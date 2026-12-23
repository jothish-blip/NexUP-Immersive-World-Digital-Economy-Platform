# 05 · Property Economics, Commercial Feasibility, Occupancy Scenarios, and Competitor Research

**Phase 09 · 23 December 2026 · Desk & Reproducible Unit Economics Model (`model.py`).** Evaluates infrastructure vs active occupancy across **12 deterministic scenarios (`HS01–HS12`)** and **17 parametric sensitivity sweeps (`SW-*`)**, compares **12 external property systems (`CMP-H01–CMP-H12`)**, and establishes when virtual properties generate genuine commercial utility versus speculative bubbles or idle compute bleed. **All NexUP pricing, occupancy assumptions, and scenario outputs represent strictly unvalidated `D0` desk hypotheses.**

[Reproducible Model Script](model.py) · [12 Occupancy Scenarios CSV](data/occupancy_economics.csv) · [17 Sensitivity Sweeps CSV](data/occupancy_sensitivity.csv) · [12 Competitors CSV](data/competitor_property_systems.csv)

---

## 1. Storage vs Active Simulation vs Cloud Rendering (`Section 10` Economics)

A persistent virtual property does **NOT** require burning server GPUs (`$0.805/hr` US / `$0.9664/hr` India `TF01–02`) or continuous stateful memory (`$12.50/M GB-s` `NH13`) while nobody is inside (`Phase 07` architectural separation):
- **Durable Cold State Storage (`Cloudflare R2 $0.0185/GB-mo + $0 egress` `TF04` & `Durable Objects SQLite $0.20/GB-mo` `NH13`):** Storing a `35 MB` personal home layout or `200 MB` retail storefront snapshot costs **`~$0.0007–$0.0037/space/month`** at rest.
- **Active State Hibernation (`WebSocket Hibernation API` `NH13`):** Compute duration bills **ONLY while active visitor requests wake the room**; empty idle rooms incur **`$0` active compute duration charges**.
- **Anti-Pattern Exposure (`24/7` Unhibernated Memory or Always-On Cloud GPU):** Keeping `100,000` free apartments warm in `128 MB` memory `720 hrs/mo` (`HS02`) burns **`$406,799.60/mo`** infra (`$4.068/room/mo` vs `$0.0135/room/mo` in `HS01` — **`301x` higher!**). Keeping `1,550` low-occupancy (`15%`) retail stores dedicated on `L4` cloud GPU servers (`HS04`) burns **`$898,719.96/mo`** (`1,045.66%` of revenue!).

---

## 2. Reproducible Property Occupancy & Stress Scenarios (`HS01–HS12` · `D0` Hypothetical)

| `ID` & Scenario (`spaces` / `% occ`) | Assumed Fee | Hyp. Rev (`$/mo`) | Total Infra (`$/mo`) | Infra `/space` & `% Rev` | Dispute + Support | Net Housing Margin (Pre-Co G&A) | Hyp. BE Count & Core Takeaway (`D0`) |
|---|---|---|---|---|---|---|---|
| `HS01` Free Personal Homes (`100k`, `5%` hib) | `$0.0` | `$0.0` | `$1,350.05` | `$0.0135` (`N/A`) | `$400.00` | `-$13,750.05` | Cold hibernation makes free homes `~1.35¢/mo` infra, cross-subsidized only if B2B converts |
| `HS02` Free Personal Homes (`100k`, `24/7` warm) | `$0.0` | `$0.0` | `$406,799.60` | `$4.0680` (`N/A`) | `$400.00` | `-$419,199.60` | Fatal `301x` compute bleed from forgetting idle state hibernation (`NH13` proof) |
| `HS03` Low-Occ Commercial (`1,550`, `15%` hib) | `$55.45` | `$85,947.50` | `$221.43` | `$0.1429` (`0.26%`) | `$10,791.95` | `+$42,934.12` | `BE=662`; elastic hibernation insulates platform margin from low foot traffic |
| `HS04` Low-Occ Commercial (`1,550`, `15%` L4 GPU) | `$55.45` | `$85,947.50` | `$898,719.96` | `$579.82` (`1045.7%`) | `$14,666.95` | `-$869,439.41` | `UNVIABLE`: always-on GPU room servers collapse unit contribution unconditionally |
| `HS05` Commercial Growth (`8,180`, `60%` hib) | `$82.20` | `$672,396.00` | `$5,256.83` | `$0.6426` (`0.78%`) | `$55,449.77` | `+$446,689.40` | `BE=2,207`; scalable only if merchants earn net positive kept sales ROI (`P04-UQ02`) |
| `HS06` Multi-Tenant Mall Operators (`200`, `65%`) | `$199.00` | `$39,800.00` | `$251.39` | `$1.2569` (`0.63%`) | `$4,641.20` | `+$10,907.41` | `BE=138`; sublease operators themselves break even at **~`9/20` booths (`45%` occ)** |
| `HS07` Institutional Campuses (`1,500`, `50%` seasonal) | `$90.00` | `$135,000.00` | `$487.26` | `$0.3248` (`0.36%`) | `$12,150.00` | `+$64,362.74` | `BE=712`; off-semester cold R2 snapshots preserve labs cleanly between terms |
| `HS08` Scheduled Event Venues (`500`, `12h/mo` burst) | `$65.00` | `$32,500.00` | `$131.41` | `$0.2628` (`0.40%`) | `$4,286.25` | `+$10,082.34` | `BE=321`; elastic bursts beat flat `Second Life $199/mo` (`98.3%` idle waste) |
| `HS09` Enterprise Offices (`800`, `$12/seat` ceiling) | `$120.00` | `$96,000.00` | `$648.02` | `$0.8100` (`0.68%`) | `$10,768.00` | `+$9,583.98` | `BE=710`; narrow headroom due to heavy SOC2/enterprise support (`$9.50/space + $75k` ops) |
| `HS10` Dispute & Refund Escalation (`15%` disputes) | `$55.45` | `$85,947.50` | `$375.37` | `$0.2422` (`0.44%`) | `$38,774.57` | `-$5,202.44` | `BE=1,723` (> current scale!); ambiguous lease terms & chargebacks flip margin negative |
| `HS11` India PPP Localized (`2,750` @ `₹799`/`₹2999`) | `$11.75` | `$32,312.50` | `$653.23` | `$0.2375` (`2.02%`) | `$5,497.73` | `+$5,161.53` | `BE=2,208`; viable ONLY at compact `<25 MB` client assets avoiding `+28%` India CDN shock |
| `HS12` Shutdown Mass Export (`2,000` x `0.5 GB`) | `$0.0` | `$0.0` | `$127.00` | `$0.0635` (`N/A`) | `$6,000.00` | `-$24,127.00` | Requires `~$12/tenant` segregated wind-down reserve; `$0` egress R2 saves `$85+/TB` CDN hit |

*Sensitivity Key Results (`occupancy_sensitivity.csv`):*
- **Third-Party Mall Operator Break-Even (`SW-MALL-VAC-10..75`):** Under illustrative `$35/booth` sublease fees (`15%` platform commission, `$199` mall host pass + `$40` maintenance), operator cash margin falls from `+$296.50/mo` (`10%` vacant) to **`-$1.00/mo` at `60%` vacancy (`8/20` occupied)** — breaking even at **`~9 occupied booths (45% occupancy)` BEFORE operator marketing/curation labor** (`vacant-mall risk`).
- **Subsidy Exposure for Free Personal Homes (`SW-FREE-RATIO-5X..250X`):** Hibernated free homes scale cleanly to `250:1` (`387,500` free rooms costing `$5,234.75/mo`, `6.09%` of `HS03` revenue), whereas unhibernated rooms (`HS02`) hit **`$1,576,352/mo` (`18x` total revenue!)** at the same ratio.

---

## 3. Commercial Integration & Anti-Speculation Economics (`Sections 11 & 12`)

1. **Where Businesses Receive Real Value Without Land Speculation:** Retailers selling dimensional/fitted goods (`furniture, eyewear, custom cabinetry` `AP13/14`, `Shopify $29–$399/mo` benchmark `NH15`), institutional university/ITI lab cohorts (`AP05`, `Labster`), architectural client sign-off portals (`PH-C04`), and booked ticketed event venues (`Cloudbeds NH17` deterministic booking -> `TN06`) have pre-existing SaaS/training/ticketing budgets (`BM02/03/05/08/14/17`). Empty standalone corporate storefronts inside unvisited malls (`Walmart Land`, `American Apparel`) fail without measurable conversion or return-reduction uplift (`P04-UQ02`).
2. **Real Service Income Without Property Flipping (`TN14`):** Instead of encouraging users to hoard scarce coordinates and wait for appreciation, creators/agencies earn legitimate income designing turnkey custom stores, parametric product showcases, AEC twins, and community clubs (`TN14`, `CR25`) for businesses lacking 3D staff (`Phase 08 WF07`).
3. **Preventing Abusive Speculation & Predatory Rent Traps:** Unlimited non-scarce instanced districts (`PH-X01` exclusion), zero secondary land-flipping royalties, mandatory multi-notice auto-renewal safeguards (`NH09/11`), zero arbitrary rent confiscation (`DSP01/02`), and clean `.glb/.usd` export portability destroy artificial-scarcity rent-seeking at its root.

---

## 4. Competitor Property Systems Matrix (`competitor_property_systems.csv`)

Synthesizing **`12` verified competitors (`CMP-H01–CMP-H12`)**:
- **Virtual Land Precedents (`Second Life`, `Decentraland`, `The Sandbox`):** `Second Life` proves dedicated hobbyist/roleplay rental communities persist (`$4–$166/mo` Mainland `NH02`, `$199/mo` estates `E10`), whereas crypto NFT land caps (`90,601` parcels `NH05` `-89%` crash; `166,464` parcels `-95%` crash) proved artificial scarcity spawns empty speculative ghost towns.
- **Instanced & Non-Scarce Social/Game Hosts (`VRChat`, `Roblox`, `UEFN`, `Spatial.io`, `OpenSim`):** `Roblox Private Servers` (`NH06`), `VRChat Group instances` (`W04`), and `OpenSimulator Hypergrid .oar archives` (`NH08`) show persistent community utility thrives on **instanced URLs & portable snapshots** rather than adjacent static plots — while `Spatial.io`'s July 2026 consumer free-tier elimination (`PROP-05`) and `Workrooms`/`Rec Room`/`ENGAGE XR`'s `2026` shutdowns (`P04-UQ07`) demonstrate acute tenant vulnerability when closed platforms shift terms overnight.
- **Conventional Hosting & Property SaaS Ceilings (`Shopify`, `WordPress.com`, `Gather`, `Cloudbeds`, `Omniverse/Matterport`):** `Shopify` (`$39/$105/$399` `NH15`), `WordPress` (`$45–$70` `NH16`), `Gather` (`$12/seat` `NH14`), and `Cloudbeds` (`NH17`) set strict unit-price and data-portability floors NexHousing must match or beat through spatial ROI.
