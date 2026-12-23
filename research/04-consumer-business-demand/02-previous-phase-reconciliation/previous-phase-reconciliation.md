# Previous Phase Reconciliation & Phase 04 Traceability Matrix

[Charter](../phase-04-research-charter.md) · [Reconciliation CSV](../28-datasets/previous-phase-reconciliation.csv) · [Execution Progress](../execution-progress.md)

All historical records across Phases 00.0, 01, 02, and 03 were inspected directly from repository files on **2026-12-22** and preserved unchanged. Every single count reported in the Phase 04 authorization brief matches the authoritative CSVs (`25/25 EXACT_MATCH`).

## 1. Exact Quantitative Reconciliation (Phases 00.0–03)

| ID | Phase | Measure | Reported | Verified | Status | Notes |
|---|---|---|---:|---:|---|---|
| REC-01 | 00.0 | Research assumptions register | 11 | 11 | EXACT_MATCH | A02 assigned to Phase 04 |
| REC-02 | 01 | Founder requirements register | 24 | 24 | EXACT_MATCH | F05 and F17 assigned directly to Phase 04 |
| REC-03 | 01 | Original unresolved research questions | 124 | 124 | EXACT_MATCH | 33 questions assigned directly to Phase 04 |
| REC-04 | 01 | Phase 01 research hypotheses | 12 | 12 | EXACT_MATCH | H01 and H02 assigned directly to Phase 04 |
| REC-05 | 01 | Stakeholder register | 27 | 27 | EXACT_MATCH | All ST01-ST27 mapped in Phase 04 stakeholder-demand-matrix.csv |
| REC-06 | 02 | Global industry taxonomy nodes | 766 | 766 | EXACT_MATCH | 21 sections / 88 divisions / 238 groups / 419 classes |
| REC-07 | 02 | Industry classes screened | 419 | 419 | EXACT_MATCH | All 419 incremental value confidence ratings remain Low |
| REC-08 | 02 | Industry divisions researched | 88 | 88 | EXACT_MATCH | 100% of ISIC divisions covered |
| REC-09 | 02 | Detailed industry application cases | 95 | 95 | EXACT_MATCH | All 95 DAX001-DAX095 carried into Phase 04 assessment |
| REC-10 | 02 | Classes receiving detailed application research | 91 | 91 | EXACT_MATCH | 328 remaining classes hold screening depth only |
| REC-11 | 02 | Broad application families | 17 | 17 | EXACT_MATCH | AP01-AP17 preserved |
| REC-12 | 02 | Employment economics profiles | 28 | 28 | EXACT_MATCH | WX01-WX28 preserved and evaluated in Phase 04 |
| REC-13 | 02 | Geographic economy records | 217 | 217 | EXACT_MATCH | 180 non-empty internet_pct (2023); 7 WB regions vs 17 RG sub-regions reconciled |
| REC-14 | 02 | Ecosystem value hypotheses | 10 | 10 | EXACT_MATCH | H1-H10 evaluated under Approaches A/B/C/D |
| REC-15 | 02 | Commercial purchase evidence observations | 16 | 16 | EXACT_MATCH | BX01-BX16 retained; zero reach top 2 Phase 02 levels |
| REC-16 | 02 | Phase 02 future-phase traceability rows | 24 | 24 | EXACT_MATCH | 2 rows routed directly to Phase 04 (F05, F17) |
| REC-17 | 03 | Competitive research universe entries | 130 | 130 | EXACT_MATCH | C1-C189 sparse IDs (130 distinct units) |
| REC-18 | 03 | First-tier competitor entries | 21 | 21 | EXACT_MATCH | 18 deep investigations covering 21 entries (3 paired) |
| REC-19 | 03 | Deep competitor investigations | 18 | 18 | EXACT_MATCH | 11 markdown case-study docs covering 18 investigations / 21 Tier-1 entries |
| REC-20 | 03 | Unique Phase 03 source URLs | 213 | 213 | EXACT_MATCH | 176 in sources-*.csv + 37 in references.csv; 0 overlap |
| REC-21 | 03 | Entries with unresolved operating status | 99 | 99 | EXACT_MATCH | All 99 queued and re-verified in Phase 04.00 |
| REC-22 | 03 | Phase 03 founder questions | 40 | 40 | EXACT_MATCH | All 40 headings verified in founder-findings.md |
| REC-23 | 03 | Phase 03 economics observations | 41 | 41 | EXACT_MATCH | 30 monetary (28 USD, 1 KRW, 1 EUR) + 11 usage/client |
| REC-24 | 03 | Phase 03 physical handoff studies | 10 | 10 | EXACT_MATCH | 5 named/reported deployments; zero verified NexUP sales |
| REC-25 | 03 | Phase 03 outcome/closure events | 17 | 17 | EXACT_MATCH | 7 scheduled closures/retirements + 2 confirmed scope changes + other events |

### Important Denominator & Taxonomy Reconciliations

- **Geographic macro-regions vs. sub-regions:** Phase 02 `geographic-evidence-expansion.csv` uses **7 World Bank macro-regions** (217 economies; 180 with 2023 `internet_pct`, 173 `mobile_per100`, 197 `gdp_ppp`, 197 `services_gdp_pct`, 215 `secure_servers`). Phase 02 `geographic-coverage-register.csv` (`RG01–RG17`) defines **17 sub-regions** matching Section 23 of Phase 04. Phase 04 maps both explicitly without splicing incompatible definitions.
- **Phase 03 URL union:** `176` unique URLs across nine `sources-*.csv` files plus `37` unique URLs in `references.csv` with `0` overlap = **213 unique Phase 03 source URLs** (excluding 130 preliminary `landing.csv` checks).
- **Phase 03 sparse IDs:** `universe.csv` uses IDs `C1–C189` with gaps representing consolidated prompts/omitted category pointers — **130 distinct units**, of which **99** carried `Current operation OPEN`. All 99 are re-verified in Phase 04.00.
- **Phase 01 Phase-04 routing anomaly noted honestly:** Several questions tagged `Phase=04` in Phase 01 `unresolved-research-questions.csv` (`O26–O27`, `O38–O42`, `O44`, `O47–O52`) contain operational, rollback, settlement, or safety/redress sub-questions alongside demand questions. Phase 04 investigates their **demand/trust/adoption impact** and explicitly cross-routes technical, payment, and governance validation to Phases 05, 06, 07, 08, 09, 10, 13, and 14 rather than pretending desk demand research resolves engineering specs.

## 2. Core Assumptions, Hypotheses & Requirements Routed to Phase 04

| Origin | ID | Statement | Phase 04 Investigation Target | Disposition Track |
|---|---|---|---|---|
| Phase 00.0 | `A02` | People return voluntarily (uncertainty: novelty effect) | Retention, abandonment, Approach A–D return motives | Secondary done; primary PENDING |
| Phase 01 | `H01` | Shared manipulation improves explanation vs. annotated video | Education/training RCTs, 3D commerce/collaboration studies | `EXP-03` designed; RCT evidence reviewed |
| Phase 01 | `H02` | People return for shared continuity vs. fresh sessions | Social/virtual world retention, Second Life/VRChat/Roblox/Rec Room | `EXP-04`, `EXP-06` designed |
| Phase 01 / 02 | `F05` | Social contact & communities (AP14 coordination check) | Social & community demand, immersive commerce group choice | `12-social-community-demand/`, `13-immersive-commerce/` |
| Phase 01 / 02 | `F17` | Education & training (AP05 funded example vs. presence penalty) | Education & training demand, RCTs & procurement | `14-education-training/` |
| Phase 02 | `H1–H10` | Ten ecosystem value hypotheses (identity, relationships, property, discovery, reuse, complementary firms, employment, settlement, infra, continuity) | Four-arm comparison (A conventional, B standalone 3D, C connected, D persistent world) | `19-integrated-ecosystem-demand/` |
| Phase 03 | `Q38` | Recent task frequency, workarounds, losses, buyer authority, access/privacy, switching, repeat paid commitment | All 60 Phase 04 founder questions + instrument pack | Secondary done; primary PENDING |

## 3. All 33 Original Phase 01 Unresolved Questions Tagged Phase 04

| ID | Origin | Question | Phase 04 Focus / Secondary Route | Cross-Phase Handoff |
|---|---|---|---|---|
| `O08` | VC08 | Can optional shared preview address slow purchase without unacceptable extra steps? | Immersive commerce & switching friction | Phase 13, 17 |
| `O09` | VC09 | Can blended practice address unsafe transfer without unacceptable equipment still needed? | Education/training safety & physical equipment limit | Phase 14, 15 |
| `O24` | VC24 | Can penalty-free breaks address compulsion without unacceptable less repeat traffic? | Healthy voluntary engagement vs. compulsion | Phase 07, 14 |
| `O26` | PN01 | Can a guest exit unseen? | Privacy / unseen guest exit demand barrier | Phase 07, 14 |
| `O27` | PN02 | Can a lost device be replaced? | Device loss & recovery accessibility concern | Phase 10, 12, 14 |
| `O28` | PN03 | Does preview improve choice? | Does preview improve buyer choice? | Phase 13, 17 |
| `O29` | PN04 | Can one person leave privately? | Private exit & social safety expectation | Phase 07, 14 |
| `O30` | PN05 | Who controls invitations? | Invitation control & spam/harassment barrier | Phase 07, 14 |
| `O31` | PN06 | Can members contest removal? | Moderation appeal & trust requirement | Phase 14 |
| `O32` | PN07 | Does skill transfer? | Skill transfer evidence (edu/training) | Phase 14, 15 |
| `O33` | PN08 | Is feedback manageable? | Feedback manageability (creators/educators) | Phase 08, 14 |
| `O34` | PN09 | Which tasks need presence? | Which tasks genuinely need shared presence? | Phase 07, 15 |
| `O35` | PN10 | Can hours be challenged? | Worker hour disputes & fairness expectation | Phase 05 |
| `O36` | PN11 | Is net pay viable? | Net pay viability after expenses/idle time | Phase 05, 06 |
| `O37` | PN12 | Does repeat use cover costs? | Does repeat use cover operating costs? | Phase 06 |
| `O38` | PN13 | Can cancellations reconcile? | Cancellation reconciliation trust requirement | Phase 05, 13 |
| `O39` | PN14 | Can rights survive withdrawal? | Rights survival after withdrawal / churn fear | Phase 09, 14 |
| `O40` | PN15 | Can release roll back? | Release rollback expectation (creator/enterprise) | Phase 08, 10 |
| `O41` | PN16 | Which edits remain portable? | Asset/edit portability switching barrier | Phase 08, 09 |
| `O42` | PN17 | Who settles overlap? | Overlap/conflict settlement expectation | Phase 09, 14 |
| `O43` | PN18 | Is assessment valid? | Assessment validity for accredited education | Phase 05, 14 |
| `O44` | PN19 | Can offboarding be verified? | Offboarding verification (privacy/enterprise IT) | Phase 09, 14 |
| `O45` | PN20 | Who cannot participate? | Who is excluded (devices, disability, income)? | Phase 12, 14 |
| `O46` | PN21 | Are beneficiaries reached? | Are intended beneficiaries actually reached? | Phase 05, 17 |
| `O47` | PN22 | Who accepts cancellations? | Cancellation accountability (physical services) | Phase 05, 13 |
| `O48` | PN23 | Can reversals be matched? | Reversal matching trust requirement (India UPI etc.) | Phase 05, 13 |
| `O49` | PN24 | How is receipt established? | Proof of receipt / fulfilment expectation | Phase 05, 13 |
| `O50` | PN25 | What recovery is acceptable? | Acceptable outage recovery (user/business) | Phase 10, 13 |
| `O51` | PN26 | Can another reviewer intervene? | Second-reviewer trust in disputes | Phase 14 |
| `O52` | PN27 | Can users obtain a remedy? | Effective remedy expectation (refund/redress) | Phase 05, 14 |
| `O61` | J09 | Does joint review help? | Joint review value vs. async annotation | Phase 07, 15 |
| `O62` | J10 | Does advice reduce errors? | Does live advice reduce buyer/user errors? | Phase 05, 13 |
| `O69` | J17 | Does practice transfer? | Does simulated practice transfer to real work? | Phase 14, 15 |
