# Phase 21 — Source Quality, Evidence Hierarchy, and Limitations (Corrected v2)

## 1. Purpose and Classification Rules

All external and internal quantitative claims in Phase 21 map individually inside the unbundled `55`-row [sources.csv](sources.csv) (`SRC21-01..SRC21-55`, preserving [`sources_v1_preserved.csv`](sources_v1_preserved.csv) for audit lineage) and follow the NexUP Demand Evidence Hierarchy (`D0–D8`):

- **D0 (Founder Hypothesis):** Proposed NexUP ecosystem claim with zero external NexUP-specific proof (`all direct consumer & merchant conversion assumptions remain D0`).
- **D1–D2 (Stated Interest / Documented Problem):** Weighted surveys (`YouGov` 2025 US poll), community critiques, and digital friction evidence.
- **D3–D4 (Existing Workaround / Expenditure):** Audited consumer/B2B spend (`Spotify`, `Netflix`, `Shopify` stores, `UNESCO`/`Labster` procurement, `UPI`).
- **D5 (Comparable Immersive Adoption):** Observed behavior inside comparable platforms (`Roblox`, `Free Fire`, `Fortnite/UEFN`, `Minecraft`, `Second Life`, `VRChat`, `Horizon Worlds`, `Decentraland`). Neither gaming scale nor historical VR closures automatically prove or disprove NexUP.
- **D6–D8 (Direct NexUP Action / Payment / Retained Usage):** **ZERO (`0`) rows validated** (`ZERO PRIMARY FIELDWORK EXECUTED`).

## 2. Specific Evidence Verification Audits (`P21-CORR-05..09`)

1. **GTA VI Launch Estimates (`SRC21-06 / 07 / 08`):** Verified directly against Take-Two Investor Relations ([ir.take2games.com/node/32701](https://ir.take2games.com/node/32701)): **`\$3.79B` day-one worldwide retail sales (`32.5M` pre-release units through Nov 19, 2026) is Take-Two's own official company launch estimate**, whereas earlier third-party trackers (`getcompound.ai / Sensor Tower`) projected only `~\$1.65B–\$2.36B` (`17M` digital pre-orders). Corrected v1's misattribution.
2. **Roblox FY2025 Profitability & DAU Split (`SRC21-01 / 02 / 03`):** Form 10-K (`filed Feb 11, 2026`) reports `127M` full-year average DAU (`Q4 2025` surged to `144M` DAU, `+69% YoY`), `123.9B` engaged hours, `\$6,788.43M` bookings, `\$4,890.55M` GAAP revenue, `\$1,503.1M` DevEx (`30.7%` of revenue), AND a **consolidated GAAP Net Loss of `-\$1,065.1M` (`-\$1.07B`)**—proving massive scale does not guarantee GAAP profit when infrastructure, R&D, and `<18` safety burdens stack up.
3. **Free Fire / Garena Disambiguation (`SRC21-11 / 12`):** Sea Limited filings confirm Q4 2025 (`633.3M` QAU / `58.0M` QPU), Q1 2026 (`666.5M` QAU / `72.6M` QPU, `10.9%`), Q2 2026 (`666.3M` QAU / `68.1M` QPU, `10.2%`), Q3 2026 (`68.6M` QPU, `10.2%`), and FY25 Garena bookings (`\$2.9B`), showing `~89%–91%` of quarterly active combat players spend `\$0` in-quarter.
4. **Shopify 3D `+94%` Conversion Claim (`SRC21-45 / 46`):** Originating in Shopify's product changelog (`observational cohort comparisons`), `visuality.fr`'s methodological critique documents **severe selection bias** (furniture/luxury Plus merchants opting in), **conflation of inline 360 rotation vs AR**, confounding store copy/ad upgrades, and **zero peer-reviewed causal significance**. Retained strictly as a `D4-D5` conditional vendor benchmark requiring independent NexUP A/B testing (`INST-05`).
5. **Labster Virtual Lab Effect Sizes (`SRC21-48`):** Replaced unreviewed vendor marketing percentages (`89%`) with `Frontiers in Education / Psychology` (2025) peer-reviewed meta-analytic bounds (**pooled Hedges' `g ≈ 0.40–0.78`** when blended into structured coursework). Does not justify autonomous weekend consumer self-pay assumptions.
6. **Second Life GDP vs. Grid Concurrency (`SRC21-42 / 43`):** Separated Linden Lab operator press disclosures (`~\$650M` internal GDP, `\$1.1B+` payouts, `~10%` fee) from independent 2025 grid telemetry (`Daniel Voyager`: **`~25,000–45,000` average concurrency**, flat/softening trend, high registration-to-active drop).
7. **Netflix / Spotify Milestones (`SRC21-49 / 50`):** Recorded Spotify audited Q4 2025 (`751M MAU / 290M Paid / €2.9B TTM FCF`) alongside Netflix FY25 (`\$45.1B–\$45.2B` rev, `\$10.9B` net income, `315M–325M` reported milestone variants).

## 3. Clean Unbundled Architecture
Every URL in [`sources.csv`](sources.csv) (`55` rows) links directly to a verified publisher endpoint with zero search-proxy redirect strings.
