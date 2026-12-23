# Phase 04 Evidence Visualization Atlas

**Generator:** [generate_charts.py](../31-scripts-and-validation/generate_charts.py) · All 12 SVG charts below are reproducibly generated directly from authoritative CSV registers in `../28-datasets/`.  
**Disclosure Rule:** Every quantitative visualization visibly marks **`MEASURED` / `OFFICIAL`** data separately from **`ANALYTICAL ESTIMATE`**, never equates research record counts with customer populations, and never treats vocal forum complaints as global prevalence.

---

## 1. Structural & Evidence-Hierarchy Relationships (Diagrams)

### A. Participant, Buyer & Employment Demand Separation

```mermaid
flowchart LR
    C["Group A: Individual Consumers"] -->|"Episodic / Utility Choice"| A["Direct Checkout or Embedded 3D"]
    B["Group D & E: Businesses & Institutions"] -->|"Buying Committee + CISO / CFO Veto"| P["Software / Pilot / Contract Budgets"]
    W["Group B: Workers & Seekers"] -->|"Desire Income (NOT Proof of Jobs!)"| E["Group D/E Employer Demand Required"]
    E -->|"Must First Deliver Value to"| C
    Cr["Group C: Creators & Developers"] -->|"NexEngine Tooling + Open Exports"| Eco["NexNodes / Connected Ecosystem"]
    V["Group F: Regulators, Partners & Active Rejectors"] -->|"Legal, Payment, Privacy & Accessibility Gates"| Eco
```

### B. Future Validation & Phase Dependency Pipeline

```mermaid
flowchart TD
    D["Phase 04 Desk Research (DONE: D1-D5 External, D0 NexUP)"] -->|"Founder Review"| G1["Wave 1 Qualitative Interviews (Non-Users & Churners First)"]
    G1 --> G2["Wave 2 B2B / Buying Committee Interviews"]
    G2 --> G3["Quantitative Surveys & Currency-Split DCE / WTP"]
    G3 -->|"Pass Thresholds"| EXP["Controlled Experiments EXP-01..EXP-16 (Phases 05, 06, 13, 15, 17)"]
    EXP -->|"Verified Paid Pilot & Renewal (D7 -> D8)"| MVP["Authorized Phase 17 MVP Scope Decision"]
```

---

## 2. Reproducible Data Visualizations (`12` SVG Charts)

1. **[01 · Competitor Re-Verification (99 Previously OPEN + 130 Total)](01-competitor-reverification-99.svg)** — `competitor-status-reverification.csv`
   ![Competitor Reverification](01-competitor-reverification-99.svg)
2. **[02 · Global Customer Segmentation Taxonomy (65 Conceptual Profiles)](02-customer-segmentation-structure.svg)** — `customer-segment-register.csv`
   ![Customer Segmentation](02-customer-segmentation-structure.svg)
3. **[03 · Five-Axis Demand Evidence Maturity Matrix (D0–D8)](03-demand-evidence-maturity-matrix.svg)** — `demand-evidence-maturity.csv`
   ![Demand Maturity](03-demand-evidence-maturity-matrix.svg)
4. **[04 · Preliminary Opportunity Categories Across 105 Cases (`A–G`)](04-opportunity-categories-105.svg)** — `opportunity-prioritization.csv`
   ![Opportunity Categories](04-opportunity-categories-105.svg)
5. **[05 · Top 10 vs. Bottom 6 Cases & Sensitivity Rank Shifts](05-top-bottom-cases-and-sensitivity.svg)** — `opportunity-prioritization.csv` & `prioritization-sensitivity.csv`
   ![Sensitivity Shifts](05-top-bottom-cases-and-sensitivity.svg)
6. **[06 · Integrated Ecosystem Evaluation: Approaches A vs. B vs. C vs. D](06-ecosystem-approach-abcd-comparison.svg)** — `platform-alternative-comparison.csv`
   ![Ecosystem Comparison](06-ecosystem-approach-abcd-comparison.svg)
7. **[07 · Measured Non-Use, Hardware Shelfware, Churn & Creator Skew (%)](07-measured-nonuse-churn-and-creator-skew.svg)** — `retention-evidence-register.csv`, `non-user-research.csv`, `creator-demand-register.csv`
   ![Non-use Churn Skew](07-measured-nonuse-churn-and-creator-skew.svg)
8. **[08 · India Structural Access, Language, RTO & Budget Constraints (%)](08-india-structural-demand-indicators.svg)** — `india-demand-register.csv` & Batch H sources
   ![India Structural Indicators](08-india-structural-demand-indicators.svg)
9. **[09 · Global 17 Sub-Regions Reconciled From 217 Economies](09-global-17-regions-internet-and-gdp.svg)** — `geographic-demand-register.csv`
   ![Global 17 Regions](09-global-17-regions-internet-and-gdp.svg)
10. **[10 · Public Customer Feedback Sample Composition (`F01–F28` Caveated)](10-public-feedback-distribution-caveated.svg)** — `public-feedback-register.csv`
    ![Public Feedback](10-public-feedback-distribution-caveated.svg)
11. **[11 · Comparable Ecosystem Financial Scale & Operating Losses ($B)](11-comparable-platform-financial-scale.svg)** — `comparable-purchase-evidence.csv`
    ![Comparable Financials](11-comparable-platform-financial-scale.svg)
12. **[12 · Phase 04 External Source Verification & Independence Breakdown](12-phase04-source-independence-audit.svg)** — `source-evidence-register.csv`
    ![Source Audit](12-phase04-source-independence-audit.svg)
