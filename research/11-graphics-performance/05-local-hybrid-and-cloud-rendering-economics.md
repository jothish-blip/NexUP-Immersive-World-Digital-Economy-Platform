# 05 · Local, Hybrid, and Cloud Rendering Cost and Energy Economics

**Phase 11 · 23 December 2026 (Audited & Reconciled Edition) · Equal-Workload Streaming Economics (`model.py` · `OPT-01..04` & `RCM-01..08`).** Algebraically links every `RCM-*` scenario directly to **Phase 10 `eval_arch()` (`SWL-1M = 3,920,000` monthly user-hours @ `28` min/session & bespoke `50k hr` CAD)**, explicitly separating **`Compute/GPU $/hr`**, **`Network/CDN/Stream $/hr`**, and **`Voice/DB/Ops/Contingency $/hr` (`P11-AUD-01/02`)** so components sum cleanly with zero rounding drift across compute, video bandwidth, cold-start targets, and physics-derived energy (`kWh / user-hr`).

[Reproducible Rendering Economics Model](model.py) · [Cost & Energy Matrix CSV](data/optimization_and_rendering_economics.csv) · [Phase 11 Audit Register](data/audit_and_correction_register.csv) · [Audited Phase 10 Economics](../10-nexnodes/05-workload-based-infrastructure-economics-and-cost-optimization.md)

---

## 1. Identical-Workload Cost, Bandwidth, Cold-Start & Energy Comparison (`optimization_and_rendering_economics.csv`)

> **Epistemic Boundary (`D0` Model Output):** External GPU/egress rates (`AWS L4 $0.85/hr blended`, `AWS vCPU $0.042/hr`, `R2 $0.015/GB-mo` Dec 2026, `CDN $0.092/GB` blended) align directly with verified Phase 10/06 tariffs; user hour counts (`3.92M hrs/mo`) and provisional server/client wattage assumptions (`3.8W` local phone SoC, `2.9W` stream decode, `0.4W` sync share, `195W` L4+CPU+PUE server share) remain unvalidated until Phase 15 (`EXP_G12`). Note `OPT-01..04` isolate scene asset/sync transfer ONLY (`voice_db_ops_contingency_usd_hr = $0`), whereas `RCM-01..08` include full backend Voice/DB/Ops/5%-Contingency (`ARCH-*` parity).

| Scenario (`ID` / Workload) | Cloud GPU % | Wire Data / Session (`GB`) | Cold Wake (`s`) | Compute/GPU (`$/hr`) | Network/CDN (`$/hr`) | Voice/DB/Ops (`$/hr`) | Total Infra (`$/user-hr` vs `Orig`) | Est. Energy (`kWh/user-hr`) | Economic & Technical Verdict |
|---|---|---|---|---|---|---|---|---|---|
| **`RCM-01` Local Client + R2 (`ARCH-02`)** | `0%` | `0.0220 GB` (`22 MB`) | `1.4s` | `$0.0010` | `$0.0052` | `$0.0113` | **`$0.0175`** (`$0.0175`) | **`0.0042 kWh`** | **Baseline Sustainable Core**: Zero cloud GPUs; hinges on `<=22 MB` wire cap |
| **`RCM-02` Local + OCI `10TB` Free (`ARCH-08`)** | `0%` | `0.0220 GB` (`22 MB`) | `1.4s` | `$0.0005` | `$0.0007` | `$0.0038` | **`$0.0050`** (`$0.0050`) | `0.0042 kWh` | Lowest marginal backend cost (trades India PoP care vs multi-cloud ops) |
| **`RCM-03` Hybrid `98%` Local + `2%` Cloud** | `2%` | `0.0356 GB` | `3.2s` | `$0.0095` | `$0.0074` | `$0.0118` | `$0.0287` (`$0.0285`) | `0.0061 kWh` | Viable **ONLY if** `2%` cloud GPU hours attach strictly to paid CAD/engineering seats |
| **`RCM-04` Hybrid `95%` Local + `5%` Cloud (`ARCH-07`)** | `5%` | `0.0559 GB` | `5.5s` | `$0.0222` | `$0.0106` | `$0.0126` | `$0.0455` (`$0.0455`) | `0.0090 kWh` | Exact `ARCH-07` (`net=$0.0106` fixed): `+$214k` FCF @ `S13`, `-FCF` @ `$485k` |
| **`RCM-05` Hybrid `85%` Local + `15%` Cloud (`SS-GPU-15`)** | `15%` | `0.1237 GB` | `10.5s` | `$0.0647` | `$0.0214` | `$0.0153` | **`$0.1015`** (`$0.1190` fixed!) | `0.0187 kWh` | Exact `SS-GPU-15` (`~5.8× ARCH-02`); bankrupts free consumer/SMB tiers |
| **`RCM-06` 100% Cloud GPU `720p` (`ARCH-06`)** | `100%` | `0.7000 GB` (`1.5/hr`) | `14.0s` | `$0.4260` | `$0.1448` | `$0.0396` | **`$0.6104`** (`$0.6104`) | **`0.1008 kWh`** | **Economically Fatal for Mass Web**: `~35×` costlier & `~24×` higher energy vs local |
| **`RCM-07` 100% Cloud GPU `1080p60` (`1 L4/user`)** | `100%` | `1.3650 GB` (`2.93/hr`) | `16.5s` | `$0.8510` | `$0.2753` | `$0.0673` | **`$1.1936`** (`$1.1760`) | **`0.1983 kWh`** | Dedicated single-user L4 (`~47×` energy vs local); ONLY viable for `$50–$150/seat` |
| **`RCM-08` Bespoke Enterprise CAD (`50k hrs`)** | `100%` | `1.3650 GB` (`2.93/hr`) | `18.0s` | `$0.8510` | `$0.2753` | `$0.0673` | **`$1.1936`** (`$1.1760`) | `0.1983 kWh` | **Viable Narrow Exception**: `40 hr/mo` heavy CAD (`~$47.74` infra) fits `$99–$149/seat` |

---

## 2. Three Dominant Cost & Architectural Conclusions

1. **Client Silicon Eliminates Server L4 GPUs & Video Egress (`35×–68×` Unit Gap):** Shifting the pixel shader onto the user's smartphone or laptop eliminates `$0.85/hr` L4 server allocation AND `1.5–2.93 GB/hr` real-time video egress (`$0.14–$0.28/hr`). On an Indian ₹149/month (`$1.75`) consumer or ₹1,499/month (`$18`) merchant plan (`Phase 06 S11`), **just 90 minutes of `1080p` cloud pixel streaming consumes an entire month's gross consumer revenue** AND drains `~1.3–2.9 GB` of a shopper's daily prepaid mobile data bundle!
2. **Energy Efficiency Strongly Favors Client-First + Progressive LODs (`~4.2 Wh/hr` vs `101–198 Wh/hr`):** Streaming real-time `60 FPS` GPU frames across remote AWS centers still draws `~2.9 W` on the client screen/video decoder/cellular modem PLUS `~98–195 W` share of datacenter L4 GPU, host CPU, cooling, and PUE — burning **`24×–47×` more total electricity per user-hour** than well-optimized local rendering (`~3.8 W` client SoC + `0.4 W` amortized state-sync share)!
3. **Precisely Scoped Exception Where Cloud Pixel Streaming Earns Its Keep (`RCM-08`):** When an automotive manufacturer, architect, or hazardous robotics enterprise needs a **100-million-polygon confidential `STEP/OpenUSD` CAD assembly (`AP02`)** inspected by remote executives on thin laptops **without leaking proprietary NURBS geometry to client RAM**, charging `$99–$149+/seat` pays cleanly for `AWS L4` containers (`40 hr/mo` active = `~$47.74/mo` infra) built cleanly with open-source signalling (`Epic Pixel Streaming Infrastructure MIT` `GR28`). Everywhere else, local `glTF+KTX2+meshopt` rendering + clean `2D` fallbacks govern NexUP viability.
