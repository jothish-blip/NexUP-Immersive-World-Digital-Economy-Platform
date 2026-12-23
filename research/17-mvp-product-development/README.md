# 17 · MVP and product development

**ACCEPTED FOR PROGRESSION (Internal Research Review `2026-12-23` · Audited `P17-AUD-01..05` & `P18-AUD-01..03` · Global `AP01–AP17` + `419`-ISIC map, `11`-candidate 5-profile sensitivity scoring, conditional `Stage-0 Concierge -> Web Declarative CAND-05` blueprint, `REQ-MVP-01..15`, `MS-0..4`, ethical `D6–D8` validation protocols & `PLT-GATE-0..3` stop/pivot rules · ZERO production product built, ZERO people contacted, ZERO final MVP build approved prior to Stage-0 clearance)** · [Roadmap](../00-program-foundation/research-roadmap.md) · [Status](../00-program-foundation/research-status.md) · [Assumptions register](../00-program-foundation/research-assumptions-register.csv)

## Purpose and scope

Translate NexUP's complete multi-system vision into testable candidate entry journeys and a rigorously gated validation & product development plan—while maintaining strict separation between existing secondary evidence (`D0–D5`) and direct NexUP behavioral/commercial proof (`D6–D8`).

## Consolidated Reports

1. [01 · Phase 16 Audit, `419`-ISIC Global Coverage (`AP01–AP17`) & 11 Entry-Slice Candidates](01-phase16-audit-and-global-entry-slice-comparison.md)
2. [02 · Multi-Profile Sensitivity Scoring, Conditional Selection (`CAND-00 -> CAND-05`) & Reversal Conditions](02-scoring-sensitivity-selection-and-reversal-conditions.md)
3. [03 · Conditional MVP Blueprint, Milestones (`MS-0..4`), Local vs Gated Scope & Functional/NFR/Safety Specs](03-mvp-architecture-blueprint-and-functional-specs.md)
4. [04 · Ethical Founder-Approved Primary Validation (`D6–D8`), Sampling & Cancellation Protocols](04-ethical-primary-validation-and-experiment-design.md)
5. [05 · Reconciled Pilot Budgets (`PLT-GATE-0..3`), Safety/Stop Gates & Phase 18/19 Handoffs](05-pilot-budgets-safety-gates-and-phase18-19-handoffs.md)

## Executable Model & Normalized Datasets (`11` CSVs)

- **Candidate Scoring, Sensitivity & Budget Engine:** [`model.py`](model.py) · **Structural QA & Link Verifier:** [`verify.py`](verify.py)
- [audit_and_phase16_reconciliation.csv](data/audit_and_phase16_reconciliation.csv) — `5` audit, Phase 15 capacity & demand-grade reconciliations (`P17-AUD-01..05`)
- [ap01_ap17_global_coverage.csv](data/ap01_ap17_global_coverage.csv) — Complete `419`-ISIC (`AP01–AP17` + `34` excluded) inclusion/exclusion audit
- [candidate_entry_slices.csv](data/candidate_entry_slices.csv) — `11` global entry candidates (`CAND-00..CAND-10` + No-Build + Approach D stress)
- [candidate_scoring_sensitivity.csv](data/candidate_scoring_sensitivity.csv) — `11 × 5` weight-profile sensitivity rankings & stability bounds
- [mvp_functional_and_nfr_specs.csv](data/mvp_functional_and_nfr_specs.csv) — `15` functional, NFR, security, a11y (`WCAG/EAA`), instrumentation, rollback & export specs (`REQ-MVP-01..15`)
- [mvp_journey_and_service_blueprint.csv](data/mvp_journey_and_service_blueprint.csv) — `6`-stage frontstage/backstage journey with 2D parity & safe exit
- [mvp_milestones_and_approval_gates.csv](data/mvp_milestones_and_approval_gates.csv) — `5` milestones (`MS-0..MS-4`) separating local prototypes from gated external approvals
- [ethical_primary_validation_plan.csv](data/ethical_primary_validation_plan.csv) — `4` staged validation waves (`VPLAN-01..04`: Concierge -> Cognitive -> A/B -> Paid Pilot)
- [pilot_budget_gates_and_pivots.csv](data/pilot_budget_gates_and_pivots.csv) — `4` cash/compliance gates (`PLT-GATE-0..3`) reconciled to Phase `14/16`
- [handoffs_to_phase18_19.csv](data/handoffs_to_phase18_19.csv) — `5` formal handoffs to Phase 18 Founder Study & Phase 19 Consolidation
- [sources.csv](data/sources.csv) — `15` verified primary methodology, UX/power, LTI 1.3, EAA & DPDP references (`2026-12-23`)
