# 05 · Commercial Risks and Validation Requirements

**Phase 06 · 23 December 2026 · Risk & Validation Matrix.** Extends Phase 05 `risks.csv` (`K01–K14`), Phase 01 unresolved questions (`O13`, `O15`, `O80`), and Phase 04 `future-phase-traceability.csv` (`FPT-02`, `P04-UQ02/04/05`) across **12 major commercial risks (`RK01–RK12`)** with quantified comparators, early-warning telemetry, non-outreach pre-build validation protocols, and hard kill thresholds.

[Risks & Validation Dataset](data/risks_and_validation.csv) · [Phase 05 Risks](../05-digital-economy-employment/data/risks.csv) · [Phase 04 Experiments](../04-consumer-business-demand/27-future-experiments/future-demand-validation-experiments.md) · [Assumptions Register](../00-program-foundation/research-assumptions-register.csv)

---

## 1. Twelve Commercial Risk Vectors & Pre-Build Validation Controls (`RK01–RK12`)

| ID | Risk Vector (Section 8) | Quantified Failure Precedent | Pre-Build Validation Test (`0` Outreach Here) | Hard Stop / Pivot Gate |
|---|---|---|---|---|
| **`RK01`** | Insufficient WTP & consumer paywalls | `HCES` India `₹42` rural / `₹119` urban ent. spend; `55%` D0 trial cancel; `42%` 6-mo SVOD churn | DCE & Van Westendorp (`EXP-06/13`) w/ mandatory `0`-price opt-out | Drop consumer paywalls; anchor B2B/institutional payer |
| **`RK02`** | Two-sided cold-start & empty stores | `Upwork` buyers `832k->785k` (`F12`); `Fiverr -13.6%` (`F13`); `SL` `$228/visit` @ 12 uses | Buyer-seeded `Approach C` widget pilot (`EXP-01/05`, `0` empty plazas) | Ban launch models reliant on ambient walk-by shopping |
| **`RK03`** | Unsustainable CAC / S&M burn | `Fiverr 41.0%` S&M (`F13`), `Unity 35.3%` (`F04`), `Coursera 33.8%` (`F05`) | Outbound/channel CAC pilot (`EXP-11/16`) vs `2D` ad cost benchmark | Reject segment if gross-margin CAC payback `>12–18` mo |
| **`RK04`** | Worker & creator poverty / income skew | `ILO $11.20->$7.60/hr` (`J17`); `Roblox $1,500/yr` median DevEx (`E01`); P05 4-way `$5.49/hr` | Paid pilot full time-diary audit (`EXP-07`) counting search/bids/wait | Require funded shift/milestone budgets; forbid empty wait |
| **`RK05`** | Virtual property speculation & collapse | Crypto land `-89%` to `-95%`; `Spatial` free-world deletion (`Jul 2026`) | Non-speculative elastic lease vs monthly fee DCE (`EXP-13`) | Prohibit scarcity land tokens & appreciation marketing |
| **`RK06`** | Ad dependence in low-ARPU regions | `Snap` `$3.62` Global Q4 ARPU (`F11`); `Meta APAC 26.8%` vs `US 39.2%` rev (`F03`); `Meta RL -$19.19B` | Model server/bandwidth cost per 1k hrs vs regional eCPM (`S06/S11`) | Ban ad-subsidized 3D streaming assumptions (`ARCH03`) |
| **`RK07`** | Infra & moderation > revenue | `Rec Room` shutdown (`150M+` players, `Jun 2026`); `AWS g6` `$0.805–$0.966/hr`, `RBLX 23.6%` infra/T&S | Field budget-Android `<20 MB` WebGL benchmark (`EXP-08/14`) | Hard cap cloud GPU (`<4%` usage); default client WebGL + `R2` |
| **`RK08`** | B2B renewal & concentration fragility | `ENGAGE XR` Sept 2026 liquidation (`1` anchor drop); `Zillow` cut `Matterport` Oct 2025 | Buying-committee CISO/CFO interviews (`SMP-06`) & exit SLA design | Ship `glTF/USD` export Day 1; cap top-client share |
| **`RK09`** | Payment MoR, India tax & RBI PA burden | `Phase 05 ticket -$0.16/tkt`; `Stripe $15` dispute (`T05`); `Razorpay 2.36%`; `0.1% 194-O / 0.5% TCS / 18% GST` | Legal/PA review (`R05/R06`) + merchant-acquirer flow (`EXP-01/11`) | Never act as physical MoR `<15%` margin or pre-RBI PA clarity |
| **`RK10`** | Job scams, fraud & abusive IAP | US FTC `>$220M` H1 2024 job-scam losses (`E15/P19`); India I4C `₹22,495 Cr` cyber-fraud | Pre-launch Trust & Safety red-team & employer KYC design (`Phase 14`) | Ban deposit-to-work schemes; verify every employer |
| **`RK11`** | Scale diseconomies & fixed R&D bleed | `Unity 50.3%` R&D (`-$479M` OpLoss `F04`); `Roblox 32.1%` R&D (`-$1.23B` OpLoss) | Estimate engineering maintenance overhead on `WebGPU/glTF` OSS base | Gate permanent R&D headcount behind `D7->D8` paid pilots |
| **`RK12`** | Device exclusion & portal lock-in | `IDC sub-$100 -59% YoY`; `51.6%` rural Indian women no own phone; `Zillow–Matterport` cutoff | Verify `2D WCAG 2.2` parity & low-end phone upload resilience (`EXP-08`) | Enforce `<20 MB` web payload, 2D fallback & merchant-owned embeds |

---

## 2. Specific Unresolved Financial Questions & Validation Sequence Before Major Engineering

Phase 06 preserves all unresolved Phase 01 (`O13`, `O15`, `O80`), Phase 04 (`P04-UQ02/04/05`, `A02`), and Phase 05 (`K01–K14`, `A03`) uncertainties alongside new financial validation gates (`A04`, `A12–A14` in [research-assumptions-register.csv](../00-program-foundation/research-assumptions-register.csv)):
1. **Before writing custom 3D engine infrastructure:** Execute authorized Wave 1 qualitative buying-committee/merchant/churner interviews (`SMP-05/06/07`, **currently NOT started**) and non-outreach pricing/margin tests verifying actual merchant 3D SKU build costs, Year-1 B2B renewal gates (`ENGAGE XR` guard), and zero-resale elastic workspace WTP (`O13`, `P04-UQ05`).
2. **Before activating marketplace settlement:** Obtain formal Indian/international counsel sign-off on **RBI Payment Aggregator / Escrow segregation (`R05`)**, **Section `194-O` / CGST Section `52` TCS (`R06`)**, VAT/sales tax nexus, and cross-border worker payout corridors (`T04`). Launch initial commercial pilots strictly under **Merchant-Direct Acquirer (`Approach C`)** billing NexUP software/attribution invoices separately so NexUP bears **zero GTV processing or RBI PA risk** during validation!
3. **Never conflate secondary desk arithmetic with live validation:** Even clean `S04` (`+$2.7k/mo`) or `S05` (`+$438k/mo`) surpluses remain `D0` model structures until live cohorts verify CAC, retention past Day 90 (`A02`/`A04`), real dispute clawbacks (`A10`), and real worker hours (`A03`/`O15`).
