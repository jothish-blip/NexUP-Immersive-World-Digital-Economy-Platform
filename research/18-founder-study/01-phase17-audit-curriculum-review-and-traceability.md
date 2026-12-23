# 01 · Phase 17 Audit, Prior-Companion Review & `A–O` Traceability

## 1. Mandatory Review & Repair of Phase 17 (`P18-AUD-01..04`)

> [!NOTE]
> **Bounded Internal Review Verdict (Phase 17):** `ACCEPTED FOR PROGRESSION` (Internal Research Review, Research Agent, `2026-12-23`), carrying forward `A01–A35 OPEN`, unexecuted Stage-0 Concierge discovery (`VPLAN-01`), blocked Step-0 physical hardware/CI benchmarks, and unissued external pentest/EAA/legal memos (`$26k`). No production software or external human contact occurred.

Inspecting [Phase 17](../17-mvp-product-development/README.md) deliverables, CSVs, scoring rules, budgets, and upstream [Phase 16](../16-engineering-team-funding/README.md) tables surfaced three targeted items resolved in place ([`audit_and_curriculum_review.csv`](data/audit_and_curriculum_review.csv)):

1. **`P18-AUD-01` (Timeline Label Sync & Stage-0 Letter Alignment):** Fixed a lingering stale label inside [Phase 16 Report 01](../16-engineering-team-funding/01-phase15-audit-and-capability-wbs.md) (`"~5–8 cal months"` -> `"6–10 cal mo / 8-mo midpoint w/ 5.5 FTE squad + 20% ramp P17-AUD-01"`). Clarified inside [Phase 17 Report 05](../17-mvp-product-development/05-pilot-budgets-safety-gates-and-phase18-19-handoffs.md) that `CF-STAGE-0-PROOF`'s `5` signed anchor letters represent an early Stage-0 prototype floor prior to `VPLAN-01`'s full `33–47` interview gate (`>=40%` advance / `<20%` halt). Verified complete `419/419` ISIC global mapping across `18` `AP01–AP17` + exclusion rows.
2. **`P18-AUD-02` (Demand & Scoring Weight Qualification):** Reaffirmed explicitly that the `5` weighting profiles (`Balanced A`, `Bootstrap B`, `Revenue Speed C`, `India Access D`, `Ecosystem E`) scoring `CAND-05-HYBRID-UNIFIED` `#1` in Profiles `A`, `C`, and `E` are **illustrative analyst stress profiles**, NOT empirical buyer utility weights. Direct NexUP demand remains **`D0`** and pricing remains unselected until primary trials run.
3. **`P18-AUD-03` (Prior Study Guides Phases `01–04` Retained & Upgraded):** Audited all historical founder guides:
   - Retained [Phase 01 Study Guide](../01-founder-vision-platform-definition/16-founder-notes/phase-01-founder-study-guide.md) & [Assessment](../01-founder-vision-platform-definition/16-founder-notes/phase-01-knowledge-assessment.md) intact (upgraded inside `Modules F–I` with Layer `1–4` isolation & `revocation_WAL` DR checks).
   - Retained [Phase 02 Study Guide](../02-global-industry-application-discovery/27-founder-study/phase-02-founder-study-guide.md) intact (noting `95` initial detailed cases expanded to **`105` `DAX` cases** across `419` ISIC classes in Phases `04/07/17`).
   - Retained [Phase 03 Study Guide](../03-competitor-historical-research/33-founder-study/guide.md) & [Assessment](../03-competitor-historical-research/33-founder-study/assessment.md) intact (upgraded inside `Modules J/N/O` with `2026` shutdowns, `PS01` own-acquirer rule vs GTV, and `CAND-04` vs `CAND-05` selection limits).
   - Linked previously unlinked [Phase 04 Study Guide](../04-consumer-business-demand/32-founder-study/phase-04-founder-study-guide.md) & [Assessment](../04-consumer-business-demand/32-founder-study/phase-04-knowledge-assessment.md) into [learning/README.md](../../learning/README.md) cleanly.
4. **`P18-AUD-04` (Strict Zero-Credit Enforcement):** Kept all `15/15` areas inside [learning/progress-tracker.md](../../learning/progress-tracker.md) **`NOT STARTED`** with zero fabricated attempts.

---

## 2. Quality Audit Across Every `A–O` Area ([`ao_area_quality_audit.csv`](data/ao_area_quality_audit.csv))

```mermaid
flowchart LR
    P01["Phases 01-04 Foundations & Historical Companions"] --> REV["Phase 18 Review: Strip Myths & Stale Figures"]
    P05["Phases 05-14 Mechanisms, Finance, Law & SEC-OPS"] --> REV
    P15["Phases 15-17 Local Telemetry, Staffing Burn & MVP Gates"] --> REV
    REV --> AO["Consolidated A-O Modules (02-07) + Safe Local Labs (08)"]
    AO --> F["Founder Independent Study + Written Attempts -> progress-tracker.md"]
```

Every subject `A–O` was audited across six checks (`missing concepts`, `oversimplification corrected`, `stale evidence fixed`, `corrected cost/metric anchor`, `accessibility parity`, and `unresolved revisions`):

| Area | Subject (`learning/README.md`) | Simplification Removed | Audited Anchor Enforced | Practical Accessibility Check | Unresolved Blocker Carried Forward |
|---|---|---|---|---|---|
| **A–C** | Worlds, Graphics & 3D Assets | Always-on GPUs; unportable scripts | `\$0.005–\$0.0175/hr` local vs `\$0.61–\$1.18/hr` L4 cloud; `-ffp-contract=off`; `87.1%` mesh pack (`<=22 MB` wire) | DOM 2D parity, portrait `DQT-01`, captioned views (`R32`/`WCAG`) | Physical `4GB` Android/`WKWebView`/TV frames & `<30m` SME creation (`EXP_E01`) |
| **D–E** | Multiplayer & Distributed Cloud | `p95` tail blindness; `85%` CDN myth; unverified DB restore | AOI `-99.55%` crowd egress; `Opus+VAD+TURN` `0.6003 MB/min`; `p99/max` `65.1ms` HoL; `revocation_WAL` pre-open DR | Auto-captions, progressive chunks `<22 MB`, offline 2D degrade | `Go/Rust` Linux CI parity (`BLK-COMP`), `tc/netem` cellular TURN NAT trials |
| **F–I** | `NexWorld`, `NexEngine`, `NexHousing`, `NexNodes` | Mandatory walkable malls; V8 heap script safety; land deeds | `4-plane` split; `5-layer` `L1–L4`; `Buffer.alloc` bypass -> `Wasmtime+cgroups`; `Debits==Credits`; Little's Law `5,444.44` CCU | `FB12` safe exit; `L3` tenant survival; `<500ms` cache purge | URL vs walk conversion (`A15`); multi-jurisdiction property lease legal audit (`A20`) |
| **J–L** | Economy, `419` Industries & Demand | `GTV` as profit; DevEx medians as wages; `D1` waitlists as demand | `support_bridge` (`-\$110.38` vs `8h` wait fix); `PS01` own acquirer (`\$0` custody); `149/156/114` = `419` ISIC; `CAND-00 -> CAND-05` | UPI local rails; Hindi/English low-bandwidth cellular validation | `0` NexUP fieldwork (`D0` direct); Day-90 net merchant margin lift (`A12`/`A34`) |
| **M–O** | Security, Safety, Finance & Strategy | Ignoring `<18` moderation wipeout; old `5–8 mo` `RES-02` burn; sunk-cost `Approach D` | `322%` minor drain (`SEC-OPS-08`); `\$229.7k` (`M5–12` `\$0` rev) + `\$289.5k` (`M13–20`) = `\$539.6k`; `SEC-OPS-04` (`\$49.1k/mo`) `S04` squeeze | Semantic DOM outside `<canvas>` + manual `NVDA/VoiceOver` (`\$5.5k`); explicit stop/pivot clarity | OWASP pentest (`\$6.5k`), EAA audit (`\$5.5k`), IN/US/EU counsel (`\$14k`), Founder mastery (`A35`) |
