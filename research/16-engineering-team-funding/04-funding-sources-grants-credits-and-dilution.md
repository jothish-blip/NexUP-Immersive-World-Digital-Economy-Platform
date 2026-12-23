# 04 · Funding Sources, Sovereign Grants, Cloud Credits & Equity Dilution Analysis

> [!IMPORTANT]
> This analysis evaluates public program guidelines, statutory changes, and market financing benchmarks strictly at scenario level. **No fundraising outreach, investor solicitation, credit applications, or claims of available funding commitments have been made.**

## 1. Capital & Non-Dilutive Program Comparison ([`funding_sources_and_dilution.csv`](data/funding_sources_and_dilution.csv))

| Source ID | Capital Pathway | Headline Amount (`USD` Equiv.) | Dilution / Financial Terms | Critical Eligibility & Spend Exclusions |
|---|---|---|---|---|
| **`FND-01`** | **Prepaid Annual B2B/Edu Pilots (`PS01/PS07`)** | `$0–$100k+` *(Traction-gated)* | **`0.0%` equity** | Requires functional working product & buyer trust (`0` NexUP `D6–D8` validation exists today); cannot fund `$29.5k` upfront gates alone |
| **`FND-02`** | **India DPIIT Startup Seed Fund (`SISFS`)** `[P16_SISFS]` | Up to `₹20L` grant (`~$23.5k`) + `₹50L` conv. debt (`~$58.8k`) | `0%` grant; debt `<=` repo rate, `<=60m` term, `<=12m` moratorium | Entity `<=2 yrs` old, DPIIT-recognized, `>=51%` Indian promoters, `<₹10L` prior govt cash; `3–6 mo` incubator evaluation lag |
| **`FND-03`** | **MeitY `SAMRIDH` / `TIDE 2.0`** `[P16_MEITY_HUB]` | `~$12k–$47k` (`up to ₹40L` `1:1` match) | Non-dilutive or `~2–8%` cohort equity | `SAMRIDH` requires `1:1` matching capital (accelerator/angel/rev) & post-PoC tech readiness |
| **`FND-04`** | **AWS Activate / Google Cloud / NVIDIA Inception** | `$1k–$5k` bootstrap; **`$100k–$350k` ONLY w/ VC backing** | `0%` dilution; **`1–2 yr` expiry cliff** | **STRICT EXCLUSION:** Never pays staff payroll, `$1.5k` physical phones, legal memos, Stripe fees, or `24/7` T&S humans! |
| **`FND-05`** | **Pre-Seed SAFE (`YC Standard` & `Carta` Benchmarks)** | `$250k – $1.0M` *(YC `$500k` total)* | YC: **`7%` on `$125k` + `$375k` uncapped MFN** (`~9–14%` stacked); Carta: `$10M` cap (`~2.5–10%`) | `92–95%` of pre-seed uses post-money SAFEs (`Carta`); India **Finance Act 2024 abolished Angel Tax `Sec 56(2)(viib)` eff. Apr 1, 2025** `[P16_INDIA_BUDGET]` |
| **`FND-06`** | **Priced Seed Round (`Carta Private Markets`)** | `$2.0M – $4.0M` *(US `$16M` pre-money median; India lower)* | **`~18%` priced round median**, stacking to **`~22–30%` cumulative** w/ SAFEs + `10–15%` ESOP | Unsuitable *before* `D6–D8` customer cohort retention (`EXP_I09`); premature priced fundraising risks rejection or severe down-round dilution |

## 2. Structural Insights on Cloud Credits & Equity Dilution Traps

1. **The "Cloud Credit Mirage":** Even winning `$100,000` in AWS Activate Portfolio credits (`FND-04`) requires institutional VC/accelerator sponsorship first (`bootstrapped Founders tier stops at $1k–$5k`) AND offsets **zero dollars of engineering payroll (`64%` of `RES-02` burn), legal counsel (`$14k`), external security pentests (`$6.5k`), EAA assistive audits (`$5.5k`), or `24/7` human Trust & Safety desks**. Worse, relying on cloud credits to subsidize unhibernated containers (`ARCH-01`) or server GPU streaming (`CPC-07 +$219k/mo`) guarantees insolvency the month credits expire.
2. **Stacked Dilution Math (`SAFE -> ESOP -> Seed`):** Under post-money SAFEs (`[P16_YC_SAFE]`), two sequential pre-seed SAFEs (`$500k @ $8M` cap = `6.25%` + `$500k @ $10M` cap = `5.0%` = `11.25%`) plus a standard `10%–15%` employee option pool (`ESOP`) and an `18%` priced Seed (`Carta`) dilute founders roughly **`35%–41%` before Series A** — reinforcing why **Step-0 Founder/Grant proof (`FND-02/03`) and minimal India-anchored pre-seed dilution (`RES-02`)** protect cap-table health far better than raising premature US-rate burn (`RES-04` burning `$500k` in `4.0` months).
3. **India Sovereign Structural Tail-Wind:** Following the Finance (No. 2) Act, 2024 abolition of `Sec 56(2)(viib)` Angel Tax (`Apr 1, 2025`), DPIIT startup registration (`Sec 80-IAC` 3-year tax holiday + fast-track IPR fee rebates) + `SISFS` / `MeitY` grants supply the cleanest non-dilutive bridge to clear Phase 17's `$29.5k` release-gate requirements before pitching priced equity.
