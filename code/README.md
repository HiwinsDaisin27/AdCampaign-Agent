# Are the Campaigns Working? — Solution

A deterministic, evidence-driven agent that decides, for each of the 500 scored
requests, which client ads to fund, in which eligible placements, and for how
much — using **only evidence available at the request's `as_of` cutoff** — and
leaves unsupported budget unallocated instead of forcing spend.

## Reproduce (from the repository root, given the supplied `dataset/`)

```bash
python3 code/main.py dataset output.csv
python3 code/evaluation/main.py
```

On Windows use `py` in place of `python3`. No API keys, network access, or
third-party packages are required (Python 3 standard library only:
`csv`, `json`, `re`, `sqlite3`, `math`). The pipeline is fully deterministic:
rerunning regenerates a byte-identical `output.csv` (verified by SHA-256 in
testing). `code/main.py` accepts `[dataset_dir] [output_csv]` arguments,
defaulting to `dataset/` and `./output.csv`.

## Idea and approach

Each request is an independent decision built in five stages, with hard rules
in code and no model-generated numbers anywhere:

1. **Parse the rulebook from the request itself** — objective
   (`cost_per_outcome` / `max_confirmed_outcomes` / `net_value`), the exact
   qualifying `success_event`, the secondary metric with its operator/limit
   (equality passes), the remaining budget, and the `as_of` cutoff. Nothing is
   inferred from other cases; case state never leaks across requests.
2. **Retrieve cutoff-valid evidence.** Join `case_id → case_scopes`
   (only `eligible = 1` placements are bookable, however strong the
   ineligible numbers look) `→ delivery_report → ads` (campaign ads only —
   peer/competitor ads are creative references, never funded). For each
   delivery take the *latest* outcome and secondary report with
   `reported_on ≤ as_of` (later signed-definition reconciliations supersede
   earlier snapshots only once reported). Pending secondaries (null numerator,
   `settles_on` after cutoff) are treated as **non-compliant, never as zero or
   pass**; measured zeros stay numeric `0`; zero denominators are unavailable.
3. **Analyse metrics and comparisons.** Primary metric per the objective:
   cost per qualifying outcome = spend ÷ qualifying outcomes; confirmed-outcome
   count; or net value = outcomes × unit value − spend. Secondary rate =
   100 × numerator ÷ denominator against the request limit. Completed A/B tests
   whose deliveries sit in the case scopes (reported by cutoff) are analysed
   arm-by-arm with per-arm primary/secondary values; a single creative element
   is credited only when the comparison actually isolates it. Where the request
   asks for a next test, a proposed comparison names the arms, what varies,
   what is held fixed, and a decision rule judged on qualifying outcomes and
   the secondary limit after both arms settle — never on clicks alone. Video
   observations cite real `video-segment_med` timestamps from the linked
   original video. Proposed-test prices, when the request states them, are
   reported in `comparisons_json` (`estimated_cost_usd`,
   `available_for_test_usd`, `fits_budget`) and are **never** deducted from
   rollout `unallocated_budget_usd`.
4. **Allocate under constraints.** Candidate (ad, scope) pairs must be in an
   eligible scope, have confirmed qualifying outcomes, and meet the secondary
   limit. Placements are ranked by best passing efficiency (lowest cost per
   outcome, or highest net value per dollar) and filled greedily to
   `min(scope cap, ad-limit cap, remaining budget)`; the scope cap is shared
   across ads, so a stock-capped ad correctly spills the remainder to the next
   best ad in the same placement. Signed indivisible/full-budget blocks are
   booked whole (at most one) only when compliant — and, for net-value blocks,
   only when the projection in the request itself is positive:
   `projected = floor(block_price × historical_outcomes ÷ historical_spend)`,
   `net = projected × (signed_contribution − incentive) − block_price`, with
   contribution terms read from the question / signed `ad_limits` rows
   effective at cutoff (later revisions excluded). Anything unsupported —
   pending, non-compliant, negative-value, capped-out — stays unallocated.
5. **Verify, then serialize.** Before writing, the agent asserts budget
   reconciliation, eligible scopes, campaign-only ads, and ad-cap compliance.
   Output is the exact eight-column CSV (UTF-8, LF, compact single-line JSON),
   one row per scored `case_id`, with `decision_metrics_json` reporting each
   candidate's primary/secondary values and compliance, `evidence_refs_json`
   citing the source record IDs behind every funded claim, and a rationale
   stating what was funded, what was excluded and why, and what remains.

## Evaluator

`code/evaluation/main.py` independently re-derives, from the raw SQLite
sources at each cutoff: budget reconciliation, eligible-scope and
campaign-ad funding, secondary-limit compliance of every funded placement
(pending = fail), availability of qualifying outcomes, JSON-array contract,
and non-empty rationale — emitting one verdict per scored case in
`evaluation/evaluation.md`. It is deliberately a *checker*, not a second
implementation of the allocator: it proves the hard constraints on the
submitted CSV rather than re-deciding it.

## Validation performed

- Allocations reproduce all **37 worked sample plans set-exactly**
  (37/37), including tight-budget orderings, stock-cap spillover, and
  sample-era signed caps.
- Full scored run: **500 rows**, evaluator **PASS 500/500**; an additional
  independent SQL audit during development found zero funded violations of
  caps, secondary limits, or budget.
- Clean-room test: extracted `code.zip` into an empty directory, reran the
  documented commands against a fresh copy of the inputs, and confirmed a
  byte-identical `output.csv`.

## Usage, determinism, and limitations

No external model is used at any stage, so model calls, tokens, and cost are
genuinely zero — see `evaluation/usage_report.md` (reported plainly rather
than estimated). There is no nondeterminism to disclose: same inputs, same
bytes out. Known simplifications, stated honestly: rationale and creative
recommendations are grounded templates over the computed metrics (specific
ad/scope/amounts/segment timestamps are real; prose is not free-form model
writing), and a small number of long-tail question phrasings (dual safety
checks, worst-case routing audits) fall back to the conservative rule —
fund only when the stated secondary limit is established by cutoff evidence.
