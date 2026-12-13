# Verified data dictionary (inspected 2026-12-13, do not commit to GitHub without user say-so)

Root: `Orchestrate-Dec/` — `dataset/marketing_requests.csv` (500 scored, case_36+ non-contiguous),
`dataset/sample_marketing_requests.csv` (37: case_01–35, 636, 637), `dataset/sample_output.csv` (37 worked plans).

## Joins
- request.case_id → `case_scopes.sqlite:case_scopes.case_id` (eligible=1 selectable; 0/NULL excluded even if cheapest/highest volume).
- `case_scopes.scope_id` → `delivery_report.sqlite:delivery_report.scope_id`; delivery.ad_id → `ads.sqlite:ads.ad_id` (ad_source campaign|peer; peers never funded, benchmark only when comparable).
- delivery.delivery_id → `outcome_reports` (stage=outcome & event=request.success_event) and `secondary_reports` (metric=request.secondary_metric).
- `ad_limits` (scope_id, ad_id): latest row with effective_on ≤ as_of controls; later revisions excluded. Reasons may encode fixed blocks / contribution terms / zero caps.
- `ab_tests` (comparison_id, arm_id, delivery_id): compare arms only; changed_element/held_fixed text describes varied vs fixed; do not attribute single element unless isolated.
- `video_segment_metrics.delivery_id`: segment_start/end_ms relative to linked original video; reported_on ≤ as_of only.

## Cutoff semantics (as_of)
Evidence counts only if reported_on ≤ as_of. Secondary with numerator NULL and settles_on > as_of = pending (value null, meets_limit null, NOT compliant). Numerator 0 with denominator>0 = measured 0%. Outcome count NULL = unavailable. Latest qualifying report supersedes earlier for same delivery/metric (signed-definition replacements included only if ≤ as_of).

## Metrics
- cost_per_outcome = delivery.spend_usd / qualifying outcome count (confirmed).
- max_confirmed_outcomes primary value = outcome count.
- net_value (request.outcome_value_usd present, or signed terms in question/ad_limits): outcomes*value − spend; fixed-block cases: floor(block_price * outcomes/spend) projected, net = projected*(contribution−incentive) − block_price.
- secondary rate = 100*numerator/denominator; meets_limit per operator (<= or >=, equality passes).

## Allocation (flexible cases, validated on samples)
Per eligible scope: among campaign ads with confirmed outcome>0 (or =0 measured), who ALSO pass secondary (or, for >= floors, meet floor), pick best primary; allocate min(scope.max_spend_usd, ad_limit, remaining budget), scope cap shared across ads. Leave unsupported budget unallocated. Decision metrics list every evaluated (ad,scope) in the case scopes — samples list all candidates, not only funded.
