# 05 · Costed Security & Safety Operations Plan & Provisional Risk Tolerances

**Phase 14 · 23 December 2026 · Reconciled Scale & Adverse Safety Economics (`SEC-OPS-01..10`) and Provisional Quantitative Risk Tolerances (`RTOL-01..14`).** Explicitly separates **Verified External Comparators (`Roblox FY25 10-K $1,153.5M = 24% rev`, `IBM 2025 $4.44M breach`)** from **`D0` Hypothetical Staffing & Reserve Bounds** generated reproducibly by [model.py](model.py) without double-counting Phase 06/10/12 baselines.

[Safety Ops Economics CSV](data/security_ops_economics.csv) · [Provisional Risk Tolerances CSV](data/risk_tolerances_and_thresholds.csv) · [Reproducible Model](model.py) · [Verified Sources `SG27–SG31`](data/sources.csv)

---

## 1. Costed Security, Privacy & Moderation Ops Across Scales & Adverse Shocks (`SEC-OPS-01..10`)

> **No-Double-Count Reconciliation Rule:** Every scenario below compares full **Phase 14 Safety/Privacy/Compliance Ops (`L1/L2 moderation + IN 48h Grievance + Age/KYB APIs + AppSec/SOC IR/Bounty + DPO/EAA Legal + Fraud Reserve`)** directly against **Phase 06 `ts_support_monthly_usd`** and **Phase 12 `CPC-01` EAA share (`$2,125/mo`)**, keeping Phase 10 `WAF + Observability` in its own column (`zero hidden double counts!`).

| Scenario (`ID`) | Scale / Shock (`Anchor`) | L1 + L2 Appeals | Age / KYB / Hash APIs | AppSec / SOC / IR + Bounty | Legal / DPO / EAA + Reserve | **P14 Total Safety Ops (`% Rev`)** | **Delta vs P06 T&S + P12 EAA** | **All-In Stack (`incl. P10 WAF`)** |
|---|---|---|---|---|---|---|---|---|
| **`SEC-OPS-01` Pre-Launch Sandbox** | `50` test users (`S01 $0 rev`) | `$0` + `$0` | `$0` | `$1,175` | `$1,850` + `$0` | **`$3,025`** (`N/A`) | **`+$3,020`** (`counsel+pentest prep`) | `$3,025` |
| **`SEC-OPS-02` Closed B2B/LTI Pilot** | `4k` MAU / `25` orgs (`S02 $3.7k`) | `$250` + `$200` | `$170` (`LTI SSO 0 age API`) | `$2,725` | `$2,600` + `$0` | **`$5,945`** (`162.2%`) | **`+$4,787`** (`S02 T&S under-costed!`) | `$6,125` |
| **`SEC-OPS-03` Early Public Launch** | `25k` MAU / `120` orgs (`S03 $28.7k`) | `$950` + `$650` | `$849` | `$8,000` | `$4,700` + `$54` | **`$15,203`** (`52.9%`) | **`+$10,799`** (`IN 48h/DSA/SOC floor`) | `$16,053` |
| **`SEC-OPS-04` Growth Base** | `250k` MAU / `1.5k` orgs (`S04 $461.8k`) | `$2,500` + `$1,800` | `$4,880` | `$22,250` | `$8,500` + `$480` | **`$40,410`** (`8.75%`) | **`+$7,821`** (`tightens S04 FCF to +$4.0k`) | `$43,610` |
| **`SEC-OPS-05` Large Persistent World** | `2.0M` MAU / `8k` orgs (`S13 $3.43M`) | `$8,000` + `$11,792` | `$40,880` | `$90,000` | `$34,000` + `$4,250` | **`$188,922`** (`5.51%`) | **`-$41,930`** (`fits inside S13 $228.7k!`) | `$194,454` |
| **`SEC-OPS-06` Global 4.32M MAU** | `4.32M` MAU (`ARCH-10 $3.65M`) | `$15,000` + `$29,992` | `$95,950` | `$193,000` | `$65,000` + `$12,000` | **`$410,942`** (`11.26%`) | **`+$180,090`** (`vs 2M S13 base`) | `$449,511` |
| **`SEC-OPS-07` Raid Surge (`5x` Flags)** | `2.0M` MAU @ `2.0%` abuse reports | **`$19,600` + `$80,291`** | `$60,880` | `$124,500` | `$41,000` + `$6,800` | **`$333,071`** (`9.71%`) | **`+$102,219`** (`erodes S13 FCF`) | `$338,603` |
| **`SEC-OPS-08` Free Minor Flood** | `1.0M` free MAU (`ARCH-09 $45k`) | `$4,000` + `$8,400` | **`$60,644`** (`45k VPCs`) | `$34,750` | `$17,000` + `$200` | **`$124,994`** (**`277.8%`!**) | **`+$92,405`** (`unviable free flood`) | `$130,526` |
| **`SEC-OPS-09` Breach (`6h/72h` IR)** | `250k` MAU crisis forensics month | `$3,000` + `$2,500` | `$4,880` | **`$128,750`** (`$95k IR`) | **`$47,000`** + `$1,800` | **`$187,930`** (`40.7%`) | **`+$155,341`** (`IBM $4.44M tail`) | `$191,130` |
| **`SEC-OPS-10` Pooled MoR Fraud (`S09`)** | `$1.005M` escrow (`PS04 $438k rev`) | `$3,500` + `$8,550` | `$8,180` | `$28,000` | `$20,000` + **`$35,166`** | **`$103,396`** (`23.6%`) | **`+$54,709`** (`+$170.7k S09 disp!`) | `$106,596` |

### Four Financial Reality Checks From `model.py`:
1. **Early Phase 06 Budgets (`S02`/`S03`) Under-Budget Mandatory Compliance Floors:** Because CERT-In `6h` escalation readiness, India `48h` Grievance Officer accountability, DPO privacy counsel, and external Wasm/API pentests impose non-linear fixed floors (`~$5.9k–$15.2k/mo`), early commercial scale (`S02/S03`) burns `+$4.8k–$10.8k/mo` more than Phase 06's naive T&S percentages! By `S04`, full safety ops (`$40.4k/mo`) narrows S04 FCF from `+$11.8k` down to **`+$4.0k/mo`**.
2. **Closed Institutional Pilots (`SEC-OPS-02`) Beat Open Free Minor Social (`SEC-OPS-08`):** Authenticating students cleanly via `LTI 1.3` school SSO keeps age-token API fees near `$0`, whereas an unmonetized free public wave requiring `45,000` paid consumer parental verification checks (`$49.5k/mo` @ `$1.10`) drives safety burn to **`277.8%` of revenue (`$125k` vs `$45k`)**.
3. **External Benchmark Realism (`Roblox FY25 10-K SG27`):** Roblox spent **`$1,153.5M` (`24%` of revenue, `+$238.0M` YoY)** on Infrastructure & Trust & Safety (incl. `$142.4M` SBC). Any persistent open world hosting public voice + minor UGC faces structural T&S costs far closer to `11%–24%` of revenue once scaling (`SEC-OPS-06` `11.3%` safety-only -> `~22–26%` combined w/ `ARCH-10` infra!).
4. **`PS01` Zero Escrow Protects Trust & Safety Solvency (`SEC-OPS-10`):** Pooled MoR custody (`S09/PS04`) adds `+$54.7k/mo` fraud/KYB reserve strain **on top of** `$170.7k` monthly refund/chargeback sinks!

---

## 2. Provisional Quantitative Risk Tolerances (`RTOL-01..RTOL-14`)

All `14` thresholds in [risk_tolerances_and_thresholds.csv](data/risk_tolerances_and_thresholds.csv) carry explicit accountable owners (`Trust & Safety Lead`, `Identity Lead`, `Runtime Lead`, `DPO`, `Accessibility Lead`), likelihood/impact scores (`15–25`), documented residual limits, and unexecuted validation paths — explicitly flagged **`PROVISIONAL TARGET — UNVALIDATED`**:
- **Critical `25/25` Gates:** `0` active CSAM tolerances & `<15m` isolation / `<=24h` NCMEC `2258A` filing (`RTOL-01`); `0` `AAL3` admin login without phishing-resistant passkeys (`RTOL-10`); `0` unauthorized minor behavioral tracking bytes (`RTOL-02`, `20/25`); `<5,000ms` active revocation & `HTTP 403` offline tablet denial (`RTOL-03`, `20/25`); `<=50ms` Wasm loop kill (`RTOL-04`, `20/25`); `100%` pre-traffic DR `revocation_wal` replay (`RTOL-05`); and `<=6h` CERT-In / `<=72h` GDPR breach filings (`RTOL-06`).
- **Operational & Rights SLAs (`12–20/25`):** `<1s` local mute/exit, `<=48h` IN grievance ack, `<=72h` appeal target (`RTOL-07`); `0` task-scam deposits & duplicate UUID debits (`RTOL-08`); `100%` cross-tenant SQL RLS block (`RTOL-09`); `<=30d` crypto-shredding erasure preserving anonymized ledgers (`RTOL-11`); `<500ms` `FB12` shared-phone purge & `0s` default audio retention (`RTOL-12`); `100%` WCAG `2.2` / `EN 301 549` HTML safety/exit controls (`RTOL-13`); and `>=30d` (`>=60d` wind-down) `Layer 4` export protection (`RTOL-14`).
