# Report 09 — Consumer Adoption, Onboarding Friction and Migration Analysis

> **Central Question (Section 18):** What actually happens between the moment a gamer, social user, or ordinary non-gamer sees a NexUP link and Day 365—and why will gamers NEVER migrate automatically?
> **Modelled Tables:** [adoption_migration_funnel.csv](../analysis/adoption_migration_funnel.csv) · [market_sizing_sensitivity.csv](../analysis/market_sizing_sensitivity.csv)

---

## 1. Six-Stage Consumer Attrition Funnel (`STG-01..STG-06`)

Comparing four real consumer cohorts per `100` initial link exposures inside [adoption_migration_funnel.csv](../analysis/adoption_migration_funnel.csv) isolates exactly where users quit:

| Funnel Stage | Active Gamer | Mainstream Non-Gamer | High-Consideration Shopper | Enrolled STEM Student | Primary Attrition Mechanism |
|---|---|---|---|---|---|
| **STG-01** Exposed Reaches Link | `100%` | `100%` | `100%` | `100%` | Initial ad, store share, SMS/WhatsApp link, or LMS module click. |
| **STG-02** Device & Speed Pass (`>=4GB RAM / >=15Mbps`) | **`72%`** | **`48%`** | **`58%`** | **`78%`** | Budget Android (`India / SEA / LATAM`), weak cellular speeds, and corporate firewall blocks strip ~22%–52% early (`DEV-01 / GSMA`). |
| **STG-03** Clears Account & Avatar Gate | **`46%`** | **`16%`** | **`44%`** | **`52%`** | **Mainstream Death Trap:** Mandatory signup + mandatory 3D avatar builder prior to seeing value eliminates `~67%` of surviving non-gamers (`48% -> 16%`)! Only **zero-login direct URL previews / LMS LTI SSO** protect shopper and student cohorts. |
| **STG-04** Completes Meaningful First Activity | **`28%`** | **`8%`** | **`31%`** | **`41%`** | Goal-oriented tasks (inspecting dimensions of a sofa or finishing an assigned lab) convert far better than aimless plaza walking. |
| **STG-05** Day-30 Organic Voluntary Return | **`5.5%`** | **`1.2%`** | **`3.5%`** | **`4.5%`** | **Cold-Start Gravity:** Friends stay on Discord/WhatsApp; routine buys return to Amazon/Flipkart; students log in only when assigned graded modules. |
| **STG-06** 12-Month Net Payer / SaaS Rate | **`0.8%`** | **`0.1%`** | **`1.4%`** (B2B attributed) | **`2.2%`** (Inst. seats) | Solo mainstream social monetization hovers near `0.1%`; targeted commerce/institutional utility delivers `14x–22x` higher paying efficiency. |

---

## 2. Why Existing Gamers Will NOT Automatically Migrate

Treating `Roblox (127M DAU)`, `Free Fire (666M QAU)`, `Fortnite (75M+ MAU)`, `Minecraft (140M–155M MAU)`, or `GTA VI` players as an easy acquisition pool ignores four structural moats:
1. **Social Graph Lock-In:** A `PUBG` or `Discord` squad migrates *together or not at all*; losing `2 of 5` friends keeps the group locked in their existing channel.
2. **Sunk Inventories & Rank Prestige:** Years of unlocked `GTA Online` garages, `LoL` skins, and `Fortnite` lockers represent high psychological switching costs.
3. **Gameplay Loop Deficit:** Without competitive combat mechanics, ranked ladders, or Rockstar-scale storytelling, a utility-oriented `NexWorld` city feels empty to action gamers within `15 minutes`.
4. **Performance Benchmark Risk:** On mid/low phones, poorly optimized user-generated scenes suffer frame drops vs battle-tested `Free Fire` native builds (`GM-02`).

---

## 3. Reproducible Sensitivity Analysis (`SENS-01..SENS-06`)

Using [market_sizing_and_demand_model.py](../analysis/market_sizing_and_demand_model.py) against Base (`\$625.95M` SAM / `\$7.194M` Year-5 SOM):

| Sensitivity Case | Driver Shock | Adjusted SAM (`\$M`) | Adjusted Year-5 SOM (`\$M`) | Delta vs. Base (`%`) |
|---|---|---|---|---|
| **SENS-01 Baseline** | Unshocked Base Scenario | `\$625.950M` | **`\$7.194M`** | `0.00%` |
| **SENS-02 Budget Android Mobile Drop** | `-35%` consumer `SEG-01/02` SAM from WebGL/RAM failure | `\$426.807M` | **`\$5.086M`** | **`-29.30%`** |
| **SENS-03 Zero Friend-Graph Migration** | `-60%` consumer social `SEG-01` capture (`-50% SEG-02`) | `\$625.950M` | **`\$5.170M`** | **`-28.14%`** |
| **SENS-04 Mandatory 3D Avatar Commerce Gate** | Consumers reject avatar login before retail inspect (`SEG-03`) | `\$576.338M` | **`\$5.129M`** | **`-28.71%`** |
| **SENS-05 Strong B2B & Lab Breakout** | Verified 3D return drop & LTI adoption (`+85% SEG-03/04`) | `\$662.961M` | **`\$11.749M`** | **`+63.32%`** |
| **SENS-06 Emerging-Market PPP Compression** | `-40%` consumer tier ARPU in India/SEA/LATAM mix | `\$446.400M` | **`\$5.545M`** | **`-22.92%`** |

> **Strategic Insight:** Notice how **blocking 3D utility behind forced avatars (`SENS-04`: `-28.71%`) damages Year-5 SOM nearly as much as failing to crack friend social graphs (`SENS-03`: `-28.14%`)**. Conversely, proving verified B2B commerce and institutional lab ROI (`SENS-05`) adds **`+63.32%` upside** even before mainstream consumer social adoption stabilizes.
