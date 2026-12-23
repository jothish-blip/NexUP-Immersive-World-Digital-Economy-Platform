# Phase 04 Data Dictionary & 60-View Schema Crosswalk

**Location:** `research/04-consumer-business-demand/28-datasets/`  
**Physical CSV Files:** `55` normalized, non-redundant CSV registers  
**Logical Research Views Covered:** `60 / 60` (per Section 31; consolidated views explicitly mapped below to avoid duplicate files)  
**Access / Generation Date:** `2026-12-22` (batches A–E, H) & `2026-12-23` (Waves 1–3 & consolidated generation)

---

## 1. Global Classification & Provenance Rules

1. **Demand Evidence Hierarchy (`D0–D8`):**
   - `D0` = Founder hypothesis / untested NexUP claim (**all** `nexup_specific_evidence_level` entries remain `D0` in Phase 04 desk research).
   - `D1` = Expressed interest / curiosity.
   - `D2` = Documented problem.
   - `D3` = Existing workaround.
   - `D4` = Existing expenditure (with original currency, period, buyer, scope).
   - `D5` = Comparable immersive adoption.
   - `D6`–`D8` = Direct NexUP behavioural, paid commercial, and repeated renewal validation (**0 entries assigned in Phase 04**).
2. **Competitor Verification Dispositions (10 allowed values):**
   `Confirmed operating within documented scope`, `Operating with limitations`, `Restricted geographic availability`, `Acquired and integrated`, `Rebranded`, `Partially discontinued`, `Retirement announced`, `Confirmed discontinued`, `Historical research project`, `Verification unavailable`.
3. **Ordinal Assessment Values (20 dimensions, Section 28):**
   - `1` = Low / Weak / Difficult (or Low barrier on barrier items `d14, d16, d17, d19` — inverted in attractiveness formulas).
   - `2` = Moderate / Conditional.
   - `3` = High / Strong / Accessible (or High barrier on `d14, d16, d17, d19`).
   - `U` = Unknown / missing evidence (never treated as zero!).
4. **Preliminary Opportunity Categories (`A–G`):**
   `A` (Strong problem & spend), `B` (Meaningful problem, conditional 3D gain), `C` (Promising, needs primary validation), `D` (Novelty-driven), `E` (Existing alternatives sufficient), `F` (Significant adoption/affordability barrier), `G` (Insufficient evidence).
5. **Strict Evidence Separation:** Zero synthetic interview/survey responses exist (`collected_responses = 0`). Conceptual segments are explicitly labeled `Conceptual`.
6. **Foreign Key Lineage:** Preserves exact Phase 01 (`ST01–ST27`, `O08–O69`, `F01–F24`, `H01–H12`), Phase 02 (`DAX001–DAX095`, `AP01–AP17`, `WX01–WX28`, `H1–H10`, `RG01–RG17`, `ISO3`), and Phase 03 (`C1–C189`) identifiers.

---

## 2. Complete 60 Logical Views → 55 Normalized CSV Mapping

| View # | Requested Logical View (Sec. 31) | Physical Authoritative CSV | Primary Key / Scope | Foreign Keys & Consolidation Note |
|---|---|---|---|---|
| 01 | `previous-phase-reconciliation.csv` | [previous-phase-reconciliation.csv](previous-phase-reconciliation.csv) | `reconciliation_id` (`REC-01..25`) | Reconciles all Phase 00–03 artifacts |
| 02 | `competitor-status-reverification.csv` | [competitor-status-reverification.csv](competitor-status-reverification.csv) | `candidate_id` (`C1..C189`, 130 rows) | FK -> Phase 03 `universe.csv` (99 OPEN re-verified + 31 retained) |
| 03 | `customer-segment-register.csv` | [customer-segment-register.csv](customer-segment-register.csv) | `segment_id` (`SEG-A01..F08`, 65 rows) | Covers Groups A–F (`is_conceptual_segment=Conceptual`) |
| 04 | `stakeholder-demand-matrix.csv` | [stakeholder-demand-matrix.csv](stakeholder-demand-matrix.csv) | `stakeholder_id` (`ST01..ST27`) | FK -> Phase 01 `stakeholder-register.csv` |
| 05 | `human-motivation-register.csv` | [human-motivation-register.csv](human-motivation-register.csv) | `motivation_id` (`MOT-01..26`) | Covers all 26 motivations (Sec. 08) |
| 06 | `customer-problem-evidence.csv` | [customer-problem-evidence.csv](customer-problem-evidence.csv) | `problem_id` (`PRB-DAX001..105`) | FK -> Phase 02 `DAX001–095` + `DAX096–105` + `AP01–17` |
| 07 | `existing-behaviour-register.csv` | [existing-behaviour-register.csv](existing-behaviour-register.csv) | `behaviour_id` (`BEH-01..10`) | Links to `SEG-*` and verified benchmarks |
| 08 | `consumer-workflow-register.csv` | *Consolidated into* [existing-behaviour-register.csv](existing-behaviour-register.csv) & [switching-cost-register.csv](switching-cost-register.csv) | `behaviour_id` / `comparison_id` | Consolidated to prevent duplicating step/time columns |
| 09 | `customer-pain-points.csv` | [customer-pain-points.csv](customer-pain-points.csv) | `pain_id` (`PP-01..10`) | FK -> `SEG-*` |
| 10 | `customer-workaround-register.csv` | [customer-workaround-register.csv](customer-workaround-register.csv) | `workaround_id` (`WA-01..10`) | FK -> `PP-*`, `SEG-*` |
| 11 | `adoption-barrier-register.csv` | [adoption-barrier-register.csv](adoption-barrier-register.csv) | `barrier_id` (`BAR-01..10`) | Structural vs temporary classification |
| 12 | `switching-cost-register.csv` | [switching-cost-register.csv](switching-cost-register.csv) | `comparison_id` (`SW-01..11`) | Covers all 11 incumbent categories (Sec. 10) |
| 13 | `consumer-demand-register.csv` | [consumer-demand-register.csv](consumer-demand-register.csv) | `activity_id` (`ACT-01..10`) | Applies Section 10 voluntary-choice test |
| 14 | `business-demand-register.csv` | [business-demand-register.csv](business-demand-register.csv) | `biz_id` (`BIZ-01..15`) | Covers all 15 Section 11 business categories |
| 15 | `enterprise-demand-register.csv` | [enterprise-demand-register.csv](enterprise-demand-register.csv) | `org_type` (3 rows) | Buying committee & pilot purgatory |
| 16 | `institutional-demand-register.csv` | [institutional-demand-register.csv](institutional-demand-register.csv) | `institution_type` (5 rows) | Schools, HEIs, ITIs, Govt, Museums/NGOs |
| 17 | `procurement-evidence-register.csv` | [procurement-evidence-register.csv](procurement-evidence-register.csv) | `procurement_id` (`PROC-01..10`) | Real tenders/contracts (GBP/EUR/KRW/INR) |
| 18 | `employer-demand-register.csv` | [employer-demand-register.csv](employer-demand-register.csv) | `employer_cat_id` (`EMP-01..07`) | Independent of worker supply |
| 19 | `worker-demand-register.csv` | [worker-demand-register.csv](worker-demand-register.csv) | `worker_path_id` (`WX01..WX28`) | FK -> Phase 02 `employment-economics-register.csv` |
| 20 | `creator-demand-register.csv` | [creator-demand-register.csv](creator-demand-register.csv) | `ecosystem` (8 rows) | Creator payouts, splits, churn triggers |
| 21 | `developer-demand-register.csv` | [developer-demand-register.csv](developer-demand-register.csv) | `engine_or_stack` (6 rows) | Engine pricing, adoption, trust |
| 22 | `social-demand-register.csv` | [social-demand-register.csv](social-demand-register.csv) | `social_id` (`SOC-01..14`) | All 14 Section 15 social contexts |
| 23 | `immersive-commerce-demand.csv` | [immersive-commerce-demand.csv](immersive-commerce-demand.csv) | `commerce_cat_id` (`COM-01..12`) | 12 product verticals (Sec. 16) |
| 24 | `education-training-demand.csv` | [education-training-demand.csv](education-training-demand.csv) | `edu_id` (`EDU-01..13`) | 13 education/training contexts (Sec. 17) |
| 25 | `digital-property-demand.csv` | [digital-property-demand.csv](digital-property-demand.csv) | `prop_id` (`PROP-01..11`) | 11 property spaces vs speculative comparator (Sec. 18) |
| 26 | `physical-integration-demand.csv` | [physical-integration-demand.csv](physical-integration-demand.csv) | `int_id` (`PHY-01..14`) | All 14 physical integrations (Sec. 19) |
| 27 | `existing-expenditure-register.csv` | [existing-expenditure-register.csv](existing-expenditure-register.csv) | `exp_id` (`EXPND-01..14`) | Original currency, period, buyer, geo |
| 28 | `comparable-purchase-evidence.csv` | [comparable-purchase-evidence.csv](comparable-purchase-evidence.csv) | `comp_purchase_id` (`CPE-01..14`) | Audited filings/tenders (NEVER claimed as NexUP demand) |
| 29 | `willingness-to-pay-register.csv` | [willingness-to-pay-register.csv](willingness-to-pay-register.csv) | `wtp_id` (`WTP-01..10`) | NexUP WTP explicitly `UNKNOWN (D0)` |
| 30 | `pricing-model-evidence.csv` | [pricing-model-evidence.csv](pricing-model-evidence.csv) | `model_id` (`PM-01..13`) | All 13 monetization models (Sec. 20) |
| 31 | `retention-evidence-register.csv` | [retention-evidence-register.csv](retention-evidence-register.csv) | `retention_id` (`RET-01..11`) | Benchmarks across gaming/SVOD/SaaS/MOOC/ecom/XR |
| 32 | `repeat-usage-register.csv` | *Consolidated into* [retention-evidence-register.csv](retention-evidence-register.csv) (`appropriate_nexup_activity_metric`) & [consumer-demand-register.csv](consumer-demand-register.csv) (`repeat_trigger`) | `retention_id` / `activity_id` | Consolidated to avoid duplicating benchmark rows |
| 33 | `abandonment-reason-register.csv` | [abandonment-reason-register.csv](abandonment-reason-register.csv) | `abandon_id` (`ABN-01..08`) | Operator, enterprise, consumer, creator churn |
| 34 | `ecosystem-demand-hypotheses.csv` | [ecosystem-demand-hypotheses.csv](ecosystem-demand-hypotheses.csv) | `item_id` (`H1..10`, `BEN-01..12`, `CNT-01..07`) | FK -> Phase 02 `ecosystem-value-hypotheses.csv` |
| 35 | `platform-alternative-comparison.csv` | [platform-alternative-comparison.csv](platform-alternative-comparison.csv) | `criterion_id` (`CRIT-01..20`) | Approaches A vs B vs C vs D across 20 criteria |
| 36 | `geographic-demand-register.csv` | [geographic-demand-register.csv](geographic-demand-register.csv) | `rg_id` (`RG01..RG17`) | FK -> Phase 02 `geographic-coverage-register.csv` + 217-econ rollup |
| 37 | `country-demand-evidence.csv` | [country-demand-evidence.csv](country-demand-evidence.csv) | `iso3` (43 stratified economies) | FK -> Phase 02 `geographic-evidence-expansion.csv` (`217` rows) |
| 38 | `india-demand-register.csv` | [india-demand-register.csv](india-demand-register.csv) | `india_seg_id` (`IND-01..17`) | All 17 India segments (Sec. 24) |
| 39 | `device-affordability-register.csv` | [device-affordability-register.csv](device-affordability-register.csv) | `device_id` (`DEV-01..19`) | All 19 hardware/constraint tiers (Sec. 25) |
| 40 | `accessibility-barrier-register.csv` | [accessibility-barrier-register.csv](accessibility-barrier-register.csv) | `acc_id` (`ACC-01..07`) | WHO, WCAG 2.2, XAUR, cybersickness, Indic script |
| 41 | `public-feedback-register.csv` | [public-feedback-register.csv](public-feedback-register.csv) | `feedback_id` (`F01..F28`) | Paraphrased, PII-free, sampling-caveated |
| 42 | `customer-complaint-register.csv` | *Consolidated into* [public-feedback-register.csv](public-feedback-register.csv) (`feedback_type=Complaint` / `Mixed`) | `feedback_id` | View subset filtered by `feedback_type` |
| 43 | `positive-experience-register.csv` | *Consolidated into* [public-feedback-register.csv](public-feedback-register.csv) (`feedback_type=Positive` / `Mixed`) | `feedback_id` | View subset filtered by `feedback_type` |
| 44 | `non-user-research.csv` | [non-user-research.csv](non-user-research.csv) | `nonuser_id` (`NU-01..10`) | 10 structural/temporary non-user segments |
| 45 | `negative-demand-evidence.csv` | [negative-demand-evidence.csv](negative-demand-evidence.csv) | `neg_id` (`NEG-01..10`) | Major negative & contradictory findings |
| 46 | `contradictory-evidence-register.csv` | *Consolidated into* [negative-demand-evidence.csv](negative-demand-evidence.csv) (`contradicted_assumption`) | `neg_id` | Preserves every counterargument & disconfirming study |
| 47 | `demand-evidence-maturity.csv` | [demand-evidence-maturity.csv](demand-evidence-maturity.csv) | `entity_id` (`AP01..17`, `SYS-*`, `ECO-FULL`) | 5 independent D0–D8 axes |
| 48 | `application-demand-assessment.csv` | [application-demand-assessment.csv](application-demand-assessment.csv) | `case_id` (`DAX001..DAX105`) | 20 ordinal dimensions (`1/2/3/U`) per case |
| 49 | `opportunity-prioritization.csv` | [opportunity-prioritization.csv](opportunity-prioritization.csv) | `case_id` (`DAX001..DAX105`) | 7 independent scores + Categories `A–G` |
| 50 | `prioritization-sensitivity.csv` | [prioritization-sensitivity.csv](prioritization-sensitivity.csv) | `case_id` (`DAX001..DAX105`) | 5 weighting schemes & rank shift flags |
| 51 | `primary-research-sampling-plan.csv` | [primary-research-sampling-plan.csv](primary-research-sampling-plan.csv) | `cohort_id` (`SMP-01..10`) | `collected_responses = 0` (`PENDING`) |
| 52 | `interview-question-bank.csv` | [interview-question-bank.csv](interview-question-bank.csv) | `iq_id` (`IQ-01..17`) | 17 interview modules (Sec. 29) |
| 53 | `survey-question-bank.csv` | [survey-question-bank.csv](survey-question-bank.csv) | `sq_id` (`SQ-01..09`) | Modular survey & DCE skeleton (NOT published) |
| 54 | `concept-testing-register.csv` | [concept-testing-register.csv](concept-testing-register.csv) | `concept_id` (`CT-01..04`) | Neutral A/B/C/D comparative concept tests |
| 55 | `future-experiment-register.csv` | [future-experiment-register.csv](future-experiment-register.csv) | `exp_id` (`EXP-01..16`) | 16 fair-comparison experiments (NOT built/run) |
| 56 | `validation-requirements.csv` | [validation-requirements.csv](validation-requirements.csv) | `val_id` (`VAL-01..06`) | Minimum D6–D8 evidence gates |
| 57 | `source-evidence-register.csv` | [source-evidence-register.csv](source-evidence-register.csv) | `source_id` (`P04-SRC-001..655`) | 655 unique URLs, 505 groups, 428 independent groups |
| 58 | `unresolved-demand-questions.csv` | [unresolved-demand-questions.csv](unresolved-demand-questions.csv) | `uq_id` (`O08..O69` + `P04-UQ01..07`) | All 33 P01 Phase-04 questions + 7 new gaps |
| 59 | `research-freshness-register.csv` | [research-freshness-register.csv](research-freshness-register.csv) | `fresh_id` (`FR-01..08`) | Revalidation cadence & triggers |
| 60 | `future-phase-traceability.csv` | [future-phase-traceability.csv](future-phase-traceability.csv) | `trace_id` (`FPT-01..15`) | Clean handoffs to Phases 05–19 |

---

## 3. Column Definitions Summary for Key Composite Files

- **`application-demand-assessment.csv`:** `d01_prob_exist` .. `d20_evid_qual` take ordinal codes `1`, `2`, `3`, or `U`. For demand/benefit columns (`d01–d13`, `d15`, `d18`, `d20`), `3` = strongest/most favorable; for friction/cost columns (`d14_switch_barrier`, `d16_impl_burden`, `d17_creator_effort`, `d19_maint_cost`), `3` = highest burden/cost.
- **`opportunity-prioritization.csv`:** Composite sub-indexes (`1.00–3.00`) use `mean_known()` skipping `'U'` so missing evidence never inflates or zeroes out an assessment. Baseline score formula:
  `0.25*customer_attractiveness + 0.30*business_attractiveness + 0.15*company_commercial_potential + 0.15*social_usefulness + 0.15*(4 - adoption_risk)`.
- **`source-evidence-register.csv`:** `url_type` distinguishes `Grounding redirect` (verbatim `search_web` citation URL), `DOI canonical` (`https://doi.org/...`), and `Canonical direct` (`https://www.w3.org/TR/WCAG22/`, `https://cybercrime.gov.in`, etc.). Zero URLs were fabricated or manually guessed.
