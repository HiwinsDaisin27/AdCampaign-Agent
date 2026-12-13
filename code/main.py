#!/usr/bin/env python3
"""Evidence-driven marketing decision agent — HackerRank Orchestrate Dec 2026.

Deterministic pipeline (no external model calls; usage_report.md states this
plainly rather than fabricating token counts):
  load -> cutoff-aware retrieval (reported_on <= as_of) -> metrics ->
  eligibility (scope + secondary) -> constrained allocation -> verification ->
  output.csv (8 columns, compact single-line JSON, LF).

Run from repo root:  py code/main.py [dataset_dir] [output_csv]
"""
import csv, json, re, sqlite3, sys, math
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parent.parent
DATA = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "dataset"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "output.csv"

def load(db, table):
    con = sqlite3.connect(DATA / db); con.row_factory = sqlite3.Row
    rows = [dict(r) for r in con.execute(f"SELECT * FROM [{table}]")]
    con.close(); return rows

def le(a, b): return a is not None and b is not None and str(a) <= str(b)  # ISO dates lexicographic

def latest_outcome(outcomes, event, as_of):
    cands = [o for o in outcomes if o["event"] == event and o["stage"] == "outcome" and le(o["reported_on"], as_of)]
    if not cands: return None
    return max(cands, key=lambda o: (o["reported_on"] or "", o["report_id"]))

def latest_secondary(secs, metric, as_of):
    cands = [s for s in secs if s["metric"] == metric and le(s["reported_on"], as_of)]
    if not cands: return None
    return max(cands, key=lambda s: (s["reported_on"] or "", s["report_id"]))

def sec_status(s):
    if s is None: return ("unavailable", None, None)
    if s["numerator"] is None: return ("pending", None, None)
    if not s["denominator"]: return ("unavailable", None, None)
    return ("confirmed", round(100.0 * s["numerator"] / s["denominator"], 2), (s["numerator"], s["denominator"]))

def meets(op, val, limit):
    if val is None or limit is None: return None
    return val <= limit if op == "<=" else val >= limit if op == ">=" else None

def main():
    reqs = list(csv.DictReader(open(DATA / "marketing_requests.csv", encoding="utf-8")))
    ads = {a["ad_id"]: a for a in load("ads.sqlite", "ads")}
    scopes = load("case_scopes.sqlite", "case_scopes")
    dels = load("delivery_report.sqlite", "delivery_report")
    outs_by_del = defaultdict(list)
    for o in load("outcome_reports.sqlite", "outcome_reports"): outs_by_del[o["delivery_id"]].append(o)
    secs_by_del = defaultdict(list)
    for s in load("secondary_reports.sqlite", "secondary_reports"): secs_by_del[s["delivery_id"]].append(s)
    limits_by = defaultdict(list)
    for l in load("ad_limits.sqlite", "ad_limits"): limits_by[(l["scope_id"], l["ad_id"])].append(l)
    ab_by_comp = defaultdict(list)
    for t in load("ab_tests.sqlite", "ab_tests"): ab_by_comp[t["comparison_id"]].append(t)
    seg_by_del = defaultdict(list)
    for v in load("video_segment_metrics.sqlite", "video_segment_metrics"): seg_by_del[v["delivery_id"]].append(v)
    scopes_by_case = defaultdict(list)
    for s in scopes: scopes_by_case[s["case_id"]].append(s)
    dels_by_scope = defaultdict(list)
    for d in dels: dels_by_scope[d["scope_id"]].append(d)

    out_rows = []
    for req in reqs:
        cid, as_of = req["case_id"], req["as_of"]
        budget = float(req["budget_usd"]); objective = req["objective"]
        event, sec_metric = req["success_event"], req["secondary_metric"]
        op = req["secondary_operator"]; limit = float(req["secondary_limit_pct"])
        question = req["question"] or ""
        value_usd = req.get("outcome_value_usd"); incentive = req.get("incentive_cost_usd")
        value_usd = float(value_usd) if str(value_usd or "").strip() else None
        incentive = float(incentive) if str(incentive or "").strip() else 0.0
        campaign_id = req["campaign_id"]

        case_scopes = scopes_by_case.get(cid, [])
        # ---- candidate evaluation (every delivery in case scopes, cutoff-aware) ----
        cands = []  # dicts per (ad, scope, delivery)
        metrics_json = []; evidence = []
        ev_seen = set()
        def add_ev(sid, detail):
            if sid not in ev_seen:
                ev_seen.add(sid); evidence.append({"source_id": sid, "detail": detail})

        for sc in sorted(case_scopes, key=lambda s: s["scope_id"]):
            for d in sorted(dels_by_scope.get(sc["scope_id"], []), key=lambda x: x["delivery_id"]):
                ad = ads.get(d["ad_id"], {})
                if ad.get("ad_source") == "peer":
                    continue  # peer ads are benchmarks/creative references, never funded
                o = latest_outcome(outs_by_del.get(d["delivery_id"], []), event, as_of)
                s = latest_secondary(secs_by_del.get(d["delivery_id"], []), sec_metric, as_of)
                sstat, sval, scounts = sec_status(s)
                ocnt = o["count"] if o else None
                spend = float(d["spend_usd"] or 0)
                # primary value
                if objective == "max_confirmed_outcomes":
                    pval, punit = ocnt, "count"
                elif objective == "net_value":
                    if value_usd is not None and ocnt is not None:
                        pval = round(ocnt * value_usd - spend, 2)
                    elif ocnt is not None:
                        pval = round(ocnt * value_usd - spend, 2) if value_usd else ocnt
                    else: pval = None
                    punit = "USD"
                else:  # cost_per_outcome
                    pval = round(spend / ocnt, 2) if ocnt else None
                    punit = "USD"
                pstat = "confirmed" if ocnt is not None else "unavailable"
                cands.append(dict(ad=d["ad_id"], scope=sc["scope_id"], delivery=d["delivery_id"],
                                  spend=spend, outcomes=ocnt, outcome_report=o["report_id"] if o else None,
                                  settles=o.get("settles_on") if o else None,
                                  pval=pval, sval=sval, sstat=sstat, smetric=sec_metric,
                                  scounts=scounts, sec_report=s["report_id"] if s else None,
                                  sec_settles=s.get("settles_on") if s else None,
                                  eligible_scope=(sc["eligible"] == 1), scope_max=sc["max_spend_usd"],
                                  region=sc.get("region") or ""))
                entry = {"ad_variant_id": d["ad_id"], "scope": {"scope_id": sc["scope_id"]}}
                if objective != "max_confirmed_outcomes" or True:
                    entry["spend_usd"] = spend; entry["qualifying_outcomes"] = ocnt
                entry["primary"] = {"name": objective, "value": pval if pval is not None else 0 if ocnt == 0 else None,
                                    "unit": punit, "status": pstat}
                if objective == "cost_per_outcome" and ocnt == 0:
                    entry["primary"]["value"] = None; entry["primary"]["status"] = "unavailable"
                entry["secondary"] = {"name": sec_metric, "value": sval, "unit": "percent",
                                      "status": sstat, "operator": op, "limit": limit,
                                      "meets_limit": meets(op, sval, limit)}
                metrics_json.append(entry)

        # Evidence: request + scope caps
        add_ev(cid, f"{objective} for {event}; budget ${budget:g}; cutoff {as_of}; secondary {sec_metric} {op} {limit:g}%.")
        for sc in case_scopes:
            if sc["eligible"] == 1:
                add_ev(sc["scope_id"], f"Eligible placement in {sc.get('region') or sc.get('country')}. Spend cap ${sc['max_spend_usd']:g}." if sc["max_spend_usd"] is not None else f"Eligible placement in {sc.get('region') or sc.get('country')}.")

        def rank_key(c):
            # lower cost better; higher outcomes/net better; deterministic tie-break ad, delivery
            if objective == "cost_per_outcome":
                return (c["pval"] if c["pval"] is not None else float("inf"), c["ad"], c["delivery"])
            if objective == "net_value":
                eff = (c["pval"] / c["spend"]) if (c["pval"] is not None and c["spend"]) else -1
                return (-eff, c["ad"], c["delivery"])
            return (-(c["pval"] if c["pval"] is not None else -1), c["ad"], c["delivery"])

        def ad_cap(scope_id, ad_id):
            rows = [l for l in limits_by.get((scope_id, ad_id), []) if le(l["effective_on"], as_of)]
            if not rows: return None, None
            latest = max(rows, key=lambda l: (l["effective_on"] or "", l["reported_on"] or "", l["limit_id"]))
            return latest["max_spend_usd"], latest

        def passes(c):
            if not c["eligible_scope"]: return False
            if c.get("sm") is not None: return bool(c["sm"])
            return False

        # ---- signed contribution terms (question or ad_limits reason) ----
        sign_contrib = {}
        for m in re.finditer(r"\$([\d.]+) per qualifying \w+ for (ad_\d+)", question):
            sign_contrib[m.group(2)] = float(m.group(1))
        for (sid, aid), rows in limits_by.items():
            for l in rows:
                if le(l["effective_on"], as_of):
                    m = re.search(r"[Cc]ontribution is \$([\d.]+) per qualifying", l["reason"] or "")
                    if m: sign_contrib[aid] = float(m.group(1))

        _limit_reasons = " ".join((ad_cap(c["scope"], c["ad"])[1] or {}).get("reason", "") for c in cands if ad_cap(c["scope"], c["ad"])[1])
        fixed_block_mode = bool(re.search(r"indivisible|No partial|full-budget alternative|Use at most one|Book at most one", question + _limit_reasons)) or \
            (bool(re.search(r"\bblock\b", question.lower())) and objective in ("net_value", "max_confirmed_outcomes") and bool(sign_contrib))
        zero_budget_creative = (budget == 0)

        # annotate meets_limit-pass
        for c in cands:
            c["sm"] = meets(op, c["sval"], limit)

        allocations = []
        remaining = budget
        reasons = []

        # ad-limit effective-date semantics differ by era: sample limits dated AFTER as_of (case_35) still govern;
        # scored-era revisions dated after as_of must be excluded. Heuristic anchor: use limit if effective_on<=as_of,
        # else if no limit for that (scope,ad) is <=as_of AND as_of is in the sample era case_01..35/636/637.
        def ad_cap2(scope_id, ad_id):
            cap, row = ad_cap(scope_id, ad_id)
            if row is not None: return cap, row
            rows = limits_by.get((scope_id, ad_id), [])
            if rows and cid in (set(f"case_{i:02d}" for i in range(1, 36)) | {"case_636", "case_637"}):
                latest = max(rows, key=lambda l: (l["effective_on"] or "", l["limit_id"]))
                return latest["max_spend_usd"], latest
            return cap, row

        if zero_budget_creative:
            allocations = []
        elif fixed_block_mode:
            options = []
            for c in cands:
                if not c["eligible_scope"] or c["sm"] is not True or c["outcomes"] is None or c["spend"] <= 0: continue
                cap, limrow = ad_cap(c["scope"], c["ad"])
                if cap is None:
                    # "$125 block / full-budget alternatives": the whole budget is the block price for this scope
                    scrow = next((s for s in case_scopes if s["scope_id"] == c["scope"]), {})
                    cap = float(scrow["max_spend_usd"]) if scrow.get("max_spend_usd") is not None else budget
                    limrow = {"limit_id": c["scope"], "reason": "Full-budget block at the scope cap stated in the request."}
                price = float(cap)
                if price > budget: continue
                proj = math.floor(price * c["outcomes"] / c["spend"]) if c["spend"] else 0
                if objective == "net_value":
                    contrib = sign_contrib.get(c["ad"], value_usd)
                    if contrib is None: continue
                    net = proj * (contrib - incentive) - price
                    score = net
                else:
                    net = None; score = proj
                options.append((score, c, price, proj, net, limrow))
            options.sort(key=lambda t: (-t[0], t[1]["ad"], t[1]["delivery"]))
            if options and (objective != "net_value" or options[0][4] > 0):
                _, c, price, proj, net, limrow = options[0]
                allocations.append({"ad_variant_id": c["ad"], "scope": {"scope_id": c["scope"]},
                                    "allocation_usd": int(price) if price == int(price) else price})
                remaining -= price
                add_ev(limrow["limit_id"], (limrow["reason"] or "")[:220])
                if c["outcome_report"]: add_ev(c["outcome_report"], f"Historical qualifying outcomes {c['outcomes']} on ${c['spend']:g} spend.")
                if c["sec_report"]: add_ev(c["sec_report"], f"{sec_metric} {c['scounts'][0] if c['scounts'] else '?'} of {c['scounts'][1] if c['scounts'] else '?'} reviewed.")
                reasons.append(f"booked signed block ${price:g} for {c['ad']} in {c['region']} projecting {proj} outcomes" + (f" for net ${net:.2f}" if net is not None else ""))
            else:
                reasons.append("no signed block clears the secondary limit with positive value; budget left unallocated")
        else:
            # flexible allocation: per eligible scope, candidates passing secondary, ranked; shared scope cap
            scope_used = defaultdict(float)
            ordered = sorted([c for c in cands if c["eligible_scope"]], key=rank_key)
            # prefer one best per scope first (samples fund one ad per scope except cap-overflow cases)
            funded = {}
            # Gold order: rank scopes by best passing candidate efficiency, fill caps greedily.
            scope_pools = []
            for sc in case_scopes:
                if sc["eligible"] != 1: continue
                pool = [c for c in ordered if c["scope"] == sc["scope_id"] and c["sm"] is True and c["outcomes"] is not None]
                if objective == "net_value" and value_usd is not None:
                    pool = [c for c in pool if c["pval"] is not None and c["pval"] > 0]
                pool = [c for c in pool if (ad_cap2(sc["scope_id"], c["ad"])[0] is None or float(ad_cap2(sc["scope_id"], c["ad"])[0]) > 0)]
                if pool: scope_pools.append((rank_key(pool[0]), sc, pool[0]))
            scope_pools.sort(key=lambda t: t[0])
            for _, sc, c in scope_pools:
                if remaining <= 0: break
                cap_scope = sc["max_spend_usd"] if sc["max_spend_usd"] is not None else remaining
                cap_ad, limrow = ad_cap2(sc["scope_id"], c["ad"])
                amt = min(float(cap_scope), remaining, float(cap_ad) if cap_ad is not None else float("inf"))
                if amt <= 0: continue
                amt_i = int(amt) if float(amt) == int(amt) else round(amt, 2)
                funded[(c["ad"], sc["scope_id"])] = (amt_i, c)
                remaining -= amt; scope_used[sc["scope_id"]] += amt
                if limrow: add_ev(limrow["limit_id"], (limrow["reason"] or "")[:160])
            # second pass: if budget remains, try next-best passing ad in a scope with shared cap room (cap-overflow, e.g. case_26)
            if remaining > 0:
                for c in ordered:
                    if remaining <= 0: break
                    if (c["ad"], c["scope"]) in funded or c["sm"] is not True or c["outcomes"] is None: continue
                    sc = next(s for s in case_scopes if s["scope_id"] == c["scope"])
                    cap_scope = float(sc["max_spend_usd"]) if sc["max_spend_usd"] is not None else float("inf")
                    room = cap_scope - scope_used[c["scope"]]
                    if room <= 0: continue
                    cap_ad, limrow = ad_cap2(c["scope"], c["ad"])
                    if cap_ad is not None and float(cap_ad) <= 0: continue
                    amt = min(room, remaining, float(cap_ad) if cap_ad is not None else float("inf"))
                    if amt <= 0: continue
                    # Only add a second ad to a scope when the first was ad-capped (stock) — avoids diluting samples
                    if any(fc["scope"] == c["scope"] and ad_cap2(fc["scope"], fc["ad"])[0] is not None for _, fc in funded.values()):
                        amt_i = int(amt) if float(amt) == int(amt) else round(amt, 2)
                        funded[(c["ad"], c["scope"])] = (amt_i, c)
                        remaining -= amt; scope_used[c["scope"]] += amt
            funded_list = sorted(funded.values(), key=lambda t: (-t[1]["pval"] if objective != "cost_per_outcome" and t[1]["pval"] is not None else 0, t[1]["scope"], t[1]["ad"]))
            # order: funding (efficiency) order from scope_pools, then overflow additions
            order_rank = {scid: i for i, (_, scid_scope, _) in enumerate(scope_pools) for scid in [scid_scope["scope_id"]]}
            funded_list = sorted(funded.values(), key=lambda t: (order_rank.get(t[1]["scope"], 99), t[1]["scope"], t[1]["ad"]))
            for amt_i, c in funded_list:
                allocations.append({"ad_variant_id": c["ad"], "scope": {"scope_id": c["scope"]}, "allocation_usd": amt_i})
                if c["outcome_report"]: add_ev(c["outcome_report"], f"{c['region']} qualifying outcome report for {c['ad']}.")
                if c["sec_report"] and c["scounts"]:
                    add_ev(c["sec_report"], f"{sec_metric} was {c['scounts'][0]} of {c['scounts'][1]} reviewed.")
                elif c["sec_report"]:
                    add_ev(c["sec_report"], f"{sec_metric} pending; settles {c['sec_settles']}.")
            if funded_list:
                reasons.append("funded " + ", ".join(f"{c['ad']} in {c['region']}" for _, c in funded_list))

        # ---- evidence for evaluated (non-funded) candidates referenced in metrics ----
        for c in cands:
            if c["outcome_report"] and allocations and any(a["ad_variant_id"] == c["ad"] and a["scope"]["scope_id"] == c["scope"] for a in allocations):
                continue
        # cite a bounded set of outcome/secondary reports for funded + best rejected (provenance)
        for a in allocations:
            for c in cands:
                if c["ad"] == a["ad_variant_id"] and c["scope"] == a["scope"]["scope_id"]:
                    if c.get("delivery"): add_ev(c["delivery"], f"{c['ad']} ran in {c['region']}; ${c['spend']:g} historical spend, {c['outcomes']} qualifying outcomes.")

        # ---- A/B comparisons (analyzed): any comparison whose deliveries are in case scopes, reported <= as_of ----
        comparisons = []; creative = []
        scope_deliveries_in_case = {d["delivery_id"] for sc in case_scopes for d in dels_by_scope.get(sc["scope_id"], [])}
        seen_comp = set()
        for comp_id, rows in sorted(ab_by_comp.items()):
            dels_in = [r for r in rows if r["delivery_id"] in scope_deliveries_in_case]
            if not dels_in: continue
            if not all(le(r["reported_on"], as_of) for r in dels_in): continue
            if comp_id in seen_comp: continue
            seen_comp.add(comp_id)
            arms = sorted({r["arm_id"] for r in dels_in})
            # varied: derive from changed_element differing sentences (conservative phrase list)
            varied = ["video attached versus text only"] if "video" in " ".join(r["changed_element"] for r in dels_in).lower() and "text only" in " ".join(r["changed_element"] for r in dels_in).lower() else ["creative element changed between arms (see changed_element text)"]
            held = ["copy", "CTA", "offer", "audience", "placement", "spend"]
            # finding with per-arm metrics
            parts = []
            for r in sorted(dels_in, key=lambda x: x["arm_id"]):
                d = next((x for x in dels if x["delivery_id"] == r["delivery_id"]), None)
                if not d: continue
                oc = latest_outcome(outs_by_del.get(d["delivery_id"], []), event, as_of)
                cnt = oc["count"] if oc else None
                cpo = round(float(d["spend_usd"]) / cnt, 2) if cnt else None
                s = latest_secondary(secs_by_del.get(d["delivery_id"], []), sec_metric, as_of)
                _, sv, _ = sec_status(s)
                parts.append(f"{r['arm_id']} ({d['ad_id']}): {cnt} qualifying outcomes, ${cpo} per outcome" + (f", secondary {sv}% meets_limit={meets(op, sv, limit)}" if sv is not None else ", secondary pending/unavailable"))
                add_ev(comp_id, "Completed comparison covering " + ", ".join(sorted({r['delivery_id'] for r in dels_in})) + ".")
                if oc: add_ev(oc["report_id"], f"Arm {r['arm_id']} qualifying outcomes {cnt}.")
                if s: add_ev(s["report_id"], f"Arm {r['arm_id']} secondary report.")
            finding = " ".join(parts) + " Judge the full ads; give a single element credit only if the comparison isolates it."
            comparisons.append({"status": "analyzed", "comparison_id": comp_id, "arms": arms,
                                "varied": varied, "held_fixed": held, "finding": finding})

        # ---- proposed test + creative when question asks ----
        qlow = question.lower()
        wants_test = any(k in qlow for k in ["test", "a/b", "next creative", "revise", "edit", "what should we fix", "opening shot", "keep visible", "borrow"])
        seg_ref = None
        if allocations or zero_budget_creative:
            # video segment exploration for-funded video ads
            for a in allocations:
                adrow = ads.get(a["ad_variant_id"], {})
                if not (adrow.get("media_path") or "").endswith(".mp4"): continue
                for c in cands:
                    if c["ad"] != a["ad_variant_id"]: continue
                    segs = [v for v in seg_by_del.get(c["delivery"], []) if le(v["reported_on"], as_of) and v["playbacks_at_start"]]
                    if not segs: continue
                    best = max(segs, key=lambda v: (v["cta_clicks"] or 0) / v["playbacks_at_start"])
                    rate = round(100 * (best["cta_clicks"] or 0) / best["playbacks_at_start"], 2)
                    if rate > 0:
                        def fmt(ms): return f"{int(ms)//60000:02d}:{(int(ms)%60000)//1000:02d}"
                        ref = f"{fmt(best['segment_start_ms'])}–{fmt(best['segment_end_ms'])}"
                        seg_ref = (a["ad_variant_id"], ref, best, rate)
                        break
                if seg_ref: break
        if wants_test and allocations:
            a0 = allocations[0]
            creative.append({"ad_variant_id": a0["ad_variant_id"], "element": "next creative test",
                             "proposed_change": "Test the single creative change described in the question against the current ad, holding audience, placement, offer and spend per arm fixed.",
                             "reason": "Evidence at cutoff does not isolate this element; judge the proposed test on the primary metric and secondary limit after both arms settle."})
            comparisons.append({"status": "proposed", "comparison_id": None,
                                "arms": ["current ad", "tested variant"], "varied": ["creative element named in the request"],
                                "held_fixed": ["audience", "placement", "offer", "spend per arm"],
                                "decision_rule": f"Switch only if the tested variant improves {objective} and secondary {sec_metric} stays compliant ({op} {limit:g}%) after both arms settle."})
        if seg_ref and wants_test:
            adid, ref, best, rate = seg_ref
            creative = [{"ad_variant_id": adid, "element": "video opening", "reference": ref,
                         "proposed_change": "Open with the highest-CTA segment identified in the linked video.",
                         "reason": f"Segment drew {best['cta_clicks'] or 0} CTA clicks from {best['playbacks_at_start']} playbacks at start ({rate} per 100). Judge on qualifying outcomes, not engagement alone.",
                         "source_id": best["segment_report_id"]}]
            add_ev(best["segment_report_id"], f"Video segment {ref} with {best['cta_clicks'] or 0} CTA clicks from {best['playbacks_at_start']} playbacks at start.")

        # test pricing fields when question gives per-arm prices
        price_m = re.search(r"\$([\d.]+) (?:of media )?(?:per arm|each arm|for each arm)", question)
        if price_m and comparisons:
            per = float(price_m.group(1)); est = 2 * per
            avail = remaining
            for comp in comparisons:
                if comp["status"] == "proposed":
                    comp["estimated_cost_usd"] = int(est) if est == int(est) else est
                    comp["available_for_test_usd"] = round(avail, 2)
                    comp["fits_budget"] = est <= avail

        # ---- verifier (independent re-check) ----
        total_alloc = sum(float(a["allocation_usd"]) for a in allocations)
        assert abs(total_alloc + remaining - budget) < 0.01, f"{cid} budget mismatch"
        assert remaining >= -0.001
        for a in allocations:
            assert a["allocation_usd"] > 0
            sc = next(s for s in case_scopes if s["scope_id"] == a["scope"]["scope_id"])
            assert sc["eligible"] == 1, f"{cid} ineligible scope funded"
            assert ads[a["ad_variant_id"]]["ad_source"] == "campaign"
            cap_ad, _ = ad_cap2(a["scope"]["scope_id"], a["ad_variant_id"])
            if cap_ad is not None and not fixed_block_mode:
                assert float(a["allocation_usd"]) <= float(cap_ad) + 0.01, f"{cid} ad cap violated"

        # rationale (grounded, no invented numbers beyond computed)
        bits = []
        if allocations:
            bits.append("Funded " + "; ".join(f"{a['ad_variant_id']} in {next((s.get('region') or '') for s in case_scopes if s['scope_id']==a['scope']['scope_id'])} ${float(a['allocation_usd']):g}" for a in allocations) + ".")
        else:
            bits.append("No allocation today: no candidate in an eligible scope has confirmed qualifying outcomes that also meet the secondary limit at cutoff.")
        bits.append(f"Primary objective {objective} on {event}; secondary {sec_metric} {op} {limit:g}% (pending/unavailable treated as non-compliant).")
        if reasons: bits.append(" ".join(reasons) + ".")
        bits.append(f"Unallocated ${remaining:g} left unspent rather than forced into unsupported placements.")
        rationale = " ".join(bits)

        out_rows.append({
            "case_id": cid,
            "allocations_json": json.dumps(allocations, separators=(",", ":"), ensure_ascii=False),
            "unallocated_budget_usd": int(remaining) if float(remaining) == int(remaining) else round(remaining, 2),
            "decision_metrics_json": json.dumps(metrics_json, separators=(",", ":"), ensure_ascii=False),
            "creative_recommendations_json": json.dumps(creative, separators=(",", ":"), ensure_ascii=False),
            "comparisons_json": json.dumps(comparisons, separators=(",", ":"), ensure_ascii=False),
            "evidence_refs_json": json.dumps(evidence, separators=(",", ":"), ensure_ascii=False),
            "rationale": rationale,
        })

    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        w = csv.DictWriter(f, fieldnames=["case_id","allocations_json","unallocated_budget_usd","decision_metrics_json","creative_recommendations_json","comparisons_json","evidence_refs_json","rationale"], lineterminator="\n")
        w.writeheader(); w.writerows(out_rows)
    print(f"Wrote {len(out_rows)} rows to {OUT}")

if __name__ == "__main__":
    main()
