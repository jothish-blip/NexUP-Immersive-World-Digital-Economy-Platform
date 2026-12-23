# 03 · Staged Cash Flow, Gross-to-Net Reconciliation, Runway & Downside Stress Models

## 1. Cost Separation: One-Time Capital vs Fixed Burn vs Capacity/Growth Spend

Following SBA financial discipline (`[P16_SBA_COST]`) and Phase 16's mandate to separate spending categories cleanly ([`staged_cashflow_and_downside.csv`](data/staged_cashflow_and_downside.csv)):

1. **One-Time Pre-Launch Procurement & Verification (`CapEx / Gate Spend = $37,600` in `RES-02` per `P17-AUD-02`):**
   - Entity & statutory setup (`$2,000` India Pvt Ltd DPIIT / Stripe Atlas `$500` Delaware baseline), engineer workstations (`$6,300` for `4.5` hires), recruiting/onboarding (`$1,800`), 4-device budget test bench (`$1,500`), initial external manual SaaS penetration test (`$6,500` OWASP-scoped `[P16_OWASP_WSTG]`), manual NVDA/VoiceOver EU EAA audit (`$5,500` W3C `[P16_W3C_EVAL]`), and initial tri-jurisdictional legal/CA memos (`$14,000` India `§194-O`/RBI/DPDP + US COPPA + EU DSA/EAA).
2. **Recurring Fixed Monthly Burn (`$24,016/mo` `RES-02` -> `$52,003/mo` `RES-03` incl. `$400/mo` CA/bookkeeping retainer):**
   - Core salaries + EPF/Gratuity, pre-seed/seed Cyber/E&O/D&O insurance (`$200–$375/mo` Vouch `[P16_VOUCH]`), ongoing AppSec/DPO/CA compliance, GTM base, and explicit `15%` cash contingency buffer.
3. **Capacity & Compliance-Triggered Scaling Spend:**
   - Asset CDN / Voice SFU (`$2.1k–$29.3k/mo` `@ 1M` users `P15`), continuous `24/7` `730 h/mo` T&S moderation shifts (`SEC-OPS-04 $49.1k/mo`, `SEC-OPS-05 $217.1k/mo`), and B2B CAC (`S&M $92k–$135k/mo` at `S04`).

```mermaid
xychart-beta
    title "12-Month $0-Revenue Cash Needed Across Team & Downside Paths ($k USD)"
    x-axis ["RES-01 Solo", "RES-02 India MVP", "RES-03 Pilot+SEC03", "RES-06 Agency", "DOWN-05 DualNative", "RES-04 US Seed"]
    y-axis "USD ($k)" 0 --> 1500
    bar [54.3, 325.8, 666.0, 918.2, 1177.1, 1405.7]
```

## 2. Staged Cash Flow: Gross Receipts (`GTV`) vs Platform Revenue vs Net Burn (`Months 1–32`)

Every cash projection keeps **Merchant GTV** (`buyer-to-merchant own acquirer`), **Recognized NexUP Net Revenue** (`SaaS + LTI + cleared brief fees`), and **Net Monthly Cash Delta** strictly distinct (`P17-AUD-03` removes optimistic pre-launch Stage 1 revenue cleanly):

| Stage / Adverse Shock ID | Duration | Merchant GTV / mo (`Off-Book`) | Recognized Net Rev / mo | Gross Outflow Burn / mo | One-Time Incremental CapEx | Net Cash Delta / mo | Stage Net Cash Required |
|---|---|---:|---:|---:|---:|---:|---:|
| **`CF-STAGE-0-PROOF`** (`Mo 1–4`) | `4 mo` | `$0` | `$0` | `$4,232` | `$3,500` *(Incorp + Bench)* | `-$4,232` | **`$20,428`** *(or `$144/mo` `RES-00`)* |
| **`CF-STAGE-1-MVP`** (`Mo 5–12` `8`-mo mid) | `8 mo` | `$0` | **`$0`** *(build only)* | **`$24,016`** | **`$34,100`** *(dedup post-Stage 0; `$37.6k` alone)* | `-$24,016` | **`$226,225`** *(dedup)* |
| **`CF-STAGE-2-PILOT`** (`Mo 13–20` Closed Beta) | `8 mo` | `$275,400` | `$16,191` *(S02–03 mid)* | `$52,003` | `$3,000` *(`ROLE-07` setup only)* | `-$35,811` | **`$289,490`** |
| **`CF-STAGE-3-GROWTH`** (`Mo 21–32` Synced `RES-05`) | `12 mo` | `$4,901,250` | `$461,780` *(S04)* | **`$466,842`** | `$65,000` | **`-$5,062`** | **`$125,739`** *(needs >1,660 orgs)* |
| **`DOWN-00-STAGE0-2-ZERO-REV`** (`Mo 1–20` `$0` Rev) | `20 mo` | `$0` | `$0` | `$33,284` *(avg)* | `$40,600` *(dedup CapEx)* | `-$33,284` | **`$665,673.36`** *(`$669,173.36` pre-dedup)* |
| **`DOWN-01-ZERO-REV-12M`** | `12 mo` | `$0` | `$0` | `$24,016` | `$37,600` | `-$24,016` | **`$325,787`** (`RES-04 US = $1.41M`) |
| **`DOWN-02-SLOW-ADOPTION`** | `12 mo` | `$137,700` | `$14,359` *(-50% S03)* | `$52,003` | `$0` | `-$37,644` | **`$451,725`** (`12-mo shortfall`) |
| **`DOWN-03-REG-TS-SURGE`** | `4 mo` | `$0` | `$3,665` | `$86,524` | `$25,000` | `-$82,859` | **`$356,434`** (`SEC-OPS-04 triggered early`) |
| **`DOWN-04-GPU-FALLBACK`** | `6 mo` | `$4,901,250` | `$461,780` | `$669,328` | `$0` | `-$207,548` | **`$1,245,291`** (`10% L4 P12 CPC-07 fail`) |
| **`DOWN-05-DUAL-NATIVE`** | `12 mo` | `$275,400` | `$28,718` | `$125,809` | `$12,000` | `-$97,092` | **`$1,177,101`** (`Play+iOS CPC-03 bloat`) |

**Audited Cash-Flow & Double-Count Elimination Conclusion (`AUD20` Sync):**
1. **No CapEx or `SEC-OPS` Double-Counting:** Deducting Stage 0's already-spent `$3,500` (`$2,000` incorporation + `$1,500` 4-device lab) from Stage 1 lowers Stage-1 incremental CapEx from `$37,600 -> $34,100` (`$226,224.88` over `M5–12`). Stage 2 adds only `$3,000` (`ROLE-07` laptop/recruiting, never repeating pentest/EAA/counsel memos), while Stage 1's `0.5x ROLE-06` (`$1,608`) + `$1,850` counsel fully absorbs `SEC-OPS-01` (`$3,025/mo`), and Stage 0 substitutes `$800/mo` fractional legal/ins (`saving $2,225/mo`).
2. **Resolved `$2,500/mo` `RES-05` vs `CF-STAGE-3-GROWTH` Gap:** Deducting `P12` EAA QA overlap (`$2,125/mo`) from `S04` R&D/G&A and syncing `$375/mo` Seed D&O/Cyber insurance across both models eliminates the `$2,500.00/mo` difference cleanly (**`$466,841.62/mo`** gross outflow, **`-$5,061.62/mo`** net cash delta in both).
3. **Complete Stages 0–2 Capital & Zero-Revenue Stress (`Months 1–20`):** Summing `Stage 0` (`$20,428.00`) + deduplicated `Stage 1` (`$226,224.88`) + `Stage 2` (`$289,490.08` net of `$16,191/mo` pilot midpoint) requires **`$536,142.96`** (`$539,642.96` pre-dedup). Under a strict **`$0`-revenue stress across all 20 months** (`DOWN-00`), cumulative burn totals **`$665,673.36`** (`$669,173.36` before Stage-0 CapEx deduplication).
