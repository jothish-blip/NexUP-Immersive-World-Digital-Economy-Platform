# 05 · Conditional Decision Records (`ADR-01..06`), Reversal Triggers, Release Gates & Handoffs

```mermaid
flowchart TD
    G0["Phase 17 Step-0 Gates (Zero Prod Launch Prior)"] --> G1["Hardware Lab: 4GB Android / iOS WKWebView / TV"]
    G0 --> G2["CI Runner: Port bench_lang_sim to Go & Rust + tc/netem + Wasmtime cgroups"]
    G0 --> G3["Legal & A11y: IN/US/EU Counsel Memos (LGATE-01..04) & Manual NVDA/VoiceOver"]
    G1 -->|"Babylon vs Three Resolved"| ADR1["Lock MVP Web Renderer (ADR-01)"]
    G2 -->|"Go vs Rust/C++ Resolved"| ADR2["Lock Stateful Worker Binary (ADR-02)"]
    G3 -->|"Pass Fail-Closed Checks"| MVP["Closed B2B PS01 + University LTI Pilot (Never Open Minor Plazas Day-1)"]
```

## 1. Conditional Architecture Decision Records & Retained Undecided Items

Phase 15 makes **conditional baseline choices** only where multi-run local evidence or verified tariff/license mechanics justify them, while keeping **four strategic decisions explicitly UNDECIDED** until blocked physical hardware, missing compilers, or legal opinions resolve ([`decision_records_and_handoffs.csv`](data/decision_records_and_handoffs.csv)):

| ADR ID | Domain | Conditional Baseline | Explicitly Retained **UNDECIDED** Decision | Explicit Reversal Trigger |
|---|---|---|---|---|
| **ADR-01** | Client Rendering | Babylon.js (`Apache-2.0`) web shell + Three.js light option | **`Babylon.js` vs `Three.js` for `<$145` `4GB` Android** | Switch to Three.js + 2D HTML storefront-first if Babylon WASM/Havok pushes bounce `>25%` or RAM `>220 MB` (`EXP_G01/G13`) |
| **ADR-02** | Backend Runtimes | TypeScript/Node APIs + AOT Hot World Worker | **`Go` vs `Rust/C++20` for shared simulation workers** | Pick Go if CI benchmark meets `<3 ms` p95 & `<25 MB`/worker; drop hot loop to Rust/C++ ONLY on GC stalls `>15 ms` or `>50k CCU` |
| **ADR-03** | Creator Authoring | No-code declarative templates (`80%`) + Wasmtime (`Apache-2.0`) | Defer arbitrary creator scripting past MVP V1 cleanly | Permit custom code ONLY inside Wasmtime + Linux `cgroups` (never raw V8 workers due to `Buffer.alloc` bypass) |
| **ADR-04** | DB, Storage & CDN | Single-Region PostgreSQL (Outbox + Double-Entry + WAL) + ClickHouse + Valkey + Cloudflare R2 (`$0` egress) | Managed RDS vs self-managed Postgres ops split early | Move to CockroachDB multi-region ONLY once paid enterprise SLA justifies `+30–80 ms` Raft write latency |
| **ADR-05** | Voice & Hosting | WebRTC UDP + HTTPS/WS; Single-region Compose (`OCI Mumbai`) -> K8s+Agones (`>10k DAU`) | **`Cloudflare Realtime SFU` vs `Self-Hosted LiveKit` on OCI** | Migrate CF SFU -> Self-Hosted LiveKit when monthly voice spend crosses `>$3,000/mo`; cap free-room audio unconditionally |
| **ADR-06** | Payments, Auth & Safety | Merchant-Direct (`PS01` own acquirer) + OIDC/LTI 1.3 + OTel/Prom (`p99/max`) + WAF + KMS Shredding | **Connect/Route Split (`PS03`) & Open Consumer Minor Plazas** | Halt escrow/Route OR `<18` consumer entry if India `§194-O`/RBI PA/DPDP Rule 10/COPPA memos flag custody or compliance block |

## 2. Release-Blocking Tests vs Later-Stage Optimizations

- **Mandatory Release-Blocking Pre-Pilot Gates (`Phase 17 Step-0`):**
  1. **Physical 4-Device Thermal/Memory Gate (`BLK-HW-ANDROID-IOS-TV` -> `EXP_G01/G02/G11/X11`):** Verify `<22 MB` wire boot, `>=30 FPS` / `<220 MB` tab RAM on real `4GB` Android, Safari `WKWebView` survival, and zero Apple `3.1.1/4.7` rejection.
  2. **Manual Assistive EAA Audit (`STEST-10` / `LGATE-05`):** Live NVDA/VoiceOver walkthrough verifying DOM focus escape from `<canvas>` and EU EAA June 2025 compliance.
  3. **In-Container Security & DR Chaos (`STEST-01..07`, `STEST-13..14`):** Run Wasmtime `cgroups` OOM cap, `revocation_wal` PITR restore check, webhook HMAC + `Debits==Credits`, DNS-pinned SSRF, and external pentest.
  4. **Jurisdictional Legal Counsel Memos (`LGATE-01..04`):** Written India (`§194-O`/PA/DPDP Rule 10), US (`COPPA/BIPA`), and EU (`DSA/GDPR/EAA`) reviews prior to collecting paid marketplace commissions or admitting non-school minors.
- **Later-Stage Scaling Tests (`Deferred Past Initial Closed B2B/LTI MVP`):** Multi-AZ CockroachDB Jepsen split (`EXP_B07`), Kubernetes/Agones autoscaling (`>50` VMs), Unreal Engine 5 / Pixel Streaming enterprise CAD option, and self-hosted global multi-PoP LiveKit TURN clustering (`>$3k/mo` voice threshold).

## 3. Formal Handoffs to Phases 16 and 17

### To Phase 16 — Engineering Team, Staffing & Funding (`research/16-engineering-team-funding/`)

> [!NOTE]
> **Phase 16 Pre-Execution Audit Qualification (`P16-AUD-01`, `P16-AUD-02`):** Provisional dollar placeholders noted below (`~$14k–$24k/mo`, `~$250k–$450k/yr` savings, `$25k–$60k` legal/pentest) reflect un-sourced Phase 15 preliminary scoping ONLY and are superseded cleanly by sourced payroll, contractor, compliance, and Phase 06 (`S01–S13`) vs Phase 14 (`SEC-OPS-01..04`) cash-flow reconciliation inside Phase 16. Note specifically that Phase 06 `S02` (`$28k` R&D) and `S03` (`$44k` R&D) cannot fund a `5–7` person global squad alongside continuous `24/7` `SEC-OPS-03/04` safety desks without India-lean payroll or external seed runway.

- **Initial Lean Core Team Range (Provisional Scope For Phase 16 Validation):** `5–7` engineers max for closed beta (`2–3` TypeScript WebGL/Frontend + API devs sharing `Babylon/Node` stack; `1–2` Go/Systems + Postgres/WebRTC devs; `1` Technical Artist / `glTF/KTX2` template pipeline; fractional SRE/AppSec), **structurally avoiding** parallel multi-OS native iOS/Android/Unity/C++ duplication (`multi-OS QA cost multiplier P12 CPC-01..07`) and deferring K8s/CockroachDB SRE staffing (`$92k–$108k/mo` at `1M` scale).
- **Software Licenses (`$0` Engine/DB Core):** All selected/candidate core tools (`Babylon.js`, `Three.js`, `Godot 4`, `Go`, `Rust`, `PostgreSQL`, `Valkey`, `ClickHouse`, `LiveKit`, `Wasmtime`, `NATS`, `Keycloak`, `Prometheus/OTel`) use `MIT`, `Apache-2.0`, `BSD-3`, or `PostgreSQL` licenses with **`$0` per-seat runtime fees or revenue royalties**.
- **Explicit Pre-Pilot Procurement & Compliance Checklist (`Audited To Phase 16`):** Price real sourced quotes for `4` physical test devices, Stage-1 cloud pilot canary (`OCI Mumbai` / `Cloudflare R2 + SFU`), external pentest + India/US/EU legal counsel memos (`LGATE-01..05`), plus continuous `24/7` `730h/mo` Trust & Safety L1/L2 coverage (`SEC-OPS-03/04`: `$17.1k–$49.1k/mo`, pushing `S04` `+$11.83k` FCF down to `-$4.69k/mo` unless higher ARPU density holds).
- **Primary TCO Confidence Ranges (`SWL-1M` Hypothetical):** Direct infra ranges **`$19,659/mo` (`ARCH-08`) to `$68,622/mo` (`ARCH-02`)** vs **`$2,392,810/mo` (`ARCH-06` 100% cloud GPU)** — subject to `[65%–85%]` Zipf edge-cache variance (`+$0` on R2 vs `+$4.5k–$7.7k` S3 penalty) and `2–5x` voice spike exposure without room-level quotas.

### To Phase 17 — MVP & Product Development (`research/17-mvp-product-development/`)

- **Day-1 Feasibility Scope Boundary:** Browser-first web links (`<=22 MB` target, zero mandatory app download) limited strictly to **adult B2B Merchant-Direct (`PS01` own acquirer)** storefronts/showrooms + **university/institutional LTI 1.3 (`PS07` SSO)** classrooms/labs, with **declarative templates only** (zero untrusted creator scripts) and **no custody wallets or unverified `<18` open social plazas**.
- **Unresolved Technical & Human Validation Queue:** All `4` physical/WAN/CI/human blocker classes (`BLK-COMP-GO-RUST`, `BLK-HW-ANDROID-IOS-TV`, `BLK-NET-WAN-CLOUD-GPU`, `BLK-HUMAN-A11Y-LEGAL-BIZ`) plus Phase 04 `D6–D8` user/merchant willingness-to-pay validation (`EXP_E01`, `EXP_H02`, `EXP_I09`).
- **Remaining Open Assumptions (`A01–A30` Unchanged OPEN):** Phase 15 verified local single-host technical invariants only; zero end-user demand, commercial margin, or live global network capacity assumption (`A04–A30`) is closed.
