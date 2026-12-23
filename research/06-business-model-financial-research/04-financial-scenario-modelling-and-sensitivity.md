# 04 · Financial Scenario Modelling and Sensitivity Analysis

**Phase 06 · 23 December 2026 · Reproducible Stress Model (`model.py`).** Evaluates `12` full-company operating scenarios (`S01–S12`) and `21` parametric stress sweeps (`SW-*`) spanning pre-launch burn, modular growth, cloud pixel-streaming shocks, low occupancy, conversion/churn shocks, refund/clawback losses, fair payout compression, India localized pricing, and US/EU enterprise economics.

[Company Scenarios CSV](data/company_scenarios.csv) · [Sensitivity Matrix CSV](data/sensitivity_matrix.csv) · [Financial Model](model.py) · [Tariffs Dataset](data/tariffs.csv)

> **Epistemic Guardrail:** Pricing tariffs (`AWS`, `Cloudflare R2`, `LiveKit`, `Stripe`, `Razorpay`, `Shopify`, `Amazon IN`, `Netflix IN`) and comparator ratios (`SEC 10-K/20-F`) are **measured external benchmarks**; customer counts, conversion rates, occupancy rates, and NexUP revenue inputs inside `model.py` are **hypothetical operating scenarios (`D0`)** — **never revenue forecasts or validated profitability claims**.

---

## 1. Twelve-Scenario Company Financial Comparison (`Monthly USD · Model Outputs`)

| Scenario (`ID`) | Stage & Architecture | Monthly GTV | Customer Escrow Liability | Recognized Net Rev | Cloud Infra Cost | Partner / Creator COGS | Payment + Clawbacks | T&S + Support | Gross Margin % | Corp OpEx (`R&D+S&M+G&A`) | Monthly EBITDA / Burn | Runway (`$1M` Reserve) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`S01`** Pre-Launch (`$0`) | Zero Rev (`Approach C` lean) | `$0` | `$0` | **`$0`** | `$0.47` | `$0` | `$0` | `$5` | `0.0%` | `$25,000` | **`-$25,005`** | `40.0 mo` |
| **`S02`** Early Pilot Conserv. | `25` B2B + `2` Inst (`C`) | `$31,950` | `$7,588` | **`$3,665`** | `$21` | `$300` | `$153` | `$358` | `77.3%` | `$45,000` | **`-$42,166`** | `23.7 mo` |
| **`S03`** Early Modular Base | `120` B2B + `8` Inst + `300` Cons (`C`) | `$275,400` | `$66,096` | **`$28,718`** | `$456` | `$3,696` | `$1,655` | `$2,279` | `71.8%` | `$72,000` | **`-$51,369`** | `19.5 mo` |
| **`S04`** Growth Base (`Approach C`) | `1.5k` B2B + `45` Inst + `12k` Cons | `$4,901,250` | `$1,176,300` | **`$461,780`** | `$9,157` | `$65,703` | `$31,735` | `$30,464` | **`70.3%`** | `$322,000` | **`+$2,721`** | Self-sustain |
| **`S05`** Large Scale (`Approach C`) | `8k` B2B + `180` Inst + `95k` Cons (`WebGPU`) | `$36,594,000` | `$8,828,303` | **`$3,428,900`** | `$132,595` | `$462,511` | `$188,493` | `$196,834` | **`71.4%`** | `$2,010,000` | **`+$438,467`** | Self-sustain |
| **`S06`** Large Scale **GPU Shock (`D`)** | Same rev as `S05` w/ `45%` L4 GPU (`25%` occ) | `$36,594,000` | `$8,828,303` | **`$3,428,900`** | **`$6,496,870`** | `$494,511` | `$188,493` | **`$643,336`** | **`-128.2%`** | `$2,200,000` | **`-$6,594,310`** | `0.15 mo` |
| **`S07`** Low Conversion / Churn Shock | Half B2B/Cons (`42%` churn + higher S&M) | `$1,839,600` | `$432,306` | **`$156,410`** | `$8,123` | `$25,340` | `$13,983` | `$24,990` | `53.7%` | `$352,000` | **`-$268,027`** | `3.7 mo` |
| **`S08`** Low Space Occupancy (`15%`) | Persistent hosted rooms @ `15%` occ (`15%` GPU) | `$2,201,250` | `$522,797` | **`$268,850`** | **`$278,952`** | `$49,395` | `$17,697` | `$35,830` | **`-42.0%`** | `$340,000` | **`-$453,024`** | `2.2 mo` |
| **`S09`** Refund & Clawback Shock | `18%` ref + `1.5%` `$15` disp + `2.5%` clawback | `$4,901,250` | `$1,004,756` | **`$438,260`** | `$9,157` | `$63,586` | **`$160,927`** | `$46,562` | `36.1%` | `$332,000` | **`-$173,972`** | `5.7 mo` |
| **`S10`** Fair Payout Compression | Creator rev-share `45%`, take `2.2%` on `S04` | `$4,891,125` | `$1,173,870` | **`$374,126`** | `$9,157` | **`$82,654`** | `$23,570` | `$30,464` | `61.0%` | `$322,000` | **`-$93,719`** | `10.7 mo` |
| **`S11`** India Mobile PPP Market | `₹1,499` B2B + `₹149` user (`₹85/$`) + `0%` GPU | `$1,387,800` | `$319,194` | **`$138,150`** | `$2,614` | `$24,934` | `$12,025` | `$24,095` | `53.9%` | `$126,000` | **`-$51,518`** | `19.4 mo` |
| **`S12`** US/EU High-WTP Enterprise | `800` B2B (`$149`) + `35` Inst (`$2.4k`) | `$4,526,000` | `$1,091,898` | **`$466,540`** | `$4,832` | `$57,688` | `$26,420` | `$12,944` | **`78.2%`** | `$418,000` | **`-$53,345`** | `18.7 mo` |

---

## 2. Four Reproducible Sensitivity Thresholds (`sensitivity_matrix.csv`)

Perturbing Growth Base (`S04`, `$461.8k/mo` rev, `+$2.72k` EBITDA) across single variables locates exact break-even failure cliffs:

1. **Cloud GPU Streaming Share (`SW-GPU-0..50`):**
   - `0%` GPU (pure client WebGL + `R2`): **`$2,678/mo` infra**, `71.7%` GM -> **`+$9,201/mo` EBITDA**.
   - `5%` GPU: `$13,477/mo` infra -> **`-$1,598/mo`** (**breaks even near `~4%` streaming share!**).
   - `15%` GPU at `30%` persistent room occupancy: `$110,668/mo` infra -> **`-$98,790/mo`**.
   - `50%` GPU at `30%` occupancy: `$362,647/mo` infra -> **`-6.2%` GM**, **`-$350,768/mo` EBITDA**.
2. **Commercial Space Occupancy (`SW-OCC-10..90` @ `15%` streaming):** Keeping persistent GPU rooms live at **`10%` occupancy** runs `$326,650/mo` infra (`1.6%` GM, **`-$314,771/mo`** EBITDA) vs `$38,675/mo` at `90%` (`-$26,796/mo`), proving elastic cold-state storage (`$0.0185/GB` R2) is non-negotiable for `NexHousing`.
3. **B2B Organization Scale (`SW-SCALE-250..5000`):** Corporate break-even requires **`~1,490` paying B2B orgs** (`1,000` orgs = `-$110,863/mo`, `1,500` orgs = `+$2,721/mo`, `2,500` orgs = `+$229,891/mo` at `72.5%` GM, `5,000` orgs = `+$797,814/mo` at `74.2%` GM).
4. **Refund & Destination-Charge Clawback Shock (`SW-REF-2..25`):** Breakeven holds at `2%` (`+$17,720/mo`) and `5%` (`+$136/mo`), flipping cleanly negative by `10%` refund / `1%` unrecovered clawback (`-$46,975/mo`) and **`-$209,303/mo` at `25%` refund / `3.5%` clawback**!

---

## 3. India vs. International Unit Economics & Cost Divergence (`S11` vs. `S12`)

Comparing `S11` (`India`) and `S12` (`US/EU`) exposes an asymmetric financial squeeze grounded in verified market tariffs:
- **Revenues drop faster than cloud bills:** Under localized PPP matching Shopify India (`₹1,499/mo ≈ $18`, `T02`) and Netflix India (`₹149/mo ≈ $1.75`, `R04`) — `~5x–8x` below US SaaS/consumer prices — India recognized ARPU falls steeply, **while AWS Mumbai `ap-south-1` `g6.xlarge` (`$0.9664/hr`, `T09`) costs `+20%` MORE and CloudFront India egress (`$0.109/GB`, `T10`) costs `+28%` MORE than US East!**
- **Payment & Tax Structure:** Standard Indian gateways like Razorpay charge `2.0% + 18% GST = 2.36%` (`T06/R07`) on domestic cards/commercial flows despite P2M UPI zero bank MDR (`R06`/Phase 05 `P04`), while e-commerce operators trigger `0.1%` Sec `194-O` TDS + `0.5%` CGST Sec `52` TCS + `18%` GST compliance (`R06`).
- **Break-Even Condition (`S11`):** Even with leaner India engineering/ops (`$126k/mo`) and `0%` server GPU streaming, `1,800` PPP SMBs + `60` institutes yield `-$51,518/mo` (`53.9%` GM because `500k` free users dilute margin) — India sustainability requires **`~3,200+` B2B orgs OR institutional/government B2B contracts** (`BM16`, `Swansea`-like tenders adapted regionally) paired with ultra-light `<20 MB` `R2` assets (`$0` egress).
- **Working Capital (`wc_reserve`):** Every scenario maintains explicit liquidity reserves (`$37.5k` minimum pre-launch -> `$494k+` at `S04` -> `$2.12M+` at `S12` assuming B2B risk/float) strictly separated from `escrow_funds_liability_usd` (`$1.18M` at `S04`, `$8.83M` at `S05`).
