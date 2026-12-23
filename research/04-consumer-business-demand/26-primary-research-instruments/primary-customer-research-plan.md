# Primary Customer Research Plan (Preparation Only — NOT Executed)

**Status:** **PENDING AUTHORIZATION.** No participant has been contacted, screened, recruited, surveyed, or compensated during Phase 04. Zero responses exist.  
[Interview Guide](remote-customer-interview-guide.md) · [Survey Instruments](customer-survey-instruments.md) · [Consent & Coding Protocol](consent-privacy-and-coding-protocol.md) · [Structured Sampling Plan](../28-datasets/primary-research-sampling-plan.csv)

---

## 1. Purpose & Remote-First Execution Design

This plan prepares **remote-first** primary customer research for future founder-authorized execution without requiring physical travel. It explicitly separates:

- **Qualitative discovery** (semi-structured interviews & task walkthroughs): uncovers mechanisms, workarounds, vocabulary, failure modes, and unexpected constraints. **Cannot** estimate population prevalence or market size.
- **Quantitative demand measurement** (stratified surveys, discrete choice experiments): estimates conditional proportions, ranking stability, and uncertainty bands *within a defined sampling frame*. **Cannot** replace revealed paid behaviour.
- **Revealed-behaviour pilots** (see [Future Demand Validation Experiments](../27-future-experiments/future-demand-validation-experiments.md)): tests actual switching, return, and payment under fair comparison against conventional alternatives.

## 2. Sampling Strategy & Sample-Size Reasoning

Arbitrary numbers (such as "interview 10 people and validate the market") are rejected. Targets below are **planning starting points** justified by methodological role, not proof of validation:

### A. Qualitative Discovery Cohorts (Remote Video/Audio/Async Voice)

| Cohort | Initial Recruitment Range | Stratification Criteria | Saturation & Stopping Rule |
|---|---|---|---|
| Individual consumers (A) | 12–18 | Mix of age, device tier (budget Android vs. laptop), non-gamers & gamers, metro/non-metro | Stop when 3 consecutive interviews add no new problem code; expect 2–3 strata iterations |
| Students, teachers & parents (A/B/E) | 12–18 (4–6 each) | Public vs. private, school vs. college/vocational, urban vs. semi-urban/rural | Separate saturation by role; teachers ≠ student buyers |
| Workers & freelancers (B) | 12–18 | Salaried remote, freelance, tutoring/sales/support, gig earners, job seekers | Separate employer-paid vs. self-employed |
| Creators & developers (C) | 12–16 | Technical (Unity/Unreal/Godot/Web3D) vs. nontechnical (teachers, merchants, SMB) | Do not pool hobbyists with income-seeking studios |
| Small businesses & retailers (D) | 12–16 | Local physical retail, online-native, B2B services, apparel/furniture/electronics | Separate owner-operator vs. employee manager |
| Enterprise & institutional buyers (D/E) | 8–12 | Budget owner, IT/security reviewer, end-user lead (L&D, real estate, operations) | Require **buying-committee** coverage, not solely champions |
| Existing & former virtual world users (F) | 10–14 | Active (≥1×/month) vs. churned (stopped >6 months ago) across VRChat/Roblox/SL/Horizon/Gather | Explicitly oversample **churned** users |
| Non-users & accessibility participants (F) | 10–14 | Zero immersive interest, screen-reader/motor/motion-sensitivity needs, shared-device households | Prevent survivor and tech-enthusiast bias |

**Total planned qualitative wave:** 88–126 remote interviews across 8 cohorts (phased in waves of 15–20 so guides are revised without premature scale). Thematic saturation limitations apply: hard-to-reach populations (rural low-literacy, institutional procurement officers) may still harbor unobserved themes.

### B. Representative Quantitative Surveys (Future Authorized Wave)

For a **binary proportion** (e.g., % experiencing a documented problem or currently spending on a comparator) under simple random sampling at 95% confidence:

$$n = \frac{z^2 \cdot p(1 - p)}{e^2}$$

At worst-case variance ($p = 0.50$, $z = 1.96$):
- **±5 percentage points margin of error:** $n \approx 385$ completes per stratum (before design effect / post-stratification weighting).
- **±3 percentage points margin of error:** $n \approx 1{,}068$ completes per stratum.
- Accounting for online-panel **design effect** ($\text{DEFF} \approx 1.3\text{–}1.8$) and subgroup analysis (e.g., India metro vs. Tier-2/3 vs. rural, or UK/US/SEA comparison), realistic minimum analytic cells require **500–600 per key country/tier stratum** (and phone/assisted supplementation to limit digital-panel exclusion).
- **Warning:** Convenience panels (social media links, Reddit posts) suffer severe self-selection bias and **must not** be labeled representative even at $n = 2{,}000$.

### C. Discrete Choice / WTP Quantitative Designs

- **Van Westendorp PSM** / **Gabor-Granger:** Minimum $n \approx 250\text{–}400$ *verified target-buyer* completes per distinct offer and currency/region (never pool India INR buyers with US USD buyers in one curve).
- **Choice-Based Conjoint (CBC / DCE):** Using Orme's guideline ($n \cdot t \cdot a / c \ge 500\text{–}1{,}000$, where $t$ = tasks, $a$ = alternatives/task, $c$ = max levels per attribute) — typically $n \ge 300\text{–}500$ per segment for 8–12 choice tasks. **All stated WTP designs carry hypothetical bias** and must be calibrated with real paid pilots.

## 3. Staged Execution Sequence (Post-Authorization)

1. **Stage 0 — Ethics, Privacy & Legal Review:** Finalize applicable compliance (India DPDP Act 2023, GDPR, UK GDPR, COPPA/age rules — do **not** recruit minors without verifiable guardian consent and formal ethics review).
2. **Stage 1 — Cognitive Pre-test ($n = 5\text{–}8$):** Test comprehension, jargon, translation accuracy, and leading phrasing across English + regional languages.
3. **Stage 2 — Wave 1 Qualitative (Non-Users, Churners & Conventional Buyers first):** Ground problems *before* mentioning NexUP or virtual worlds.
4. **Stage 3 — Wave 2 Qualitative (Businesses, Institutions, Workers, Creators):** Map buying committees, budgets, switching costs, and payout floors.
5. **Stage 4 — Quantitative Prevalence & Stated-Choice Surveys:** Measure frequency, spending, and ecosystem A/B/C/D preference neutrally.
6. **Stage 5 — Behavioural Pilot Handoff (Phase 05/06/17):** Only for segments passing Stage 2–4 thresholds.

## 4. Screening Criteria & Anti-Bias Rules

- **Do NOT disclose NexUP's vision before Part 1 (historical behaviour).** Screen for *activity/role* (e.g., "bought furniture online in past 6 months"), never "interested in the metaverse."
- Include **explicit exclusion checks**: XR vendor employees, professional survey-takers failing open-ended coherence checks, repeat participants across waves.
- Include **quota floors**: ≥30% non-gamers, ≥30% low/mid-tier Android users (consumer strata), ≥25% people who prefer NOT to use avatars/VR.
- **No fabricated responses:** Actual response storage remains empty until live fieldwork is authorized.

## 5. Compensation & Ethical Guardrails

- Modest, fixed, non-contingent honoraria **independent of answer positivity** (paid for time even if participant rejects the concept).
- Calibrate to avoid coercion in lower-income catchments while respecting lost working hours for merchants, teachers, and professionals.
- Document local payout channels (UPI, bank transfer, voucher) without collecting unnecessary ID documents. No money spent in Phase 04.

## 6. Decision Gates

| Future Primary Evidence Outcome | Resulting Program Action |
|---|---|
| ≥60% of segment solves task satisfactorily with existing tool & reports negligible loss | Reclassify application toward Category E (alternatives sufficient) |
| High stated interest, zero verifiable past spend or workaround | Hold at D1; do **not** build |
| Clear D3/D4 pain, but Approach A/B equals C/D value | Do **not** mandate persistent-world integration for that use case |
| Strong D4 pain + verified buyer authority + willingness to trial | Advance to controlled behavioural pilot (Phase 05/06/17) |
