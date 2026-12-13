# Evaluation — one verdict per scored case

Evaluator: deterministic, cutoff-aware re-derivation (`code/evaluation/main.py`). Checks: budget reconciliation, eligible scope, campaign-ad funding, secondary-limit compliance from source reports at `as_of`, qualifying-outcome availability, JSON-array contract, non-empty rationale. Summary: PASS 500, FAIL 0 of 500.

## case_36 — PASS

- Objective: net_value on `net_fulfilled_featured_apple_unit`; secondary `late_gift_fulfillment_rate` <= 6%; budget $125; cutoff 2026-12-16.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_37 — PASS

- Objective: cost_per_outcome on `fulfilled_first_app_order_from_new_install`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-10-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_38 — PASS

- Objective: cost_per_outcome on `fulfilled_featured_multipack_order`; secondary `stock_related_cancellation_rate` <= 8%; budget $145; cutoff 2026-12-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_41 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_gift_claim`; secondary `rejected_eligible_area_claim_rate` <= 8%; budget $135; cutoff 2026-12-12.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_43 — PASS

- Objective: cost_per_outcome on `retained_eligible_fold8_switcher_order`; secondary `eligible_fold8_return_rate` <= 10%; budget $160; cutoff 2026-03-24.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_44 — PASS

- Objective: net_value on `retained_eligible_playset_order`; secondary `late_gift_delivery_rate` <= 8%; budget $125; cutoff 2026-12-16.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_46 — PASS

- Objective: cost_per_outcome on `first_confirmed_two_channel_cross_post`; secondary `two_channel_publication_failure_rate` <= 12%; budget $135; cutoff 2026-04-11.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_47 — PASS

- Objective: cost_per_outcome on `first_confirmed_two_channel_cross_post`; secondary `two_channel_publication_failure_rate` <= 12%; budget $135; cutoff 2026-04-10.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_48 — PASS

- Objective: cost_per_outcome on `attended_qualified_token_spend_demo`; secondary `qualified_demo_no_show_rate` <= 20%; budget $130; cutoff 2026-01-16.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_49 — PASS

- Objective: cost_per_outcome on `verified_eligible_in_store_purchase`; secondary `invalid_campaign_code_rate` <= 10%; budget $150; cutoff 2026-05-22.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_50 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_kit_request`; secondary `kit_eligibility_rejection_rate` <= 12%; budget $166; cutoff 2026-01-27.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_52 — PASS

- Objective: cost_per_outcome on `verified_eligible_in_store_purchase`; secondary `invalid_campaign_code_rate` <= 10%; budget $150; cutoff 2026-05-22.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_54 — PASS

- Objective: max_confirmed_outcomes on `retained_eligible_fold8_switcher_order`; secondary `eligible_fold8_return_rate` <= 10%; budget $160; cutoff 2026-03-26.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_55 — PASS

- Objective: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $120; cutoff 2026-08-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_57 — PASS

- Objective: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`; secondary `number_transfer_failure_rate` <= 10%; budget $145; cutoff 2026-03-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_58 — PASS

- Objective: cost_per_outcome on `verified_first_sandbox_campaign_published`; secondary `first_sandbox_publish_failure_rate` <= 10%; budget $120; cutoff 2026-08-28.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_59 — PASS

- Objective: net_value on `fulfilled_paid_featured_tiramisu_drink_order`; secondary `paid_pickup_cancellation_rate` <= 8%; budget $135; cutoff 2026-07-24.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_60 — PASS

- Objective: cost_per_outcome on `verified_eligible_in_store_purchase`; secondary `invalid_campaign_code_rate` <= 10%; budget $150; cutoff 2026-05-23.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_61 — PASS

- Objective: cost_per_outcome on `eligible_attributed_first_app_open`; secondary `install_eligibility_rejection_rate` <= 5%; budget $140; cutoff 2026-09-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_62 — PASS

- Objective: cost_per_outcome on `first_submitted_review_of_passing_agent_change`; secondary `first_exercise_test_failure_rate` <= 12%; budget $125; cutoff 2026-10-07.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_63 — PASS

- Objective: max_confirmed_outcomes on `four_distinct_lines_active_and_ports_complete`; secondary `number_transfer_failure_rate` <= 10%; budget $145; cutoff 2026-03-13.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_64 — PASS

- Objective: cost_per_outcome on `verified_first_sandbox_campaign_published`; secondary `first_sandbox_publish_failure_rate` <= 10%; budget $120; cutoff 2026-08-27.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_65 — PASS

- Objective: cost_per_outcome on `first_confirmed_two_channel_cross_post`; secondary `two_channel_publication_failure_rate` <= 12%; budget $135; cutoff 2026-04-09.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_67 — PASS

- Objective: net_value on `retained_eligible_coastal_collection_order`; secondary `coastal_collection_return_rate` <= 8%; budget $155; cutoff 2026-06-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_68 — PASS

- Objective: cost_per_outcome on `retained_eligible_air_monarch_iv_order`; secondary `eligible_air_monarch_iv_return_rate` <= 10%; budget $125; cutoff 2026-09-27.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_70 — PASS

- Objective: cost_per_outcome on `retained_eligible_air_monarch_iv_order`; secondary `eligible_air_monarch_iv_return_rate` <= 10%; budget $125; cutoff 2026-09-23.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_71 — PASS

- Objective: cost_per_outcome on `retained_eligible_soundgear_clips_order`; secondary `eligible_soundgear_clips_return_rate` <= 10%; budget $150; cutoff 2026-07-16.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_72 — PASS

- Objective: cost_per_outcome on `first_paid_delivered_eligible_app_order`; secondary `first_order_delivery_failure_rate` <= 10%; budget $120; cutoff 2026-11-21.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_73 — PASS

- Objective: cost_per_outcome on `first_submitted_review_of_passing_agent_change`; secondary `first_exercise_test_failure_rate` <= 12%; budget $125; cutoff 2026-10-10.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_74 — PASS

- Objective: cost_per_outcome on `retained_order_with_featured_creme_bar`; secondary `featured_bar_substitution_rate` <= 10%; budget $160; cutoff 2026-05-05.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_75 — PASS

- Objective: cost_per_outcome on `attended_qualified_token_spend_demo`; secondary `qualified_demo_no_show_rate` <= 20%; budget $130; cutoff 2026-01-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_76 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_gift_claim`; secondary `approved_poster_share_of_qr_entries` >= 88%; budget $135; cutoff 2026-12-11.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_77 — PASS

- Objective: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $120; cutoff 2026-08-22.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_78 — PASS

- Objective: cost_per_outcome on `retained_eligible_air_monarch_iv_order`; secondary `eligible_air_monarch_iv_return_rate` <= 10%; budget $125; cutoff 2026-09-25.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_80 — PASS

- Objective: cost_per_outcome on `first_completed_assigned_test_mode_checkout`; secondary `live_mode_misrouting_rate` <= 2%; budget $140; cutoff 2026-10-24.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_81 — PASS

- Objective: net_value on `retained_eligible_coastal_collection_order`; secondary `coastal_collection_return_rate` <= 8%; budget $155; cutoff 2026-06-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_82 — PASS

- Objective: cost_per_outcome on `first_submitted_review_of_passing_agent_change`; secondary `first_exercise_test_failure_rate` <= 12%; budget $125; cutoff 2026-10-06.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_83 — PASS

- Objective: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`; secondary `dealer_no_show_rate` <= 18%; budget $155; cutoff 2026-04-22.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_85 — PASS

- Objective: cost_per_outcome on `fulfilled_first_app_order_from_new_install`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-10-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_86 — PASS

- Objective: cost_per_outcome on `retained_order_with_featured_creme_bar`; secondary `featured_bar_substitution_rate` <= 10%; budget $160; cutoff 2026-05-07.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_87 — PASS

- Objective: cost_per_outcome on `first_fulfilled_attributed_app_order`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-06-02.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_88 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_kit_request`; secondary `kit_eligibility_rejection_rate` <= 12%; budget $166; cutoff 2026-01-27.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_89 — PASS

- Objective: cost_per_outcome on `retained_eligible_stack_case_order`; secondary `eligible_case_return_rate` <= 10%; budget $150; cutoff 2026-05-16.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_90 — PASS

- Objective: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`; secondary `late_gift_fulfillment_rate` <= 6%; budget $125; cutoff 2026-12-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_91 — PASS

- Objective: cost_per_outcome on `first_confirmed_two_channel_cross_post`; secondary `two_channel_publication_failure_rate` <= 12%; budget $174; cutoff 2026-04-07.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_93 — PASS

- Objective: cost_per_outcome on `first_completed_eligible_trade_in_estimate`; secondary `invalid_estimate_rate` <= 8%; budget $155; cutoff 2026-11-06.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_94 — PASS

- Objective: cost_per_outcome on `verified_eligible_in_store_purchase`; secondary `invalid_campaign_code_rate` <= 10%; budget $150; cutoff 2026-05-22.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_99 — PASS

- Objective: cost_per_outcome on `fulfilled_featured_multipack_order`; secondary `stock_related_cancellation_rate` <= 8%; budget $145; cutoff 2026-12-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_100 — PASS

- Objective: cost_per_outcome on `retained_order_with_featured_creme_bar`; secondary `featured_bar_substitution_rate` <= 10%; budget $160; cutoff 2026-05-05.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_101 — PASS

- Objective: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`; secondary `paid_pickup_cancellation_rate` <= 8%; budget $135; cutoff 2026-07-24.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_102 — PASS

- Objective: cost_per_outcome on `first_fulfilled_attributed_app_order`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-06-02.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_103 — PASS

- Objective: cost_per_outcome on `attended_qualified_token_spend_demo`; secondary `qualified_demo_no_show_rate` <= 20%; budget $130; cutoff 2026-01-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_106 — PASS

- Objective: cost_per_outcome on `retained_eligible_soundgear_clips_order`; secondary `eligible_soundgear_clips_return_rate` <= 10%; budget $150; cutoff 2026-07-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_107 — PASS

- Objective: cost_per_outcome on `retained_eligible_fold8_switcher_order`; secondary `eligible_fold8_return_rate` <= 10%; budget $160; cutoff 2026-03-27.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_109 — PASS

- Objective: cost_per_outcome on `first_confirmed_two_channel_cross_post`; secondary `two_channel_publication_failure_rate` <= 12%; budget $135; cutoff 2026-04-07.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_111 — PASS

- Objective: cost_per_outcome on `first_verified_assigned_workflow_after_install`; secondary `workflow_verification_failure_rate` <= 12%; budget $130; cutoff 2026-11-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_112 — PASS

- Objective: cost_per_outcome on `first_paid_delivered_eligible_app_order`; secondary `first_order_delivery_failure_rate` <= 10%; budget $120; cutoff 2026-11-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_113 — PASS

- Objective: cost_per_outcome on `first_confirmed_two_channel_cross_post`; secondary `two_channel_publication_failure_rate` <= 12%; budget $174; cutoff 2026-04-07.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_114 — PASS

- Objective: cost_per_outcome on `fulfilled_eligible_first_grocery_order`; secondary `substitution_rate` <= 10%; budget $160; cutoff 2026-07-01.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_115 — PASS

- Objective: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`; secondary `late_gift_fulfillment_rate` <= 6%; budget $125; cutoff 2026-12-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_116 — PASS

- Objective: cost_per_outcome on `verified_eligible_in_store_purchase`; secondary `invalid_campaign_code_rate` <= 10%; budget $150; cutoff 2026-05-23.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_117 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_gift_claim`; secondary `rejected_eligible_area_claim_rate` <= 8%; budget $135; cutoff 2026-12-12.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_118 — PASS

- Objective: cost_per_outcome on `first_completed_eligible_trade_in_estimate`; secondary `invalid_estimate_rate` <= 8%; budget $155; cutoff 2026-11-04.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_119 — PASS

- Objective: cost_per_outcome on `attended_qualified_token_spend_demo`; secondary `qualified_demo_no_show_rate` <= 20%; budget $130; cutoff 2026-01-13.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_121 — PASS

- Objective: cost_per_outcome on `retained_eligible_air_monarch_iv_order`; secondary `eligible_air_monarch_iv_return_rate` <= 10%; budget $184; cutoff 2026-09-23.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_122 — PASS

- Objective: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`; secondary `paid_pickup_cancellation_rate` <= 8%; budget $176; cutoff 2026-07-22.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_123 — PASS

- Objective: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`; secondary `paid_pickup_cancellation_rate` <= 8%; budget $135; cutoff 2026-07-25.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_124 — PASS

- Objective: cost_per_outcome on `verified_first_published_working_project`; secondary `post_publish_verification_failure_rate` <= 10%; budget $145; cutoff 2026-02-04.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_126 — PASS

- Objective: cost_per_outcome on `verified_first_published_working_project`; secondary `post_publish_verification_failure_rate` <= 10%; budget $145; cutoff 2026-02-06.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_127 — PASS

- Objective: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`; secondary `number_transfer_failure_rate` <= 10%; budget $145; cutoff 2026-03-13.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_128 — PASS

- Objective: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`; secondary `late_gift_fulfillment_rate` <= 6%; budget $125; cutoff 2026-12-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_129 — PASS

- Objective: cost_per_outcome on `unique_confirmed_intended_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $140; cutoff 2026-02-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_131 — PASS

- Objective: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`; secondary `late_gift_fulfillment_rate` <= 6%; budget $125; cutoff 2026-12-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_132 — PASS

- Objective: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`; secondary `late_gift_fulfillment_rate` <= 6%; budget $125; cutoff 2026-12-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_133 — PASS

- Objective: cost_per_outcome on `attended_qualified_token_spend_demo`; secondary `qualified_demo_no_show_rate` <= 20%; budget $130; cutoff 2026-01-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_134 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_gift_claim`; secondary `rejected_eligible_area_claim_rate` <= 8%; budget $135; cutoff 2026-12-12.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_135 — PASS

- Objective: cost_per_outcome on `first_confirmed_two_channel_cross_post`; secondary `two_channel_publication_failure_rate` <= 12%; budget $135; cutoff 2026-04-09.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_138 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_gift_claim`; secondary `rejected_eligible_area_claim_rate` <= 8%; budget $181; cutoff 2026-12-09.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_139 — PASS

- Objective: cost_per_outcome on `retained_eligible_fold8_switcher_order`; secondary `eligible_fold8_return_rate` <= 10%; budget $160; cutoff 2026-03-24.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_140 — PASS

- Objective: cost_per_outcome on `verified_first_published_working_project`; secondary `post_publish_verification_failure_rate` <= 10%; budget $145; cutoff 2026-02-08.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_141 — PASS

- Objective: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`; secondary `paid_pickup_cancellation_rate` <= 8%; budget $135; cutoff 2026-07-26.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_142 — PASS

- Objective: cost_per_outcome on `retained_order_with_featured_creme_bar`; secondary `featured_bar_substitution_rate` <= 10%; budget $160; cutoff 2026-05-09.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_143 — PASS

- Objective: cost_per_outcome on `verified_first_published_working_project`; secondary `post_publish_verification_failure_rate` <= 10%; budget $145; cutoff 2026-02-04.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_145 — PASS

- Objective: net_value on `retained_eligible_air_monarch_iv_order`; secondary `eligible_air_monarch_iv_return_rate` <= 10%; budget $125; cutoff 2026-09-25.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_147 — PASS

- Objective: cost_per_outcome on `attended_qualified_token_spend_demo`; secondary `qualified_demo_no_show_rate` <= 20%; budget $130; cutoff 2026-01-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_148 — PASS

- Objective: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $120; cutoff 2026-08-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_149 — PASS

- Objective: cost_per_outcome on `verified_first_sandbox_campaign_published`; secondary `first_sandbox_publish_failure_rate` <= 10%; budget $120; cutoff 2026-08-25.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_150 — PASS

- Objective: net_value on `retained_eligible_playset_order`; secondary `late_gift_delivery_rate` <= 8%; budget $125; cutoff 2026-12-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_151 — PASS

- Objective: net_value on `retained_eligible_coastal_collection_order`; secondary `coastal_collection_return_rate` <= 8%; budget $155; cutoff 2026-06-21.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_152 — PASS

- Objective: cost_per_outcome on `retained_eligible_stack_case_order`; secondary `eligible_case_return_rate` <= 10%; budget $150; cutoff 2026-05-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_153 — PASS

- Objective: cost_per_outcome on `attended_qualified_token_spend_demo`; secondary `qualified_demo_no_show_rate` <= 20%; budget $196; cutoff 2026-01-13.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_155 — PASS

- Objective: net_value on `retained_eligible_coastal_collection_order`; secondary `coastal_collection_return_rate` <= 8%; budget $155; cutoff 2026-06-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_156 — PASS

- Objective: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`; secondary `late_gift_fulfillment_rate` <= 6%; budget $125; cutoff 2026-12-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_157 — PASS

- Objective: cost_per_outcome on `fulfilled_first_app_order_from_new_install`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-10-16.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_158 — PASS

- Objective: net_value on `retained_eligible_coastal_collection_order`; secondary `coastal_collection_return_rate` <= 8%; budget $155; cutoff 2026-06-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_160 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_gift_claim`; secondary `rejected_eligible_area_claim_rate` <= 8%; budget $135; cutoff 2026-12-13.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_161 — PASS

- Objective: cost_per_outcome on `retained_eligible_air_monarch_iv_order`; secondary `eligible_air_monarch_iv_return_rate` <= 10%; budget $125; cutoff 2026-09-26.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_162 — PASS

- Objective: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`; secondary `dealer_no_show_rate` <= 18%; budget $155; cutoff 2026-04-24.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_164 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_kit_request`; secondary `kit_eligibility_rejection_rate` <= 12%; budget $120; cutoff 2026-01-29.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_165 — PASS

- Objective: cost_per_outcome on `first_submitted_review_of_passing_agent_change`; secondary `first_exercise_test_failure_rate` <= 12%; budget $125; cutoff 2026-10-06.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_166 — PASS

- Objective: cost_per_outcome on `verified_first_published_working_project`; secondary `post_publish_verification_failure_rate` <= 10%; budget $145; cutoff 2026-02-07.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_168 — PASS

- Objective: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`; secondary `number_transfer_failure_rate` <= 10%; budget $145; cutoff 2026-03-11.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_169 — PASS

- Objective: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $120; cutoff 2026-08-22.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_170 — PASS

- Objective: cost_per_outcome on `first_completed_assigned_test_mode_checkout`; secondary `live_mode_misrouting_rate` <= 2%; budget $140; cutoff 2026-10-25.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_171 — PASS

- Objective: cost_per_outcome on `fulfilled_featured_multipack_order`; secondary `stock_related_cancellation_rate` <= 8%; budget $145; cutoff 2026-12-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_172 — PASS

- Objective: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`; secondary `dealer_no_show_rate` <= 18%; budget $155; cutoff 2026-04-22.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_173 — PASS

- Objective: cost_per_outcome on `fulfilled_featured_multipack_order`; secondary `stock_related_cancellation_rate` <= 8%; budget $145; cutoff 2026-12-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_175 — PASS

- Objective: cost_per_outcome on `first_verified_assigned_workflow_after_install`; secondary `workflow_verification_failure_rate` <= 12%; budget $130; cutoff 2026-11-14.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_176 — PASS

- Objective: cost_per_outcome on `retained_eligible_fold8_switcher_order`; secondary `eligible_fold8_return_rate` <= 10%; budget $160; cutoff 2026-03-28.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_177 — PASS

- Objective: net_value on `retained_eligible_playset_order`; secondary `late_gift_delivery_rate` <= 8%; budget $125; cutoff 2026-12-16.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_178 — PASS

- Objective: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $120; cutoff 2026-08-22.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_179 — PASS

- Objective: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`; secondary `late_gift_fulfillment_rate` <= 6%; budget $125; cutoff 2026-12-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_180 — PASS

- Objective: net_value on `retained_eligible_playset_order`; secondary `late_gift_delivery_rate` <= 8%; budget $125; cutoff 2026-12-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_182 — PASS

- Objective: cost_per_outcome on `attended_qualified_token_spend_demo`; secondary `qualified_demo_no_show_rate` <= 20%; budget $196; cutoff 2026-01-13.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_183 — PASS

- Objective: net_value on `retained_eligible_playset_order`; secondary `late_gift_delivery_rate` <= 8%; budget $125; cutoff 2026-12-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_184 — PASS

- Objective: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`; secondary `dealer_no_show_rate` <= 18%; budget $155; cutoff 2026-04-25.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_188 — PASS

- Objective: cost_per_outcome on `retained_eligible_stack_case_order`; secondary `eligible_case_return_rate` <= 10%; budget $150; cutoff 2026-05-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_189 — PASS

- Objective: cost_per_outcome on `first_verified_assigned_workflow_after_install`; secondary `correct_practice_org_share_of_workflow_starts` >= 82%; budget $130; cutoff 2026-11-13.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_190 — PASS

- Objective: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`; secondary `paid_pickup_cancellation_rate` <= 8%; budget $135; cutoff 2026-07-26.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_191 — PASS

- Objective: cost_per_outcome on `retained_eligible_soundgear_clips_order`; secondary `eligible_soundgear_clips_return_rate` <= 10%; budget $150; cutoff 2026-07-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_192 — PASS

- Objective: cost_per_outcome on `retained_eligible_soundgear_clips_order`; secondary `eligible_soundgear_clips_return_rate` <= 10%; budget $150; cutoff 2026-07-16.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_193 — PASS

- Objective: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`; secondary `paid_pickup_cancellation_rate` <= 8%; budget $135; cutoff 2026-07-26.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_195 — PASS

- Objective: cost_per_outcome on `retained_order_with_featured_creme_bar`; secondary `featured_bar_substitution_rate` <= 10%; budget $160; cutoff 2026-05-05.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_196 — PASS

- Objective: cost_per_outcome on `fulfilled_eligible_first_grocery_order`; secondary `substitution_rate` <= 10%; budget $160; cutoff 2026-07-04.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_197 — PASS

- Objective: max_confirmed_outcomes on `attended_eligible_kangoo_e_tech_test_drive`; secondary `dealer_no_show_rate` <= 18%; budget $155; cutoff 2026-04-24.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_198 — PASS

- Objective: cost_per_outcome on `fulfilled_eligible_first_grocery_order`; secondary `substitution_rate` <= 10%; budget $160; cutoff 2026-07-05.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_199 — PASS

- Objective: net_value on `retained_eligible_playset_order`; secondary `late_gift_delivery_rate` <= 8%; budget $125; cutoff 2026-12-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_200 — PASS

- Objective: cost_per_outcome on `fulfilled_eligible_first_grocery_order`; secondary `substitution_rate` <= 10%; budget $160; cutoff 2026-07-04.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_201 — PASS

- Objective: cost_per_outcome on `retained_eligible_fold8_switcher_order`; secondary `eligible_fold8_return_rate` <= 10%; budget $160; cutoff 2026-03-25.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_202 — PASS

- Objective: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`; secondary `late_gift_fulfillment_rate` <= 6%; budget $125; cutoff 2026-12-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_205 — PASS

- Objective: cost_per_outcome on `eligible_attributed_first_app_open`; secondary `install_eligibility_rejection_rate` <= 5%; budget $140; cutoff 2026-09-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_207 — PASS

- Objective: cost_per_outcome on `verified_first_sandbox_campaign_published`; secondary `first_sandbox_publish_failure_rate` <= 10%; budget $120; cutoff 2026-08-25.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_208 — PASS

- Objective: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`; secondary `number_transfer_failure_rate` <= 10%; budget $145; cutoff 2026-03-14.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_209 — PASS

- Objective: cost_per_outcome on `attended_qualified_token_spend_demo`; secondary `target_company_share_of_booked_demos` >= 80%; budget $130; cutoff 2026-01-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_210 — PASS

- Objective: cost_per_outcome on `first_submitted_review_of_passing_agent_change`; secondary `first_exercise_test_failure_rate` <= 12%; budget $125; cutoff 2026-10-06.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_211 — PASS

- Objective: net_value on `retained_eligible_playset_order`; secondary `late_gift_delivery_rate` <= 8%; budget $125; cutoff 2026-12-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_212 — PASS

- Objective: net_value on `retained_eligible_coastal_collection_order`; secondary `coastal_collection_return_rate` <= 8%; budget $155; cutoff 2026-06-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_213 — PASS

- Objective: cost_per_outcome on `first_confirmed_two_channel_cross_post`; secondary `two_channel_publication_failure_rate` <= 12%; budget $135; cutoff 2026-04-10.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_214 — PASS

- Objective: cost_per_outcome on `first_paid_delivered_eligible_app_order`; secondary `first_order_delivery_failure_rate` <= 10%; budget $120; cutoff 2026-11-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_215 — PASS

- Objective: cost_per_outcome on `fulfilled_eligible_first_grocery_order`; secondary `substitution_rate` <= 10%; budget $160; cutoff 2026-07-04.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_216 — PASS

- Objective: cost_per_outcome on `retained_eligible_fold8_switcher_order`; secondary `eligible_fold8_return_rate` <= 10%; budget $160; cutoff 2026-03-26.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_217 — PASS

- Objective: cost_per_outcome on `verified_first_sandbox_campaign_published`; secondary `first_sandbox_publish_failure_rate` <= 10%; budget $120; cutoff 2026-08-29.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_218 — PASS

- Objective: cost_per_outcome on `fulfilled_eligible_first_grocery_order`; secondary `substitution_rate` <= 10%; budget $160; cutoff 2026-07-05.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_219 — PASS

- Objective: cost_per_outcome on `first_fulfilled_attributed_app_order`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-06-05.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_221 — PASS

- Objective: cost_per_outcome on `first_verified_assigned_workflow_after_install`; secondary `workflow_verification_failure_rate` <= 12%; budget $130; cutoff 2026-11-11.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_222 — PASS

- Objective: net_value on `retained_eligible_playset_order`; secondary `late_gift_delivery_rate` <= 8%; budget $125; cutoff 2026-12-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_224 — PASS

- Objective: cost_per_outcome on `fulfilled_first_app_order_from_new_install`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-10-14.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_225 — PASS

- Objective: cost_per_outcome on `verified_eligible_in_store_purchase`; secondary `invalid_campaign_code_rate` <= 10%; budget $150; cutoff 2026-05-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_226 — PASS

- Objective: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`; secondary `dealer_no_show_rate` <= 18%; budget $155; cutoff 2026-04-26.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_227 — PASS

- Objective: net_value on `retained_eligible_coastal_collection_order`; secondary `coastal_collection_return_rate` <= 8%; budget $155; cutoff 2026-06-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_228 — PASS

- Objective: cost_per_outcome on `verified_first_published_working_project`; secondary `post_publish_verification_failure_rate` <= 10%; budget $145; cutoff 2026-02-06.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_229 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_gift_claim`; secondary `rejected_eligible_area_claim_rate` <= 8%; budget $135; cutoff 2026-12-13.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_231 — PASS

- Objective: cost_per_outcome on `unique_confirmed_intended_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $140; cutoff 2026-02-22.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_232 — PASS

- Objective: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`; secondary `paid_pickup_cancellation_rate` <= 8%; budget $135; cutoff 2026-07-22.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_233 — PASS

- Objective: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`; secondary `number_transfer_failure_rate` <= 10%; budget $215; cutoff 2026-03-11.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_234 — PASS

- Objective: cost_per_outcome on `verified_first_published_working_project`; secondary `post_publish_verification_failure_rate` <= 10%; budget $145; cutoff 2026-02-07.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_235 — PASS

- Objective: cost_per_outcome on `attended_qualified_token_spend_demo`; secondary `qualified_demo_no_show_rate` <= 20%; budget $130; cutoff 2026-01-13.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_236 — PASS

- Objective: cost_per_outcome on `first_fulfilled_attributed_app_order`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-06-04.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_237 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_gift_claim`; secondary `rejected_eligible_area_claim_rate` <= 8%; budget $135; cutoff 2026-12-11.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_238 — PASS

- Objective: cost_per_outcome on `fulfilled_first_app_order_from_new_install`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-10-14.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_240 — PASS

- Objective: cost_per_outcome on `first_submitted_review_of_passing_agent_change`; secondary `first_exercise_test_failure_rate` <= 12%; budget $125; cutoff 2026-10-10.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_241 — PASS

- Objective: cost_per_outcome on `unique_confirmed_intended_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $140; cutoff 2026-02-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_242 — PASS

- Objective: cost_per_outcome on `fulfilled_first_app_order_from_new_install`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-10-16.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_243 — PASS

- Objective: net_value on `retained_eligible_coastal_collection_order`; secondary `coastal_collection_return_rate` <= 8%; budget $155; cutoff 2026-06-21.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_244 — PASS

- Objective: cost_per_outcome on `unique_confirmed_intended_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $140; cutoff 2026-02-21.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_245 — PASS

- Objective: net_value on `retained_eligible_stack_case_order`; secondary `eligible_case_return_rate` <= 10%; budget $150; cutoff 2026-05-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_246 — PASS

- Objective: cost_per_outcome on `first_submitted_review_of_passing_agent_change`; secondary `first_exercise_test_failure_rate` <= 12%; budget $125; cutoff 2026-10-08.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_247 — PASS

- Objective: max_confirmed_outcomes on `verified_first_sandbox_campaign_published`; secondary `first_sandbox_publish_failure_rate` <= 10%; budget $120; cutoff 2026-08-27.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_249 — PASS

- Objective: cost_per_outcome on `first_fulfilled_attributed_app_order`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-06-05.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_250 — PASS

- Objective: cost_per_outcome on `attended_qualified_token_spend_demo`; secondary `qualified_demo_no_show_rate` <= 20%; budget $130; cutoff 2026-01-16.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_251 — PASS

- Objective: cost_per_outcome on `retained_order_with_featured_creme_bar`; secondary `featured_bar_substitution_rate` <= 10%; budget $160; cutoff 2026-05-08.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_253 — PASS

- Objective: cost_per_outcome on `fulfilled_featured_multipack_order`; secondary `stock_related_cancellation_rate` <= 8%; budget $145; cutoff 2026-12-16.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_254 — PASS

- Objective: cost_per_outcome on `retained_order_with_featured_creme_bar`; secondary `featured_bar_substitution_rate` <= 10%; budget $160; cutoff 2026-05-05.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_255 — PASS

- Objective: cost_per_outcome on `first_confirmed_two_channel_cross_post`; secondary `two_channel_publication_failure_rate` <= 12%; budget $135; cutoff 2026-04-10.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_256 — PASS

- Objective: cost_per_outcome on `first_paid_delivered_eligible_app_order`; secondary `first_order_delivery_failure_rate` <= 10%; budget $120; cutoff 2026-11-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_257 — PASS

- Objective: cost_per_outcome on `eligible_attributed_first_app_open`; secondary `install_eligibility_rejection_rate` <= 5%; budget $140; cutoff 2026-09-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_258 — PASS

- Objective: cost_per_outcome on `first_completed_assigned_test_mode_checkout`; secondary `live_mode_misrouting_rate` <= 2%; budget $140; cutoff 2026-10-22.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_260 — PASS

- Objective: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $120; cutoff 2026-08-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_261 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_kit_request`; secondary `kit_eligibility_rejection_rate` <= 12%; budget $120; cutoff 2026-01-28.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_263 — PASS

- Objective: cost_per_outcome on `first_confirmed_two_channel_cross_post`; secondary `two_channel_publication_failure_rate` <= 12%; budget $135; cutoff 2026-04-07.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_264 — PASS

- Objective: cost_per_outcome on `unique_confirmed_intended_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $140; cutoff 2026-02-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_265 — PASS

- Objective: cost_per_outcome on `retained_eligible_stack_case_order`; secondary `eligible_case_return_rate` <= 10%; budget $150; cutoff 2026-05-14.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_266 — PASS

- Objective: cost_per_outcome on `attended_qualified_token_spend_demo`; secondary `qualified_demo_no_show_rate` <= 20%; budget $130; cutoff 2026-01-14.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_267 — PASS

- Objective: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $120; cutoff 2026-08-21.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_268 — PASS

- Objective: cost_per_outcome on `first_verified_assigned_workflow_after_install`; secondary `workflow_verification_failure_rate` <= 12%; budget $130; cutoff 2026-11-13.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_270 — PASS

- Objective: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`; secondary `paid_pickup_cancellation_rate` <= 8%; budget $135; cutoff 2026-07-25.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_272 — PASS

- Objective: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`; secondary `late_gift_fulfillment_rate` <= 6%; budget $125; cutoff 2026-12-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_273 — PASS

- Objective: net_value on `retained_eligible_playset_order`; secondary `late_gift_delivery_rate` <= 8%; budget $125; cutoff 2026-12-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_274 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_kit_request`; secondary `kit_eligibility_rejection_rate` <= 12%; budget $120; cutoff 2026-01-31.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_275 — PASS

- Objective: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`; secondary `dealer_no_show_rate` <= 18%; budget $155; cutoff 2026-04-26.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_276 — PASS

- Objective: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $120; cutoff 2026-08-21.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_277 — PASS

- Objective: cost_per_outcome on `first_verified_assigned_workflow_after_install`; secondary `workflow_verification_failure_rate` <= 12%; budget $130; cutoff 2026-11-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_281 — PASS

- Objective: cost_per_outcome on `first_submitted_review_of_passing_agent_change`; secondary `first_exercise_test_failure_rate` <= 12%; budget $125; cutoff 2026-10-06.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_282 — PASS

- Objective: net_value on `retained_eligible_stack_case_order`; secondary `eligible_case_return_rate` <= 10%; budget $150; cutoff 2026-05-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_283 — PASS

- Objective: cost_per_outcome on `retained_eligible_fold8_switcher_order`; secondary `eligible_fold8_return_rate` <= 10%; budget $160; cutoff 2026-03-28.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_285 — PASS

- Objective: net_value on `retained_eligible_coastal_collection_order`; secondary `coastal_collection_return_rate` <= 8%; budget $155; cutoff 2026-06-21.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_287 — PASS

- Objective: cost_per_outcome on `verified_eligible_in_store_purchase`; secondary `invalid_campaign_code_rate` <= 10%; budget $150; cutoff 2026-05-23.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_288 — PASS

- Objective: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`; secondary `number_transfer_failure_rate` <= 10%; budget $145; cutoff 2026-03-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_289 — PASS

- Objective: cost_per_outcome on `first_submitted_review_of_passing_agent_change`; secondary `first_exercise_test_failure_rate` <= 12%; budget $125; cutoff 2026-10-09.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_290 — PASS

- Objective: cost_per_outcome on `retained_order_with_featured_creme_bar`; secondary `featured_bar_substitution_rate` <= 10%; budget $160; cutoff 2026-05-06.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_291 — PASS

- Objective: net_value on `retained_order_with_featured_creme_bar`; secondary `featured_bar_substitution_rate` <= 10%; budget $160; cutoff 2026-05-07.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_293 — PASS

- Objective: max_confirmed_outcomes on `first_fulfilled_attributed_app_order`; secondary `seven_day_uninstall_rate` <= 10%; budget $120; cutoff 2026-06-02.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_294 — PASS

- Objective: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`; secondary `number_transfer_failure_rate` <= 10%; budget $145; cutoff 2026-03-14.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_295 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_kit_request`; secondary `kit_eligibility_rejection_rate` <= 12%; budget $120; cutoff 2026-01-30.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_296 — PASS

- Objective: net_value on `retained_eligible_coastal_collection_order`; secondary `coastal_collection_return_rate` <= 8%; budget $155; cutoff 2026-06-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_297 — PASS

- Objective: cost_per_outcome on `retained_order_with_featured_creme_bar`; secondary `featured_bar_substitution_rate` <= 10%; budget $160; cutoff 2026-05-08.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_298 — PASS

- Objective: cost_per_outcome on `retained_eligible_stack_case_order`; secondary `eligible_case_return_rate` <= 10%; budget $150; cutoff 2026-05-13.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_299 — PASS

- Objective: cost_per_outcome on `first_submitted_review_of_passing_agent_change`; secondary `first_exercise_test_failure_rate` <= 12%; budget $125; cutoff 2026-10-10.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_300 — PASS

- Objective: cost_per_outcome on `first_completed_assigned_test_mode_checkout`; secondary `live_mode_misrouting_rate` <= 2%; budget $140; cutoff 2026-10-25.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_302 — PASS

- Objective: cost_per_outcome on `retained_eligible_soundgear_clips_order`; secondary `eligible_soundgear_clips_return_rate` <= 10%; budget $150; cutoff 2026-07-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_303 — PASS

- Objective: cost_per_outcome on `retained_eligible_stack_case_order`; secondary `eligible_case_return_rate` <= 10%; budget $150; cutoff 2026-05-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_304 — PASS

- Objective: net_value on `retained_eligible_coastal_collection_order`; secondary `coastal_collection_return_rate` <= 8%; budget $155; cutoff 2026-06-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_305 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_kit_request`; secondary `kit_eligibility_rejection_rate` <= 12%; budget $120; cutoff 2026-01-29.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_306 — PASS

- Objective: cost_per_outcome on `eligible_attributed_first_app_open`; secondary `install_eligibility_rejection_rate` <= 5%; budget $140; cutoff 2026-09-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_307 — PASS

- Objective: max_confirmed_outcomes on `retained_eligible_fold8_switcher_order`; secondary `eligible_fold8_return_rate` <= 10%; budget $160; cutoff 2026-03-26.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_308 — PASS

- Objective: max_confirmed_outcomes on `verified_first_sandbox_campaign_published`; secondary `first_sandbox_publish_failure_rate` <= 10%; budget $120; cutoff 2026-08-27.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_309 — PASS

- Objective: cost_per_outcome on `first_completed_eligible_trade_in_estimate`; secondary `invalid_estimate_rate` <= 8%; budget $155; cutoff 2026-11-08.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_311 — PASS

- Objective: cost_per_outcome on `verified_first_sandbox_campaign_published`; secondary `first_sandbox_publish_failure_rate` <= 10%; budget $120; cutoff 2026-08-25.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_312 — PASS

- Objective: cost_per_outcome on `fulfilled_featured_multipack_order`; secondary `stock_related_cancellation_rate` <= 8%; budget $145; cutoff 2026-12-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_313 — PASS

- Objective: cost_per_outcome on `fulfilled_eligible_first_grocery_order`; secondary `substitution_rate` <= 10%; budget $160; cutoff 2026-07-01.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_314 — PASS

- Objective: cost_per_outcome on `first_verified_assigned_workflow_after_install`; secondary `workflow_verification_failure_rate` <= 12%; budget $130; cutoff 2026-11-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_315 — PASS

- Objective: cost_per_outcome on `retained_eligible_soundgear_clips_order`; secondary `eligible_soundgear_clips_return_rate` <= 10%; budget $150; cutoff 2026-07-14.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_316 — PASS

- Objective: cost_per_outcome on `unique_confirmed_intended_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $140; cutoff 2026-02-21.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_317 — PASS

- Objective: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`; secondary `number_transfer_failure_rate` <= 10%; budget $145; cutoff 2026-03-14.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_318 — PASS

- Objective: cost_per_outcome on `first_completed_eligible_trade_in_estimate`; secondary `invalid_estimate_rate` <= 8%; budget $155; cutoff 2026-11-07.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_319 — PASS

- Objective: cost_per_outcome on `first_completed_eligible_trade_in_estimate`; secondary `invalid_estimate_rate` <= 8%; budget $155; cutoff 2026-11-04.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_320 — PASS

- Objective: cost_per_outcome on `retained_eligible_soundgear_clips_order`; secondary `eligible_soundgear_clips_return_rate` <= 10%; budget $150; cutoff 2026-07-14.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_322 — PASS

- Objective: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`; secondary `paid_pickup_cancellation_rate` <= 8%; budget $135; cutoff 2026-07-26.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_323 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_kit_request`; secondary `kit_eligibility_rejection_rate` <= 12%; budget $120; cutoff 2026-01-29.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_325 — PASS

- Objective: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $120; cutoff 2026-08-23.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_326 — PASS

- Objective: cost_per_outcome on `first_confirmed_two_channel_cross_post`; secondary `two_channel_publication_failure_rate` <= 12%; budget $135; cutoff 2026-04-09.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_327 — PASS

- Objective: cost_per_outcome on `first_paid_delivered_eligible_app_order`; secondary `first_order_delivery_failure_rate` <= 10%; budget $120; cutoff 2026-11-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_328 — PASS

- Objective: cost_per_outcome on `retained_eligible_soundgear_clips_order`; secondary `eligible_soundgear_clips_return_rate` <= 10%; budget $150; cutoff 2026-07-14.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_329 — PASS

- Objective: cost_per_outcome on `verified_eligible_in_store_purchase`; secondary `invalid_campaign_code_rate` <= 10%; budget $150; cutoff 2026-05-21.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_330 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_gift_claim`; secondary `rejected_eligible_area_claim_rate` <= 8%; budget $135; cutoff 2026-12-10.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_331 — PASS

- Objective: cost_per_outcome on `first_paid_delivered_eligible_app_order`; secondary `first_order_delivery_failure_rate` <= 10%; budget $120; cutoff 2026-11-21.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_332 — PASS

- Objective: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $120; cutoff 2026-08-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_333 — PASS

- Objective: cost_per_outcome on `verified_eligible_in_store_purchase`; secondary `invalid_campaign_code_rate` <= 10%; budget $150; cutoff 2026-05-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_334 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_gift_claim`; secondary `rejected_eligible_area_claim_rate` <= 8%; budget $135; cutoff 2026-12-10.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_335 — PASS

- Objective: cost_per_outcome on `retained_eligible_stack_case_order`; secondary `eligible_case_return_rate` <= 10%; budget $150; cutoff 2026-05-14.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_336 — PASS

- Objective: cost_per_outcome on `eligible_attributed_first_app_open`; secondary `install_eligibility_rejection_rate` <= 5%; budget $140; cutoff 2026-09-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_337 — PASS

- Objective: cost_per_outcome on `unique_confirmed_intended_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $140; cutoff 2026-02-21.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_339 — PASS

- Objective: net_value on `retained_eligible_playset_order`; secondary `late_gift_delivery_rate` <= 8%; budget $125; cutoff 2026-12-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_340 — PASS

- Objective: cost_per_outcome on `verified_first_published_working_project`; secondary `post_publish_verification_failure_rate` <= 10%; budget $145; cutoff 2026-02-07.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_342 — PASS

- Objective: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`; secondary `paid_pickup_cancellation_rate` <= 8%; budget $135; cutoff 2026-07-25.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_343 — PASS

- Objective: net_value on `fulfilled_eligible_first_grocery_order`; secondary `substitution_rate` <= 10%; budget $160; cutoff 2026-07-03.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_346 — PASS

- Objective: net_value on `retained_eligible_air_monarch_iv_order`; secondary `eligible_air_monarch_iv_return_rate` <= 10%; budget $125; cutoff 2026-09-25.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_347 — PASS

- Objective: cost_per_outcome on `first_completed_eligible_trade_in_estimate`; secondary `invalid_estimate_rate` <= 8%; budget $155; cutoff 2026-11-07.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_348 — PASS

- Objective: cost_per_outcome on `retained_eligible_stack_case_order`; secondary `eligible_case_return_rate` <= 10%; budget $150; cutoff 2026-05-13.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_349 — PASS

- Objective: cost_per_outcome on `unique_confirmed_intended_guide_download`; secondary `intended_audience_share_of_delivered_guides` >= 80%; budget $140; cutoff 2026-02-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_350 — PASS

- Objective: cost_per_outcome on `fulfilled_eligible_first_grocery_order`; secondary `substitution_rate` <= 10%; budget $160; cutoff 2026-07-05.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_351 — PASS

- Objective: cost_per_outcome on `first_completed_eligible_trade_in_estimate`; secondary `invalid_estimate_rate` <= 8%; budget $155; cutoff 2026-11-07.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_352 — PASS

- Objective: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`; secondary `number_transfer_failure_rate` <= 10%; budget $215; cutoff 2026-03-11.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_353 — PASS

- Objective: cost_per_outcome on `first_completed_assigned_test_mode_checkout`; secondary `live_mode_misrouting_rate` <= 2%; budget $140; cutoff 2026-10-22.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_354 — PASS

- Objective: cost_per_outcome on `attended_qualified_token_spend_demo`; secondary `qualified_demo_no_show_rate` <= 20%; budget $130; cutoff 2026-01-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_355 — PASS

- Objective: cost_per_outcome on `first_verified_assigned_workflow_after_install`; secondary `workflow_verification_failure_rate` <= 12%; budget $130; cutoff 2026-11-14.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_358 — PASS

- Objective: cost_per_outcome on `first_verified_assigned_workflow_after_install`; secondary `correct_practice_org_share_of_workflow_starts` >= 82%; budget $130; cutoff 2026-11-13.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_359 — PASS

- Objective: cost_per_outcome on `retained_eligible_soundgear_clips_order`; secondary `eligible_soundgear_clips_return_rate` <= 10%; budget $150; cutoff 2026-07-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_360 — PASS

- Objective: cost_per_outcome on `fulfilled_featured_multipack_order`; secondary `stock_related_cancellation_rate` <= 8%; budget $145; cutoff 2026-12-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_361 — PASS

- Objective: cost_per_outcome on `first_paid_delivered_eligible_app_order`; secondary `first_order_delivery_failure_rate` <= 10%; budget $120; cutoff 2026-11-21.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_362 — PASS

- Objective: cost_per_outcome on `first_completed_eligible_trade_in_estimate`; secondary `invalid_estimate_rate` <= 8%; budget $155; cutoff 2026-11-07.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_364 — PASS

- Objective: net_value on `retained_eligible_coastal_collection_order`; secondary `coastal_collection_return_rate` <= 8%; budget $155; cutoff 2026-06-21.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_365 — PASS

- Objective: cost_per_outcome on `retained_order_with_featured_creme_bar`; secondary `featured_bar_substitution_rate` <= 10%; budget $160; cutoff 2026-05-06.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_366 — PASS

- Objective: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`; secondary `number_transfer_failure_rate` <= 10%; budget $145; cutoff 2026-03-11.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_367 — PASS

- Objective: cost_per_outcome on `first_fulfilled_attributed_app_order`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-06-03.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_370 — PASS

- Objective: cost_per_outcome on `retained_eligible_fold8_switcher_order`; secondary `eligible_fold8_return_rate` <= 10%; budget $160; cutoff 2026-03-25.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_371 — PASS

- Objective: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`; secondary `dealer_no_show_rate` <= 18%; budget $155; cutoff 2026-04-26.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_372 — PASS

- Objective: cost_per_outcome on `retained_eligible_soundgear_clips_order`; secondary `eligible_soundgear_clips_return_rate` <= 10%; budget $150; cutoff 2026-07-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_374 — PASS

- Objective: cost_per_outcome on `retained_eligible_stack_case_order`; secondary `eligible_case_return_rate` <= 10%; budget $207; cutoff 2026-05-13.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_375 — PASS

- Objective: cost_per_outcome on `verified_first_published_working_project`; secondary `post_publish_verification_failure_rate` <= 10%; budget $145; cutoff 2026-02-04.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_376 — PASS

- Objective: cost_per_outcome on `first_completed_assigned_test_mode_checkout`; secondary `live_mode_misrouting_rate` <= 2%; budget $140; cutoff 2026-10-23.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_377 — PASS

- Objective: cost_per_outcome on `first_fulfilled_attributed_app_order`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-06-06.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_378 — PASS

- Objective: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`; secondary `paid_pickup_cancellation_rate` <= 8%; budget $135; cutoff 2026-07-25.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_379 — PASS

- Objective: cost_per_outcome on `first_submitted_review_of_passing_agent_change`; secondary `first_exercise_test_failure_rate` <= 12%; budget $125; cutoff 2026-10-08.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_380 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_gift_claim`; secondary `approved_poster_share_of_qr_entries` >= 85%; budget $135; cutoff 2026-12-11.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_382 — PASS

- Objective: cost_per_outcome on `first_completed_assigned_test_mode_checkout`; secondary `first_attempt_assigned_test_link_share` >= 95%; budget $140; cutoff 2026-10-23.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_383 — PASS

- Objective: cost_per_outcome on `first_paid_delivered_eligible_app_order`; secondary `first_order_delivery_failure_rate` <= 10%; budget $120; cutoff 2026-11-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_384 — PASS

- Objective: cost_per_outcome on `retained_eligible_air_monarch_iv_order`; secondary `eligible_air_monarch_iv_return_rate` <= 10%; budget $125; cutoff 2026-09-27.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_385 — PASS

- Objective: cost_per_outcome on `fulfilled_first_app_order_from_new_install`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-10-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_386 — PASS

- Objective: cost_per_outcome on `first_completed_assigned_test_mode_checkout`; secondary `live_mode_misrouting_rate` <= 2%; budget $140; cutoff 2026-10-21.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_387 — PASS

- Objective: cost_per_outcome on `fulfilled_eligible_first_grocery_order`; secondary `substitution_rate` <= 10%; budget $160; cutoff 2026-07-04.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_388 — PASS

- Objective: cost_per_outcome on `first_paid_delivered_eligible_app_order`; secondary `first_order_delivery_failure_rate` <= 10%; budget $120; cutoff 2026-11-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_389 — PASS

- Objective: cost_per_outcome on `attended_qualified_token_spend_demo`; secondary `target_company_share_of_booked_demos` >= 75%; budget $130; cutoff 2026-01-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_390 — PASS

- Objective: cost_per_outcome on `retained_eligible_soundgear_clips_order`; secondary `eligible_soundgear_clips_return_rate` <= 10%; budget $150; cutoff 2026-07-14.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_391 — PASS

- Objective: cost_per_outcome on `fulfilled_eligible_first_grocery_order`; secondary `substitution_rate` <= 10%; budget $160; cutoff 2026-07-03.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_392 — PASS

- Objective: cost_per_outcome on `unique_confirmed_intended_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $140; cutoff 2026-02-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_393 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_kit_request`; secondary `kit_eligibility_rejection_rate` <= 12%; budget $120; cutoff 2026-01-30.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_394 — PASS

- Objective: cost_per_outcome on `first_fulfilled_attributed_app_order`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-06-05.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_395 — PASS

- Objective: cost_per_outcome on `first_paid_delivered_eligible_app_order`; secondary `first_order_delivery_failure_rate` <= 10%; budget $120; cutoff 2026-11-21.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_396 — PASS

- Objective: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $120; cutoff 2026-08-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_397 — PASS

- Objective: cost_per_outcome on `retained_order_with_featured_creme_bar`; secondary `featured_bar_substitution_rate` <= 10%; budget $160; cutoff 2026-05-07.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_398 — PASS

- Objective: cost_per_outcome on `first_submitted_review_of_passing_agent_change`; secondary `first_exercise_test_failure_rate` <= 12%; budget $125; cutoff 2026-10-07.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_399 — PASS

- Objective: net_value on `retained_eligible_coastal_collection_order`; secondary `coastal_collection_return_rate` <= 8%; budget $155; cutoff 2026-06-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_400 — PASS

- Objective: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $120; cutoff 2026-08-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_401 — PASS

- Objective: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $120; cutoff 2026-08-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_402 — PASS

- Objective: cost_per_outcome on `fulfilled_featured_multipack_order`; secondary `stock_related_cancellation_rate` <= 8%; budget $145; cutoff 2026-12-16.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_404 — PASS

- Objective: cost_per_outcome on `fulfilled_featured_multipack_order`; secondary `stock_related_cancellation_rate` <= 8%; budget $145; cutoff 2026-12-16.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_406 — PASS

- Objective: cost_per_outcome on `verified_first_published_working_project`; secondary `post_publish_verification_failure_rate` <= 10%; budget $145; cutoff 2026-02-04.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_407 — PASS

- Objective: net_value on `retained_eligible_playset_order`; secondary `late_gift_delivery_rate` <= 8%; budget $125; cutoff 2026-12-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_408 — PASS

- Objective: cost_per_outcome on `verified_first_published_working_project`; secondary `post_publish_verification_failure_rate` <= 10%; budget $145; cutoff 2026-02-08.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_409 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_kit_request`; secondary `kit_eligibility_rejection_rate` <= 12%; budget $120; cutoff 2026-01-29.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_411 — PASS

- Objective: cost_per_outcome on `first_paid_delivered_eligible_app_order`; secondary `first_order_delivery_failure_rate` <= 10%; budget $120; cutoff 2026-11-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_412 — PASS

- Objective: cost_per_outcome on `first_fulfilled_attributed_app_order`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-06-05.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_413 — PASS

- Objective: cost_per_outcome on `retained_order_with_featured_creme_bar`; secondary `featured_bar_substitution_rate` <= 10%; budget $160; cutoff 2026-05-09.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_414 — PASS

- Objective: cost_per_outcome on `retained_eligible_air_monarch_iv_order`; secondary `eligible_air_monarch_iv_return_rate` <= 10%; budget $184; cutoff 2026-09-23.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_415 — PASS

- Objective: cost_per_outcome on `fulfilled_featured_multipack_order`; secondary `stock_related_cancellation_rate` <= 8%; budget $145; cutoff 2026-12-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_416 — PASS

- Objective: cost_per_outcome on `first_completed_assigned_test_mode_checkout`; secondary `live_mode_misrouting_rate` <= 2%; budget $140; cutoff 2026-10-21.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_417 — PASS

- Objective: cost_per_outcome on `unique_confirmed_intended_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $140; cutoff 2026-02-22.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_418 — PASS

- Objective: cost_per_outcome on `verified_eligible_in_store_purchase`; secondary `invalid_campaign_code_rate` <= 10%; budget $150; cutoff 2026-05-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_419 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_kit_request`; secondary `kit_eligibility_rejection_rate` <= 12%; budget $120; cutoff 2026-01-28.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_421 — PASS

- Objective: cost_per_outcome on `unique_confirmed_intended_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $140; cutoff 2026-02-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_422 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_kit_request`; secondary `kit_eligibility_rejection_rate` <= 12%; budget $120; cutoff 2026-01-27.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_423 — PASS

- Objective: cost_per_outcome on `eligible_attributed_first_app_open`; secondary `install_eligibility_rejection_rate` <= 5%; budget $140; cutoff 2026-09-16.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_424 — PASS

- Objective: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $120; cutoff 2026-08-22.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_425 — PASS

- Objective: cost_per_outcome on `fulfilled_first_app_order_from_new_install`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-10-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_426 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_gift_claim`; secondary `rejected_eligible_area_claim_rate` <= 8%; budget $181; cutoff 2026-12-09.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_427 — PASS

- Objective: cost_per_outcome on `first_submitted_review_of_passing_agent_change`; secondary `first_exercise_test_failure_rate` <= 12%; budget $125; cutoff 2026-10-09.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_429 — PASS

- Objective: cost_per_outcome on `first_completed_assigned_test_mode_checkout`; secondary `first_attempt_assigned_test_link_share` >= 94%; budget $140; cutoff 2026-10-23.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_430 — PASS

- Objective: cost_per_outcome on `fulfilled_featured_multipack_order`; secondary `stock_related_cancellation_rate` <= 8%; budget $145; cutoff 2026-12-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_431 — PASS

- Objective: cost_per_outcome on `unique_confirmed_intended_guide_download`; secondary `intended_audience_share_of_delivered_guides` >= 84%; budget $140; cutoff 2026-02-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_432 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_gift_claim`; secondary `rejected_eligible_area_claim_rate` <= 8%; budget $135; cutoff 2026-12-09.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_433 — PASS

- Objective: cost_per_outcome on `unique_confirmed_intended_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $140; cutoff 2026-02-22.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_434 — PASS

- Objective: cost_per_outcome on `eligible_attributed_first_app_open`; secondary `install_eligibility_rejection_rate` <= 5%; budget $140; cutoff 2026-09-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_435 — PASS

- Objective: cost_per_outcome on `fulfilled_eligible_first_grocery_order`; secondary `substitution_rate` <= 10%; budget $160; cutoff 2026-07-03.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_436 — PASS

- Objective: cost_per_outcome on `fulfilled_featured_multipack_order`; secondary `stock_related_cancellation_rate` <= 8%; budget $145; cutoff 2026-12-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_437 — PASS

- Objective: cost_per_outcome on `retained_order_with_featured_creme_bar`; secondary `featured_bar_substitution_rate` <= 10%; budget $160; cutoff 2026-05-08.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_438 — PASS

- Objective: cost_per_outcome on `first_confirmed_two_channel_cross_post`; secondary `two_channel_publication_failure_rate` <= 12%; budget $135; cutoff 2026-04-10.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_440 — PASS

- Objective: max_confirmed_outcomes on `four_distinct_lines_active_and_ports_complete`; secondary `number_transfer_failure_rate` <= 10%; budget $145; cutoff 2026-03-13.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_441 — PASS

- Objective: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $120; cutoff 2026-08-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_442 — PASS

- Objective: max_confirmed_outcomes on `first_fulfilled_attributed_app_order`; secondary `seven_day_uninstall_rate` <= 10%; budget $120; cutoff 2026-06-02.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_443 — PASS

- Objective: cost_per_outcome on `eligible_attributed_first_app_open`; secondary `install_eligibility_rejection_rate` <= 5%; budget $140; cutoff 2026-09-16.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_444 — PASS

- Objective: cost_per_outcome on `first_paid_delivered_eligible_app_order`; secondary `first_order_delivery_failure_rate` <= 10%; budget $120; cutoff 2026-11-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_446 — PASS

- Objective: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`; secondary `paid_pickup_cancellation_rate` <= 8%; budget $176; cutoff 2026-07-22.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_447 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_kit_request`; secondary `kit_eligibility_rejection_rate` <= 12%; budget $120; cutoff 2026-01-30.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_448 — PASS

- Objective: cost_per_outcome on `fulfilled_first_app_order_from_new_install`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-10-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_449 — PASS

- Objective: cost_per_outcome on `retained_eligible_air_monarch_iv_order`; secondary `eligible_air_monarch_iv_return_rate` <= 10%; budget $125; cutoff 2026-09-26.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_450 — PASS

- Objective: cost_per_outcome on `retained_order_with_featured_creme_bar`; secondary `featured_bar_substitution_rate` <= 10%; budget $160; cutoff 2026-05-08.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_451 — PASS

- Objective: net_value on `retained_eligible_playset_order`; secondary `late_gift_delivery_rate` <= 8%; budget $125; cutoff 2026-12-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_452 — PASS

- Objective: cost_per_outcome on `verified_eligible_in_store_purchase`; secondary `invalid_campaign_code_rate` <= 10%; budget $150; cutoff 2026-05-21.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_453 — PASS

- Objective: cost_per_outcome on `fulfilled_first_app_order_from_new_install`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-10-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_454 — PASS

- Objective: cost_per_outcome on `first_completed_eligible_trade_in_estimate`; secondary `invalid_estimate_rate` <= 8%; budget $155; cutoff 2026-11-06.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_455 — PASS

- Objective: cost_per_outcome on `first_paid_delivered_eligible_app_order`; secondary `first_order_delivery_failure_rate` <= 10%; budget $120; cutoff 2026-11-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_456 — PASS

- Objective: cost_per_outcome on `retained_eligible_fold8_switcher_order`; secondary `eligible_fold8_return_rate` <= 10%; budget $160; cutoff 2026-03-26.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_457 — PASS

- Objective: cost_per_outcome on `verified_eligible_in_store_purchase`; secondary `invalid_campaign_code_rate` <= 10%; budget $150; cutoff 2026-05-22.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_458 — PASS

- Objective: net_value on `retained_eligible_playset_order`; secondary `late_gift_delivery_rate` <= 8%; budget $125; cutoff 2026-12-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_459 — PASS

- Objective: cost_per_outcome on `unique_confirmed_intended_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $140; cutoff 2026-02-22.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_460 — PASS

- Objective: net_value on `retained_eligible_coastal_collection_order`; secondary `coastal_collection_return_rate` <= 8%; budget $155; cutoff 2026-06-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_461 — PASS

- Objective: cost_per_outcome on `fulfilled_first_app_order_from_new_install`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-10-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_462 — PASS

- Objective: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`; secondary `late_gift_fulfillment_rate` <= 6%; budget $125; cutoff 2026-12-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_463 — PASS

- Objective: cost_per_outcome on `retained_eligible_air_monarch_iv_order`; secondary `eligible_air_monarch_iv_return_rate` <= 10%; budget $125; cutoff 2026-09-24.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_464 — PASS

- Objective: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`; secondary `late_gift_fulfillment_rate` <= 6%; budget $125; cutoff 2026-12-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_465 — PASS

- Objective: cost_per_outcome on `first_completed_eligible_trade_in_estimate`; secondary `invalid_estimate_rate` <= 8%; budget $155; cutoff 2026-11-04.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_466 — PASS

- Objective: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`; secondary `late_gift_fulfillment_rate` <= 6%; budget $125; cutoff 2026-12-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_467 — PASS

- Objective: cost_per_outcome on `first_fulfilled_attributed_app_order`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-06-03.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_468 — PASS

- Objective: net_value on `retained_eligible_coastal_collection_order`; secondary `coastal_collection_return_rate` <= 8%; budget $155; cutoff 2026-06-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_469 — PASS

- Objective: cost_per_outcome on `first_completed_eligible_trade_in_estimate`; secondary `invalid_estimate_rate` <= 8%; budget $155; cutoff 2026-11-08.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_470 — PASS

- Objective: net_value on `fulfilled_paid_featured_tiramisu_drink_order`; secondary `paid_pickup_cancellation_rate` <= 8%; budget $135; cutoff 2026-07-24.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_471 — PASS

- Objective: cost_per_outcome on `retained_eligible_stack_case_order`; secondary `eligible_case_return_rate` <= 10%; budget $150; cutoff 2026-05-16.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_472 — PASS

- Objective: net_value on `retained_eligible_playset_order`; secondary `late_gift_delivery_rate` <= 8%; budget $125; cutoff 2026-12-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_473 — PASS

- Objective: cost_per_outcome on `first_completed_eligible_trade_in_estimate`; secondary `invalid_estimate_rate` <= 8%; budget $155; cutoff 2026-11-05.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_474 — PASS

- Objective: net_value on `retained_eligible_coastal_collection_order`; secondary `coastal_collection_return_rate` <= 8%; budget $155; cutoff 2026-06-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_477 — PASS

- Objective: max_confirmed_outcomes on `first_fulfilled_attributed_app_order`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-06-04.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_479 — PASS

- Objective: cost_per_outcome on `retained_eligible_soundgear_clips_order`; secondary `eligible_soundgear_clips_return_rate` <= 10%; budget $150; cutoff 2026-07-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_480 — PASS

- Objective: cost_per_outcome on `first_confirmed_two_channel_cross_post`; secondary `two_channel_publication_failure_rate` <= 12%; budget $135; cutoff 2026-04-08.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_481 — PASS

- Objective: cost_per_outcome on `first_completed_assigned_test_mode_checkout`; secondary `live_mode_misrouting_rate` <= 2%; budget $140; cutoff 2026-10-25.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_482 — PASS

- Objective: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`; secondary `paid_pickup_cancellation_rate` <= 8%; budget $135; cutoff 2026-07-22.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_483 — PASS

- Objective: cost_per_outcome on `fulfilled_featured_multipack_order`; secondary `stock_related_cancellation_rate` <= 8%; budget $145; cutoff 2026-12-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_484 — PASS

- Objective: cost_per_outcome on `eligible_attributed_first_app_open`; secondary `install_eligibility_rejection_rate` <= 5%; budget $140; cutoff 2026-09-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_485 — PASS

- Objective: cost_per_outcome on `unique_confirmed_ai_factory_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $120; cutoff 2026-08-23.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_486 — PASS

- Objective: cost_per_outcome on `eligible_attributed_first_app_open`; secondary `install_eligibility_rejection_rate` <= 5%; budget $140; cutoff 2026-09-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_487 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_kit_request`; secondary `kit_eligibility_rejection_rate` <= 12%; budget $120; cutoff 2026-01-27.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_488 — PASS

- Objective: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`; secondary `dealer_no_show_rate` <= 18%; budget $155; cutoff 2026-04-23.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_490 — PASS

- Objective: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`; secondary `dealer_no_show_rate` <= 18%; budget $204; cutoff 2026-04-22.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_491 — PASS

- Objective: cost_per_outcome on `verified_first_sandbox_campaign_published`; secondary `first_sandbox_publish_failure_rate` <= 10%; budget $120; cutoff 2026-08-28.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_492 — PASS

- Objective: net_value on `retained_eligible_coastal_collection_order`; secondary `coastal_collection_return_rate` <= 8%; budget $155; cutoff 2026-06-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_494 — PASS

- Objective: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`; secondary `late_gift_fulfillment_rate` <= 6%; budget $125; cutoff 2026-12-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_495 — PASS

- Objective: cost_per_outcome on `verified_first_sandbox_campaign_published`; secondary `first_sandbox_publish_failure_rate` <= 10%; budget $120; cutoff 2026-08-25.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_497 — PASS

- Objective: cost_per_outcome on `verified_first_published_working_project`; secondary `post_publish_verification_failure_rate` <= 10%; budget $145; cutoff 2026-02-08.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_498 — PASS

- Objective: cost_per_outcome on `fulfilled_featured_multipack_order`; secondary `stock_related_cancellation_rate` <= 8%; budget $145; cutoff 2026-12-16.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_499 — PASS

- Objective: cost_per_outcome on `retained_eligible_fold8_switcher_order`; secondary `eligible_fold8_return_rate` <= 10%; budget $160; cutoff 2026-03-25.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_500 — PASS

- Objective: cost_per_outcome on `first_verified_assigned_workflow_after_install`; secondary `workflow_verification_failure_rate` <= 12%; budget $130; cutoff 2026-11-11.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_501 — PASS

- Objective: cost_per_outcome on `eligible_attributed_first_app_open`; secondary `install_eligibility_rejection_rate` <= 5%; budget $140; cutoff 2026-09-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_502 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_kit_request`; secondary `kit_eligibility_rejection_rate` <= 12%; budget $120; cutoff 2026-01-31.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_503 — PASS

- Objective: cost_per_outcome on `first_submitted_review_of_passing_agent_change`; secondary `first_exercise_test_failure_rate` <= 12%; budget $125; cutoff 2026-10-09.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_505 — PASS

- Objective: cost_per_outcome on `retained_eligible_soundgear_clips_order`; secondary `eligible_soundgear_clips_return_rate` <= 10%; budget $150; cutoff 2026-07-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_507 — PASS

- Objective: cost_per_outcome on `first_completed_eligible_trade_in_estimate`; secondary `invalid_estimate_rate` <= 8%; budget $155; cutoff 2026-11-08.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_510 — PASS

- Objective: cost_per_outcome on `verified_first_sandbox_campaign_published`; secondary `first_sandbox_publish_failure_rate` <= 10%; budget $120; cutoff 2026-08-29.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_512 — PASS

- Objective: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`; secondary `late_gift_fulfillment_rate` <= 6%; budget $125; cutoff 2026-12-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_513 — PASS

- Objective: cost_per_outcome on `fulfilled_paid_featured_tiramisu_drink_order`; secondary `paid_pickup_cancellation_rate` <= 8%; budget $135; cutoff 2026-07-24.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_514 — PASS

- Objective: cost_per_outcome on `retained_eligible_air_monarch_iv_order`; secondary `eligible_air_monarch_iv_return_rate` <= 10%; budget $125; cutoff 2026-09-24.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_515 — PASS

- Objective: cost_per_outcome on `verified_eligible_in_store_purchase`; secondary `invalid_campaign_code_rate` <= 10%; budget $150; cutoff 2026-05-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_516 — PASS

- Objective: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`; secondary `late_gift_fulfillment_rate` <= 6%; budget $125; cutoff 2026-12-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_517 — PASS

- Objective: cost_per_outcome on `retained_eligible_stack_case_order`; secondary `eligible_case_return_rate` <= 10%; budget $150; cutoff 2026-05-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_518 — PASS

- Objective: net_value on `retained_order_with_featured_creme_bar`; secondary `featured_bar_substitution_rate` <= 10%; budget $160; cutoff 2026-05-07.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_519 — PASS

- Objective: cost_per_outcome on `unique_confirmed_intended_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $140; cutoff 2026-02-21.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_520 — PASS

- Objective: max_confirmed_outcomes on `first_fulfilled_attributed_app_order`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-06-04.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_521 — PASS

- Objective: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`; secondary `dealer_no_show_rate` <= 18%; budget $155; cutoff 2026-04-26.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_522 — PASS

- Objective: cost_per_outcome on `retained_eligible_air_monarch_iv_order`; secondary `eligible_air_monarch_iv_return_rate` <= 10%; budget $125; cutoff 2026-09-23.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_523 — PASS

- Objective: cost_per_outcome on `first_paid_delivered_eligible_app_order`; secondary `first_order_delivery_failure_rate` <= 10%; budget $120; cutoff 2026-11-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_525 — PASS

- Objective: cost_per_outcome on `first_completed_assigned_test_mode_checkout`; secondary `live_mode_misrouting_rate` <= 2%; budget $140; cutoff 2026-10-21.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_526 — PASS

- Objective: cost_per_outcome on `fulfilled_first_app_order_from_new_install`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-10-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_528 — PASS

- Objective: cost_per_outcome on `fulfilled_first_app_order_from_new_install`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-10-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_529 — PASS

- Objective: cost_per_outcome on `retained_eligible_air_monarch_iv_order`; secondary `eligible_air_monarch_iv_return_rate` <= 10%; budget $125; cutoff 2026-09-24.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_531 — PASS

- Objective: cost_per_outcome on `first_completed_assigned_test_mode_checkout`; secondary `live_mode_misrouting_rate` <= 2%; budget $140; cutoff 2026-10-24.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_532 — PASS

- Objective: net_value on `net_fulfilled_featured_apple_unit`; secondary `late_gift_fulfillment_rate` <= 6%; budget $125; cutoff 2026-12-16.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_533 — PASS

- Objective: cost_per_outcome on `retained_eligible_fold8_switcher_order`; secondary `eligible_fold8_return_rate` <= 10%; budget $160; cutoff 2026-03-24.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_534 — PASS

- Objective: cost_per_outcome on `verified_first_sandbox_campaign_published`; secondary `first_sandbox_publish_failure_rate` <= 10%; budget $120; cutoff 2026-08-29.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_535 — PASS

- Objective: cost_per_outcome on `eligible_attributed_first_app_open`; secondary `install_eligibility_rejection_rate` <= 5%; budget $140; cutoff 2026-09-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_536 — PASS

- Objective: cost_per_outcome on `first_completed_assigned_test_mode_checkout`; secondary `live_mode_misrouting_rate` <= 2%; budget $140; cutoff 2026-10-23.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_537 — PASS

- Objective: cost_per_outcome on `attended_qualified_token_spend_demo`; secondary `qualified_demo_no_show_rate` <= 20%; budget $130; cutoff 2026-01-14.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_538 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_gift_claim`; secondary `rejected_eligible_area_claim_rate` <= 8%; budget $135; cutoff 2026-12-12.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_539 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_kit_request`; secondary `kit_eligibility_rejection_rate` <= 12%; budget $120; cutoff 2026-01-30.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_541 — PASS

- Objective: cost_per_outcome on `first_verified_assigned_workflow_after_install`; secondary `workflow_verification_failure_rate` <= 12%; budget $130; cutoff 2026-11-14.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_542 — PASS

- Objective: cost_per_outcome on `first_completed_assigned_test_mode_checkout`; secondary `live_mode_misrouting_rate` <= 2%; budget $140; cutoff 2026-10-25.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_543 — PASS

- Objective: cost_per_outcome on `first_paid_delivered_eligible_app_order`; secondary `first_order_delivery_failure_rate` <= 10%; budget $120; cutoff 2026-11-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_544 — PASS

- Objective: cost_per_outcome on `retained_eligible_soundgear_clips_order`; secondary `eligible_soundgear_clips_return_rate` <= 10%; budget $150; cutoff 2026-07-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_545 — PASS

- Objective: cost_per_outcome on `fulfilled_first_app_order_from_new_install`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-10-14.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_546 — PASS

- Objective: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`; secondary `number_transfer_failure_rate` <= 10%; budget $145; cutoff 2026-03-12.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_547 — PASS

- Objective: net_value on `retained_eligible_coastal_collection_order`; secondary `coastal_collection_return_rate` <= 8%; budget $155; cutoff 2026-06-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_548 — PASS

- Objective: cost_per_outcome on `verified_first_published_working_project`; secondary `post_publish_verification_failure_rate` <= 10%; budget $145; cutoff 2026-02-06.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_550 — PASS

- Objective: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`; secondary `late_gift_fulfillment_rate` <= 6%; budget $125; cutoff 2026-12-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_551 — PASS

- Objective: cost_per_outcome on `first_submitted_review_of_passing_agent_change`; secondary `first_exercise_test_failure_rate` <= 12%; budget $125; cutoff 2026-10-10.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_552 — PASS

- Objective: cost_per_outcome on `eligible_attributed_first_app_open`; secondary `install_eligibility_rejection_rate` <= 5%; budget $140; cutoff 2026-09-16.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_553 — PASS

- Objective: cost_per_outcome on `first_verified_assigned_workflow_after_install`; secondary `workflow_verification_failure_rate` <= 12%; budget $130; cutoff 2026-11-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_554 — PASS

- Objective: cost_per_outcome on `verified_first_published_working_project`; secondary `post_publish_verification_failure_rate` <= 10%; budget $145; cutoff 2026-02-06.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_555 — PASS

- Objective: cost_per_outcome on `eligible_attributed_first_app_open`; secondary `install_eligibility_rejection_rate` <= 5%; budget $140; cutoff 2026-09-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_556 — PASS

- Objective: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`; secondary `number_transfer_failure_rate` <= 10%; budget $145; cutoff 2026-03-12.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_557 — PASS

- Objective: net_value on `retained_eligible_playset_order`; secondary `late_gift_delivery_rate` <= 8%; budget $125; cutoff 2026-12-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_559 — PASS

- Objective: net_value on `retained_eligible_playset_order`; secondary `late_gift_delivery_rate` <= 8%; budget $125; cutoff 2026-12-16.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_561 — PASS

- Objective: cost_per_outcome on `fulfilled_featured_multipack_order`; secondary `stock_related_cancellation_rate` <= 8%; budget $145; cutoff 2026-12-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_562 — PASS

- Objective: cost_per_outcome on `attended_qualified_token_spend_demo`; secondary `qualified_demo_no_show_rate` <= 20%; budget $130; cutoff 2026-01-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_565 — PASS

- Objective: cost_per_outcome on `verified_first_sandbox_campaign_published`; secondary `first_sandbox_publish_failure_rate` <= 10%; budget $120; cutoff 2026-08-28.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_567 — PASS

- Objective: cost_per_outcome on `first_completed_eligible_trade_in_estimate`; secondary `invalid_estimate_rate` <= 8%; budget $155; cutoff 2026-11-05.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_568 — PASS

- Objective: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`; secondary `late_gift_fulfillment_rate` <= 6%; budget $125; cutoff 2026-12-16.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_569 — PASS

- Objective: net_value on `retained_eligible_playset_order`; secondary `late_gift_delivery_rate` <= 8%; budget $125; cutoff 2026-12-16.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_570 — PASS

- Objective: cost_per_outcome on `first_fulfilled_attributed_app_order`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-06-04.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_571 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_gift_claim`; secondary `rejected_eligible_area_claim_rate` <= 8%; budget $135; cutoff 2026-12-09.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_572 — PASS

- Objective: cost_per_outcome on `verified_first_sandbox_campaign_published`; secondary `first_sandbox_publish_failure_rate` <= 10%; budget $120; cutoff 2026-08-27.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_573 — PASS

- Objective: cost_per_outcome on `verified_first_published_working_project`; secondary `post_publish_verification_failure_rate` <= 10%; budget $145; cutoff 2026-02-08.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_574 — PASS

- Objective: cost_per_outcome on `retained_eligible_stack_case_order`; secondary `eligible_case_return_rate` <= 10%; budget $150; cutoff 2026-05-14.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_575 — PASS

- Objective: cost_per_outcome on `retained_eligible_stack_case_order`; secondary `eligible_case_return_rate` <= 10%; budget $150; cutoff 2026-05-14.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_576 — PASS

- Objective: cost_per_outcome on `first_confirmed_two_channel_cross_post`; secondary `two_channel_publication_failure_rate` <= 12%; budget $135; cutoff 2026-04-08.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_577 — PASS

- Objective: net_value on `retained_eligible_playset_order`; secondary `late_gift_delivery_rate` <= 8%; budget $125; cutoff 2026-12-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_578 — PASS

- Objective: cost_per_outcome on `first_completed_assigned_test_mode_checkout`; secondary `live_mode_misrouting_rate` <= 2%; budget $140; cutoff 2026-10-21.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_579 — PASS

- Objective: cost_per_outcome on `unique_confirmed_intended_guide_download`; secondary `failed_guide_delivery_rate` <= 8%; budget $140; cutoff 2026-02-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_580 — PASS

- Objective: cost_per_outcome on `fulfilled_eligible_first_grocery_order`; secondary `substitution_rate` <= 10%; budget $160; cutoff 2026-07-05.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_581 — PASS

- Objective: cost_per_outcome on `fulfilled_featured_multipack_order`; secondary `stock_related_cancellation_rate` <= 8%; budget $145; cutoff 2026-12-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_582 — PASS

- Objective: cost_per_outcome on `verified_eligible_in_store_purchase`; secondary `invalid_campaign_code_rate` <= 10%; budget $150; cutoff 2026-05-23.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_584 — PASS

- Objective: cost_per_outcome on `retained_eligible_fold8_switcher_order`; secondary `eligible_fold8_return_rate` <= 10%; budget $160; cutoff 2026-03-25.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_585 — PASS

- Objective: cost_per_outcome on `retained_eligible_soundgear_clips_order`; secondary `eligible_soundgear_clips_return_rate` <= 10%; budget $150; cutoff 2026-07-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_586 — PASS

- Objective: max_confirmed_outcomes on `attended_eligible_kangoo_e_tech_test_drive`; secondary `dealer_no_show_rate` <= 18%; budget $155; cutoff 2026-04-24.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_587 — PASS

- Objective: cost_per_outcome on `first_confirmed_two_channel_cross_post`; secondary `two_channel_publication_failure_rate` <= 12%; budget $135; cutoff 2026-04-11.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_588 — PASS

- Objective: cost_per_outcome on `retained_eligible_air_monarch_iv_order`; secondary `eligible_air_monarch_iv_return_rate` <= 10%; budget $125; cutoff 2026-09-25.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_589 — PASS

- Objective: net_value on `retained_eligible_playset_order`; secondary `late_gift_delivery_rate` <= 8%; budget $125; cutoff 2026-12-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_590 — PASS

- Objective: cost_per_outcome on `verified_first_sandbox_campaign_published`; secondary `first_sandbox_publish_failure_rate` <= 10%; budget $120; cutoff 2026-08-29.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_591 — PASS

- Objective: net_value on `retained_eligible_coastal_collection_order`; secondary `coastal_collection_return_rate` <= 8%; budget $155; cutoff 2026-06-18.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_592 — PASS

- Objective: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`; secondary `dealer_no_show_rate` <= 18%; budget $204; cutoff 2026-04-22.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_593 — PASS

- Objective: cost_per_outcome on `first_verified_assigned_workflow_after_install`; secondary `workflow_verification_failure_rate` <= 12%; budget $130; cutoff 2026-11-14.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_595 — PASS

- Objective: cost_per_outcome on `verified_eligible_in_store_purchase`; secondary `invalid_campaign_code_rate` <= 10%; budget $150; cutoff 2026-05-21.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_596 — PASS

- Objective: cost_per_outcome on `retained_eligible_fold8_switcher_order`; secondary `eligible_fold8_return_rate` <= 10%; budget $160; cutoff 2026-03-27.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_597 — PASS

- Objective: max_confirmed_outcomes on `net_fulfilled_featured_apple_unit`; secondary `late_gift_fulfillment_rate` <= 6%; budget $125; cutoff 2026-12-16.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_598 — PASS

- Objective: cost_per_outcome on `retained_eligible_stack_case_order`; secondary `eligible_case_return_rate` <= 10%; budget $207; cutoff 2026-05-13.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_599 — PASS

- Objective: cost_per_outcome on `first_confirmed_two_channel_cross_post`; secondary `two_channel_publication_failure_rate` <= 12%; budget $135; cutoff 2026-04-09.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_600 — PASS

- Objective: cost_per_outcome on `eligible_attributed_first_app_open`; secondary `install_eligibility_rejection_rate` <= 5%; budget $140; cutoff 2026-09-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_601 — PASS

- Objective: cost_per_outcome on `first_fulfilled_attributed_app_order`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-06-06.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_602 — PASS

- Objective: cost_per_outcome on `verified_first_sandbox_campaign_published`; secondary `first_sandbox_publish_failure_rate` <= 10%; budget $120; cutoff 2026-08-28.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_603 — PASS

- Objective: cost_per_outcome on `fulfilled_featured_multipack_order`; secondary `stock_related_cancellation_rate` <= 8%; budget $145; cutoff 2026-12-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_604 — PASS

- Objective: cost_per_outcome on `verified_eligible_in_store_purchase`; secondary `invalid_campaign_code_rate` <= 10%; budget $150; cutoff 2026-05-21.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_605 — PASS

- Objective: cost_per_outcome on `fulfilled_featured_multipack_order`; secondary `stock_related_cancellation_rate` <= 8%; budget $145; cutoff 2026-12-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_606 — PASS

- Objective: net_value on `retained_eligible_playset_order`; secondary `late_gift_delivery_rate` <= 8%; budget $125; cutoff 2026-12-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_607 — PASS

- Objective: cost_per_outcome on `first_completed_eligible_trade_in_estimate`; secondary `invalid_estimate_rate` <= 8%; budget $155; cutoff 2026-11-08.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_608 — PASS

- Objective: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`; secondary `number_transfer_failure_rate` <= 10%; budget $145; cutoff 2026-03-14.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_609 — PASS

- Objective: cost_per_outcome on `first_verified_assigned_workflow_after_install`; secondary `workflow_verification_failure_rate` <= 12%; budget $130; cutoff 2026-11-11.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_610 — PASS

- Objective: net_value on `retained_eligible_coastal_collection_order`; secondary `coastal_collection_return_rate` <= 8%; budget $155; cutoff 2026-06-19.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_611 — PASS

- Objective: cost_per_outcome on `first_submitted_review_of_passing_agent_change`; secondary `first_exercise_test_failure_rate` <= 12%; budget $125; cutoff 2026-10-09.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_612 — PASS

- Objective: cost_per_outcome on `four_distinct_lines_active_and_ports_complete`; secondary `number_transfer_failure_rate` <= 10%; budget $145; cutoff 2026-03-13.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_613 — PASS

- Objective: cost_per_outcome on `verified_first_published_working_project`; secondary `post_publish_verification_failure_rate` <= 10%; budget $145; cutoff 2026-02-07.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_614 — PASS

- Objective: cost_per_outcome on `confirmed_eligible_gift_claim`; secondary `rejected_eligible_area_claim_rate` <= 8%; budget $135; cutoff 2026-12-11.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_617 — PASS

- Objective: cost_per_outcome on `retained_eligible_air_monarch_iv_order`; secondary `eligible_air_monarch_iv_return_rate` <= 10%; budget $125; cutoff 2026-09-24.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_618 — PASS

- Objective: cost_per_outcome on `retained_eligible_fold8_switcher_order`; secondary `eligible_fold8_return_rate` <= 10%; budget $160; cutoff 2026-03-24.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_619 — PASS

- Objective: cost_per_outcome on `fulfilled_eligible_first_grocery_order`; secondary `substitution_rate` <= 10%; budget $160; cutoff 2026-07-01.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_620 — PASS

- Objective: cost_per_outcome on `eligible_attributed_first_app_open`; secondary `install_eligibility_rejection_rate` <= 5%; budget $140; cutoff 2026-09-16.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_621 — PASS

- Objective: cost_per_outcome on `first_paid_delivered_eligible_app_order`; secondary `first_order_delivery_failure_rate` <= 10%; budget $120; cutoff 2026-11-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_622 — PASS

- Objective: cost_per_outcome on `fulfilled_first_app_order_from_new_install`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-10-15.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_624 — PASS

- Objective: cost_per_outcome on `retained_eligible_soundgear_clips_order`; secondary `eligible_soundgear_clips_return_rate` <= 10%; budget $150; cutoff 2026-07-17.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_625 — PASS

- Objective: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`; secondary `dealer_no_show_rate` <= 18%; budget $155; cutoff 2026-04-24.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_626 — PASS

- Objective: net_value on `fulfilled_eligible_first_grocery_order`; secondary `substitution_rate` <= 10%; budget $160; cutoff 2026-07-03.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_627 — PASS

- Objective: cost_per_outcome on `first_verified_assigned_workflow_after_install`; secondary `workflow_verification_failure_rate` <= 12%; budget $130; cutoff 2026-11-13.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_628 — PASS

- Objective: cost_per_outcome on `fulfilled_eligible_first_grocery_order`; secondary `substitution_rate` <= 10%; budget $160; cutoff 2026-07-01.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_629 — PASS

- Objective: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`; secondary `dealer_no_show_rate` <= 18%; budget $155; cutoff 2026-04-23.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_631 — PASS

- Objective: cost_per_outcome on `fulfilled_first_app_order_from_new_install`; secondary `seven_day_uninstall_rate` <= 10%; budget $130; cutoff 2026-10-14.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_632 — PASS

- Objective: cost_per_outcome on `attended_eligible_kangoo_e_tech_test_drive`; secondary `dealer_no_show_rate` <= 18%; budget $155; cutoff 2026-04-25.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_634 — PASS

- Objective: cost_per_outcome on `first_completed_eligible_trade_in_estimate`; secondary `invalid_estimate_rate` <= 8%; budget $155; cutoff 2026-11-04.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_635 — PASS

- Objective: cost_per_outcome on `first_verified_assigned_workflow_after_install`; secondary `workflow_verification_failure_rate` <= 12%; budget $130; cutoff 2026-11-11.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_638 — PASS

- Objective: cost_per_outcome on `verified_eligible_in_store_purchase`; secondary `invalid_campaign_code_rate` <= 10%; budget $150; cutoff 2026-05-22.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_639 — PASS

- Objective: cost_per_outcome on `verified_eligible_in_store_purchase`; secondary `invalid_campaign_code_rate` <= 10%; budget $150; cutoff 2026-05-22.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_640 — PASS

- Objective: cost_per_outcome on `first_paid_delivered_eligible_app_order`; secondary `first_order_delivery_failure_rate` <= 10%; budget $120; cutoff 2026-11-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_641 — PASS

- Objective: cost_per_outcome on `first_paid_delivered_eligible_app_order`; secondary `first_order_delivery_failure_rate` <= 10%; budget $120; cutoff 2026-11-20.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_642 — PASS

- Objective: cost_per_outcome on `first_completed_assigned_test_mode_checkout`; secondary `live_mode_misrouting_rate` <= 2%; budget $140; cutoff 2026-10-24.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

## case_643 — PASS

- Objective: cost_per_outcome on `first_completed_assigned_test_mode_checkout`; secondary `live_mode_misrouting_rate` <= 2%; budget $140; cutoff 2026-10-24.
- All deterministic checks pass: allocations reconcile to budget, use eligible campaign ads in case scopes, and every funded placement meets the secondary limit on cutoff-aware evidence (pending treated as non-compliant).

