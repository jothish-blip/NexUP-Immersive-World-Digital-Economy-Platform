# 03 · Cross-Phase Quantitative Model Reconciliation (`05–17`) & Conflict Register (`CONF-01..12`)

## 1. Unified Economic, Workload & Cash-Flow Reconciliation ([`p19_reconciled_economic_scenarios.csv`](data/p19_reconciled_economic_scenarios.csv))

[`model.py`](model.py) reads the authoritative Phase `06`, `10`, `14`, and `16` CSV datasets directly from disk and recomputes **eleven harmonized cross-phase scenarios** (`RES-00` minimal exploration through `S13 2M MAU` vs `SWL-1M 480k MAU` cleanly separated) with zero row-math imbalance (`max |diff| <= $0.02`):

| Reconciled Scenario (`Origin Sync`) | Orgs / MAU | CCU / Active Rooms | Monthly GTV (`Off-Book`) | Recognized Net Rev | Infra (`P06/10/16`) | `SEC-OPS` (`P14`) | Reconciled Monthly Cash Delta (`FCF`) | Cumulative Cash / Solvency Finding |
|---|---|---|---:|---:|---:|---:|---:|---|
| **`P19-SCN-00-MINIMAL`** (`RES-00` Exist HW) | `0` / `10` | Personal Laptop | `\$0` | `\$0` | `\$50` | `\$25` *(templates)* | **`-\$143.75`** | **`\$1,725.00/yr`**: Minimal safe exploration pre-bench/contractors |
| **`P19-SCN-01-STAGE0`** (`RES-01` `M1–4`) | `0` / `50` | Local + `\$1.5k` Bench | `\$0` | `\$0` | `\$280` | `\$800` *(replaces `SEC01`)* | **`-\$4,232.00`** | **`\$20,428.00`** (`Mo 1–4` ceiling incl. `\$3.5k` Incorp+bench) |
| **`P19-SCN-02-STAGE1`** (`RES-02`, `M5–12`) | `0` build | Staging Canary (`5.5` FTE) | `\$0` | **`\$0`** *(strict)* | `\$850` | `\$2,450` *(absorbs `SEC01`)* | **`-\$24,015.61`** | **`\$226,224.88`** (`M5–12` dedup CapEx `\$34.1k`; `\$229.7k` alone) |
| **`P19-SCN-03-STAGE2`** (`RES-03`, `M13–20`) | `25->120` / `14.5k` | `~200–500` CCU | `\$275,400` | `\$16,191` | `\$1,850` | `\$17,916` | **`-\$35,811.26`** | **`\$289,490.08`** gap -> **`\$536,142.96`** w/ rev (`\$665,673.36` `@ \$0` rev) |
| **`P19-SCN-04-S04-SEC04`** (`RES-05==CF3`) | `1,500` / `250k` | `~1.1%` active | `\$4,901,250` | `\$461,780` | `\$9,157` | **`\$49,485`** *(`SEC04+\$375`)* | **`-\$5,061.62`** | Exact `\$0.00` diff w/ `RES-05` -> needs **`>~1,660` orgs** |
| **`P19-SCN-05A-S13-2M-MAU`** (`Approach D` @ `2M`) | `8,000` / `2M` | `~4.17× SWL-1M` eq. | `\$36,594,000` | `\$3,428,900` | `\$138,804` *(P06 S13)* | `\$228,727` | **`+\$331,815.45`** | Profitable (`D0` model) ONLY if client render (`<5%` GPU) + `8k` orgs hold |
| **`P19-SCN-05B-SWL1M-480K`** (`P10 SWL-1M`) | `~8k` / **`480k` MAU** | `5,444.44` Little's CCU | `\$0` | `\$485,000` *(P10 D0)* | `\$68,622` (`\$19.7k` OCI) | `\$49,110` *(SEC04)* | **`+\$275,268.45`** *(Pre-G&A)* | Backend-only TCO (`+\$92k` SRE); kept strictly distinct from `2M` MAU `S13` |
| **`P19-SCN-06-INDIA-PPP`** (`S11` `@ ₹85/\$`) | `1,800` / `500k` | `4GB` Android `+28%` CDN | `\$1,387,800` | `\$138,150` | `\$2,614` | `\$24,095` | **`-\$46,601.29`** | Needs `>2,500–3,200` India SMBs (`\$0` consumer fees viable) |
| **`P19-SCN-07-GPU-COLLAPSE`** (`S06` `45%` L4) | `8,000` / `2M` | `45%` L4 + `25%` always-on | `\$36,594,000` | `\$3,428,900` | **`\$6,496,870`** | `\$643,336` | **`-\$6,538,320.80`** | **FALSIFIED SCENARIO:** `10%` fallback (`DOWN-04`) loses `\$1.25M / 6 mo` (not all cloud models) |
| **`P19-SCN-08-MOR-ESCROW`** (`S09 + SEC10`) | `1,500` / `250k` | `\$1.0M` buyer custody | `\$4,901,250` | `\$438,260` | `\$9,157` | `\$89,927` | **`-\$229,049.64`** | **FALSIFIED SCENARIO:** `18%–20%` RTO loses `-\$10.17`/order + licensing risk |
| **`P19-SCN-09-VIRAL-MINOR`** (`ARCH09 + SEC08`) | `250` / `1M` free | `45k` VPC checks (`\$1.10`) | `\$0` | `\$45,000` | `\$162,986` | **`\$145,084`** | **`-\$586,994.97`** | **`322.4%` of rev** eaten by minor T&S + S04 base OpEx (`hypothetical shock`) |

> **Complete Zero-Revenue Stress (`DOWN-00-STAGE0-2-ZERO-REV`):** Stopping pre-build caps exposure at `\$1,725/yr` (`RES-00`) or `\$20,428` (`Stage 0`). If Stages `0–2` (`M1–20`) run full course at **`\$0` revenue**, deduplicated cumulative cash burn is **`\$665,673.36`** (`\$669,173.36` prior to removing `\$3,500` duplicate Stage-0 setup), vs **`\$536,142.96`** with midpoint Stage-2 pilot revenue (`\$539,642.96` pre-dedup).

---

## 2. Consolidated Conflict & Contradiction Resolution Register ([`cross_phase_conflicts_and_resolutions.csv`](data/cross_phase_conflicts_and_resolutions.csv))

| Conflict ID | Domain | Original Conflict / Drift Across Phases | Disposition & Consolidated Resolution | Remaining Open Test |
|---|---|---|---|---|
| **`CONF-01`** | Provenance (`04/05/17`) | Phase 04/17 cited `Ofgem £600k` while Phase 05 excluded `Ofgem (619)` & `NPCI (131)` + `28` `404`s | **`RESOLVED` (`P19-AUD-01`):** Removed `Ofgem` from Phase 17; kept `Swansea`, `Birmingham`, `Labster`, `Coban` | Zero remaining reference |
| **`CONF-02`** | Concurrency (`10`) | `8,400` (`peak*0.42`) vs `5,444.44` Little's Law mean CCU | **`RESOLVED`:** Use `5,444.44` `true_avg_ccu` × explicit `1.25×` headroom (`6,805.56`) | Measure peak/mean ratio (`EXP_B01`) |
| **`CONF-03`** | Voice Bitrate (`10`) | Comment `2.7 MB/min` vs `0.45 MB/min` multiplier | **`RESOLVED`:** Derived `0.6003 MB/min` (`Opus 48k` × `1.45` VAD + `15%` TURN) + free cap | Live TURN NAT % (`EXP_B14/X08`) |
| **`CONF-04`** | Wire Cap (`04/10/11/17`) | `<20 MB`, `22 MB`, `25 MB`, and `98 MB` thresholds | **`RECONCILED`:** `25 MB` manifest × `(1-12% cache)` = `<=22 MB` wire (`<20 MB`/`12 MB` mobile aim) | Step-0 `4GB` Android (`EXP_G01/02`) |
| **`CONF-05`** | CDN Cache (`10/15`) | `85%` assumed vs `73.2%–84.9%` Zipf (`53.5%` mutable) | **`MITIGATED`:** Immutable `SHA-256` paths + `Cloudflare R2` (`\$0` origin egress `ADR-04`) | Stage `<\$500` PoP test (`EXP_B16`) |
| **`CONF-06`** | Tail Metrics (`15`) | `tcp_p95_ms` hid `65.1 ms` cellular HoL stall on `4/5` runs | **`RESOLVED`:** Alert strictly on **`p99/max`**; split UDP motion from TCP checkout (`REQ-MVP-08`) | Linux `tc/netem` WAN test (`EXP_X03`) |
| **`CONF-07`** | Sandbox (`08/15`) | Node `worker_threads` bypassed via native `Buffer.alloc` | **`RESOLVED`:** Ban arbitrary scripts Day 1 (`REQ-MVP-02`); gate future UGC in `Wasmtime+cgroups` | Run `STEST-01` inside Linux cgroups |
| **`CONF-08`** | Growth FCF (`06/14/16`) | `S04 +\$11.83k` vs `RES-05` `\$2.5k` delta | **`RESOLVED`:** Deducted `\$2,125` EAA QA overlap + synced `\$375` Seed D&O -> **`-\$5,061.62/mo` (`>=1,660` orgs)** | Measure Day-90 cohort (`VPLAN-04`) |
| **`CONF-09`** | Stage Build & Dedup (`16/17`) | Old `5–8 mo`/`\$1.8k` rev + `\$3.5k` dup CapEx | **`RESOLVED` (`P17/P20`):** `M1–4 / M5–12 / M13–20`, `\$34.1k` dedup CapEx -> **`\$536.1k` (`\$665.7k` `\$0`-rev)** | Lock Stage-1 cash before Wave 1 |
| **`CONF-10`** | Stage-0 Gate (`17/20`) | `<25%` vs `<20%/\>=40%` & parallel sequence | **`RESOLVED` (`P20`):** `33–47` prospects (`>=5` PoC letters): `>=40%` advance / `<20%` stop & reassess/pivot (parallel discovery) | Prep+consent+approval pre-outreach |
| **`CONF-11`** | Stack Locks (`11/15`) | `Babylon vs Three` (`ADR-01`) & `Go vs Rust/C++20` (`ADR-02`) | **`OPEN CONDITIONAL GATES`:** Keep both explicitly undecided until Step-0 bench & Linux CI | Step-0 `MS-0` hardware & CI bench |
| **`CONF-12`** | Cases & Tracker (`02/04/18`) | `95` vs `105` DAX & curriculum complete vs `0%` personal credit | **`RESOLVED`:** `95 + 10 = 105` DAX traced in `419` ISICs; `progress-tracker.md` locked `15/15 NOT STARTED` | Founder personal study (`A35`) |
