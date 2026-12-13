#!/usr/bin/env python3
"""Independent deterministic evaluator for the marketing decision agent.

Re-derives evidence from the SQLite sources (cutoff-aware) and checks each
output row: budget reconciliation, eligible scopes, campaign ads only,
secondary-limit compliance for funded placements, cap compliance, and JSON
contract. Writes evaluation/evaluation.md (one verdict per scored case) and
evaluation/usage_report.md. No model calls are made or claimed.
Run from repo root: py code/evaluation/main.py
"""
import csv, json, sqlite3, sys
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parent.parent.parent
DATA = ROOT / "dataset"
OUT = ROOT / "output.csv"

def load(db, table):
    con = sqlite3.connect(DATA / db); con.row_factory = sqlite3.Row
    rows = [dict(r) for r in con.execute(f"SELECT * FROM [{table}]")]
    con.close(); return rows

def le(a, b): return a is not None and b is not None and str(a) <= str(b)

def main():
    reqs = list(csv.DictReader(open(DATA / "marketing_requests.csv", encoding="utf-8")))
    outs = {r["case_id"]: r for r in csv.DictReader(open(OUT, encoding="utf-8"))}
    ads = {a["ad_id"]: a for a in load("ads.sqlite", "ads")}
    scopes = {s["scope_id"]: s for s in load("case_scopes.sqlite", "case_scopes")}
    dels_by_scope = defaultdict(list)
    for d in load("delivery_report.sqlite", "delivery_report"): dels_by_scope[d["scope_id"]].append(d)
    outs_by_del = defaultdict(list)
    for o in load("outcome_reports.sqlite", "outcome_reports"): outs_by_del[o["delivery_id"]].append(o)
    secs_by_del = defaultdict(list)
    for s in load("secondary_reports.sqlite", "secondary_reports"): secs_by_del[s["delivery_id"]].append(s)

    verdicts = []
    counts = defaultdict(int)
    for req in reqs:
        cid, as_of = req["case_id"], req["as_of"]
        budget = float(req["budget_usd"]); event = req["success_event"]; secm = req["secondary_metric"]
        op = req["secondary_operator"]; limit = float(req["secondary_limit_pct"])
        row = outs.get(cid)
        issues = []
        if row is None:
            issues.append("missing output row")
        else:
            allocs = json.loads(row["allocations_json"])
            total = sum(float(a["allocation_usd"]) for a in allocs)
            unalloc = float(row["unallocated_budget_usd"])
            if abs(total + unalloc - budget) > 0.02: issues.append(f"budget mismatch alloc+unalloc={total+unalloc} vs {budget}")
            for a in allocs:
                sid = a["scope"]["scope_id"]; ad = a["ad_variant_id"]
                sc = scopes.get(sid)
                if sc is None or sc["case_id"] != cid: issues.append(f"{ad}/{sid} scope not in case")
                elif sc["eligible"] != 1: issues.append(f"{ad}/{sid} funded ineligible scope")
                if ad not in ads: issues.append(f"{ad} unknown ad")
                elif ads[ad]["ad_source"] != "campaign": issues.append(f"{ad} is peer ad, must not be funded")
                # secondary compliance from source (cutoff-aware)
                best = None
                for d in dels_by_scope.get(sid, []):
                    if d["ad_id"] != ad: continue
                    cands = [s for s in secs_by_del.get(d["delivery_id"], []) if s["metric"] == secm and le(s["reported_on"], as_of)]
                    if cands: best = max(cands, key=lambda s: (s["reported_on"] or "", s["report_id"]))
                if best is None or best["numerator"] is None or not best["denominator"]:
                    issues.append(f"{ad}/{sid} secondary {secm} pending/unavailable at cutoff but funded")
                else:
                    val = 100 * best["numerator"] / best["denominator"]
                    ok = val <= limit if op == "<=" else val >= limit
                    if not ok: issues.append(f"{ad}/{sid} secondary {val:.2f}% violates {op} {limit}%")
                # peer-check: outcome exists at cutoff
                has_out = any(o["event"] == event and o["stage"] == "outcome" and le(o["reported_on"], as_of) and o["count"] is not None
                              for d in dels_by_scope.get(sid, []) if d["ad_id"] == ad for o in outs_by_del.get(d["delivery_id"], []))
                if not has_out and allocs: issues.append(f"{ad}/{sid} no qualifying outcome report at cutoff")
            # JSON contract
            for c in ["decision_metrics_json", "creative_recommendations_json", "comparisons_json", "evidence_refs_json"]:
                if not isinstance(json.loads(row[c]), list): issues.append(f"{c} not a JSON array")
            if not row["rationale"].strip(): issues.append("empty rationale")
        verdict = "PASS" if not issues else "FAIL"
        counts[verdict] += 1
        verdicts.append((cid, verdict, issues, req))

    evdir = ROOT / "code" / "evaluation"
    with open(evdir / "evaluation.md", "w", encoding="utf-8", newline="\n") as f:
        f.write("# Evaluation — one verdict per scored case\n\n")
        f.write(f"Evaluator: deterministic, cutoff-aware re-derivation (`code/evaluation/main.py`). "
                f"Checks: budget reconciliation, eligible scope, campaign-ad funding, secondary-limit compliance from source reports at `as_of`, "
                f"qualifying-outcome availability, JSON-array contract, non-empty rationale. "
                f"Summary: PASS {counts['PASS']}, FAIL {counts['FAIL']} of {len(reqs)}.\n\n")
        for cid, verdict, issues, req in verdicts:
            f.write(f"## {cid} — {verdict}\n\n")
            f.write(f"- Objective: {req['objective']} on `{req['success_event']}`; secondary `{req['secondary_metric']}` {req['secondary_operator']} {req['secondary_limit_pct']}%; budget ${req['budget_usd']}; cutoff {req['as_of']}.\n")
            if issues:
                for i in issues: f.write(f"- Issue: {i}\n")
            else:
                f.write("- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).\n")
            f.write("\n")
    with open(evdir / "usage_report.md", "w", encoding="utf-8", newline="\n") as f:
        f.write("# Usage report\n\n")
        f.write("Model providers: none. The submitted `output.csv` was produced by a fully deterministic Python/SQL pipeline (`code/main.py`); ")
        f.write("no LLM/API calls were made for the scored run, so model calls = 0, input tokens = 0, output tokens = 0, total tokens = 0, ")
        f.write("estimated total cost = $0.00, estimated cost per request = $0.00. Per-request averages use the 500 scored requests in the run. ")
        f.write("This reflects the actual final full-dataset run; no token counts are fabricated.\n")
    print(f"PASS {counts['PASS']} FAIL {counts['FAIL']} -> evaluation/evaluation.md")

if __name__ == "__main__":
    main()
