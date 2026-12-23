# 03 · Conditional MVP Blueprint, Milestones (`MS-0..4`), Local vs Gated Scope & Functional/NFR/Safety Specs

## 1. End-to-End Service Blueprint & Vertical Journeys (`BP-01..BP-06`)

Every shortlisted `CAND-05` experience flows through direct shareable web links (`zero mandatory city walk`), deterministic `NexEngine` templates, `NexHousing` `Layer 1–4` isolation, and fail-closed `NexNodes` accounting ([`mvp_journey_and_service_blueprint.csv`](data/mvp_journey_and_service_blueprint.csv)):

```mermaid
flowchart LR
    U["Direct Web URL (Product/AEC/LMS Link)"] --> DOM["BP-01 Semantic 2D HTML Shell + WCAG Focus (<2.5s)"]
    DOM --> P["BP-02 Alias Persona (<5m JWT) or LTI 1.3 SSO (<18 Locked)"]
    P --> R["BP-04 Shared AOI Space (WebRTC UDP p99/max) + Mute/Captions"]
    P --> ALT["2D Parity Inspection & Instant FB12 Exit (0 Coercion)"]
    R --> OUT["BP-05 Outcome: Merchant Own Acquirer (PS01) OR LTI Grade / CAD Revision"]
    OUT --> LED["Postgres Double-Entry Audit (`Debits==Credits`) + Canonical GET Check"]
    R --> MOD["BP-06 1-Tap Mute / Report / KMS Crypto-Shredding (L3 Preserved)"]
```

- **Three Concrete Onboarding-to-Outcome Journeys Over One Engine:**
  1. **Rigid Fit & Group Co-Buying (`AP13/14`):** Buyer clicks merchant product URL (`BP-01`) -> enters scaled 3D room (`N<=4` private household link, `0` login gate until checkout/alias) -> swaps finishes or reverts to 2D DOM specs (`BP-04`) -> completes payment directly on merchant's `PS01` Stripe/Razorpay checkout w/ `600ms` ERP fallback (`BP-05`) -> receives clean order receipt (`L4`) & exits via `1`-tap `FB12`.
  2. **University / EHS Procedural Lab (`AP05`):** Student clicks course assignment inside Canvas/Moodle -> authenticates silently via `LTI 1.3 SSO` (`BP-02`, `<18` non-tracking `0` cookie flag locked) -> runs instructor-configured substation/safety step sequence w/ text captions -> submits attempt score cleanly via signed LTI outbox (`BP-05`).
  3. **AEC Layout & Equipment Sign-Off (`AP01/02`):** Engineer uploads simplified IFC/glTF assembly (`BP-03` `<30 min`) -> invites contractor/client via alias booth (`BP-02`) -> verifies hatch clearances (`<=22 MB` wire bundle) & signs SHA-256 timestamped revision log (`BP-05`) w/ full `glTF + JSON` self-service export (`REQ-MVP-15`).

## 2. Functional, NFR, Security, Instrumentation & Rollback Specs (`REQ-MVP-01..15`)

Full machine-readable specifications reside inside [`mvp_functional_and_nfr_specs.csv`](data/mvp_functional_and_nfr_specs.csv):

| Requirement Class | Core Target & Ownership | Mandatory Release Gate / Constraint |
|---|---|---|
| **Functional Entry & Authoring** (`REQ-MVP-01..02`) | Instant URL entry (`PL10`); `<30`-min JSON+glTF declarative template wizard (`NexWorld + NexEngine`) | Semantic 2D parity preserved; arbitrary user scripts (`Wasmtime`) deferred out of MVP V1 |
| **Housing & Real-World Billing** (`REQ-MVP-03..04`) | `Layer 1–4` RLS tenant boundaries; `PS01` own-acquirer webhooks (`Stripe/Razorpay`) + `LTI 1.3` (`NexHousing + NexNodes`) | `$0` NexUP escrow custody; creator removal preserves tenant SKUs & customer receipts |
| **Spatial Interaction & Privacy** (`REQ-MVP-05..06`) | `WebRTC DataChannel` AOI delta (`-99.55%` crowd bytes) + optional VAD spatial voice; isolated work/shop aliases & `1`-tap `FB12` exit | Hard voice duration cap on free tiers (`HS01`); zero dark streaks (`SA06`); zero ads |
| **Mobile Performance & Infra** (`REQ-MVP-07..09`) | `<=22 MB` progressive KTX2+Meshopt wire load (`provisional`), `<=25 ms` room tick (`p99/max` alerting!), `<2,000 ms` cold wake (`R2` + single-flight) | Must pass real `4GB` Android thermal lab (`EXP_G01`) prior to commercial pilot |
| **Accessibility (`EU EAA June 2025`)** (`REQ-MVP-10`) | All pricing, cart, hazard prompts, reports & exit links inside semantic DOM (`WCAG 2.2 AA`) outside `<canvas>` | Manual `NVDA` + `VoiceOver` external audit sign-off (`STEST-10` / `$5.5k`) required |
| **Security & DR Integrity** (`REQ-MVP-11..12`) | `<=5m` persona JWTs, `<5,000 ms` `revocation_epoch` cutoff, pre-traffic `revocation_wal` PITR replay, DNS-pinned egress, `Debits==Credits`, `KMS` erasure | OWASP manual pentest (`$6.5k`) + `STEST-01..07/14` CI checks mandatory pre-beta |
| **Telemetry, Rollback & Safe Export** (`REQ-MVP-13..15`) | OTel/Prom `p99/max` + SRM alerts; `<60s` SHA-256 blue/green manifest rollback + `600ms` ERP circuit break; `glTF 2.0 + JSON/CSV` exit export | Zero child PII in ClickHouse; expired `L2` operator never erases `L3` tenant SKUs or `L4` receipts |

## 3. Milestone Work Breakdown, Test Environments & Local vs Gated Approval Boundaries ([`mvp_milestones_and_approval_gates.csv`](data/mvp_milestones_and_approval_gates.csv))

| Milestone (`Stage`) | Mapped `WBS` / `ADR` | Test Environment | What Can Be Prototyped Locally (`NO Prod Build`) | Separate Approvals, Legal, Research & Budget Gates Required |
|---|---|---|---|---|
| **`MS-0-STEP0-PROBES`** (`Mo 1–4` · `RES-01`) | `WBS-08/10/11/15`; `ADR-01/02` | Local Docker + Linux CI + `$1.5k` 4-device bench | **YES:** glTF/KTX2 compression tests, Go vs Rust sim port, local 2D/3D mockup | Founder authorization + ethics consent for `33–47` `VPLAN-01` interviews + device bench budget |
| **`MS-1-CORE-FOUNDATION`** (`Mo 5–8` · `RES-02`) | `WBS-03..05/07/09/19`; `ADR-04/06` | Single-region OCI Mumbai + R2 + Stripe/Razorpay sandboxes | **YES:** Layer 1–4 RLS schema, `Debits==Credits` ledger, local LTI 1.3 sandbox | Founder release of `$229.7k` Stage-1 capital + Wave 1 hiring + written legal memos (`$14k`) |
| **`MS-2-DECL-ENGINE-UI`** (`Mo 9–11` · `RES-02`) | `WBS-01/02/06/10..12/17`; `ADR-01/03/05` | OCI staging + `4G` physical Android/`WKWebView` + NVDA | **YES:** `<30m` JSON+glTF wizard, AOI grid sync, DOM checkout parity | Consented human usability testing (`VPLAN-02` `n=5–8/20` + `n=15` a11y/Android) + SFU canary spend |
| **`MS-3-STATUTORY-GATES`** (`Mo 12` Hard Gate) | `WBS-13/14/16..18`; `STEST` + `LGATE` | Synthetic PITR chaos mirror (`revocation_wal` pre-traffic) | **PARTIAL:** Automated `STEST-01..07/13/14` CI, `p99/max` + SRM checks locally | Independent OWASP pentest (`$6.5k`), Manual NVDA/VoiceOver EAA audit (`$5.5k`), Signed Counsel Memos |
| **`MS-4-CLOSED-PILOT`** (`Mo 13–20` · `RES-03`) | `WBS-18/20`; `VPLAN-03/04` | Metered beta (`25->120` `PS01` orgs + `2->8` LTI tenants) | **NO:** Real commercial `D7->D8` renewals, return drop & LTI passback require live orgs | Founder launch sign-off + Seed/grant bridge (`$289.5k` gap) + 30-day transparent contracts |
