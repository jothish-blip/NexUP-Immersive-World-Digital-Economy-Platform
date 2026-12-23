# Phase 11 — Graphics and Performance

**Phase Status:** `ACCEPTED FOR PROGRESSION` (Desk research, Phase 10 audit `P10-AUD-01..05` & Phase 11 audit `P11-AUD-01..04` complete: algebraic `eval_arch()` sync on `RCM-01..08` + `voice/DB/ops` column + `DQT-01` portrait DRS fix + `audit_and_correction_register.csv` added preserving original baselines; **zero engine, stack, MVP, or pricing committed; `A09, A23 & EXP_G01–G14` remain `OPEN` for Phases `12–15`**).

**Dependencies:** Accepted findings and open limits from **Phases 07 (`NexWorld`), 08 (`NexEngine`), and 10 (`NexNodes`, corrected `P10-AUD-01..05`)**.

## Six Consolidated Reports

1. [01 · Graphics, Simulation, Avatars & Accessible Realism Foundations](01-graphics-simulation-and-realism-foundations.md) — Evaluates TBDR mobile vs Forward+ rasterization, baked GI vs dynamic lighting, `meshopt` vs Draco, `KTX2 BasisU` (`ASTC/BC7`), instancing, `VRM 1.0` visemes & atlased outfits, nearest-8 `HRTF` audio, `W3C XAUR` DOM parity & `WCAG 2.2 SC 2.3.3` reduced motion (`Mermaid Pipeline 1`, `GT01–14`).
2. [02 · Rendering Engines and Pipeline Comparison](02-rendering-engines-and-pipeline-comparison.md) — Compares `10` engines (`Unreal 5`, `Unity 6`, `Godot 4`, `Three.js`, `Babylon.js`, `PlayCanvas`, `Filament`, `O3DE`, `Bevy`, and `Composed Hybrid Shell` `ENG01–10`) on license terms, royalties, browser reach & hiring skills **without prematurely selecting a final stack**.
3. [03 · Global Phase 02 Industry Workload Taxonomy & Budgets](03-global-industry-workload-taxonomy-and-budgets.md) — Reconciles all **`419` ISIC industry classes (`17` AP01–17 = `385` + `34` unmapped = `419`)** across triangles, draw calls, VRAM, crowds, reuse % & accuracy criticality, cleanly exempting `156` classes (`37%`: `AP06/07/11/16/UNMAPPED`) into fast `2D` workflows.
4. [04 · Eight Device Quality Tiers, Optimization & Graceful Fallbacks](04-device-quality-tiers-optimization-and-fallbacks.md) — Defines provisional `p50/p95/p99` frame, RAM/VRAM, thermal, battery, and bandwidth budgets across **Low/Mid Android, iOS, Windows, macOS, Browser, Smart TV & Optional XR (`DQT-01..08`)** alongside `OPT-01..04`, `AMD FSR`/`Apple MetalFX`, `12` user-visible degradation rules, & `FB10` Accuracy Locks (`Mermaid Diagram 2`).
5. [05 · Local, Hybrid and Cloud Rendering Cost & Energy Economics](05-local-hybrid-and-cloud-rendering-economics.md) — Quantifies identical `3.92M hr/mo` (`SWL-1M`) & `50k hr` CAD costs/energy (`RCM-01..08`: **`$0.005–$0.0175/user-hr` & `~4.2 Wh` local** vs **`$0.61–$1.18/user-hr` & `~101–198 Wh` 100% cloud L4 GPU**).
6. [06 · Benchmark Protocols, Phase 10 Audit Synthesis & Completion Report](06-benchmark-protocols-p10-reconciliation-and-completion-report.md) — Synthesizes Phase 10 audit acceptance (`P10-AUD-01..05`), declares non-extrapolated local host boundaries (`MacBook Air M5 16GB`), preregisters `EXP_G01–G14` (`+ EXP_B13/B16`, strictly `NOT EXECUTED`), traces `O01/F20/A09/A23`, and hands off to **Phases `12` & `15`**.

## Normalized Datasets (`data/`), Reproducible Model & Verification

- [model.py](model.py) · [verify.py](verify.py)
- [sources.csv](data/sources.csv) (`28` canonical `HTTP 200` primary URLs `GR01–GR28` accessed `2026-12-23`; Unreal EULA `403` curl note recorded cleanly)
- [audit_and_correction_register.csv](data/audit_and_correction_register.csv) (`4` Phase 11 pre-Phase-12 audit & baseline-preservation records `P11-AUD-01..04`)
- [graphics_techniques_and_realism.csv](data/graphics_techniques_and_realism.csv) (`14` rendering, avatar, cloth, audio & accessibility trade-offs `GT01–14`)
- [rendering_engine_comparison.csv](data/rendering_engine_comparison.csv) (`10` engines & architectures `ENG01–10`)
- [workload_taxonomy_global.csv](data/workload_taxonomy_global.csv) (`18` normalized workloads mapping ALL `419/419` ISIC classes `WLG-AP01..AP18`)
- [device_quality_tiers.csv](data/device_quality_tiers.csv) (`8` platform tiers `DQT-01–08` strictly labeled provisional unmeasured targets)
- [optimization_and_rendering_economics.csv](data/optimization_and_rendering_economics.csv) (`4` asset optimization stages + `8` local/hybrid/cloud cost & energy scenarios)
- [fallback_and_accuracy_rules.csv](data/fallback_and_accuracy_rules.csv) (`12` weak-network, low-RAM, thermal, accessibility & `CRITICAL_LOCKED` accuracy rules `FB01–12`)
- [benchmark_protocols_and_handoffs.csv](data/benchmark_protocols_and_handoffs.csv) (`14` unexecuted benchmarks `EXP_G01–G14` linking `EXP_B13/16` + `6` Phase `12/15` handoffs)
