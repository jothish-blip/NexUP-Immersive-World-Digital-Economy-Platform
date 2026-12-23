# Instruments INST-05 & INST-06 — Willingness-to-Pay, Concept Testing & Behavioral Measurement Protocols

> **STATUS: ZERO PRIMARY FIELDWORK EXECUTED. UNEXECUTED VALIDATION DESIGNS. ZERO PAID PILOTS, DEPOSITS, OR CONCEPT ADS LAUNCHED.**

---

## INST-05 — Willingness-to-Pay & Concept Parity Experiments

### 1. Eliminating Hypothetical Pricing Lies (Stated vs. Revealed Commitment)
Standard surveys overstate willingness to pay by `2x–4x` on unfamiliar digital worlds. All pricing validation uses a **two-stage funnel**:
1. **Stage A (Stated Price Sensitivity — Van Westendorp + Gabor-Granger):** Measures expected price ceilings across exact currency & PPP regimes:
   - *India Consumer Club/Customization Tier:* Ladder `₹0 / ₹29 / ₹49 / ₹99 / ₹149 / ₹249 / ₹499` per month.
   - *India SME Storefront SaaS:* Ladder `₹0 / ₹499 / ₹999 / ₹1,499 / ₹2,999 / ₹4,999` per month.
   - *US/UK/EU Private Group Hosting / Creator Pro:* Ladder `\$0 / \$3 / \$7 / \$12 / \$20 / \$35` per month.
   - *US/UK B2B Showroom SaaS:* Ladder `\$0 / \$49 / \$149 / \$299 / \$599` per month.
2. **Stage B (Revealed Commitment — Transparent Refundable Waitlist / LOI):**
   - B2B merchants/institutions receive an explicit, honest pre-launch pilot proposal (clearly marked *conceptual evaluation slot — 100% refundable / no production lock-in*). True conversion `= Signed Paid Pilot LOI or Refundable Slot / Qualified Discovery Calls` (cross-aligned with Phase 17 `VPLAN-01 >=40%` D6 commitment gate before engineering expansion).

### 2. Concept A/B Framing Test (`Virtual City Hub` vs. `Direct Web Link Parity`)
Randomized between-subjects online test (`n >= 400/arm` matching Phase 17 `VPLAN-03` rigor):
- **Arm 1 (Fast 2D Incumbent Control):** Standard high-res e-commerce product page / LMS PDF video lesson / Discord invite card.
- **Arm 2 (Direct 1-Click 3D Utility Link — Zero Avatar Gate):** Opens lightweight browser `<22 MB` interactive 3D inspection / shared voice lab directly via URL.
- **Arm 3 (Full Persistent World Entry — Avatar + Plaza Hub):** User creates avatar -> spawns in public plaza -> navigates to store/classroom booth.
- **Primary Falsification Metrics:**
  - Task completion rate (`%`), **Seconds to target utility**, User-reported cognitive annoyance (`NASA-TLX` short), and **Next-session opt-in click rate** (`behavioral click without prompting`).
  - **Stopping Rule:** If Arm 3 takes `>2x` longer OR loses `>40%` of users before target interaction vs Arm 2 (`direct URL`), continuous forced lobby entry MUST NOT block utility pathways.

---

## INST-06 (Standardized Reference inside wtp-and-concept-tests.md §2) — Prototype Performance & Behavioral Retention Telemetry Schema (Future Phase 17 Ready)

When a safe local prototype is tested with **explicitly consenting adult test participants**, collect purely anonymous session events (zero unauthorized PII tracking):
- `t_first_byte_ms`, `t_interactive_ms`, `bundle_transfer_mb` (testing whether mobile users abandon past `22 MB` / `>8s` cellular load).
- `fps_p50`, `fps_p95`, `thermal_throttle_flag` on actual `4GB` budget Android and `iOS Safari/WKWebView` test units (Phase 15/17 Step-0 blocked checks).
- `pct_abort_before_avatar`, `pct_complete_first_task`, `pct_invite_peer_unprompted`, `day_7_organic_return`, `day_30_organic_return`, and `day_90_unsubsidized_renewal` (for B2B merchants/educators).
- **Success Threshold Calibration:** Behavioral demand is ONLY considered empirically moving from `D0` to `D6–D7` if uncoached adult cohorts return organically past Day 30 and B2B pilots achieve measurable conversion/return payback net of 3D creation cost.
