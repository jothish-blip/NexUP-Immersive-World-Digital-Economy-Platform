# 05 · Costed Security & Safety Operations Plan & Provisional Risk Tolerances

**Phase 14 · 23 December 2026 · Reconciled Scale & Adverse Safety Economics (`SEC-OPS-01..10`) and Provisional Quantitative Risk Tolerances (`RTOL-01..14`).** Explicitly separates **Verified External Comparators (`Roblox FY25 10-K $1,153.5M = 24% rev`, `IBM 2025 $4.44M breach`)** from **`D0` Hypothetical Staffing & Reserve Bounds** generated reproducibly by [model.py](model.py) without double-counting Phase 06/10/12 baselines.

[Safety Ops Economics CSV](data/security_ops_economics.csv) · [Provisional Risk Tolerances CSV](data/risk_tolerances_and_thresholds.csv) · [Reproducible Model](model.py) · [Verified Sources `SG27–SG31`](data/sources.csv)

---

## 1. Costed Security, Privacy & Moderation Ops Across Scales & Adverse Shocks (`SEC-OPS-01..10`)

> **No-Double-Count Reconciliation Rule:** Every scenario below compares full **Phase 14 Safety/Privacy/Compliance Ops (`L1/L2 moderation + IN 48h Grievance + Age/KYB APIs + AppSec/SOC IR/Bounty + DPO/EAA Legal + Fraud Reserve`)** directly against **Phase 06 `ts_support_monthly_usd`** and **Phase 12 `CPC-01` EAA share (`$2,125/mo`)**, keeping Phase 10 `WAF + Observability` in its own column (`zero hidden double counts!`).

| Scenario (`ID`) | Scale / Shock (`Anchor`) | L1 + L2 Appeals | Age / KYB / Hash APIs | AppSec / SOC / IR + Bounty | Legal / DPO / EAA + Reserve | **P14 Total Safety Ops (`% Rev`)** | **Delta vs P06 T&S + P12 EAA** | **All-In Stack (`incl. P10 WAF`)** |
|---|---|---|---|---|---|---|---|---|
| **`SEC-OPS-01` Pre-Launch Sandbox** | `50` test users (`S01 $0 rev`) | `$0` + `$0` | `$0` | `$1,175` | `$1,850` + `$0` | **`$3,025`** (`N/A`) | **`+$3,020`** (`counsel+pentest prep`) | `$3,025` |
| **`SEC-OPS-02` Closed B2B/LTI Pilot** | `4k` MAU / `25` orgs (`S02 $3.7k`) | `$450` + `$300` | `$170` (`LTI SSO 0 age API`) | `$2,725` | `$2,600` + `$0` | **`$6,245`** (`170.4%`) | **`+$5,087`** (`S02 T&S under-costed!`) | `$6,495` |
| **`SEC-OPS-03` Early Public Launch** | `25k` MAU / `120` orgs (`S03 $28.7k`) | `$2,738` + `$800` | `$849` | `$8,000` | `$4,700` + `$54` | **`$17,141`** (`59.7%`) | **`+$12,737`** (`IN 48h/DSA/SOC floor`) | `$17,429` |
| **`SEC-OPS-04` Growth Base (`1 24/7 Seat`)** | `250k` MAU / `1.5k` orgs (`S04 $461.8k`) | **`$11,680`** + `$1,800` | `$4,880` | `$22,250` | `$8,500` + `$0` | **`$49,110`** (`10.63%`) | **`+$16,521`** (`pushes S04 FCF to -$4.69k`) | `$51,991` |
| **`SEC-OPS-05` Large World (`3 Seats`)** | `2.0M` MAU / `8k` orgs (`S13 $3.43M`) | **`$36,135`** + `$11,792` | `$40,880` | `$90,000` | `$34,000` + `$4,250` | **`$217,057`** (`6.33%`) | **`-$13,795`** (`fits S13 $228.7k cushion`) | `$222,589` |
| **`SEC-OPS-06` Global 4.32M (`6 Seats`)** | `4.32M` MAU (`ARCH-10 $3.65M`) | **`$78,840`** + `$29,992` | `$95,950` | `$193,000` | `$65,000` + `$12,000` | **`$474,782`** (`13.01%`) | **`+$243,930`** (`vs 2M S13 base`) | `$513,351` |
| **`SEC-OPS-07` Raid Surge (`8 Seats`)** | `2.0M` MAU @ `2.0%` abuse reports | **`$122,640` + `$80,291`** | `$60,880` | `$124,500` | `$41,000` + `$6,800` | **`$436,111`** (`12.72%`) | **`+$205,259`** (`erodes S13 FCF`) | `$441,643` |
| **`SEC-OPS-08` Free Minor Flood** | `1.0M` free MAU (`ARCH-09 $45k`) | `$24,090` + `$8,400` | **`$60,644`** (`45k VPCs`) | `$34,750` | `$17,000` + `$200` | **`$145,084`** (**`322.4%`!**) | **`+$112,495`** (`unviable free flood`) | `$150,616` |
| **`SEC-OPS-09` Breach (`6h/72h` IR)** | `250k` MAU crisis forensics month | `$13,140` + `$2,500` | `$4,880` | **`$128,750`** (`$95k IR`) | **`$47,000`** + `$0` | **`$196,270`** (`42.5%`) | **`+$163,681`** (`IBM $4.44M tail`) | `$199,151` |
| **`SEC-OPS-10` Pooled MoR KYB (`S09`)** | `$1.005M` escrow (`PS04 $438k rev`) | `$13,140` + `$8,550` | `$8,180` | `$28,000` | `$20,000` + **`$12,057`** | **`$89,927`** (`20.5%`) | **`+$41,240`** (`+$170.7k P06 disp`) | `$92,808` |

### Four Financial Reality Checks From `model.py` (`Updated Post-Audit P14-AUD-01`):
1. **Continuous `24/7` Seat Math Shows `S02–S04` Under-Budget Safety Ops:** Maintaining even **`1` continuous `24/7` moderation desk (`4.56 FTEs = 730 hrs/mo/seat`)** pushes `S04` (`250k MAU`) safety ops to **`$49,110/mo` (`+$16,521` above S04 `$30.5k T&S + $2.1k EAA`)** — eliminating `S04`'s thin `+$11,834/mo` Phase 06 FCF (`-$4,687/mo` FCF deficit before WAF) unless org ARPU or paid density rises! Early `S02/S03` run `+$5.1k–$12.7k/mo` over naive T&S lines due to CERT-In `6h`, India `48h` Grievance Officer, and external AppSec floors (`reconciled in Phase 16`).
2. **Closed Institutional Pilots (`SEC-OPS-02`) Beat Open Free Minor Social (`SEC-OPS-08`):** Authenticating students cleanly via `LTI 1.3` school SSO keeps age-token API fees near `$0`, whereas an unmonetized free public wave requiring `45,000` paid consumer parental verification checks (`$49.5k/mo` @ `$1.10`) plus `2` `24/7` moderation desks drives safety burn to **`322.4%` of revenue (`$145.1k` vs `$45k`)**.
3. **External Benchmark Realism (`Roblox FY25 10-K SG27`):** Roblox spent **`$1,153.5M` (`24%` of revenue, `+$238.0M` YoY)** on Infrastructure & Trust & Safety (incl. `$142.4M` SBC). At `4.32M MAU` (`6` multilingual `24/7` desks = `27.4 FTEs`), safety/SOC ops hits `13.0%` of revenue (`$474.8k/mo`, rising toward `~27%` combined w/ `ARCH-10` infra!).
4. **`PS01` Zero Escrow Protects Trust & Safety Solvency (`SEC-OPS-10`):** Pooled MoR custody (`S09/PS04`) adds `+$41.2k/mo` incremental KYB & arbitration Ops (`$12.1k` reserve without double-counting `S09`'s `$170.7k` payment/clawback loss!).

---

## 2. Provisional Quantitative Risk Tolerances (`RTOL-01..RTOL-14`)

All `14` thresholds in [risk_tolerances_and_thresholds.csv](data/risk_tolerances_and_thresholds.csv) carry explicit accountable owners (`Trust & Safety Lead`, `Identity Lead`, `Runtime Lead`, `DPO`, `Accessibility Lead`), likelihood/impact scores (`15–25`), documented residual limits, and unexecuted validation paths — explicitly flagged **`PROVISIONAL TARGET — UNVALIDATED`**:
- **Critical `25/25` Gates:** `0` active CSAM tolerances, `<1s` sync hash quarantine (`all tiers`), `<=24h` human pilot / `<15m` `24/7` `SEC-OPS-04+` triage & `<=24h` NCMEC `2258A` filing (`RTOL-01`); `0` `AAL3` admin login without phishing-resistant passkeys (`RTOL-10`); `0` unauthorized minor behavioral tracking bytes (`RTOL-02`, `20/25`); `<5,000ms` active revocation & `HTTP 403` offline tablet denial (`RTOL-03`, `20/25`); `<=50ms` Wasm loop kill (`RTOL-04`, `20/25`); `100%` pre-traffic DR `revocation_wal` replay (`RTOL-05`); and `<=6h` CERT-In / `<=72h` GDPR breach filings (`RTOL-06`).
- **Operational & Rights SLAs (`12–20/25`):** `<1s` local mute/exit, `<=48h` IN grievance ack, `<=72h` appeal target (`RTOL-07`); `0` task-scam deposits & duplicate UUID debits (`RTOL-08`); `100%` cross-tenant SQL RLS block (`RTOL-09`); `<=30d` crypto-shredding erasure preserving anonymized ledgers (`RTOL-11`); `<500ms` `FB12` shared-phone purge & `0s` default audio retention (`RTOL-12`); `100%` WCAG `2.2` / `EN 301 549` HTML safety/exit controls (`RTOL-13`); and `>=30d` (`>=60d` wind-down) `Layer 4` export protection (`RTOL-14`).
