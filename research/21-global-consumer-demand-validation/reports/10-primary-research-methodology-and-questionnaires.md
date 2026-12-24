# Report 10 — Primary Research Methodology and Ready-to-Use Questionnaires (Corrected v2)

> **MANDATORY EXECUTION STATUS: ZERO PRIMARY FIELDWORK EXECUTED.**
> Zero interviews, surveys, concept tests, ads, or prototype trials have been initiated or conducted. Do NOT start external outreach without explicit founder authorization and age/consent clearance. Every NexUP-specific customer metric remains **UNKNOWN (`D0`)**.

---

## 1. Hardened Five-Pathway Research Architecture

All primary instruments under [`methodology/`](../methodology/) have been audited to guarantee unbiased, non-leading neutral measurement across **five distinct participant pathways** (`PW-GAMER`, `PW-NONGAMER`, `PW-MERCH`, `PW-INST`, `PW-CREATOR`):

1. **[demand-research-framework.md](../methodology/demand-research-framework.md)** — Stratifies `n = 400` quantitative surveys per arm (`±4.9%` at `95% CI`) across India Tier-1/2, US/UK, and selective EU/SEA/LATAM strata; enforces `>=50%` non-gamer balance; excludes `<18` unconsented minors (`DPDP §9`, `COPPA 2025`, `Ofcom`); cleanly separates stated interest (`D1`) from behavioral action / refundable pilot deposit (`D6–D8`).
2. **[consumer-interviews.md](../methodology/consumer-interviews.md) (`INST-01`)** — Neutral past-7-day "Mom Test" qualitative guide auditing real switching friction, shopping returns `>\$50`, friend-group lock-in, safety vetoes, and unprompted open-range pricing responses (`no NexUP pitch in first 25 minutes`).
3. **[structured-surveys-gamer-vs-non-gamer.md](../methodology/structured-surveys-gamer-vs-non-gamer.md) (`INST-02A / INST-02B`)** — Separate survey tracks for **Gamers (`PW-GAMER`: combat/objective removal test + Discord squad migration)** vs. **Non-Gamers (`PW-NONGAMER`: randomized `(A/B/C)` forced choices between Fast 2D, Direct 1-Click 3D Link, and Shared Avatar World)** with balanced symmetrical Likert scales (eliminated prior negative-anchored wording).
4. **[merchant-educator-creator-interviews.md](../methodology/merchant-educator-creator-interviews.md) (`INST-03`, `INST-04A`, `INST-04B`)** — Dedicated commercial/institutional buyer discovery across **Merchants (`PW-MERCH`: return/RTO unit loss, direct embed vs mall)**, **Universities/Vocational Institutions (`PW-INST`: LTI SSO, `<30 min` teacher prep, free `PhET` ceiling)**, and **Creators / Service Pros / Event Organizers (`PW-CREATOR`: actual take-home net of fees/refunds, `glTF/USD` portability, unpaid liquidity limits)**.
5. **[wtp-and-concept-tests.md](../methodology/wtp-and-concept-tests.md) (`INST-05` + `INST-06` Standardized inside `wtp-and-concept-tests.md §2`)** — Van Westendorp + Gabor-Granger PPP pricing ladders (`₹29–₹4,999` vs `$3–$599`), transparent refundable pre-launch waitlist pilot tests (`VPLAN-01 >=40%`), randomized `3`-arm `2D vs Direct 3D vs World Plaza` parity protocol (`VPLAN-03`), and `INST-06` (`4GB` Android behavioral telemetry schema inside `wtp-and-concept-tests.md §2`).

> **Phase 21 Consolidated Traceability:** See [Report 15 — Master Question (`Q01–Q15`) and Audit (`A01–A15`) Register](./15-master-question-and-audit-register.md) (`§4`) for the exact 1-to-1 mapping across `PW-*` Research Pathways, `COM-01..06` Commercial Lanes, and `SEG-01..05` Sizing Segments.


---

## 2. Complete Design Across the Four Consumer-Demand Validation Studies (`Section 11 Integration`)

Reusing all hardened instruments `INST-01..06` cleanly and adding dedicated quantitative survey modules (`S-M`, `S-U`, `S-C` inside [`merchant-educator-creator-interviews.md`](../methodology/merchant-educator-creator-interviews.md)), all **`4` end-to-end validation studies** carry full execution parity across all `10` required methodology dimensions (`ZERO PRIMARY FIELDWORK EXECUTED`):

### Study 1 — Consumer Demand & Recurring Usage (`PW-GAMER` & `PW-NONGAMER`)
1. **Objectives:** Test whether everyday users replace `2D` workflows (`UTAUT2`), isolate `2D` vs `Embedded 3D` vs `World Plaza` preference (`VPLAN-03`), and measure uncoached Day-30 organic return without bribes.
2. **Target Participants & Sampling:** Adults `18+` (`never unconsented <18`) stratified `n = 400/arm` (`±4.9% MOE @ 95% CI`) across India Tier-1/2 (`GEO-LMI`) & US/UK (`GEO-HI`), enforcing `>=50%` non-gamer control quota (`demand-research-framework.md`).
3. **Interviews & Surveys:** [`INST-01`](../methodology/consumer-interviews.md) (`35–40 min` past-7-day Mom Test, zero pitch first 25 min) + [`INST-02A/02B`](../methodology/structured-surveys-gamer-vs-non-gamer.md) (combat removal test for gamers; neutral 5-pt Likert + randomized `(A/B/C)` task parity for non-gamers).
4. **Concept Tests, WTP, Telemetry & Retention:** `3`-arm test [`INST-05 §2`](../methodology/wtp-and-concept-tests.md) (`Arm 1 2D` vs `Arm 2 1-Click 3D` vs `Arm 3 Plaza`); Van Westendorp ladders (`₹0–₹499` India vs `\$0–\$35` HI); [`INST-06` in `wtp-and-concept-tests.md §2`](../methodology/wtp-and-concept-tests.md) (`t_interactive_ms`, `4GB` thermal throttle, `pct_abort_before_avatar`); **Day-7/Day-30 organic return** (`>=3.5%–5.5%`).
5. **Success / Failure Gate:** **FAIL** if `Arm 3` plaza drops `>40%` vs `Arm 2` direct link, if `4GB` Android throttles `<15 min`, or `<1%` show paid club intent (`P21-A01/02/03`).

### Study 2 — Merchant & Immersive Shopping Demand (`PW-MERCH` / `COM-03`)
1. **Objectives:** Audit freight/COD RTO losses across furniture, apparel, auto, interiors & hotels; verify buyer conversion uplift & Day-90 merchant SaaS ROI net of SKU creation.
2. **Target Participants & Sampling:** Decision-makers across dimensional retail (`n = 15–20` interviews per sub-vertical + `n = 80+` D2C/mid-market survey across `GEO-HI` & `India`).
3. **Interviews & Surveys:** [`INST-03`](../methodology/merchant-educator-creator-interviews.md) (`Return/RTO & Stripe/UPI checkout audit`) + **`S-M` Survey Module** (`100-point budget across Model A Direct 3D / Model B Mall / Model C Co-Shop`).
4. **Concept Tests, WTP, Telemetry & Retention:** Direct website embed vs virtual mall click-through parity + `PS01` checkout test; Gabor-Granger ladder (`₹499–₹4,999` vs `\$49–\$599/mo`) + transparent refundable pilot slot LOI (`VPLAN-01`); zero-login `>=30s` inspect depth & **Day-90 unsubsidized SaaS renewal (`>=72%`)**.
5. **Success / Failure Gate:** **PASS** if `VPLAN-01 >=40%` pilot LOI clears, zero buyers bounce at `Merchant-Direct` checkout, and modeled conversion/return payback clears within `90` days (`P21-A04/10`).

### Study 3 — University & Institutional STEM Demand (`PW-INST` / `COM-04`)
1. **Objectives:** Identify hazard/cadaver/equipment bottlenecks where `NexEngine/NexWorld` labs beat **`\$0` free `PhET`** baselines; prove IT `LTI` & faculty prep fit (`<30 min`).
2. **Target Participants & Sampling:** Higher-ed STEM deans, anatomy/nursing directors, and vocational/trade heads (`n = 15–20` discovery interviews + `n = 50+` faculty survey; `LTI/IRB` trials ONLY).
3. **Interviews & Surveys:** [`INST-04A`](../methodology/merchant-educator-creator-interviews.md) + **`S-U` Survey Module** (`LMS SSO non-negotiables & PhET displacement ceiling`).
4. **Concept Tests, WTP, Telemetry & Retention:** Curriculum-scaffolded multi-user lab module (`CAMIL`) vs unguided quad; annual per-seat tender ladders (`\$0`, `\$3.30 LMI` -> `\$12–\$30 HI/yr`); Chromebook load (`<22 MB`) + `<30 min` teacher config; **Semester-to-Semester Institutional Renewal (`>=82%`)**.
5. **Success / Failure Gate:** **PASS** if IT security clears `LTI SSO` cleanly and deans verify material savings vs hazardous wet labs/cadavers beyond free `PhET` (`P21-A05`).

### Study 4 — Creator, Community & Ecosystem Demand (`PW-CREATOR` / `COM-02, 05, 06`)
1. **Objectives:** Measure real-world unpaid hours limits, `87.5%` net payout competitiveness vs `SL/Roblox/Upwork/Patreon`, `glTF/USD` portability, and hosted private club group persistence (`COM-02`).
2. **Target Participants & Sampling:** Active `Blender/Roblox/UEFN/SL` builders, freelance CAD pros, `Discord/VRChat Group` hosts & event promoters (`n = 15–20` per sub-track + `n = 80+` survey).
3. **Interviews & Surveys:** [`INST-04B`](../methodology/merchant-educator-creator-interviews.md) (`net take-home & portability`) + **`S-C` Survey Module** (`cold-start unpaid hrs & group fee bounds`).
4. **Concept Tests, WTP, Telemetry & Retention:** `glTF/USD` roundtrip template upload + hosted `Group-Plus` club invite room; payout split ladder (`80% / 87.5% / 90%`) + `\$5–\$10/mo` host pass; `<4 hr` publish time + invite link viral k-factor; **Day-90 Active Group Survival (`>=62%`)** & repeat client escrow orders (`>=64%`).
5. **Success / Failure Gate:** **REVISE / PIVOT** if creators refuse building before B2B buyer traffic arrives (`lock creator supply directly to B2B Stage 1 merchants first`) or if private hosts reject paying above `\$0` free `Discord` (`P21-A06/07`).
