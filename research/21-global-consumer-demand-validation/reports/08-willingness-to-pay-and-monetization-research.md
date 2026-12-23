# Report 08 — Willingness-to-Pay, Commercial Unit Economics & Stakeholder P&L (Corrected v2)

> **v2 Commercial Correction (`P21-CORR-04`):** Extended willingness-to-pay (`MON-01..13`, Phase 04 `WTP-01..10`) into a **full revenue-to-operating-income P&L waterfall** built cleanly on top of [`market_sizing_tam_sam_som.csv`](../data/market_sizing_tam_sam_som.csv) (`\$0.3993M / \$3.9599M / \$29.9099M` Year-5 Gross Platform Revenue).
> **Reconciled Model Outputs:** [commercial_unit_economics_model.py](../analysis/commercial_unit_economics_model.py) · [commercial_pnl_scenarios.csv](../data/commercial_pnl_scenarios.csv) · [stakeholder_economics_breakdown.csv](../data/stakeholder_economics_breakdown.csv) · [consumer_wtp_and_monetization.csv](../data/consumer_wtp_and_monetization.csv)

---

## 1. Stakeholder Money Separation: GMV vs. Participant Funds vs. Platform Profit

Treating gross sales volume (`GMV`) flowing through merchants, event hosts, or creators as NexUP revenue violates basic marketplace accounting (`Phase 06` + `Phase 13`):
- Across our **Base Year-5 Trajectory (`\$21.5074M` Total Ecosystem GMV)**, **`\$17.5475M` (`81.6%`) never belongs to NexUP**—it stays directly with **Merchants (`92%` of retail order GMV via `PS01`)**, **Event Organizers (`~84.6%` of ticket proceeds)**, and **Creators / Service Providers (`87.5%` net payouts)**.
- NexUP recognizes **`\$3.9599M` Gross Platform Revenue**, from which **payment processing, refunds, variable cloud/CDN, trust/safety moderation, and retention-driven `CAC`** must all be deducted before paying fixed R&D & compliance salaries.

---

## 2. Reconciled 6-Lane Commercial Waterfall (`Base Year-5 = \$3.9599M Gross Rev`)

All numbers directly computed in [`stakeholder_economics_breakdown.csv`](../data/stakeholder_economics_breakdown.csv):

| Commercial Pathway (`COM-01..06`) | Gross `GMV` (`\$M`) | Retained by Participant (`\$M`) | Platform Gross Rev (`\$M`) | Payment & Refund Reserve | Hosting + Moderation | Annual `CAC` Spend | **Lane Contribution (`\$M` / `%`)** | Annual Logo Retention (`Base`) |
|---|---|---|---|---|---|---|---|---|
| **COM-01 Social Consumers** (`70% SEG-01`) | `\$1.6596M` | `\$0` | `\$1.1617M` | `-\$0.1046M` (`9%`) | `-\$0.4415M` (`38%`) | `-\$0.6389M` (`55%`) | **`-\$0.0232M (-2.0%)`** | `42%` |
| **COM-02 Private Virtual Spaces** (`30% SEG-01`) | `\$0.4979M` | `\$0` | `\$0.4979M` | `-\$0.0283M` (`5.7%`) | `-\$0.0896M` (`18%`) | `-\$0.1693M` (`34%`) | **`+\$0.2106M (+42.3%)`** | `62%` |
| **COM-03 Commercial Merchants** (`SEG-02`) | `\$17.3975M` | `\$16.0057M` (`92%`) | `\$1.3918M` | `-\$0.1016M` (`7.3%`) | `-\$0.1253M` (`9%`) | `-\$0.4175M` (`30%`) | **`+\$0.7474M (+53.7%)`** | `72%` |
| **COM-04 Educational Institutions** (`SEG-03`) | `\$0.6701M` | `\$0` | `\$0.6701M` | `-\$0.0235M` (`3.5%`) | `-\$0.0670M` (`10%`) | `-\$0.1742M` (`26%`) | **`+\$0.4054M (+60.5%)`** | `82%` |
| **COM-05 Event Organizers** (`SEG-04`) | `\$0.5505M` | `\$0.4658M` (`84.6%`) | `\$0.0847M` | `-\$0.0098M` (`11.5%`) | `-\$0.0178M` (`21%`) | `-\$0.0296M` (`35%`) | **`+\$0.0275M (+32.5%)`** | `54%` |
| **COM-06 Creators & Service Pros** (`SEG-05`) | `\$1.2296M` | `\$1.0759M` (`87.5%`) | `\$0.1537M` | `-\$0.0123M` (`8.0%`) | `-\$0.0215M` (`14%`) | `-\$0.0430M` (`28%`) | **`+\$0.0768M (+50.0%)`** | `64%` |
| **Portfolio Total (`Base Year-5`)** | **`\$21.5074M`** | **`\$17.5475M`** | **`\$3.9599M`** | **`-\$0.2800M`** | **`-\$0.7626M`** | **`-\$1.4727M`** | **`+\$1.4446M (+36.5%)`** | *Blended mix* |

*(Look at the sharp unit-level contrast in `COM-01` vs `COM-02/03/04`: Open consumer social avatars lose money (`-\$0.0232M`, `-2.0%` lane contribution) because high minor/public `22%` moderation + `55%` churn-driven CAC swallow net fees—echoing Roblox's real-world `-\$1.065B` FY25 GAAP net loss! Meanwhile `COM-03` Merchants and `COM-04` University STEM Labs drive **`79.8%` of positive total contribution (`\$1.1528M` of `\$1.4446M`)**.)*

---

## 3. Company Consolidated Operating P&L Scenarios (`commercial_pnl_scenarios.csv`)

Subtracting annualized core fixed R&D, compliance (`DPDP/Ofcom/EAA/AppSec`), and administrative overhead (`\$1.05M` Cons / `\$2.15M` Base / `\$7.80M` Opt) exposes the honest operating reality:

| Scenario (`Year-5`) | Total `GMV` (`\$M`) | Retained Funds (`\$M`) | Platform Gross Rev (`\$M`) | Contribution Margin (`\$M`) | Fixed Core OpEx (`\$M`) | **Operating Income (`\$M` / `%`)** | Sustainability Verdict |
|---|---|---|---|---|---|---|---|
| **Conservative** | `\$2.1165M` | `\$1.7172M` | `\$0.3993M` | `+\$0.0196M` | `-\$1.0500M` | **`-\$1.0304M (-258.05%)`** | **STRUCTURAL LOSS** |
| **Base** | `\$21.5074M` | `\$17.5475M` | `\$3.9599M` | `+\$1.4446M` | `-\$2.1500M` | **`-\$0.7054M (-17.81%)`** | **STRUCTURAL DEFICIT** *(needs `SENS-05` B2B scale or `< \$1.4M/yr` ultra-lean fixed OpEx)* |
| **Optimistic** | `\$170.8775M` | `\$140.9676M` | `\$29.9099M` | `+\$16.1762M` | `-\$7.8000M` | **`+\$8.3762M (+28.00%)`** | **SURPLUS ONLY IF** `72%–90%` B2B/Inst retention & client-first infra hold |

### Explicit Scenario Break-Even Thresholds (`A08` — [`commercial_breakeven_analysis.csv`](../data/commercial_breakeven_analysis.csv))

Using `Break-Even Gross Rev = Fixed Core OpEx / (Total Contribution Margin / Recognized Gross Revenue)`:
- **Conservative (`4.91%` contrib ratio):** Requires **`\$21.3911M`** gross revenue (`\$113.3839M` GMV / `~17,143` blended paying orgs) — a `+\$20.9918M` gap above its `\$0.3993M` Yr-5 SOM, proving low-retention consumer-heavy adoption cannot cover fixed R&D/compliance overhead.
- **Base (`36.48%` contrib ratio):** Requires **`\$5.8935M`** gross revenue (`\$32.0095M` GMV / `~4,001` blended paying orgs) — a `+\$1.9336M` gap above Base Yr-5 (`\$3.9599M`), closable either via B2B-heavy expansion (`SENS-05` `\$6.339M` SOM) or operating ultra-lean India-anchored Fixed OpEx (`<= \$1.44M/yr` at `~1.66k` paying orgs, Phase 19/20 baseline).
- **Optimistic (`54.08%` contrib ratio):** Breaks even at **`\$14.4223M`** gross revenue (`\$82.3954M` GMV / `~8,272` blended paying orgs), leaving a `\$15.4876M` revenue cushion at `\$29.9099M` Yr-5 SOM.

---

## 4. Consumer & Participant Earnings Reality (`MON-01..MON-13`)

- **India (`GEO-LMI 0.15x PPP`) vs. High-Income (`GEO-HI 1.00x`):** With India telecom-bundled OTT norms (`71%` bundled, rural entertainment `~₹42/mo`), charging consumers mandatory monthly rent fails (`MON-01/04`). Consumer access stays `\$0` base; revenue leans on `COM-02` group hosting (`1 payer for 6–12 friends`), `COM-03` B2B commerce (`<= ₹1,499/mo` India / `\$100/mo` US Base), `COM-04` LTI STEM labs, and `COM-06` `87.5%` creator payouts fed *strictly after* B2B buyers exist.
