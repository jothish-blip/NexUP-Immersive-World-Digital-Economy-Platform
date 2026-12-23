# Customer Survey Instruments & WTP Research Designs (NOT Published)

**Status:** Draft instruments prepared for future founder-authorized execution. **ZERO surveys published; ZERO responses collected.**  
[Research Plan](primary-customer-research-plan.md) · [Interview Guide](remote-customer-interview-guide.md) · [CSV Question Bank](../28-datasets/survey-question-bank.csv)

---

## 1. Design Standards (Anti-Leading & Quality Control)

- **Behaviour first, opinion second:** Never ask "Would you use NexUP?" before measuring past 90-day behaviour, current spending, and current satisfaction.
- **Explicit "None / Prefer existing / Don't know" options** on every choice question to avoid forced endorsement.
- **Randomized option order** for non-ordinal lists to neutralize primacy/recency bias.
- **Neutral framing:** Do not describe 3D/immersive options with adjectives ("innovative", "amazing", "photorealistic future"); pair them with concrete setup time, download size, device requirement, and privacy disclosure!
- **Attention & bot checks:** Include one factual instruction check + free-text coherence review; exclude speeders (<33% median completion time).
- **Separate currencies/regions:** Never mix INR, USD, EUR, GBP price lists in one pooled instrument.

---

## 2. Core Modular Survey Questionnaires

### Module S1 — Screening, Context & Device Baseline (All Respondents)
1. **Q1.1 (Age band):** `<18 (route out unless formal guardian-consent study)`, `18–24`, `25–34`, `35–44`, `45–54`, `55–64`, `65+`, `Prefer not to say`.
2. **Q1.2 (Role — multi-select):** Student, Salaried employee, Freelancer/independent worker, Business owner/merchant, Creator/developer, Educator/trainer, Institutional buyer/admin, Parent/guardian, None of the above.
3. **Q1.3 (Primary device & RAM/age band):** Budget smartphone (<4 GB RAM or >3 yrs old), Midrange smartphone (4–8 GB), Flagship smartphone, Shared household smartphone, Laptop (integrated graphics), Desktop/laptop (dedicated GPU), Tablet, Smart TV, VR/MR headset, Don't know.
4. **Q1.4 (Typical internet reliability):** Always stable broadband/Wi-Fi, Mostly stable mobile data, Frequently capped/expensive prepaid data, Intermittent/slow rural connection, Offline/shared cafe or campus access.
5. **Q1.5 (Language comfort):** Select preferred UI language (regional options per country stratum).

### Module S2 — Problem Frequency, Severity & Existing Spending
6. **Q2.1 (Last 90-day task incidence — matrix):** For each concrete task (e.g., returned online item due to size/dimensions; missed practical lab/equipment training; failed remote collaboration on a physical object; struggled to preview physical accessibility of venue; lost potential client due to distance), select: `Did not encounter`, `1 time`, `2–3 times`, `Monthly+`, `Weekly+`.
7. **Q2.2 (Worst outcome — single select):** Time wasted (>1 hr), Direct money lost/return shipping, Cancelled purchase/booking, Physical revisit required, Safety/error risk, Minor annoyance only, No meaningful harm.
8. **Q2.3 (Current workaround — multi-select):** Photos/videos, Video call (WhatsApp/Zoom/Teams), Physical visit/sample, Messaging seller/support, Hired specialist, Ignored/postponed, Used 3D/AR viewer, Used VR/virtual world.
9. **Q2.4 (Past 12-month actual expenditure on comparator — band in local currency):** `Zero / free tools only`, `<band 1>`, `<band 2>`, `<band 3>`, `Employer/institution paid`, `Prefer not to say`. *(Follow-up asks which exact tool/service.)*

### Module S3 — Immersive Prior Experience, Abandonment & Non-User Reasons
10. **Q3.1 (Prior exposure):** `Never heard of`, `Heard of, never tried`, `Tried once/twice and stopped`, `Use occasionally (few times/year)`, `Use monthly`, `Use weekly+`.
11. **Q3.2 (If tried & stopped — select top 3 reasons):** Hardware cost/weight, Motion sickness/eye strain, Slow/laggy/battery drain, Friends stopped using it, Empty/boring spaces, Harassment/safety, Privacy/data concerns, Setup/account friction, Existing 2D apps are faster, Subscription/item cost, Platform shut down, Other (text).
12. **Q3.3 (If never tried — select top 3 reasons):** No clear problem it solves, Too expensive/device incompatible, Prefer physical/real-life interaction, Distrust avatars/virtual worlds, Privacy/tracking worry, Low storage/data cap, Don't know how to start, Accessibility barrier, Other (text).

### Module S4 — Integrated Ecosystem Preference (Approaches A vs. B vs. C vs. D)
Present four **neutrally described, effort-disclosed** cards for *one specific task* (randomized order):
- **Option A (Ordinary web/app):** Instant browser link, no avatar, familiar checkout/call, separate apps for each task.
- **Option B (Standalone 3D view):** Browser/app 3D preview only for this task; 20–100 MB load; no persistent world or avatar.
- **Option C (Connected 3D apps):** Shared sign-in & saved items across several specialized 3D apps; optional avatar; direct jump links.
- **Option D (Single persistent world):** Download/stream persistent shared world with avatar, walkable spaces, shared social identity across shopping/learning/work/social.

13. **Q4.1:** "For [specific task], which single option would you actually choose tomorrow?" (`A`, `B`, `C`, `D`, `None / prefer physical visit`).
14. **Q4.2 (Identity separation check):** "How comfortable are you using the **same** profile/avatar across work, learning, shopping, and socializing with friends?" (`1 = Strongly prefer separate` to `5 = Strongly prefer single`, plus `Would not use an avatar`).
15. **Q4.3 (Download/friction threshold):** Maximum acceptable wait/download *before leaving* (`<10 sec / <20 MB`, `30 sec / <100 MB`, `2 min / <500 MB`, `10 min / 1–5 GB`, `Any size if worthwhile`, `Will not install new app`).

### Module S5 — Business, Employer & Institutional Supplement
16. **Q5.1 (Buying authority):** `End user only`, `Recommender`, `Co-decision maker`, `Budget holder`, `IT/Security/Legal reviewer`, `Procurement/Finance`.
17. **Q5.2 (Current annual budget line):** Marketing/e-commerce, L&D/training, IT software, Real estate/events, Freelance/staffing, Zero dedicated budget, Unknown.
18. **Q5.3 (Top refusal reasons — rank top 3):** Insufficient customer traffic, Creation/maintenance cost, Staff time, No proven ROI, Integration difficulty, Platform lock-in, Data/security/compliance, Brand/reputation risk, Existing tools sufficient.

---

## 3. Willingness-to-Pay (WTP) Experimental Designs (Proposals Only — NO Final Prices!)

> **Warning:** Every method below measures *stated* preference under hypothetical scenarios. Do **not** cite outputs as D7/D8 commercial validation.

| Method | Best Use | Structure (Placeholder Anchors Only) | Key Limitation |
|---|---|---|---|
| **Van Westendorp PSM** | Narrow exploratory range for a *well-defined* subscription/rental | 4 questions: Too cheap / Bargain / Getting expensive / Too expensive (in local currency, per month/seat) | Sensitive to reference-price bias; ignores competitive switching; **no** direct revenue-maximizing claim |
| **Gabor-Granger** | Testing discrete candidate price points for one standardized offer | Sequential "Would you definitely/probably purchase at [X]?" (randomized entry anchor) | Overstates real conversion by 1.5–3× unless calibrated; sensitive to anchor framing |
| **Discrete Choice Experiment (DCE / CBC)** | Tradeoffs between *realism, download size, privacy, access, price, and Approach A–D* | 8–12 forced choice sets of 2–3 profiles + **"None / stay with current tool"** opt-out | Complex to design/analyze; fatigue past 12 tasks; requires orthogonal/D-efficient design |
| **Payment-card / BDM auction (pilot)** | Closer to incentive-compatible WTP in future authorized trials | Real commitment/deposit with refundable terms | Requires legal/payment readiness & ethics approval (Phase 06/17 only) |

### Example Neutral DCE Attribute Skeleton (Values to Be Calibrated *After* Qualitative Wave)
- **Format:** Ordinary 2D web/app | Standalone 3D viewer | Connected 3D app | Persistent shared world
- **Access & load:** Instant browser (<20 MB) | App install (500 MB) | Dedicated PC/headset
- **Privacy mode:** Guest/anonymous | Separate work/personal profiles | Single persistent profile
- **Support/remedy:** Self-service only | Accountable live human + refund guarantee
- **Price tier:** Free (ad-free limits) | [Anchor L] | [Anchor M] | [Anchor H] *(in local currency; calibrated from actual comparable spend — NEVER invented globally!)*

---

## 4. Empty Response Storage Contract

No responses exist. Future authorized data collection must store raw anonymized records externally in encrypted storage — **never** inside Git — and publish only aggregated, k-anonymized tables ($k \ge 5$ per cell) with full denominators and missing-response counts.
