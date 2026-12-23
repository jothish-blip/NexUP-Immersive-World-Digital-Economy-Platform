# Report 06 — Global Consumer Segmentation, Device Accessibility & Market Sizing

> **Purpose (Sections 12, 13 & 17):** Prevents treating "3.70B gamers" or "6.15B internet users" as a single addressable wallet. Models `10` major geographic markets, `9` consumer device classes, and a strictly **deduplicated, reproducible Python bottom-up TAM -> SAM -> SOM (`Conservative / Base / Optimistic`)** using **Net Recognized Platform Revenue (`Ex-GMV`)**.
> **Generated Outputs:** [global_market_segmentation.csv](../data/global_market_segmentation.csv) · [device_accessibility_matrix.csv](../data/device_accessibility_matrix.csv) · [market_sizing_tam_sam_som.csv](../data/market_sizing_tam_sam_som.csv) · [market_sizing_and_demand_model.py](../analysis/market_sizing_and_demand_model.py)

---

## 1. Ten-Region Global Consumer Segmentation (Section 12)

Market readiness differs radically between emerging mobile-first UPI/QR economies and high-ARPU broadband desktop nations (`SRC21-03/04/15/16/17/18/19/20`):

| Region / Market | Verified Connectivity & Gaming Footprint | Payment & Device Reality | NexUP Addressability & Demand Certainty |
|---|---|---|---|
| **India (`MKT-01`)** | `1.03B` internet (`70.0%` pop; `958M` IAMAI active, `57%` rural); `1.13B` TRAI (`1.08B` wireless vs `49M` wired); `131.77 / 59.07 Mbps`; `~555M` post-RMG gamers (`\$1.5B` rev, `25%` payers) | Budget/Mid Android dominant; **80%+ UPI frictionless**; acute PPP wall (`~₹8/GB`, consumer micro-sachets `₹5–₹49`, mass OTT bundled) | **Priority 1 supply/pilot testbed** for low-cost B2B & vocational LTI; **Consumer paid sub demand (`>=₹149/mo`) remains D0 & risky**. |
| **United States (`MKT-02`)** | `324M` internet (`93.1%`); `154.48 / 285.59 Mbps`; `212M+` players (`NA \$57.1B` Newzoo; `avg age 37`); `26%` YouGov past-yr virtual world exposure | Multi-device high-income (`iPhone`, `Win/Mac`, `Console`); strong B2B 3D/EdTech spend vs high consumer SVOD churn | **Priority 2 highest-ARPU B2B commercialization target** (3D furniture/auto retail + higher-ed STEM + creator tools). |
| **United Kingdom (`MKT-03`)** | `68.5M` internet (`97.8%`); `68.55 / 143.83 Mbps`; **`£8.76B` games market (`+7.4%` UKIE)** | Mature cards/Apple Pay; stringent **Online Safety Act / Ofcom Children's Codes** | Strong English higher-ed/retail B2B tier; minor protection rules mandate strict `<18` gating. |
| **European Union (`MKT-04`)** | `199M` players across `16` tracked European markets (`€29.7B`, `91%` digital, `82%` mobile/tablet); e.g., Germany `70.54 / 98.33 Mbps` | Strict **GDPR**, **DSA**, & mandatory **EU EAA June 2025** accessibility on web services | Viable high-ARPU B2B & museum/ed sector **strictly post-GDPR & EAA semantic compliance (`A24`)**. |
| **China (`MKT-05`)** | `1.30B` internet (`91.6%`); `164.94 / 214.34 Mbps`; **`683M` domestic gamers / `CNY 350.79B (~ \$50B)`** | WeChat/Douyin super-app ecosystem + strict NPPA foreign content/data localization barriers | **Priority 10 (Deferred)**—super-app incumbents & regulatory gates block early startup entry. |
| **Japan (`MKT-06`)** | `107M` internet (`87.0%`); **`~JPY 2.59T (~ \$16B)`** games; `~68%` iOS tablet share | Console (`Switch 2` / `PS5`) + strong VTuber/anime fandom loyalty | Niche creator/VTuber upside; demands native Japanese quality & IP partnerships. |
| **South Korea (`MKT-07`)** | `50.6M` internet (`97.9%`); top symmetric fiber; **`~KRW 23.85T (~ \$17B)`** (`7.2%` global) | High mobile/PC-bang density & prior `ZEPETO` social familiarity | Strong benchmark for creator/avatar commerce once multi-language parity matures. |
| **Southeast Asia (`MKT-08`)** | `500M+` internet (`ID 230M / 80.5%`, `45.01 / 39.88 Mbps`); **GMV `\$305B–\$368B`**; **`~25%` video-commerce share** | Cross-border QR payments; overwhelmingly mobile Android (`Free Fire` core) | Strong live-video commerce appetite; requires ultra-lightweight mobile web before 3D cities. |
| **Middle East (`MKT-09`)** | GCC `95%–99%` (`SA 34.4M / 99%`, `194.49 / 126.35 Mbps`); MENA/MEA **`~550M–640M` players / `\$8.6B` (`ME >\$5B`)** | High AOV retail + sovereign digital/event transformation budgets | High-value partner event & luxury real-estate/retail showroom opportunity (EN/AR). |
| **Latin America (`MKT-10`)** | Brazil mobile leader (`239.43 / 206.35 Mbps`); **`335M–394M` players / `\$9.3B`** (`>58%` mobile) | `Brazil Pix` instant payments + Android-dominant (`72%` Android tablet share) | High engagement & mobile appetite yet low USD ARPU (`Free Fire` cohort) requires `<22 MB` web core first. |

---

## 2. Device Accessibility & Affordability Ceiling (Section 13)

Across all `10` tracked device profiles covering all `9` requested categories ([device_accessibility_matrix.csv](../data/device_accessibility_matrix.csv)):
- **Viable Core Entry (`2026`):** **Mid/Flagship Android (`6GB+`)**, **iPhone Safari**, **Windows Standard Laptops (`76%` desktop web)**, **macOS (`16%` desktop)**, and **Tablets** (especially for pinch-rotate 3D models/labs, *not* twin-stick city walking) provide instant browser link entry.
- **Constrained Fallback Only (`DEV-01` Budget `<= \$150` `4GB` Android):** `Sub-\$100` shipments fell `-59% YoY` (`Phase 04`), and `4GB` devices overheat within `10–15 min` of heavy WebGL; consumers tolerate clean 2D/minimal-poly views **only if payload stays `<22 MB` (`A23`)** rather than forced native APK downloads.
- **Unsuitable Primary Entry (`DEV-07/09/10`):**
  - **Smart TVs (`>1B` households):** `5-button` D-pad remotes and `<2 GB` SoC RAM support **passive 4K concert/event companion streams only**, never interactive world walking.
  - **Consoles (`PS5 >100M`, `Switch ~157M`, `Switch 2 ~26.3M`):** Certification walls, `30%` cuts, and `GTA VI` graphic expectations make consoles poor early-stage utility browsers.
  - **XR Headsets:** Steam VR sits at **`1.5%–1.8%` of PC gamers** even late in 2026 (`Steam Frame` + `Quest`), proving VR must remain strictly optional—never required.

---

## 3. Deduplicated Bottom-Up Market Sizing (`TAM -> SAM -> SOM`)

Why naive "Gaming + Social + E-Commerce = Trillions" claims fail (`Section 17`): a person playing `Free Fire`, messaging on `WhatsApp`, and buying shoes on `Amazon` is **one individual with one monthly disposable budget**—not three separate new customers. Furthermore, counting a `\$1,000` physical sofa sale (`GMV`) inside NexUP software revenue misstates platform economics by `20x–50x`.

Recomputed deterministically by [market_sizing_and_demand_model.py](../analysis/market_sizing_and_demand_model.py) across **unique human internet headcounts** and **five non-overlapping Net Platform Revenue tranches (`Ex-GMV`)**:

| Metric (Deduplicated Across `6,150.0M` Internet Users) | Conservative | Base | Optimistic |
|---|---|---|---|
| **Device & Broadband Eligible Base (`>=4GB / >=15 Mbps / Paid Rail`)** | `2,337.0M` (`38%`) | `3,075.0M` (`50%`) | `3,813.0M` (`62%`) |
| **Deduplicated Serviceable Addressable Users (`SAM Users`)** | **`233.70M`** (`10%` fit) | **`492.00M`** (`16%` fit) | **`915.12M`** (`24%` fit) |
| **Obtainable Year-5 Active Users (`SOM Active`)** | **`0.5843M`** (`0.25%`) | **`3.6900M`** (`0.75%`) | **`18.3024M`** (`2.00%`) |
| **Obtainable Year-5 Blended Paying Users (`SOM Payers`)** | `0.0204M` (`3.5%`) | `0.2030M` (`5.5%`) | `1.4642M` (`8.0%`) |
| **TAM — Net Platform Revenue (`5` Clean Tranches)** | **`\$624.0M`** | **`\$2,034.3M`** | **`\$6,015.6M`** |
| **SAM — Net Platform Revenue (Device/UX/Non-Crypto Filtered)** | **`\$138.552M`** | **`\$625.950M`** | **`\$2,411.792M`** |
| **SOM Year-5 — Net Platform Revenue (Realistic Capture)** | **`\$0.540M`** | **`\$7.194M`** | **`\$70.878M`** |

### Five-Tranche Breakdown (`Base Scenario`: `\$2,034.3M` TAM / `\$625.95M` SAM / `\$7.194M` Year-5 SOM)
1. **SEG-01 Consumer Social, Avatar Identity & Club Passes** (`3.8%` payer @ `\$22/yr` PPP blended): TAM `\$1,254.0M` -> SAM `\$376.2M` -> SOM Yr-5 **`\$2.822M`**
2. **SEG-02 Consumer Ticketed Virtual Events & Culture** (`1.8%` payer @ `\$12/yr` take): TAM `\$205.2M` -> SAM `\$51.3M` -> SOM Yr-5 **`\$0.385M`**
3. **SEG-03 Assisted 3D Commerce (B2B SaaS + Attributed Commission, Ex-GMV)**: TAM `\$405.0M` -> SAM `\$141.75M` -> SOM Yr-5 **`\$2.835M`** (`~3,150` global merchant accounts—aligning directly past Phase 06/16/19/20 break-even bounds!)
4. **SEG-04 Interactive Higher-Ed / Vocational STEM Labs (`Net SaaS`)**: TAM `\$94.5M` -> SAM `\$30.24M` -> SOM Yr-5 **`\$0.756M`**
5. **SEG-05 Creator Studios & Hosted Space SaaS (Non-Speculative)**: TAM `\$75.6M` -> SAM `\$26.46M` -> SOM Yr-5 **`\$0.397M`**

> **Critical Market Sizing Contrast:** Equating `\$216.9B` global gaming consumer spend to NexUP overstates NexUP's non-game net addressable TAM by **`>100x`**. Even inside our Base Scenario, **`SEG-03` + `SEG-04` (B2B 3D Commerce + Institutional STEM Labs)** contribute **`\$3.591M` (`49.9%`) of Year-5 obtainable net revenue** while carrying vastly higher Day-90 retention certainty than cold-start consumer worlds.
