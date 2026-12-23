# 05 · Property Economics, Commercial Feasibility, Occupancy Scenarios, and Competitor Research

**Phase 09 · 23 December 2026 (Corrected Review Edition) · Reproducible Workload & Financial Model (`model.py`).** Evaluates realistic operational workloads across **12 deterministic scenarios (`HS01–HS12`)**, **17 clean un-overloaded sensitivity sweeps (`SW-*`)**, explicit **Phase 06 company P&L reconciliation (`phase06_reconciliation.csv`)**, and **12 competitors (`CMP-H01–CMP-H12`)**. Separates registered vs paying vs active vs vacant spaces, simultaneous occupancy, monthly visits, churn/renewal, 7 infrastructure workload components (storage/recovery, DB ops, orchestration compute, **explicit 5% `HS05` GPU fallback**, sync/asset bandwidth, WebRTC SFU voice, and monitoring/jobs/security), and all four accounting layers (**Infra -> Gross Contribution -> Operating Profit (EBITDA) -> Actual Free Cash Flow**). **All workload tariffs, targets, and scenario figures remain strictly unvalidated `D0` desk hypotheses.**

[Reproducible Model Script](model.py) · [12 Scenarios CSV](data/occupancy_economics.csv) · [17 Sensitivity Sweeps CSV](data/occupancy_sensitivity.csv) · [Phase 06 Reconciliation CSV](data/phase06_reconciliation.csv) · [12 Competitors CSV](data/competitor_property_systems.csv)

---

## 1. Realistic Infrastructure Workloads vs Provisional Hibernation Targets (`Section 10`)

A persistent property architecture decouples durable state storage (`Cloudflare R2 $0.0185/GB-mo x 1.5` backup/PITR replication `TF04`), database reads/writes (`$0.20/GB-mo` + `$1.00/M` row writes benchmark `NH13`), stateful room wake/hibernation, optional `L4` server GPU fallback (`$0.805/$0.9664/hr` `TF01/02`), CDN + multiplayer synchronization traffic (`~12–30 MB/user-hr @ $0.085/$0.109/GB` `TF05`), managed `WebRTC SFU` voice (`$0.0008/user-min` conservative `TF06` benchmark), and background jobs/monitoring/security logs:
- **Provisional Engineering Hypothesis (`NH13` Hibernation):** Under `WebSocket Hibernation API` billing rules, inactive spaces incur zero active compute duration fees; actual wake latency (`O02` `<2s` target), revocation propagation (`O108` `<5s` target), and real idle savings remain **provisional design targets requiring benchmark verification (`EXP_H08`, `EXP_H10`)**, not observed test telemetry.
- **Hidden Voice Relay Cost Discovery on Free Rooms (`HS01`):** Even with hibernated compute, giving `100,000` free personal homes (`8,500` active/mo) unrestricted cloud SFU voice rooms generates **`$4,700.16/mo` in voice relay fees out of `$7,746.55/mo` total infra (`~61%`)**, showing why small free rooms (`2–4` users) must default to text or low-cost WebRTC topology rather than always-on cloud SFU (`HS01 vs HS02 $424,108.60/mo`).

---

## 2. Reproducible 4-Layer Occupancy Economics (`HS01–HS12` · `D0` Hypothetical)

| `ID` & Scenario (`reg / pay / act / % vac`) | Visits/Mo (`Sim`) | Churn (`Renew%`) | Hyp. Rev | Total Infra (`incl. GPU + Voice`) | Gross Contrib (`GM%`) | Housing + Corp OpEx | Operating Profit (EBITDA) | Actual FCF (`BE Tenants`) |
|---|---|---|---|---|---|---|---|---|
| `HS01` Free Homes (`100k reg / 0 pay / 8.5k act / 91.5%`) | `119k` (`1.6`) | `8.0%` (`92%`) | `$0.00` | `$7,746.55` (`$0.08/reg`) | `-$8,571.55` (`N/A`) | `$30,000` | `-$38,571.55` | `-$38,771.55` (`N/A`) |
| `HS02` Free Homes `24/7` Warm RAM (`100k / 0 / 8.5k`) | `119k` (`1.6`) | `8.0%` (`92%`) | `$0.00` | **`$424,108.60`** (`$4.24/reg`) | `-$424,933.60` | `$30,000` | `-$454,933.60` | `-$455,133.60` (`N/A`) |
| `HS03` Low-Util Commercial (`1,550 / 1,550 / 233 / 85%`) | `41.9k` (`2.2`) | `4.0%` (`96%`) | `$85,947.50` | `$984.24` (`1.15%`, `$0` GPU) | `$65,062.81` (`75.7%`) | `$80,000` | `-$14,937.19` | `-$16,217.19` (`1,906`) |
| `HS04` Low-Util Commercial `24/7` L4 GPU (`1,550`) | `41.9k` (`2.2`) | `4.0%` (`96%`) | `$85,947.50` | **`$908,629.38`** (`1057%`, `$898.4k` GPU) | `-$845,256.84` | `$90,000` | `-$935,256.84` | `-$936,936.84` (`UNVIABLE`) |
| `HS05` Growth `5%` GPU Fallback (`8,180 / 8,180 / 4,908 / 40%`) | `1.57M` (`2.8`) | `4.0%` (`96%`) | `$672,396.00` | **`$76,399.93`** (`11.36%`, **`$42.9k` GPU**) | `$469,216.70` (`69.8%`) | `$440,000` | `+$29,216.70` | **`+$18,265.03`** (`7,671`) |
| `HS06` Mall Operators (`200 / 200 / 130 / 35%`) | `182k` (`14.0`) | `5.0%` (`95%`) | `$39,800.00` | `$8,979.04` (`22.56%`, `$3.1k` GPU) | `$22,579.76` (`56.7%`) | `$46,000` | `-$23,420.24` | `-$24,380.24` (`408`) |
| `HS07` Seasonal Campuses (`1,500 / 1,500 / 750 / 50%`) | `315k` (`8.5`) | `1.5%` (`98.5%`) | `$135,000.00` | `$21,729.64` (`16.10%`, `$15.4k` SFU) | `$87,620.36` (`64.9%`) | `$93,000` | `-$5,379.64` | `-$7,299.64` (`1,593`) |
| `HS08` Event Venues Burst (`500 / 500 / 400 / 20%`) | `208k` (`65.0`) | `6.0%` (`94%`) | `$32,500.00` | `$8,007.80` (`24.64%`, `$6.6k` SFU) | `$15,055.95` (`46.3%`) | `$36,000` | `-$20,944.05` | `-$21,664.05` (`1,196`) |
| `HS09` Enterprise Offices (`800 / 800 / 440 / 45%`) | `264k` (`6.0`) | `2.5%` (`97.5%`) | `$96,000.00` | `$26,809.71` (`27.93%`, `$20.3k` SFU) | `$43,142.29` (`44.9%`) | `$123,000` | `-$79,857.71` | `-$82,457.71` (`2,281`) |
| `HS10` Disputes & Churn Stress (`1,550 / 1,550 / 620`) | `86.8k` (`2.0`) | `8.0%` (`92%`) | `$85,947.50` | `$1,565.32` (`1.82%`) | `$24,527.61` (`28.5%`) | `$96,000` | `-$71,472.39` | `-$73,392.39` (`6,067`) |
| `HS11` India PPP (`2,750 / 2,750 / 1,375 / 50%`) | `302.5k` (`2.4`) | `6.0%` (`94%`) | `$32,312.50` | `$4,689.11` (`14.51%`, `$3.4k` SFU) | `$16,213.16` (`50.2%`) | `$53,000` | `-$36,786.84` | `-$37,626.84` (`8,990`) |
| `HS12` Shutdown Mass Export (`2k reg / 0 pay / 2k act`) | `4k` (`1.0`) | `0.0%` | `$0.00` | `$386.16` (`$1.00` DB, `$0` R2 egress alt) | `-$4,886.16` | `$33,000` | `-$37,886.16` | `-$38,086.16` (`N/A`) |

*Key Corrections & Clean Sensitivity Results (`occupancy_sensitivity.csv`):*
- **`HS05` 5% Optional GPU Correction:** Explicitly pricing `5%` GPU fallback sessions across `1,570,560` monthly visits adds **`$42,867.70/mo` GPU spend** (`56.1%` of `HS05`'s `$76,399.93/mo` total infra). Even at scale, infra takes `11.36%` of property revenue, leaving modest `$18,265.03/mo` actual Free Cash Flow (`BE = 7,671` paying tenants) — never trivialized.
- **Unmixed Free Personal Home Subsidy Burden (`SW-FREE-RATIO-5X..250X`):** Keeping `standalone_rev_usd = $0.00` strictly separate from comparator paid revenue, a `250:1` free-to-paid cohort (`387,500` registered free homes / `32,938` monthly active) consumes `$30,021.63/mo` hibernated infra + `$3,196.90` support (`FCF = -$33,418.53/mo`, equal to `~38.6%` of `HS03` reference property revenue due largely to cloud SFU voice!), versus **`$1,643,424.53/mo`** (`19.1x` `HS03` rev) without hibernation!
- **Third-Party Mall Operator Break-Even (`SW-MALL-VAC-10..75`):** Modeling strictly the independent mall operator entity (`20` booths @ `$35/mo`, `15%` platform commission, `$199/mo` mall tier + `$40` maint), operator FCF drops from `+$296.50` (`10%` vacant) to **`-$1.00/mo` at `60%` vacancy (`8/20` occupied)** — breaking even at **`~9/20` occupied booths (`45%` occ) BEFORE operator marketing/moderation labor** (`A19`).

---

## 3. Reconciliation With Phase 06 Company-Level Financials (`phase06_reconciliation.csv`)

To prevent double-counting NexHousing overhead against Phase 06's full-company scenarios (`S04, S11, S13`), [phase06_reconciliation.csv](data/phase06_reconciliation.csv) isolates property-tier slice (`~18.6%–23.4%` of total company revenue) plus allocated shared R&D/G&A:
- **`HS03` (`1.5k` shops) ↔ `Phase 06 S04` (`$461.8k` total company rev):** `HS03` carries `$85.9k` standalone space lease rev (`18.6%` of company), `$984` core hosting/voice infra, `$32k` direct housing team ops, and `$48k` allocated shared corporate overhead (cleanly inside `S04`'s `$322k` total OpEx — **zero double-counting**). Crucially, `HS03` proves sub-scale standalone property leases lose `-$16.2k/mo` FCF without companion commerce/creator/enterprise streams.
- **`HS05` (`8.18k` spaces, 5% GPU) ↔ `Phase 06 S13` (`$3.43M` total company rev):** `HS05`'s granular `$76.4k` housing infra (which explicitly accounts for `$42.9k` optional GPU + `$22.5k` SFU voice) + `$440k` housing-allocated OpEx reconciles directly under `S13`'s `$138.8k` total infra / `$2.05M` OpEx / `$331.8k` company FCF ceiling (`$18.3k` standalone property FCF).
- **`HS11` (`2.75k` India rooms) ↔ `Phase 06 S11` (`$138.2k` India company rev):** Both independently confirm sub-scale India localized pricing (`₹799–₹1,499/mo`) generates negative EBITDA/FCF (`-$37.6k/mo` property FCF vs `-$46.6k/mo` Phase 06 FCF) due to voice/CDN (`+28%`) and `2.36%` payment fees below `~9,000` rooms.

---

## 4. Competitor Property Systems Matrix (`competitor_property_systems.csv`)

Synthesizing **`12` verified competitors (`CMP-H01–CMP-H12`)**:
- **Virtual Land Precedents (`Second Life`, `Decentraland`, `The Sandbox`):** `Second Life` proves dedicated hobbyist/roleplay rental communities persist (`$4–$166/mo` Mainland `NH02`, `$199/mo` estates `E10`), whereas crypto NFT land caps (`90,601` parcels `NH05` `-89%` crash; `166,464` parcels `-95%` crash) proved artificial scarcity spawns empty speculative ghost towns.
- **Instanced & Non-Scarce Social/Game Hosts (`VRChat`, `Roblox`, `UEFN`, `Spatial.io`, `OpenSim`):** `Roblox Private Servers` (`NH06`), `VRChat Group instances` (`W04`), and `OpenSimulator Hypergrid .oar archives` (`NH08`) show persistent community utility thrives on **instanced URLs & portable snapshots** — while `Spatial.io`'s July 2026 consumer free-tier elimination (`PROP-05`) and `Workrooms`/`Rec Room`/`ENGAGE XR`'s `2026` shutdowns (`P04-UQ07`) demonstrate acute tenant vulnerability when closed platforms shift terms overnight.
- **Conventional Hosting & Property SaaS Ceilings (`Shopify`, `WordPress.com`, `Gather`, `Cloudbeds`, `Omniverse/Matterport`):** `Shopify` (`$39/$105/$399` `NH15`), `WordPress` (`$45–$70` `NH16`), `Gather` (`$12/seat` `NH14`), and `Cloudbeds` (`NH17`) set strict unit-price and data-portability floors NexHousing must match or beat through verified spatial ROI.
