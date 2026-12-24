# Report 09 — Consumer Adoption, Onboarding Friction and Migration Analysis (Corrected v2)

> **Scope (Section 18):** Models onboarding attrition (`STG-01..STG-06` in [`adoption_migration_funnel.csv`](../analysis/adoption_migration_funnel.csv)) and links consumer migration sensitivity shocks cleanly to our reconstructed `v2` Geo-PPP sizing baseline (`\$360.454M` Base SAM / `\$3.960M` Base Yr-5 SOM in [`market_sizing_sensitivity.csv`](../analysis/market_sizing_sensitivity.csv)).

---

## 1. Six-Stage Consumer Attrition Funnel (`STG-01..STG-06`)

| Funnel Stage | Active Gamer | Mainstream Non-Gamer | High-Consideration Shopper | Enrolled STEM Student | Primary Attrition Mechanism |
|---|---|---|---|---|---|
| **STG-01** Exposed Reaches Web/App Link | `100%` | `100%` | `100%` | `100%` | Initial ad, store share, WhatsApp link, or LMS module click. |
| **STG-02** Passes Device & Speed (`>=4GB / >=15Mbps`) | **`72%`** | **`48%`** | **`58%`** | **`78%`** | Budget Android (`GEO-LMI 32%` pass), weak cellular speeds, and corporate firewall blocks drop 22%–52%. |
| **STG-03** Clears Account & Avatar Gate | **`46%`** | **`16%`** | **`44%`** | **`52%`** | Mandatory avatar builder prior to value loses `~67%` of surviving non-gamers (`48% -> 16%`). Zero-login URL preview / LTI SSO preserves B2B/Edu volume. |
| **STG-04** Completes First Meaningful Activity | **`28%`** | **`8%`** | **`31%`** | **`41%`** | Concrete goals (furniture sizing, assigned STEM lab) vastly outperform unguided world wandering. |
| **STG-05** Day-30 Organic Voluntary Return | **`5.5%`** | **`1.2%`** | **`3.5%`** | **`4.5%`** | Incumbent Discord/WhatsApp friend locks and fast 2D checkout curb unprompted returns. |
| **STG-06** 12-Month Net Payer / SaaS Rate | **`0.8%`** | **`0.1%`** | **`1.4%`** (B2B attributed) | **`2.2%`** (Inst. seats) | Solo mainstream social pays minimally (`0.1%`); targeted utility/institutional lanes convert `14x–22x` more reliably. |

---

## 2. Why Gaming Audiences Do Not Automatically Migrate

1. **Squad Social Lock-In:** Groups stay in *Discord / PUBG / Free Fire* unless all friends move together.
2. **Sunk Cosmetics & Progress:** Locked skins, ranks (`LoL`, `Fortnite`, `GTA Online`) act as switching walls.
3. **Combat Loop Gap:** Stripping combat/story leaves utility worlds flat to adrenaline gamers (`INST-02A` tests this explicitly).

---

## 3. Reconciled `v2` Geo-PPP Sensitivity Shocks (`SENS-01..SENS-06`)

Measured directly against reconstructed `v2` Base (`\$360.454M` SAM / `\$3.960M` Year-5 SOM):

| Sensitivity Case | Driver Shock | Adjusted `SAM` (`\$M`) | Adjusted `Yr-5 SOM` (`\$M`) | Delta vs. `v2` Base (`%`) |
|---|---|---|---|---|
| **SENS-01 Baseline** | Unshocked `v2` Geo-PPP Base Trajectory | `\$360.454M` | **`\$3.960M`** | `0.00%` |
| **SENS-02 Budget Android & LMI Drop** | `-35%` consumer/creator SAM under mobile/4GB latency | `\$252.689M` | **`\$2.897M`** | **`-26.85%`** |
| **SENS-03 Zero Friend-Graph Migration** | `-60%` consumer social (`SEG-01`) capture | `\$360.454M` | **`\$2.888M`** | **`-27.06%`** |
| **SENS-04 Mandatory 3D Avatar Retail Gate** | Shoppers bounce on avatar login before 3D inspect (`SEG-02`) | `\$330.008M` | **`\$2.960M`** | **`-25.25%`** |
| **SENS-05 B2B 3D & LTI Lab Breakout** | `+75%` Day-90 retention/capture expansion across `SEG-02/03` | `\$386.939M` | **`\$6.339M`** | **`+60.08%`** |
| **SENS-06 Deeper GEO-LMI Mix Shift** | Heavy India/SEA weighting cuts realized blended ARPU (`-30%`) | `\$266.834M` | **`\$3.045M`** | **`-23.11%`** |

> **Key Operational Lesson:** Notice that `SENS-05` (`\$6.339M` Year-5 SOM) is the single sensitivity pathway that generates enough contribution (`+\$2.4M–\$2.8M`) to push cleanly past `\$2.15M` Base Fixed OpEx into cash-positive territory—confirming why validation MUST test B2B/Institutional utilities first!


---

## 4. Complete 10-Stage Consumer Lifecycle, Network Effects & Repeat-Usage Model (`Section 10 Integration`)

Reconciling the `6`-stage market-sizing funnel (`STG-01..06`) directly into the complete **`10`-stage operational lifecycle (`LC-01..LC-10`)** inside [`consumer_lifecycle_10stage_model.csv`](../data/consumer_lifecycle_10stage_model.csv) proves **how merchants, universities, creators, and communities import their own users without expensive consumer ad burn**:

| Stage ID | Lifecycle Stage (`Mapped to STG`) | Observable Action & Audience-Import Mechanism | Measurable KPI Indicator (`Benchmarked Anchor`) | Primary Attrition Wall (`Must Defend`) |
|---|---|---|---|---|
| **`LC-01`** | **Discovery** (`STG-01`) | Merchant store `3D View` tag, WhatsApp invite, `Canvas` syllabus embed, or Discord creator promo imports partner's *own* audience | Partner-surface CTR (`Shopify/LMS/WhatsApp`, `SRC21-62/63`) | Paid B2C plaza ads burning `55%+` CAC (`COM-01` deficit) |
| **`LC-02`** | **First Visit** (`STG-02`) | Zero-install browser URL opens `<22 MB` progressive WebGL or `2D` fallback across `4GB` mobile/Chromebooks | `t_interactive_ms`, `<=22 MB` load completion (`32%–84%` pass by Geo) | Native APK gates (`-50%+`) or `4GB` thermal lag (`SENS-02` `-26.85%`) |
| **`LC-03`** | **First Useful Experience** (`STG-03/04`) | Completes target inspection, anatomy rotation, or room preview **prior to signup or avatar builder** | Guest Task Completion Rate (`Target >40%` B2B vs `8%–16%` non-gamer) | Forced avatar setup pre-utility (`STG-03` kills **`~67%`** non-gamers) |
| **`LC-04`** | **Account Creation** (`STG-03/04`) | Saves room measurements, shopping cart fit, or graded lab output via `1`-tap Passkey or `LTI SSO` | Post-Utility Sign-Up Rate (`Shop Pay` / `LTI` pattern) | Lengthy forms or `<18` unvetted registration (`DPDP §9 / COPPA`) |
| **`LC-05`** | **First Meaningful Interaction** (`STG-04`) | Annotates CAD/furniture, partners on STEM experiment, or enters moderated friend voice room | Multi-User Co-Session Rate & Mute/Report safety health | Empty lobbies or public voice griefers (`VRChat` non-group chaos) |
| **`LC-06`** | **First Purchase / Commitment** (`STG-06`) | Buys item via external **Merchant-Direct `Stripe/Razorpay/UPI` (`PS01`)**, hires creator, or renews LTI PO | Attributed Conversion (`%`), `GMV` vs `87.5%/92%` retained payout | Unfamiliar proprietary checkout escrow scams (`SENS-04` `-25.25%`) |
| **`LC-07`** | **Second Visit** (`STG-05`) | Voluntarily returns within `7–30` days without promo bribes (check saved room, follow-up syllabus lab, scheduled meetup) | **Day-7 & Day-30 Organic Return** (`3.5%–5.5%` organic cohorts) | One-off tour novelty with nothing persistent left behind (`RB-09`) |
| **`LC-08`** | **Repeat Usage** (`STG-05`) | Develops episodic shopping/study cadence or weekly friend club night (`Shop App` cross-store discovery) | `WAU/MAU` stickiness (`avoiding daily avatar exhaustion SRC21-61`) | Artificial daily login chores causing screen/notification fatigue |
| **`LC-09`** | **Community Formation** (`STG-05/06`) | `1` paying club host (`COM-02`) unlocks room for `6–12` friends; faculty & `Group-Plus` mods run regular sessions | Moderated Group `90-Day` Survival (`62%` `COM-02` / `82%` `COM-04`) | Open mixed-age plazas pushing `T&S` moderation past `22%–35%` rev |
| **`LC-10`** | **Long-Term Engagement** (`STG-06`) | Cross-world identity (`NexNodes`), portable assets (`A20` inside `NexEngine`), B2B renewals & opt-in `NexWorld` districts | Annual Logo Retention (`72%–82%` B2B), `NRR` & Asset Reuse | Artificial land scarcity (`-95%`), closed lock-in, or bloated Fixed OpEx |
