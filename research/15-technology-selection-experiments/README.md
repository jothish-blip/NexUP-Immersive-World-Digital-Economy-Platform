# 15 · Technology selection and experiments

**ACCEPTED FOR PROGRESSION (Audited `P16-AUD-01..03` · Local harnesses & decomposed TCO complete · Physical mobile/TV hardware, Go/Rust CI compilers, paid cloud WAN, assistive accessibility, legal counsel & human cohorts strictly BLOCKED / open)** · [Research roadmap](../00-program-foundation/research-roadmap.md) · [Research status](../00-program-foundation/research-status.md) · [Assumptions register](../00-program-foundation/research-assumptions-register.csv)

## Purpose and scope

Evaluate build, buy, and open-source reuse candidates across all 15 NexUP architecture categories using **preregistered, seed-pinned local experiments** (`102` genuine subprocess benchmark runs on Apple M5 `arm64`), **preserved historical experiments** ([`X01–X14` & `validation-r1`](../experiments/README.md)), **Phase 10–14 reconciled TCO/safety models**, and **explicit failure/blocker boundaries** without committing to an unvalidated vendor, language, or production capacity claim.

## Reports & reproduction guide

1. [01 · Phase 14 Audit, Historical Lineage Preservation, Preregistered Protocols & Reproduction](01-phase14-audit-history-preservation-and-protocols.md)
2. [02 · Backend Language Matched Benchmarks, Room Packing & Creator Sandbox Isolation](02-backend-languages-compute-and-sandbox-experiments.md)
3. [03 · Persistence, Loopback Ledger Idempotency, Network Tail Loss, CDN Cache & Failed/Blocked Tests](03-persistence-payments-network-cache-and-failed-blocked-register.md)
4. [04 · Comprehensive 15-Category Build-vs-Buy Comparison & Decomposed TCO Sensitivity](04-comprehensive-technology-comparison-and-tco-models.md)
5. [05 · Conditional Decision Records (`ADR-01..06`), Reversal Triggers, Release Gates & Phase 16/17 Handoffs](05-conditional-decision-records-reversals-and-handoffs.md)

## Executable harness, raw evidence & verification

- **Harness Orchestrator & Scripts:** [`harness/run_all.py`](harness/run_all.py) (executes `bench_lang_sim.cpp/.mjs/.py`, `bench_wake_and_dr.py`, `bench_sandbox_sec.mjs`, `bench_payments_and_ledger.py`, `bench_net_loss_and_revocation.py`, `bench_assets_cache_tenant_gdpr.py`)
- **Immutable Raw Artifacts & Checksums:** [`raw/p15_summary.json`](raw/p15_summary.json) · [`raw/manifest_sha256.json`](raw/manifest_sha256.json) · [`raw/*.jsonl`](raw/)
- **Analytical & TCO Reconciliation Script:** [`model.py`](model.py) · **Structural QA & Integrity Verifier:** [`verify.py`](verify.py)

## Normalized CSV datasets (`data/`)

- [audit_and_p10_14_reconciliation.csv](data/audit_and_p10_14_reconciliation.csv) — `9` Phase 10–15 (`P15-AUD-01..06`, `P16-AUD-01..03`) & `X01–X14` reconciliation records
- [preregistered_protocols.csv](data/preregistered_protocols.csv) — `7` preregistered experimental specs (`P15-PRG-*`) with thresholds, seeds & selection bias limits
- [experiment_execution_and_runs.csv](data/experiment_execution_and_runs.csv) — `23` local measured & historical reused benchmark distributions
- [failed_and_blocked_tests.csv](data/failed_and_blocked_tests.csv) — `9` preserved failures, mixed/edge findings & explicit external blockers (`FAIL-*`, `WARN-*`, `BLK-*`)
- [technology_comparison_and_tco.csv](data/technology_comparison_and_tco.csv) — `21` evaluation rows across all `15` stack categories + decomposed TCO sensitivities
- [decision_records_and_handoffs.csv](data/decision_records_and_handoffs.csv) — `6` Architecture Decision Records (`ADR-01..06`) w/ undecided options, gates & Phase `16/17` handoffs
- [sources.csv](data/sources.csv) — `30` verified primary license, pricing & standard references (`HTTP 200` checked `2026-12-23` + preserved local logs)
