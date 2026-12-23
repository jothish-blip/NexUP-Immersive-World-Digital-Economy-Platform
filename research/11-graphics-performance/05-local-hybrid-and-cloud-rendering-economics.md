# 05 · Local, Hybrid, and Cloud Rendering Cost and Energy Economics

**Phase 11 · 23 December 2026 · Equal-Workload Streaming Economics (`model.py` · `OPT-01..04` & `RCM-01..08`).** Evaluates **100% Local Client WebGPU/WebGL2**, **Hybrid Local + Optional Cloud Fallback (`2% / 5% / 15%`)**, and **100% Server Cloud GPU Pixel Streaming (`720p / 1080p` / Industrial CAD Workstation)** under **identical Phase 10 workloads (`SWL-1M` = `3,920,000` monthly user-hours @ `28` min/session & bespoke `50k hr` CAD tiers)** across compute/GPU dollars, network delivery, cold-start targets, and estimated energy (`kWh / user-hr`).

[Reproducible Rendering Economics Model](model.py) · [Cost & Energy Matrix CSV](data/optimization_and_rendering_economics.csv) · [Audited Phase 10 Economics](../10-nexnodes/05-workload-based-infrastructure-economics-and-cost-optimization.md)

---

## 1. Identical-Workload Cost, Bandwidth, Cold-Start & Energy Comparison (`optimization_and_rendering_economics.csv`)

> **Epistemic Boundary (`D0` Model Output):** External GPU/egress rates (`AWS L4 $0.85/hr blended`, `AWS vCPU $0.042/hr`, `R2 $0.015/GB-mo` Dec 2026, `CDN $0.092/GB` blended) align directly with verified Phase 10/06 tariffs; user hour counts (`3.92M hrs/mo`) and provisional server/client wattage assumptions remain unvalidated until Phase 15 (`EXP_G12`).

| Scenario (`ID` / Workload) | Cloud GPU Share | Wire Data / Session (`MB`) | Cold Wake Target (`s`) | Compute/GPU (`$/hr`) | Network/CDN (`$/hr`) | Total Direct Infra (`$/user-hr`) | Est. System Energy (`kWh/user-hr`) | Economic & Technical Verdict |
|---|---|---|---|---|---|---|---|---|
| **`RCM-01` Local Client + R2 (`ARCH-02`)** | `0%` | `22.0 MB` | `1.4s` | `$0.0009` | `$0.0052` | **`$0.0175`** (`$68.6k/mo`) | **`0.0042 kWh`** (`4.2 Wh`) | **Baseline Sustainable Core**: Zero cloud GPUs; hinges strictly on `<22 MB` `KTX2/meshopt` budget |
| **`RCM-02` Local + OCI `10TB` Free (`ARCH-08`)** | `0%` | `22.0 MB` | `1.4s` | `$0.0003` | `$0.0007` | **`$0.0050`** (`$19.7k/mo`) | `0.0042 kWh` (`4.2 Wh`) | Lowest marginal backend cost (trades India PoP care vs multi-cloud complexity) |
| **`RCM-03` Hybrid `98%` Local + `2%` Cloud** | `2%` | `22.0 MB*` | `3.2s` | `$0.0094` | `$0.0106` | `$0.0285` | `0.0061 kWh` (`6.1 Wh`) | Viable **ONLY if** `2%` cloud GPU hours attach strictly to paid CAD/engineering seats |
| **`RCM-04` Hybrid `95%` Local + `5%` Cloud (`ARCH-07`)** | `5%` | `22.0 MB*` | `5.5s` | `$0.0222` | `$0.0185` | `$0.0455` (`$178.3k/mo`) | `0.0090 kWh` (`9.0 Wh`) | Reconciles Phase 10 `ARCH-07`: sustains `+$214k` FCF under `S13` ARPU (`D0` hyp.), fails at `$485k` |
| **`RCM-05` Hybrid `85%` Local + `15%` Cloud** | `15%` | `22.0 MB*` | `10.5s` | `$0.0647` | `$0.0451` | `$0.1190` (`$397.7k/mo`) | `0.0185 kWh` (`18.5 Wh`) | Multiplies variable bill `~6.8×` vs `RCM-01`; bankrupts consumer/SMB tiers |
| **`RCM-06` 100% Cloud GPU `720p` (`ARCH-06`)** | `100%` | `700 MB` | `14.0s` | `$0.4259` | `$0.1380` | **`$0.6104`** (`$2.39M/mo`) | **`0.1008 kWh`** (`101 Wh`) | **Economically Fatal for Mass Web**: `~35×` costlier & `~24×` higher energy than local |
| **`RCM-07` 100% Cloud GPU `1080p60` (`1 L4/user`)** | `100%` | `1,365 MB` | `16.5s` | `$0.8509` | `$0.2691` | **`$1.1760`** | **`0.1983 kWh`** (`198 Wh`) | Dedicated single-user L4 + `2.93 GB/hr` video egress (`~47×` energy vs local phone) |
| **`RCM-08` Bespoke Enterprise CAD (`50k hrs`)** | `100%` | `1,365 MB` | `18.0s` | `$0.8509` | `$0.2691` | **`$1.1760`** | `0.1983 kWh` (`198 Wh`) | **Viable Narrow Exception**: `40 hr/mo` heavy CAD engineer = `~$47` infra inside `$99–$150+/seat` |

*\*Hybrid rows combine `22 MB` local session assets plus proportional `1.5 GB/hr` cloud video stream egress on the GPU-rendered fraction.*

---

## 2. Three Dominant Cost & Architectural Conclusions

1. **Client Silicon Is Practically Free Compared to Server L4 GPUs & Video Egress (`35×–67×` Unit Gap):** Shifting the pixel shader onto the user's smartphone or laptop eliminates `$0.85/hr` L4 server allocation AND `1.5–2.9 GB/hr` real-time video egress (`$0.14–$0.27/hr`). On an Indian ₹149/month (`$1.75`) consumer or ₹1,499/month (`$18`) merchant plan (`Phase 06 S11`), **just 90 minutes of `1080p` cloud pixel streaming consumes an entire month's gross consumer revenue** AND drains `~1.3–2.9 GB` of a shopper's daily prepaid mobile data bundle!
2. **Energy Efficiency Strongly Favors Client-First + Progressive LODs (`~4.2 Wh/hr` vs `101–198 Wh/hr`):** Streaming real-time `60 FPS` GPU frames across remote AWS centers still draws `~2.9 W` on the client screen/video decoder/cellular modem PLUS `~98–195 W` share of datacenter L4 GPU, host CPU, cooling, and PUE — burning **`24×–47×` more total electricity per user-hour** than well-optimized local rendering (`~3.8 W` client SoC + `0.4 W` amortized state-sync share)!
3. **Precisely Scoped Exception Where Cloud Pixel Streaming Earns Its Keep (`RCM-08`):** When an automotive manufacturer, architect, or hazardous robotics enterprise needs a **100-million-polygon confidential `STEP/OpenUSD` CAD assembly (`AP02`)** inspected by remote executives on thin laptops **without leaking proprietary NURBS geometry to client RAM**, charging `$99–$149+/seat` pays cleanly for `AWS L4` containers (`~30–40 hrs/mo` active = `$35–$47/mo` infra) built cleanly with open-source signalling (`Epic Pixel Streaming Infrastructure MIT` `GR28`). Everywhere else, local `glTF+KTX2+meshopt` rendering + clean `2D` fallbacks govern NexUP viability.
