# 03 · Staged Cash Flow, Gross-to-Net Reconciliation, Runway & Downside Stress Models

## 1. Cost Separation: One-Time Capital vs Fixed Burn vs Capacity/Growth Spend

Following SBA financial discipline (`[P16_SBA_COST]`) and Phase 16's mandate to separate spending categories cleanly ([`staged_cashflow_and_downside.csv`](data/staged_cashflow_and_downside.csv)):

1. **One-Time Pre-Launch Procurement & Verification (`CapEx / Gate Spend = $29,500` in `RES-02`):**
   - Entity & statutory setup (`$2,000` India Pvt Ltd DPIIT / Stripe Atlas `$500` Delaware baseline), 4-device budget test bench (`$1,500`), initial external manual SaaS penetration test (`$6,500` OWASP-scoped `[P16_OWASP_WSTG]`), manual NVDA/VoiceOver EU EAA audit (`$5,500` W3C `[P16_W3C_EVAL]`), and initial tri-jurisdictional legal/CA memos (`$14,000` India `§194-O`/RBI/DPDP + US COPPA + EU DSA/EAA).
2. **Recurring Fixed Monthly Burn (`$23,556/mo` `RES-02` -> `$51,543/mo` `RES-03`):**
   - Core salaries + EPF/Gratuity, pre-seed/seed Cyber/E&O/D&O insurance (`$200–$375/mo` Vouch `[P16_VOUCH]`), ongoing AppSec/DPO compliance, GTM base, and explicit `15%` cash contingency buffer.
3. **Capacity & Compliance-Triggered Scaling Spend:**
   - Asset CDN / Voice SFU (`$2.1k–$29.3k/mo` `@ 1M` users `P15`), continuous `24/7` `730 h/mo` T&S moderation shifts (`SEC-OPS-04 $49.1k/mo`, `SEC-OPS-05 $217.1k/mo`), and B2B CAC (`S&M $92k–$135k/mo` at `S04`).

```mermaid
xychart-beta
    title "12-Month $0-Revenue Cash Needed Across Team & Downside Paths ($k USD)"
    x-axis ["RES-01 Solo", "RES-02 India MVP", "RES-03 Pilot+SEC03", "RES-06 Agency", "DOWN-05 DualNative", "RES-04 US Seed"]
    y-axis "USD ($k)" 0 --> 1500
    bar [54.3, 312.2, 651.0, 918.2, 1215.8, 1405.7]
```

## 2. Staged Cash Flow: Gross Receipts (`GTV`) vs Platform Revenue vs Net Burn (`Months 1–30`)

Every cash projection keeps **Merchant GTV** (`buyer-to-merchant own acquirer`), **Recognized NexUP Net Revenue** (`SaaS + LTI + cleared brief fees`), and **Net Monthly Cash Delta** strictly distinct:

| Stage / Adverse Shock ID | Duration | Merchant GTV / mo (`Off-Book`) | Recognized Net Rev / mo | Gross Outflow Burn / mo | One-Time Gate CapEx | Net Cash Delta / mo | Stage Net Cash Required |
|---|---|---:|---:|---:|---:|---:|---:|
| **`CF-STAGE-0-PROOF`** (`Mo 1–4`) | `4 mo` | `$0` | `$0` | `$4,232` | `$3,500` | `-$4,232` | **`$20,428`** |
| **`CF-STAGE-1-MVP`** (`Mo 5–10`) | `6 mo` | `$15,000` | `$1,800` | `$23,556` | `$29,500` | `-$21,756` | **`$160,034`** |
| **`CF-STAGE-2-PILOT`** (`Mo 11–18`) | `8 mo` | `$275,400` | `$16,191` *(S02–03 mid)* | `$51,543` | `$3,000` | `-$35,351` | **`$285,810`** |
| **`CF-STAGE-3-GROWTH`** (`Mo 19–30`) | `12 mo` | `$4,901,250` | `$461,780` *(S04)* | `$466,467` | `$65,000` | **`-$4,687`** | **`$121,239`** *(needs >1,650 orgs)* |
| **`DOWN-01-ZERO-REV-12M`** | `12 mo` | `$0` | `$0` | `$23,556` | `$29,500` | `-$23,556` | **`$312,167`** (`RES-04 US = $1.41M`) |
| **`DOWN-02-SLOW-ADOPTION`** | `12 mo` | `$137,700` | `$14,359` *(-50% S03)* | `$51,543` | `$0` | `-$37,184` | **`$446,205`** (`12-mo shortfall`) |
| **`DOWN-03-REG-TS-SURGE`** | `4 mo` | `$0` | `$3,665` | `$86,064` | `$25,000` | `-$82,399` | **`$354,594`** (`SEC-OPS-04 triggered early`) |
| **`DOWN-04-GPU-FALLBACK`** | `6 mo` | `$4,901,250` | `$461,780` | `$669,328` | `$0` | `-$207,548` | **`$1,245,291`** (`10% L4 P12 CPC-07 fail`) |
| **`DOWN-05-DUAL-NATIVE`** | `12 mo` | `$275,400` | `$28,718` | `$125,349` | `$12,000` | `-$96,632` | **`$1,171,581`** (`Play+iOS CPC-03 bloat`) |

**Key Cash-Flow Conclusion:** Summing `Stage 0` (`$20.4k`) + `Stage 1` (`$160.0k`) + `Stage 2` (`$285.8k`) across an `18`-month India-lean runway totals **`$466,272`** net of early pilot receipts — demonstrating that even a `$500k` pre-seed leaves only `~$33.7k` slack before `DOWN-02` slow B2B sales (`-$37.2k/mo`) or `DOWN-03` early T&S escalation forces headcount freeze or bridge financing. Under `CF-STAGE-3-GROWTH`, Phase 14's `24/7` `SEC-OPS-04` desk (`+$16,521/mo` delta over `S04`) keeps net FCF slightly negative (`-$4,687/mo`) until active B2B density exceeds `~1,650` paying orgs (`$99+/mo`).
