# Report 06 — Global Consumer Segmentation, Device Accessibility & Market Sizing (Corrected v2)

> **v2 Audit Corrections Applied (`P21-CORR-01..03`):** Replaced v1's repeated `6,150.0M` internet-user TAM column ([preserved v1 baseline](../data/market_sizing_v1_preserved.csv)) with **five independently justified non-overlapping segment denominators**, stratified across **three Geographic & PPP pricing tiers (`GEO-HI 1.00x`, `GEO-UMI 0.38x`, `GEO-LMI 0.15x`)**, explicitly separating **Active Individuals, Paying Individuals, Paying Organizations, Institutional Seats, and Gross GMV Context**.
> **Generated Outputs:** [market_sizing_tam_sam_som.csv](../data/market_sizing_tam_sam_som.csv) · [market_sizing_geo_ppp_breakdown.csv](../data/market_sizing_geo_ppp_breakdown.csv) · [market_sizing_v1_vs_v2_comparison.csv](../analysis/market_sizing_v1_vs_v2_comparison.csv) · [global_market_segmentation.csv](../data/global_market_segmentation.csv) · [device_accessibility_matrix.csv](../data/device_accessibility_matrix.csv)

---

## 1. Ten-Region Segmentation & Geographic PPP Stratification

Rather than applying Western `$10–$38/mo` consumer or `$100/mo` B2B pricing globally, [`market_sizing_and_demand_model.py`](../analysis/market_sizing_and_demand_model.py) maps the `10` tracked markets (`MKT-01..10`, `SRC21-20..36`) into three exhaustive regional PPP tiers:

| Geo-PPP Tier | Representative Markets | Consumer / Org Share | PPP Price Index | Device & Speed Pass | Base `SAM` Net Rev (`\$M`) | Base `Yr-5 SOM` (`\$M`) |
|---|---|---|---|---|---|---|
| **`GEO-HI`** (`High-Income`) | US (`324M`), UK (`68.5M`), EU (`199M` tracked players), JP (`107M`), KR (`50.6M`), GCC | `22%` Ind / `45%` Orgs | **`1.00x`** | `84%` Ind / `78%` Orgs | **`\$266.643M`** (`74.0%`) | **`\$3.0425M`** (`76.8%`) |
| **`GEO-UMI`** (`Upper-Middle`) | Brazil (`239 Mbps` mobile) / LATAM Core, ASEAN-UMI, Rest UMI | `28%` Ind / `30%` Orgs | **`0.38x`** | `58%` Ind / `52%` Orgs | **`\$69.984M`** (`19.4%`) | **`\$0.7009M`** (`17.7%`) |
| **`GEO-LMI`** (`Mobile-First`) | India (`1.03B` conn; `1.133B` TRAI vs `49M` wired; `~₹8/GB`), Indonesia (`45 Mbps` mobile), Developing | `50%` Ind / `25%` Orgs | **`0.15x`** | `32%` Ind / `34%` Orgs | **`\$23.827M`** (`6.6%`) | **`\$0.2165M`** (`5.5%`) |

*Notice the decisive strategic consequence:* While `GEO-LMI` (`India` / `ASEAN-LMI`) represents `50%` of eligible individual population volume, low `0.15x` PPP affordability (`₹149/mo` / `₹1,499/mo`) plus `32%` device/connectivity reliability yields **`~74%–77%` of Base SAM and Year-5 net platform revenue originating inside `GEO-HI`**.

- **10-Market Country Rollup Reconciliation (`A02`):** [`market_sizing_country_rollup.csv`](../data/market_sizing_country_rollup.csv) (`33` rows across all `3` scenarios) explicitly disaggregates the three PPP tiers back onto all `10` tracked markets (`MKT-01..10`) without changing tier totals (`US` `\$101.32M` SAM / `\$1.1562M` Base Yr-5 SOM; `EU Tracked` `\$69.33M` / `\$0.7911M`; `UK` & `Japan` `\$26.66M` / `\$0.3043M` each; `Brazil/LATAM Core` `\$31.49M` / `\$0.3154M`; `India` `\$14.77M` / `\$0.1342M`), linked directly to `adoption_migration_funnel.csv` (`A04`).

---

## 2. Device Accessibility Ceiling Across 9 Categories (`DEV-01..10`)

- **Accessible Web Entry (`2026`):** Mid/Flagship Android (`6GB+`), `iPhone Safari`, `Windows iGPU Laptops` (`76%` desktop traffic), `macOS` (`16%` desktop), and `Tablets` (`52.8% Android / 47.1% iPadOS`, strong for pinch-rotate CAD/labs, poor for walking simulators) allow zero-install URL access.
- **Fallback-Required Constrained Tier (`DEV-01` Budget `<= \$150` `4GB` Android):** Suffers thermal throttling past `10–15 min` of continuous WebGL and storage drops; mandates progressive `<22 MB` / clean 2D fallback (`A23`).
- **Secondary / Deferred (`DEV-07/09/10`):** `Smart TVs` (`>1B` households) remain strictly passive video screens (`<2 GB` usable RAM, D-pad remote); `Consoles` (`PS5 >100M`, `Switch 2 ~26.3M`) face 30% fees & `GTA VI` graphic bars; `Steam VR` stays at **`~1.5%–1.8%` of Steam gamers** (`SRC21-53`).

---

## 3. Independently Reconstructed 5-Segment Sizing (`TAM -> SAM -> SOM`)

Each segment uses its own non-overlapping universe (`SRC21-18/40/45/48/54`) — **never adding individual users (`SEG-01`) and organizations (`SEG-02..05`) into a single merged headcount**:

| Customer Segment (`Separated Unit`) | Base `TAM` Eligible Universe | Base `TAM` Net Rev (`\$M`) | Base `SAM` Net Rev (`\$M`) | Base `Yr-5 SOM` Scale | Base `Yr-5 SOM` Net Rev (`\$M`) | Base Gross `GMV` Context |
|---|---|---|---|---|---|---|
| **SEG-01 · Individual Consumers** (`Adult 18+ multi-app social`) | `2,718.0M` adults | `\$1,492.495M` | `\$221.281M` | `2.2746M` Active / `81.9k` Payers | **`\$1.6596M`** | `\$1.6596M` |
| **SEG-02 · Commercial Merchants** (`Dimensional retail orgs`) | `4.20M` stores | `\$363.787M` | `\$86.989M` | **`1.623k` Paying Merchants** | **`\$1.3918M`** | `\$17.3977M` |
| **SEG-03 · Educational Institutions** (`UNESCO 269M x STEM`) | `22k` insts / `100.0M` seats | `\$132.330M` | `\$33.504M` | **`9` Orgs (`k` scale) -> `42.62k` Paid Seats** | **`\$0.6701M`** | `\$0.6701M` |
| **SEG-04 · Event Organizers** (`Ticketed concerts/conf/workshops`) | `1.25M` organizer entities | `\$39.098M` | `\$7.699M` | **`0.228k` Paying Organizers** | **`\$0.0847M`** | `\$0.5505M` |
| **SEG-05 · Creator & Service Businesses** (`GS ~4% pro + tutors`) | `2.40M` monetizing creators | `\$48.794M` | `\$10.981M` | **`0.827k` Paying Studios/Pros** | **`\$0.1537M`** | `\$1.2299M` |
| **Total Non-Overlapping Portfolio (`Base`)** | *Never mixed* | **`\$2,076.504M`** | **`\$360.454M`** | `2.2746M` Ind + `2.688k` Orgs + `42.62k` Seats | **`\$3.9599M`** | **`\$21.5078M`** |

### Scenario Totals & Exact `v1 -> v2` Delta Comparison ([`market_sizing_v1_vs_v2_comparison.csv`](../analysis/market_sizing_v1_vs_v2_comparison.csv))

| Scenario | `v1` Preserved SOM (`\$M`) | `v2` Corrected `TAM` (`\$M`) | `v2` Corrected `SAM` (`\$M`) | `v2` Corrected `Yr-5 SOM` (`\$M`) | `v2` Gross `GMV` (`\$M`) | `v2 - v1` SOM Change |
|---|---|---|---|---|---|---|
| **Conservative** | `\$0.540M` | `\$934.1518M` | `\$104.1137M` | **`\$0.3993M`** (`426k` Ind, `320` Orgs, `6.35k` Seats) | `\$2.1159M` | `-\$0.141M` (`Geo-PPP & org pass cut`) |
| **Base** | `\$7.194M` | `\$2,076.5035M` | `\$360.4541M` | **`\$3.9599M`** (`2.275M` Ind, `2,688` Orgs, `42.62k` Seats) | `\$21.5078M` | `-\$3.234M` (`GEO-UMI/LMI 0.38x/0.15x`) |
| **Optimistic** | `\$70.878M` | `\$4,698.2537M` | `\$1,131.7159M` | **`\$29.9099M`** (`8.491M` Ind, `17,156` Orgs, `245.51k` Seats) | `\$170.8778M` | `-\$40.968M` (`Removed flat HI price bias`) |

> *Correction Note (`P21-CORR-01/02`):* Applying empirical Geo-PPP haircuts reduced Year-5 Base net platform revenue by `45.0%` (`\$7.194M -> \$3.960M`) and separated individual consumers cleanly from commercial organizations (`Merchants`, `Institutions`, `Event Organizers`, `Creator Businesses`).
