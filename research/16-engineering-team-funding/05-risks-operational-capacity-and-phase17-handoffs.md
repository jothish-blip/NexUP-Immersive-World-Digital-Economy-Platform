# 05 · Operational Capacity Risks, Contingency Rules & Phase 17 Development Prerequisites

## 1. Conditional Resource Ranges (Included vs Strictly Deferred)

Phase 16 does NOT select a fixed delivery date or commit an approved budget. All ranges below assume **open-source reuse (`$0` runtime fees)** and are conditional on passing upstream demand and device tests (`[risks_contingency_and_p17_handoffs.csv](data/risks_contingency_and_p17_handoffs.csv)`):

| Delivery Stage | Included Scope | Explicitly Excluded / Deferred | Resource & Calendar Range *(Conditional)* |
|---|---|---|---|
| **Founder Proof** *(Months 1–4)* | Learning, local WebGPU/three/SQLite prototypes, B2B/Edu problem interviews (`EXP_E01` prep) | Production multi-tenant billing, paid users, custom creator code | `1` Founder + `~$2.2k/mo` contract art/tools (`$4.23k/mo` burn, `$3.5k` lab/setup = **`~$20.4k`**; **`17.5 PM`** founder time) |
| **Narrow Web MVP** *(Months 5–12)* | Browser-only links (`<=22 MB`), declarative templates (`WBS-02`), `PS01` own-acquirer checkout, LTI 1.3 SSO, `R2`, `WebRTC AOI` | Native iOS/Android/TV wrappers (`CPC-03/05`), untrusted Wasm UGC scripts, custody wallets, unverified minors | `5.5 FTE` India squad (`RES-02`: **`$24.02k/mo`** + **`$37.6k`** gates/workstations -> **`$229.7k`** 8-mo build `@ $0` rev; **`26.0–43.3 PM`**) |
| **Closed Beta Pilot** *(Months 13–20)* | First `25–120` B2B orgs + `2–8` university LTI cohorts (`EXP_I09` Day-90 margin lift), `SEC-OPS-02/03` | Open social consumer plazas (`SEC-OPS-08`), consumer ad networks, cloud Pixel Streaming | `7.0 FTE` + `SEC-OPS-03` (`RES-03`: **`$52.00k/mo`** -> **`$289.5k`** 8-mo cash gap net of `$16.2k/mo` rev; **`+36.5 PM`**) |
| **Growth / Long-Term Evolution** | `1,500+` orgs (`CF-STAGE-3`), Wasmtime + `cgroups`, `24/7` `SEC-OPS-04/05`, `Go/Rust` shards, `CPC-04` Desktop MSIX/DMG | Heavy `24/7` server GPU worlds (`S06`) or premature console ports | Requires `$2M–$4M` priced Seed OR `>1,650` paying B2B orgs covering `SEC-OPS-04` (`+91.0` to **`+256.0 PM`**) |

## 2. Operational Risks & Contingency Circuit Breakers (`P16-RSK-01..05`)

1. **Burn Mismatch (`P16-RSK-01`):** Hiring US-loaded `5.5 FTE` (`RES-04 $113.4k/mo`) or native mobile wrappers (`DOWN-05 +$96.6k/mo` net burn) drains `$500k` in `4–5` months. *Contingency:* Lock Web-First (`CPC-01`) + India-anchored hiring until B2B net contribution breaks even.
2. **Safety/Compliance Premature Exposure (`P16-RSK-02`):** Admitting non-school minors early triggers `24/7` `SEC-OPS-04` (`+$49.1k/mo`) + statutory DPDP/COPPA risk (`DOWN-03 -$82.4k/mo`). *Contingency:* Gate Day-1 strictly to adult `PS01` merchants + verified `LTI 1.3` schools (`SEC-OPS-01..03`).
3. **Cloud Credit & Mobile GPU Trap (`P16-RSK-03`):** Mobile WebGPU failure forcing `10%` cloud L4 fallback (`DOWN-04 +$219k/mo`) bankrupts any `<$2M` Seed upon credit expiry. *Contingency:* Graceful 2D HTML + lightweight Three.js preview degradation cleanly overrides server GPU rescue.
4. **Founder Learning vs Production Velocity (`P16-RSK-04`):** Counting founder study hours (`learning/progress-tracker.md` — still `15/15 NOT STARTED`) against multi-tenant delivery masks `~25–35%` integration/QA rework.
5. **Single-Point Agency Lock-In (`P16-RSK-05`):** Studio builds (`RES-06 $74.1k/mo`) fail post-handover ownership transfer; external vendors belong strictly on modular 3D packs, pentests (`$6.5k`), EAA audits (`$5.5k`), and legal memos (`$14k`).

## 3. Handoff to Phase 17 — Minimum Resources & Evidence Required Before Development Approval

Phase 17 (`MVP and product development`) MUST NOT greenlight commercial build or open public access until all **four minimum pre-development prerequisites** hold simultaneously:

1. **Committed Cash Floor:** At least **`$250k–$326k`** committed capital (via founder reserves + DPIIT `SISFS`/`MeitY` grants +/or modest pre-seed SAFE) to cover audited Stage-0/1 India-lean `RES-02` (`8`-mo build `$229.7k` + `Stage 0` `$20.4k`, up to `$325.8k` for `12` months) **OR** strict limitation to `Stage 0` (`$4.23k/mo` proof only).
2. **Step-0 Technical Gate Clearance (`~$1,500` lab + `<$500` CI canary):** Real `4GB` Android thermal/FPS + Safari `WKWebView` survival (`EXP_G01/G13/X11`) plus `Go` vs `Rust` CI benchmark parity resolving Phase 15's undecided components (`ADR-01/02`).
3. **Pre-Pilot Compliance & Security Spend Cleared (`$26k` non-negotiable external audits):** Written India/US/EU counsel memos (`$14k` covering `§194-O`/RBI/DPDP/COPPA/DSA), external manual OWASP pentest (`$6.5k`), and manual NVDA/VoiceOver EU EAA audit (`$5.5k`).
4. **Anchored Demand Gate (`Phase 04 D6–D8`):** Validated `EXP_E01` `<30`-minute merchant template usability & initial binding `D6` commercial/university pilot letters before scaling past Stage 1 (`A01–A32` remain **`OPEN`**).
