# 01 · Phase 15 Audit, Reconciled Cost Basis & 20-Domain WBS Dependency Graph

## 1. Phase 15 Pre-Execution Audit & Repairs (`P16-AUD-01..04`)

Before using [Phase 15 outputs](../15-technology-selection-experiments/README.md) to size engineering teams or runway, Phase 16 audited its raw logs, verification checks, TCO assumptions, and Phase `06/12/14` financial continuity, recording fixes inside [`audit_and_phase15_reconciliation.csv`](data/audit_and_phase15_reconciliation.csv):

- **`P16-AUD-01` (Superseded Unsourced Phase 15 Budget Placeholders):** Phase 15 [Report 05](../15-technology-selection-experiments/05-conditional-decision-records-reversals-and-handoffs.md) originally quoted preliminary pre-16 dollar figures (`~$14k–$24k/mo` devs, `~$250k–$450k/yr` savings, `~$15k–$25k` Wasmtime, `$25k–$60k` legal/pentest). Those estimates were qualified in Phase 15 and replaced in Phase 16 by verified US BLS May 2025 Software Developer wages (`$135,980/yr` × `1.4286` Sep 2026 ECEC multiplier = `$194,257/yr` loaded), India Bengaluru startup mid/senior bands (`₹16–35 LPA` × `1.168` EPF/Gratuity/benefit burden `@ ₹85/$`), and sourced SaaS pentest/WCAG/insurance quotes.
- **`P16-AUD-02` (Reconciled Early `S01–S04` OpEx vs Continuous `SEC-OPS` Squeeze):** Phase 15 evaluated `SWL-1M` infra (`ARCH-02`/`08`) without verifying whether Phase 06 early OpEx (`S01 $25k/mo`, `S02 $45k/mo`, `S03 $72k/mo`) can fund engineering plus Phase 14 `SEC-OPS-03` (`$17,140.50/mo`) and continuous `24/7` `SEC-OPS-04` (`$49,110/mo`, which turns `S04` `+$11.83k` FCF negative to `-$4.69k/mo`). Phase 16 separates `Stage 1` (`B2B/LTI gated`) from `Stage 2` commercial compliance cleanly without double-counting AppSec or SRE salaries.
- **`P16-AUD-03` (CPU Loop Ceiling vs Production Network/IO Worker Headcount):** Phase 15 Report `02` was updated to clarify that `bench_lang_sim` (`1,000` rooms in `1.26 ms` C++ / `1.79 ms` Node) tests **pure CPU hash-grid math only** (`0` real socket framing, collision geometry, or Postgres IO). Consequently, Phase 16 does not extrapolate multi-node SRE fleet headcount from local laptop runs and retains `Go` vs `Rust/C++` open until Phase 17 CI networking tests.
- **`P16-AUD-04` (Cross-Platform Surface Cost Discipline):** Verified against [Phase 12 `CPC-01` vs `CPC-03`](../12-cross-platform-technology/data/platform_cost_and_complexity_scenarios.csv): Open Web/PWA (`CPC-01`) carries `$8,500/mo` CI/QA burden vs Dual Native Mobile (`CPC-03` `$150,928/mo` burden, `+$73.8k/mo` incremental IAP/QA/eng tax), proving a `5–7` FTE early team cannot survive native mobile/TV duplication pre-PMF.

## 2. Critical-Path WBS & Effort Architecture Across All 20 Domains (`WBS-01..20`)

Using `MIT`/`Apache-2.0`/`PostgreSQL` open-source foundations (Babylon/Three, glTF-Transform/Meshopt, Postgres+Outbox, Keycloak/OIDC, Cloudflare R2, OTel/Prometheus/ClickHouse) keeps software runtime license fees at `$0` and trims initial MVP engineering effort dramatically compared to greenfield custom engines:

```mermaid
flowchart LR
    G["Phase 17 Step-0 Hardware & Go/Rust CI Lab (1.5k Devices)"] --> W10["WBS-10 Web Renderer & WBS-07 Asset/KTX2"]
    W5["WBS-05 Identity / Persona / LTI 1.3 SSO"] --> W3["WBS-03 Housing Leases & RLS"]
    W5 --> W9["WBS-09 Postgres Double-Entry Ledger + PS01"]
    W10 --> W6["WBS-06 Hybrid 2D/3D UI & WBS-17 WCAG/EAA DOM"]
    W3 --> W2["WBS-02 Declarative Store/Lab Templates"]
    W4["WBS-04 Hibernated Room Wake + R2 Cache"] --> W11["WBS-11 WebRTC Spatial Grid & WBS-12 Voice Caps"]
    W9 --> W19["WBS-19 Merchant Webhooks & ERP Degrade"]
    W2 --> GATES["Release Gates: WBS-14 Pentest ($6.5k) + WBS-17 Manual A11y ($5.5k) + Counsel ($14k)"]
    W6 --> GATES
    W19 --> GATES
```

### Stage-Separated Effort Estimates ([work_breakdown_and_effort.csv](data/work_breakdown_and_effort.csv))

| Horizon | Scope Included & Explicitly Excluded | Aggregate Effort Range (Person-Months) | Critical Path Owners |
|---|---|---|---|
| **Founder Learning & Proof** | Self-directed R&D across engines, WebRTC & SQLite prototypes (`separate from commercial MVP billing`) | **`17.50 PM`** *(Non-commercial founder time)* | `ROLE-01` Founder |
| **Narrow Web MVP** *(B2B `PS01` + LTI)* | Browser-first URL shell, declarative scene templates, RLS leases, Postgres ledger + R2, WebRTC AOI (`ZERO custom Wasm scripts, ZERO native apps, ZERO open minor plazas`) | **`26.00 – 43.25 PM`** *(6–10 cal mo / 8-mo midpoint w/ 5.5 FTE squad + 20% ramp `P17-AUD-01`)* | `WBS-02, 03, 05, 06, 07, 09, 10, 11, 19` |
| **Closed Pilot Additions** | Hardening across 25 orgs + 2 inst: 4-device QA automation, AppSec pentest remediation, EAA fixes, `SEC-OPS-02/03` dashboards | **`+36.50 PM`** *(Cumulative ~62.5–79.8 PM)* | `WBS-08, 14, 15, 17, 18, 20` |
| **Production Growth Readiness** | Multi-tenant scale (`S04`), Wasmtime + `cgroups` UGC scripts, K8s/Agones readiness, LiveKit self-host migration, `24/7` T&S tooling | **`+91.00 PM`** *(Cumulative ~153.5–170.8 PM)* | `WBS-02, 04, 11, 14, 16` |
| **Long-Term Platform Vision** | Native Desktop/Mobile/XR companions (`CPC-04/05`), OpenUSD/CAD industrial twin, CockroachDB multi-region, `1M–10M` scale | **`+256.00 PM`** *(Cumulative **`426.75 PM`** high)* | Cross-org Wave 4 specialists |
