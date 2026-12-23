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

| Stage / Adverse Shock ID | Duration | Merchant GTV / mo (`Off-Book`) | Recognized Net Rev / mo | Gross Outflow Burn / mo | One-Time Gate CapEx | Net Cash Delta / mo | Stage Net Cash Required |
|---|---|---:|---:|---:|---:|---:|---:|
| **`CF-STAGE-0-PROOF`** (`Mo 1–4`) | `4 mo` | `$0` | `$0` | `$4,232` | `$3,500` | `-$4,232` | **`$20,428`** |
| **`CF-STAGE-1-MVP`** (`8 mo` midpoint) | `8 mo` | `$0` | **`$0`** *(build only)* | **`$24,016`** | **`$37,600`** | `-$24,016` | **`$229,725`** |
| **`CF-STAGE-2-PILOT`** (`Closed Beta`) | `8 mo` | `$275,400` | `$16,191` *(S02–03 mid)* | `$52,003` | `$3,000` | `-$35,811` | **`$289,490`** |
| **`CF-STAGE-3-GROWTH`** (`P06 S04`) | `12 mo` | `$4,901,250` | `$461,780` *(S04)* | `$466,467` | `$65,000` | **`-$4,687`** | **`$121,239`** *(needs >1,650 orgs)* |
| **`DOWN-01-ZERO-REV-12M`** | `12 mo` | `$0` | `$0` | `$24,016` | `$37,600` | `-$24,016` | **`$325,787`** (`RES-04 US = $1.41M`) |
| **`DOWN-02-SLOW-ADOPTION`** | `12 mo` | `$137,700` | `$14,359` *(-50% S03)* | `$52,003` | `$0` | `-$37,644` | **`$451,725`** (`12-mo shortfall`) |
| **`DOWN-03-REG-TS-SURGE`** | `4 mo` | `$0` | `$3,665` | `$86,524` | `$25,000` | `-$82,859` | **`$356,434`** (`SEC-OPS-04 triggered early`) |
| **`DOWN-04-GPU-FALLBACK`** | `6 mo` | `$4,901,250` | `$461,780` | `$669,328` | `$0` | `-$207,548` | **`$1,245,291`** (`10% L4 P12 CPC-07 fail`) |
| **`DOWN-05-DUAL-NATIVE`** | `12 mo` | `$275,400` | `$28,718` | `$125,809` | `$12,000` | `-$97,092` | **`$1,177,101`** (`Play+iOS CPC-03 bloat`) |

**Audited Cash-Flow Conclusion (`P17-AUD-01..03`):** Summing `Stage 0` (`$20.4k`) + `Stage 1` (`$229.7k` over `8` months build `@ $0` pre-launch rev + `$37.6k` setup) + `Stage 2` (`$289.5k` net of `$16.2k/mo` pilot midpoint) across `20` months totals **`$539,643`** — showing that even a `$500k` pre-seed misses Stage 2 completion cleanly without DPIIT grant assistance or staged B2B prepayments, while `DOWN-02` (`$451.7k/yr`) or `DOWN-03` (`-$82.9k/mo`) triggers headcount freeze or bridge risk. Under `CF-STAGE-3-GROWTH`, Phase 14's `24/7` `SEC-OPS-04` desk (`+$16,521/mo` delta over `S04`) keeps net FCF negative (`-$4,687/mo`) until paying B2B density exceeds `~1,650` orgs.
