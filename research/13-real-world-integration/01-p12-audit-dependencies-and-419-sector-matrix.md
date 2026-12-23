# 01 · Phase 12 Audit Reconciliation, Dependencies, and 419-ISIC Integration Matrix

**Phase 13 · 23 December 2026 · Reconciles Phase 12 (`ACCEPTED FOR PROGRESSION`, `P12-AUD-01..04`), Phases `05/06/09/10`, `29` Phase 01 `O`-Questions, and ALL `419` Global ISIC Sectors (`sector_integration_matrix.csv`).** Rejects shortlisted cherries, excludes unsuited/regulated classes transparently (`AP06/07` + `34` unmapped ISICs), and binds cross-platform checkout rules directly into external commerce & education rails.

[419-ISIC Integration CSV](data/sector_integration_matrix.csv) · [Phase 12 Audit Register](../12-cross-platform-technology/data/audit_and_correction_register.csv) · [Sources `RW01–RW33`](data/sources.csv)

---

## 1. Phase 12 Pre-Phase-13 Audit Reconciliation (`P12-AUD-01..04`)

Auditing [research/12-cross-platform-technology/](../12-cross-platform-technology/README.md) prior to opening Phase 13 caught and resolved four documented defects (`audit_and_correction_register.csv`), enabling progression:
1. **`P12-AUD-01` (Cost & Fee Separation):** Fixed Phase 12's treatment of Google Play Console's **$25 one-time** setup fee (`XP27`) as an annual recurring fee, aligned `CPC-02` naming with its `15%` Play Billing test, standardized `15.75%` (`35% Android × 45% pack reuse`) Play PAD savings uniformly across `CPC-02/03/05/06` (`$200.9k` TV / `$301.6k` Console), and corrected `CPC-07` (`4.20x` infra / `4.05x` burden).
2. **`P12-AUD-02` (Critical Fixes Governing Phase 13 Payments, Identity & Location):**
   - Added **Apple App Store `3.1.3(d)`**: 1-to-1 live person-to-person consultations/tutoring (`AP05/AP11`) are IAP-exempt alongside physical shipped goods (`3.1.3(e)` `AP13/14`), whereas 1-to-many webinars and digital downloads inside iOS/Android native apps still pay `15%–30%` IAP (`XP01/XP28`).
   - Removed offline checkout click queuing from `STA-05`: offline users can draft SKU carts only (`Checkout CTA disabled offline`), preventing silent stale-price or sold-out overcharges when cellular returns; checkout strictly demands **live online re-pricing/stock lock BEFORE minting a single-use `idempotency_key`**.
   - Flagged `WKWebView` Apple Pay disabling after script injection (`XP29`), hybrid Android `WebView` `upi://` deep-link breaks (`XP12`), and separated OS GPS permissions from billing-address/PSP tax nexus (`FLD04`).
3. **`P12-AUD-03 & P12-AUD-04`:** Upgraded Phase 12 sources (`30` canonical `HTTP 200` URLs), flagged unverified market/RAM `%` estimates as provisional, added `O01` to Report `05`, fixed typos, and recorded `P12-AUD-01..04` persistently.

---

## 2. Reconciling Upstream Dependencies (`Phases 05, 06, 09, 10, 12 -> Phase 13`)

| Source Phase | Core Constraint Inherited Into Phase 13 Real-World Integration |
|---|---|
| **Phase 05 (`payments / flows / risks`)** | `FL01–FL12` & `PM01–PM15`: Merchant owns physical returns & stock; passive plaza waiting fails (`support_bridge.csv`); block pay-to-work job scams (`PM14 / K03`); disclose FX & minimum withdrawal floors upfront (`K05`). |
| **Phase 06 (`S04 / S09 / S11 / S13 / TF10–11`)** | Merchant-Direct own-acquirer (`$0` escrow `S04/S05/S13`) preserves SaaS margins (`+$11.8k–$389.7k/mo` FCF), whereas Platform-MoR custody (`S09`) triggers `18%` refund + `2.5%` clawback losses (`-$187.8k/mo` FCF); Amazon India `0% <₹1k` (`TF11`) proves thin micro-tickets cannot bear percentage tolls. |
| **Phase 09 (`RJ01–10` / `DSP01–17`)** | Five-layer separation guarantees landlord/operator suspensions NEVER destroy tenant merchant books (`RJ05` / `DSP10`); independent `Layer 4` export manifests stay decoupled from lease expiry. |
| **Phase 10 (`SVC13 / SVC16 / EXP_B09 / SLO-06`)** | `SVC13` double-entry append ledger + monotonic `fencing_token` bookings (`DCF01/02`) + `3s` external ERP timeout circuit breaker (`SLO-06`) + mandatory backup revocation replay (`DCF14`). |
| **Phase 12 (`HO-P13-01..02` / `STA-05`)** | System browser web checkout handoff from TV/laptop/phone avoids App Store `3.1.1/4.7` cuts & `WKWebView` Apple Pay traps (`XP29`); offline cart drafts never auto-submit orders. |

---

## 3. Complete `419`-ISIC Integration Taxonomy & Explicit Exclusions (`sector_integration_matrix.csv`)

Reconciling all **`419` ISIC classes (`95` P02 DAX cases / `105` workflows / `23 RI01–23`)** establishes six structural groups without picking arbitrary favorites:
- **Commercial Fit, Retail & Events (`AP03, AP12, AP13, AP14`: `80` classes):** Operated cleanly via **Catalog/Inventory Sync + Online Price Lock + Issuer/Merchant Own-Acquirer Checkout (`PS01`)**, keeping NexUP completely out of physical goods/ticket cash custody (`$0` retail escrow). `AP03/12` must attach dated access verification timestamps (`RI23`).
- **AEC Design, Industrial Twin & Logistics (`AP01, AP02, AP16`: `99` classes):** B2B revision sign-off (`FL10`), encrypted CAD/IFC desktop workflows (`CAD-06`), and Net-30 enterprise invoices (`PS07`). `AP16` stays `95%` `2D` WMS/GIS with rare crane clash overlays.
- **Education, Hiring & Community (`AP05, AP08, AP15, AP17`: `26` classes):** Institutional **1EdTech LTI 1.3 AGS** roster/grade webhooks (`AP05`), GDPR/DPDP §9 `<18` minor consent locks, employer-paid `AP15` anti-task-scam recruiting (`$0` worker deposit), & opt-in association dues (`AP08`). **No 3D lab replaces statutory physical exams (`DAX076/091`).**
- **B2B Creator Briefs & Support Escalation (`AP04, AP09`: `28` classes):** Pre-funded creator milestone escrows **strictly inside licensed PSP accounts (`PS03` Stripe Connect / `PS05` Razorpay Route post-CA audit)** plus salaried CRM L2 triage seats (`AP04`).
- **Regulated & Explicitly Excluded Domains (`AP06, AP07, AP10, AP11` & `34` Unmapped = `186` classes):** `AP06` (`32` clinical/health classes: **2D calendar referral only** to prevent lethal delays `DAX067`); `AP07` (`68` tax/banking/KYC/gambling exclusion classes: **100% 2D HTML**); `AP11` (`8` confidential consults: `2D` E2EE call first; `3.1.3(d)` IAP-exempt 1-to-1); `AP10` (`44` civic hearings: mandatory HTML accessibility equivalence); and `34` unmapped ISIC residuals (`UNMAPPED_DEFAULT_2D`).

---

## 4. Phase 01 Traceability Summary (`29` Open `O`-Questions + `F11/F12/VC17/H10/A10`)

- **`O17 (VC17)` & `O63 (J11)`:** Resolved architecturally via online-locked UUID `idempotency_key` (`API03`), `PENDING_RECONCILE` sweeper (`REC-03`), & `EXP_I01` test (unexecuted).
- **`O60 (J08)`, `O78 (J26)`, `O79 (J27)`, `O81 (J29)`:** Resolved via live ERP catalog timestamping (`API01`), dated `access_survey_timestamp` flags (`FLD06`), `fencing_token` gate admissions (`AP12`), and double-entry reconciliation (`REC-01..06`).
- **`O64 (J12)`, `O65 (J13)`, `O114 (SD08)`, `O120 (SD14)`, `O121 (SD15)`:** Resolved cleanly across `PS01..08` & `FAIL07–13` (`PS01` places buyer refunds & return freight explicitly on merchant acquirer; `PS03/04` creates platform clawback exposure unless reserves exist; `settled` requires PSP API confirmation + statutory ship/withdrawal clocks).
- **`O88–O106 (RI01–RI19)` + `RI20–RI23`, `F11`, `F12`, `I05`, `I10`, `P10`, `H10`, `A10`:** Every single `RI01..23` flow maps into `API01–08` & `sector_integration_matrix.csv`; **`A10` and `H10` remain `OPEN`** pending live sandbox (`EXP_I01–08`) and merchant pilot (`EXP_I09`) evidence!