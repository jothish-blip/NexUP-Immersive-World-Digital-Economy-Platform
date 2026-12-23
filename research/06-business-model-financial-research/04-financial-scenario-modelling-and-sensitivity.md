# 04 · Financial Scenario Modelling and Sensitivity Analysis

**Phase 06 · 23 December 2026 (Corrected Review Edition) · Reproducible Stress Model (`model.py`).** Evaluates `13` full-company operating scenarios (`S01–S13`) — explicitly adding **`S13`, an equal-footing client-rendered & dynamically hibernated Persistent World (`Approach D`)** alongside **`S05` Modular (`Approach C`)** and **`S06` Always-On Server GPU Shock** — plus `22` parametric sensitivity sweeps (`SW-*`), separating **EBITDA**, **CapEx**, **Cash Tax**, **OCF**, **Free Cash Flow (FCF)**, **Escrow Custody**, and **CAC/Churn Retention**.

[Company Scenarios CSV](data/company_scenarios.csv) · [Sensitivity Matrix CSV](data/sensitivity_matrix.csv) · [Financial Model](model.py) · [Tariffs Dataset](data/tariffs.csv)

> **Epistemic Guardrail:** Market tariffs (`AWS`, `Cloudflare R2`, `LiveKit`, `Stripe`, `Razorpay`, `Shopify`, `Amazon IN`, `Netflix IN`) and comparator ratios (`SEC 10-K/20-F`) are **measured external benchmarks** (no technical stack committed); customer counts, conversion rates, churn, CAC, occupancy rates, and NexUP revenue inputs in `model.py` are **hypothetical scenarios (`D0`)** — never revenue forecasts.

---

## 1. Thirteen-Scenario Company Financial Comparison (`Monthly USD · Exact model.py Outputs`)

| Scenario (`ID`) | Monthly GTV | Escrow Cust. Liability | Recognized Rev | Cloud Infra | Total COGS | Gross Margin | Corp OpEx | EBITDA (`Margin %`) | CapEx | Est. Cash Tax (`22%`) | Free Cash Flow (`FCF`) | WC Reserve | B2B Churn / CAC / Payback | Runway (`$1M`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| **`S01`** Zero Rev (`$0`) | `$0` | `$0` | **`$0`** | `$0.47` | `$5` | `0.0%` | `$25,000` | **`-$25,005`** (`0.0%`) | `$250` | `$0` | **`-$25,255`** | `$37,500` | `N/A` | `39.6 mo` |
| **`S02`** Early Pilot Conserv. (`C`) | `$31,950` | `$0` | **`$3,665`** | `$21` | `$813` | `77.81%` | `$45,000` | **`-$42,148`** | `$840` | `$0` | **`-$42,988`** | `$67,500` | `6.0%` / `$400` / `10.5m` | `23.3 mo` |
| **`S03`** Early Modular Base (`C`) | `$275,400` | `$0` | **`$28,718`** | `$456` | `$7,421` | `74.16%` | `$72,000` | **`-$50,704`** | `$1,320` | `$0` | **`-$52,024`** | `$108,000` | `5.5%` / `$450` / `7.7m` | `19.2 mo` |
| **`S04`** Growth Base (`Approach C`) | `$4,901,250` | **`$0`** | **`$461,780`** | `$9,157` | `$120,558` | **`73.89%`** | `$322,000` | **`+$19,222`** (`4.16%`) | `$4,050` | `$3,338` | **`+$11,834`** | **`$483,000`** | `4.0%` / `$600` / `8.2m` | `FCF_POS` |
| **`S05`** Large Scale (`Approach C`) | `$36,594,000` | **`$0`** | **`$3,428,900`** | `$132,595` | `$895,944` | **`73.87%`** | `$2,010,000` | **`+$522,956`** (**`15.25%`**) | `$23,400` | `$109,902` | **`+$389,654`** | `$3,015,000` | `4.0%` / `$680` / `7.7m` | `FCF_POS` |
| **`S13`** Persistent Client-Rendered (`D` = `S05`) | `$36,594,000` | **`$0`** | **`$3,428,900`** | `$138,804` | `$934,046` | **`72.76%`** | `$2,045,000` | **`+$449,854`** (**`13.12%`**) | `$24,450` | `$93,589` | **`+$331,815`** | `$3,067,500` | `4.0%` / `$680` / `7.9m` | `FCF_POS` |
| **`S06`** Server-GPU Always-On Shock (`D`) | `$36,594,000` | `$0` | **`$3,428,900`** | **`$6,496,870`** | `$7,738,721` | **`-125.69%`** | `$2,200,000` | **`-$6,509,821`** (`-189.85%`) | `$28,500` | `$0` | **`-$6,538,321`** | `$3,300,000` | `4.0%` / `$680` / `N/A` | `0.15 mo` |
| **`S07`** Low Conversion / Churn Shock | `$1,839,600` | `$0` | **`$156,410`** | `$8,123` | `$64,170` | `58.97%` | `$352,000` | **`-$259,760`** | `$4,050` | `$0` | **`-$263,810`** | `$528,000` | `7.5%` / `$850` / `18.2m` | `3.8 mo` |
| **`S08`** Low Space Occupancy (`15%` Live) | `$2,201,250` | `$0` | **`$268,850`** | **`$278,952`** | `$373,951` | **`-39.09%`** | `$340,000` | **`-$445,101`** | `$4,350` | `$0` | **`-$449,451`** | `$510,000` | `6.5%` / `$600` / `N/A` | `2.2 mo` |
| **`S09`** Platform-MoR Escrow/Clawback | `$4,901,250` | **`$1,004,756`** | **`$438,260`** | `$9,157` | `$290,020` | `33.82%` | `$332,000` | **`-$183,760`** | `$4,050` | `$0` | **`-$187,810`** | **`$538,190`** | `4.0%` / `$600` / `17.9m` | `5.3 mo` |
| **`S10`** Fair Payout Compression | `$4,891,125` | `$0` | **`$374,126`** | `$9,157` | `$134,616` | `64.02%` | `$322,000` | **`-$82,490`** | `$4,050` | `$0` | **`-$86,540`** | `$483,000` | `4.0%` / `$600` / `11.0m` | `11.6 mo` |
| **`S11`** India Mobile PPP Market | `$1,387,800` | `$0` | **`$138,150`** | `$2,614` | `$57,071` | `58.69%` | `$126,000` | **`-$44,921`** | `$1,680` | `$0` | **`-$46,601`** | `$189,000` | `6.0%` / `$120` / `11.4m` | `21.5 mo` |
| **`S12`** US/EU High-WTP Enterprise | `$4,526,000` | `$0` | **`$466,540`** | `$4,832` | `$91,247` | **`80.44%`** | `$418,000` | **`-$42,707`** | `$5,250` | `$0` | **`-$47,957`** | **`$627,000`** | `2.5%` / `$1,400` / `11.7m` | `20.9 mo` |

> **Reconciliation Note vs. Pre-Correction Figures:** Earlier draft prose had misquoted `S05` EBITDA margin (`12.79%` before model adjustments vs `"~18–20%"`), overstated `S12` liquidity reserves above the modeled `$670,675.90` (with `$530,052` on `S04`), and erroneously assessed a `25%` retail escrow liability & GTV clawbacks inside Merchant-Direct scenarios. Removing phantom retail escrow custody (`$0` across `S02–S08`, `S10–S13`) aligns Merchant-Direct cleanly (`S04` WC reserve `$483,000`; `S12` WC reserve `$627,000`; `S05` EBITDA exact `15.25%` / FCF `+$389,654/mo`), reserving escrow custody + GTV clawbacks strictly for **`S09` (`$1,004,756` escrow, `$538,190` WC reserve)**.

---

## 2. Equal-Footing Comparison (`S05` vs `S13` vs `S06`) & Parametric Thresholds (`sensitivity_matrix.csv`)

1. **Modular `C` (`S05`) vs. Client-Rendered Hibernated Persistent World `D` (`S13`) vs. Server-Streamed `D` (`S06`):**
   - Holding rendering (`5%` optional stream / `95%` client device), active occupancy (`85%` when awake via cold-storage room hibernation), usage (`2.5 hr/mo`), functionality, and monetization (`$3,428,900/mo`) strictly constant, **`S13` generates `+$449,854/mo` EBITDA (`13.12%` margin) and `+$331,815/mo` FCF (`$3.98M/yr`)** — capturing **`85%` of `S05`'s FCF (`+$389,654/mo`)** while funding an incremental `~$35k/mo` state-sync R&D and `~$38k/mo` public-plaza moderation & storage buffer.
   - Only when that identical `$3.43M/mo` revenue is shifted onto **`45%` server-side cloud GPU rendering + `25%` always-on room occupancy (`S06`)** does infra explode to `$6,496,870/mo`, producing **`-$6,538,321/mo` FCF**. Thus, **cloud pixel-streaming and `24/7` unhibernated room hosting — not persistent shared worlds — create the fatal cost trap**.
2. **Cloud GPU Streaming Cliff (`SW-GPU-0..50` on `S04`):** `0%` GPU yields `+$16,888/mo` FCF (`+$25,702` EBITDA); `5%` yields `+$8,465/mo` FCF; **`10%` dynamically hibernated streaming sits directly on the `S04` FCF break-even cliff (`+$41.79/mo` FCF)**; and `15%` with `30%` always-on occupancy crashes immediately to **`-$86,339/mo` FCF**. *(Threshold holds strictly under `S04` ARPU/tariff parameters — NOT a permanent hardware rule.)*
3. **Always-On Room Occupancy Cliff (`SW-OCC-10..90` on `S04` @ `15%` GPU):** `10%` occupancy bleeds `$326,650/mo` infra (`-$302,321/mo` FCF) vs `$38,675/mo` at `90%` (`-$14,345/mo` FCF).
4. **Scale & MoR Refund Cliffs (`SW-SCALE-250..5000`, `SW-REF-2..25`):** Under `S04` assumptions, `1,000` B2B orgs lose `-$103,913/mo` FCF while `1,500` generate `+$11,834/mo` FCF (`~1,440` FCF breakeven under `S04` churn/CAC). When `S04` is switched into **MoR escrow custody (`SW-REF`)**, `2%` refunds/`0.1%` clawback leaves just `+$962/mo` FCF before flipping negative at **`5%` refunds (`-$16,352/mo` FCF)** and `-223,141/mo` FCF at `25%` refunds.

---

## 3. India vs. International Unit Economics & Cash Reality (`S11` vs. `S12`)

Comparing `S11` (`India`) and `S12` (`US/EU`) highlights the geographic revenue/infrastructure squeeze:
- **Revenues drop faster than cloud bills:** Under localized PPP matching Shopify India (`₹1,499/mo ≈ $18`, `T02`) and Netflix India (`₹149/mo ≈ $1.75`, `R04`), India recognized ARPU compresses `~5x–8x`, **while AWS Mumbai `ap-south-1` `g6.xlarge` (`$0.9664/hr`, `T09`) costs `+20%` MORE and CloudFront India egress (`$0.109/GB`, `T10`) costs `+28%` MORE than US East!**
- **Payment, Retention & Scale Gaps:** In `S11`, `1,800` Indian SMEs at `6.0%/mo` churn (`$120` CAC, `$176` Gross LTV, `1.47x` LTV:CAC, `11.4 mo` payback) yield **`-$46,601/mo` FCF** even with `0%` GPU streaming and lean `$126k/mo` OpEx; breaking even strictly on India PPP pricing requires higher institutional/employer B2B density or lower S&M/delivery overhead. In `S12` (`800` US/EU orgs @ `$149/mo`, `80.44%` GM, `2.5%/mo` churn, `$4,794` LTV, `3.42x` LTV:CAC), `-$47,957/mo` FCF improves smoothly past `~950+` enterprise orgs.
