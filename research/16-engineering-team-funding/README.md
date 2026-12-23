# 16 · Engineering team and funding

**ACCEPTED FOR PROGRESSION (Internal Research Review, 2026-12-23 · Audited `P16-AUD-01..04` & `P17-AUD-01..05` · Complete 20-domain WBS, BLS/India sourced staffing w/ workstation/CA/ramp fixes, staged cash-flow & downside models, grant/SAFE/Seed dilution analysis & Phase 17 gate prerequisites · Zero fundraising outreach, hiring commitments or product build authorization)** · [Roadmap](../00-program-foundation/research-roadmap.md) · [Status](../00-program-foundation/research-status.md) · [Assumptions register](../00-program-foundation/research-assumptions-register.csv)

## Purpose and scope

Determine realistic engineering, content-pipeline, security, compliance, Trust & Safety, and operating-capital envelopes across founder proof, a narrow web MVP, a closed commercial pilot, and long-term platform scale—without guaranteeing budgets, delivery dates, or unvalidated revenue.

## Consolidated Reports

1. [01 · Phase 15 Audit, Reconciled Cost Basis & 20-Domain WBS Dependency Graph](01-phase15-audit-and-capability-wbs.md)
2. [02 · Specialized Roles, Hiring Sequence, India vs US BLS Payroll & Agency Comparison](02-roles-hiring-sequence-and-team-scenarios.md)
3. [03 · Staged Cash Flow, Gross-to-Net Reconciliation, Runway & Downside Stress Models](03-staged-cashflow-burn-and-downside-stress.md)
4. [04 · Funding Sources, Sovereign Grants, Cloud Credits & Equity Dilution Analysis](04-funding-sources-grants-credits-and-dilution.md)
5. [05 · Operational Capacity Risks, Contingency Rules & Phase 17 Development Prerequisites](05-risks-operational-capacity-and-phase17-handoffs.md)

## Executable Model & Datasets

- **Deterministic Financial & Staffing Engine:** [`model.py`](model.py) · **Structural QA & Reconciliation Verifier:** [`verify.py`](verify.py)
- [audit_and_phase15_reconciliation.csv](data/audit_and_phase15_reconciliation.csv) — `4` audit items (`P16-AUD-01..04`) reconciling Phases 06, 12, 14 & 15
- [work_breakdown_and_effort.csv](data/work_breakdown_and_effort.csv) — `20` capability domains (`WBS-01..20`) separating founder learning from MVP & scale
- [roles_and_hiring_sequence.csv](data/roles_and_hiring_sequence.csv) — `10` waved roles across India statutory (`1.168x`) vs US BLS (`1.4286x`) & external vendors
- [resource_scenarios_and_runway.csv](data/resource_scenarios_and_runway.csv) — `7` resource archetypes (`RES-00-MINIMAL` `$144/mo` + `RES-01..06` `$4.23k/mo` Solo Proof to `$466.8k/mo` Scale matching `CF-STAGE-3`)
- [staged_cashflow_and_downside.csv](data/staged_cashflow_and_downside.csv) — `4` staged transitions (`CF-STAGE-0..3`, Stage-1 dedup `$34.1k`) + `6` downside shocks (`DOWN-00` `$0`-rev `M1–20` `$665.7k` + `DOWN-01..05`)
- [funding_sources_and_dilution.csv](data/funding_sources_and_dilution.csv) — `6` capital sources (`FND-01..06`) w/ eligibility, expiry cliffs & dilution math
- [risks_contingency_and_p17_handoffs.csv](data/risks_contingency_and_p17_handoffs.csv) — `5` resource risk controls & mandatory Phase 17 pre-build criteria
- [sources.csv](data/sources.csv) — `21` primary salary, statutory payroll, grant, credit, insurance & SAFE sources (`2026-12-23` verified)
