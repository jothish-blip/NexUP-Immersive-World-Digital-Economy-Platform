# 01 · Phase 16 Audit, `419`-ISIC Global Coverage (`AP01–AP17`) & 11 Entry-Slice Candidates

## 1. Bounded Review Verdict & Audit of Phase 15/16 (`P17-AUD-01..05`)

> [!NOTE]
> **Bounded Internal Review Verdict (Phase 16):** `ACCEPTED FOR PROGRESSION` (Internal Research Review, Research Agent, `2026-12-23`), carrying forward `P17-AUD-01..05`, `A01–A32` **`OPEN`**, pending founder study, unexecuted hardware/WAN benchmarks, external legal/pentest/EAA sign-offs, and pending `D6–D8` validation. No founder approval or legal clearance has occurred.

Prior to comparing candidate product slices, Phase 17 audited [Phase 16 staffing, cash-flow, and funding deliverables](../16-engineering-team-funding/README.md) alongside [Phase 15 technology telemetry](../15-technology-selection-experiments/05-conditional-decision-records-reversals-and-handoffs.md), [Phase 02](../02-global-industry-application-discovery/README.md), [Phase 03](../03-competitor-historical-research/34-final-reports/completion.md), and [Phase 04](../04-consumer-business-demand/33-final-reports/phase-04-completion-report.md), recording five fixes inside [`audit_and_phase16_reconciliation.csv`](data/audit_and_phase16_reconciliation.csv):

- **`P17-AUD-01` (Timeline Arithmetic & Stage Shift):** Phase 16 `work_breakdown_and_effort.csv` summed Narrow Web MVP effort to `26.00 – 43.25 PM` across `4.5` active builders (`5.78 – 9.61` ideal months, or `~6.93 – 11.53` months w/ `20%` Brooks coordination overhead), making Phase 16's initial `"5–8 mo"` range optimistic. Fixed inside Phase 16 `RES-02` to **`6–10 mo` (`8-mo` midpoint, `M5–12`)**, and repaired `CF-STAGE-2-PILOT` (`Months 13–20`) and `CF-STAGE-3-GROWTH` (`Months 21–32`) to remove the two-month stage overlap.
- **`P17-AUD-02` (Missing Workstations, Recruiting & India Statutory Retainer):** Added omitted engineer workstation laptops (`$6,300`), initial recruiting (`$1,800`), bringing `RES-02` one-time setup from `$29,500 -> $37,600`, plus ongoing `$400/mo` India CA/GST/payroll statutory retainer (`RES-02 burn: $24,015.61/mo`).
- **`P17-AUD-03` (Stage-1 Build Revenue Credit Removed):** Removed optimistic `$1,800/mo` pre-launch revenue from `CF-STAGE-1-MVP`, fixing Stage-1 construction cash required accurately at **`$226,224.88`** incremental post-Stage-0 (`$229,724.88` standalone; `$20,428` Stage-0 + `$226,225` Stage-1 = `$246,653` before Stage-2 `$289,490` pilot).
- **`P17-AUD-04` (Demand Evidence Hierarchy Preserved Strictly `D0`):** Reaffirmed Phase 04's audit finding: external markets show `D4–D5` comparable traction ONLY on narrow browser-3D/EHS utilities while `71/105` cases (`67.6%`) shift `>=25` ranks under weight changes and **direct NexUP demand (`D6–D8`) remains `D0` (`pending real human validation`)**.
- **`P17-AUD-05` (Phase 15 Measured Capacity vs Hardware/Compiler Blockers):** Reconciles Phase 16's `$850/mo` Compose/`R2`/`$0`-royalty MVP stack with Phase 15's `102` local telemetry runs (`AOI -99.55%` crowd egress, `Zipf 73.2%` PoP hit absorbed via `Cloudflare R2` `$0` origin egress, `SQLite WAL <5s`), while keeping `ADR-01` renderer and `ADR-02` Go/Rust strictly open pending Step-0 physical `4GB` Android and Linux Go/Rust CI runs.

## 2. Complete `419`-ISIC (`AP01–AP17` + Exclusions) Global Taxonomy Coverage

To verify that ZERO Phase 02 industries are silently ignored ([`ap01_ap17_global_coverage.csv`](data/ap01_ap17_global_coverage.csv)), every single `AP01–AP17` family (`385` mapped links) plus the **`OTHER-34-ISIC`** excluded classes (`419` total ISIC classes) receives an explicit Phase 17 disposition:

- **Shortlisted Unified Core (`AP01 [33] + AP02 [52] + AP05 [10] + AP13 [33] + AP14 [21] = 149` ISIC links -> `CAND-05-HYBRID-UNIFIED`):** Layout sign-off, equipment clearance, scaffolded procedural rehearsal (`LTI 1.3`), rigid fit/furniture showrooms, and private group co-buying share ONE declarative `glTF/KTX2` room engine.
- **Explicitly Excluded / Stay-2D or Physical (`AP06 [32] + AP07 [68] + AP11 [8] + AP16 [14] + OTHER-34-ISIC [34] = 156` ISIC classes):** Physical clinical palpation/manual trades (`AP06`), banking/tax/payroll record forms (`AP07`), fiduciary 1:1 E2EE consultations (`AP11` — invoke 3D artifact embed only), real-time logistics shift dispatch (`AP16`), and bulk primary commodities/utilities (`OTHER-34-ISIC`) stay 100% physical or semantic 2D HTML because 3D spatial navigation adds latency, error, or clinical/privacy hazard.
- **Explicitly Deferred Later-Stage (`AP03 [21] + AP04 [14] + AP08 [6] + AP09 [14] + AP10 [44] + AP12 [5] + AP15 [5] + AP17 [5] = 114` ISIC classes):** Sightline widgets (`CAND-04`), escalated tech triage & job previews (`CAND-08`/`CAND-02`), clubrooms (`CAND-06`), creator supply splits (`CAND-07`), civic twins (`CAND-09`), concerts (`CAND-04/10`), and museums stay deferred until Stage 2 B2B/Edu unit margins & safety gates hold.

## 3. Candidate Entry Slices & Deferral Baselines (`CAND-00..10`)

Derived directly from the complete Phase 02–07 taxonomy above, [`candidate_entry_slices.csv`](data/candidate_entry_slices.csv) compares `11` slices including explicit **No-Build Concierge** and monolithic **`Approach D`**:

| ID | Candidate Slice (`AP` Families Mapped) | Demand Evidence Grade | Effort (`PM`) | Explicit Non-Goals / Boundary Exclusions |
|---|---|---|---|---|
| **`CAND-00-NO-BUILD`** | Delayed-Build Wizard-of-Oz Concierge (`All AP01–17`) | Stage-0 Disproof Gate (`D0`) | `0.5–2.0 PM` | Zero auth DB, zero billing webhooks, zero platform engineering (`$4.23k/mo` `RES-01`) |
| **`CAND-01-FIT-RETAIL`** | High-Consideration Rigid Fit & Furniture/Eyewear Showrooms (`AP13/14`) | `D5` Ext (`20–27%` return drop) / `D0` NexUP | `18–28 PM` | NO soft apparel/groceries (`DAX013/043`), NO walkable 3D malls, NO escrow |
| **`CAND-02-SCAFFOLD-LABS`** | University/Technical Procedural Labs (`AP05` LTI 1.3 SSO) | `D5` Ext (`Labster`/`Swansea`/Coban `g=0.38`) | `20–32 PM` | NO unguided open VR classrooms (`Makransky`), NO K-12 consumer lobbies |
| **`CAND-03-AEC-CAD-REVIEW`** | Architectural Layout & Industrial Equipment Sign-Off (`AP01/02/04`) | `D5` Ext (`Birmingham £2M`, `BMW`) | `22–34 PM` | NO Revit/SolidWorks replacement (`TECH13`), NO cloud RTX GPU streaming |
| **`CAND-04-VENUE-SIGHTLINE`** | Venue Seat Views & Accessible Ramp Previews (`AP03/12/17`) | `D5` Ext (`3DDV + Secutix`) | `12–18 PM` | Single-user iframe widget risk (weak multi-system expansion pull) |
| **`CAND-05-HYBRID-UNIFIED`** | **Unified Declarative 3D Spaces Core (`AP01/02/05/13/14` `Option C`)** | `D4–D5` Parts / `D0` Ecosystem (`RES-02`) | **`26.0–43.25 PM`** | **NO `<18` public lobbies, NO arbitrary Wasm scripts Day-1, NO mobile app stores** |
| **`CAND-06-CLUB-SOCIAL`** | Invite-Only Study & Hobby Clubrooms (`AP08`) | `D3–D5` High Churn (`Rec Room`, `0.7% D30`) | `22–34 PM` | NO compulsive chore streaks (`SA06`), NO public minor lobbies (`322%` rev drain) |
| **`CAND-07-CREATOR-MKT`** | 3D Template & Asset Supply Marketplace (`AP09`) | `D5` Skew Risk (`81.6% UEFN <$100/yr`) | `28–44 PM` | Cold-start & `§194-O`/RBI Connect PA counsel blocker pre-buyer scale |
| **`CAND-08-WORKER-SERVICE`** | Verified Remote Tech Triage & Job Preview Hub (`AP04/15` `WX`) | `D3–D4` High Switch Friction (`Upwork`) | `28–42 PM` | Marketplace cold-start + unproven `EXP-07` net hourly worker wages |
| **`CAND-09-CIVIC-TRANSIT`** | Civic Planning & Transit Consultation Twins (`AP10`) | `D4` Public Lag (`12–24 mo` RFP freeze) | `24–38 PM` | Incompatible w/ `RES-02` startup runway unless pulled by B2B AEC (`CAND-03`) |
| **`CAND-10-OPEN-WORLD-D`** | Monolithic Walkable Consumer City + Free Plazas (`Approach D`) | **`D5` Negative (`85%` reject; 2026 exits)** | `90–250+ PM` | Unviable pre-PMF (`SEC-OPS-04/08`, `Workrooms`/`ENGAGE XR`/`Spatial` failures) |
