# Evidence-Based Opportunity Prioritization (105 Cases)

[20-Dimension Assessment](../28-datasets/application-demand-assessment.csv) · [Opportunity Prioritization](../28-datasets/opportunity-prioritization.csv) · [Sensitivity Analysis (5 Profiles)](../28-datasets/prioritization-sensitivity.csv) · [5-Axis D0–D8 Maturity](../28-datasets/demand-evidence-maturity.csv)

> **Non-MVP & Non-Pricing Rule:** This ranking surfaces promising candidates for **primary customer discovery and controlled testing only**. **No final MVP has been selected and no final price is set.** Missing evidence (`U`) is never treated as zero demand.

---

## 1. Scoring Formula & Independent Sub-Indexes (20 Dimensions)

Every one of the **105 cases** (`95` Phase 02 + `10` new Phase 04 discoveries `DAX096–DAX105`) is evaluated across 20 ordinal dimensions (`1/2/3/U`) producing independent sub-indexes (`1.00–3.00`):
- **Customer Attractiveness:** mean of `[d1_prob_exist, d2_prob_sev, d3_prob_freq, d8_alt_dissat, d9_imm_val, d13_repeat_use, d15_dev_access]`
- **Business Attractiveness:** mean of `[d4_spend, d5_buyer_id, d6_buyer_auth, d7_wtp, (4-d16_impl_burden), (4-d19_maint_cost)]`
- **Worker Attractiveness:** mean of `[d18_worker_opp, (4-d14_switch), d15_dev_access]`
- **Creator Attractiveness:** mean of `[(4-d17_creator_effort), d9_imm_val, d12_eco_val]`
- **Company Commercial Potential:** `0.35*d4 + 0.35*d7 + 0.15*d13 + 0.15*(4-d16)`
- **Social Usefulness:** `0.40*d1 + 0.30*d10 + 0.30*d15`
- **Adoption Risk:** mean of `[d14, (4-d15), d16, d19]`
- **Baseline Composite:** `0.25*Cust + 0.30*Biz + 0.15*Comm + 0.15*Soc + 0.15*(4 - Risk)`

---

## 2. Preliminary Category Distribution (`105` Cases Across `A–G`)

| Category | Meaning | Count | Representative Examples |
|---|---|---:|---|
| **A** | Strong existing problem & spending evidence | **28** | `DAX096` Eyewear/watch WebAR (2.85), `DAX100` 3D stadium seat widget (2.67), `DAX099` AI 3D prototyping (2.66), `DAX103` Furniture room AR (2.63), `DAX007/012/014/030/066` Custom fabrication & `DAX015/021–027` Architecture/CAD clash sign-offs |
| **B** | Meaningful problem, conditional 3D benefit | **33** | `DAX098` Hazardous substation VR (`AP05`, Ofgem precedent), `DAX101` Cadaver-free anatomy (`AP05`), `DAX097` Virtual multi-monitor workspace, `AP03` Venue access, `AP04` Support triage, `AP10` Civic planning |
| **C** | Promising, needs primary validation | **18** | `DAX102` Private belonging clubrooms (`AP08`), `AP09` Publishing, `AP12` Live concerts, `AP15` Job previews, `AP17` Museums |
| **D** | Predominantly novelty-driven | **2** | `DAX043`, `DAX065` Social display/group shopping placement (`AP14`) |
| **E** | Existing alternatives appear sufficient | **18** | Clinical touch (`AP06`), bureaucratic forms (`AP07`), general advisory (`AP11`), dock shift ops (`AP16`), hair styling (`DAX085`) |
| **F** | Significant adoption/physics/affordability barrier | **2** | `DAX013` Soft apparel garment hem/drape (`F16–F18`), `DAX105` Rural India budget-phone vocational training |
| **G** | Insufficient evidence (`U` inputs) | **4** | `DAX004`, `DAX006`, `DAX009`, `DAX088` |

---

## 3. Sensitivity Analysis & Rank Instability (`5` Weight Profiles)

Evaluating **5 distinct weightings** (Baseline Equal, Commercial/WTP-Heavy, India/Accessibility-Heavy, Ecosystem/Persistence-Heavy, Low-Risk/Evidence-Heavy) reveals **material rank instability**:
- **71 / 105 cases (`67.6%`) shift >=25 rank positions** across weighting models (`High sensitivity`), **26 / 105** shift 10–24 places (`Moderate`), and only **8 / 105** remain `Stable`!
- **Why this matters:** Depending on whether NexUP prioritizes immediate B2B/WebAR cashflow (`DAX096`, `DAX100`, `DAX099`) versus India budget-device social inclusion (`DAX105`) versus ecosystem persistence (`AP08/AP09`), the middle tiers invert dramatically. Secondary ordinal scoring **cannot substitute for authorized primary interviews and controlled experiments**.
- **NexUP-Specific Maturity Guardrail (`demand-evidence-maturity.csv`):** Even the strongest Category `A` applications achieve at most `D4–D5` on *comparable external evidence* — **all 17 families, all 4 internal systems, and the integrated world remain strictly `D0` on NexUP-specific evidence**.
