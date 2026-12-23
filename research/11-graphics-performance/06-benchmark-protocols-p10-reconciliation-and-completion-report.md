# 06 · Benchmark Protocols, Phase 10–11 Audit Reconciliation, and Phase 11 Acceptance Report

**Phase 11 · 23 December 2026 (Audited & Accepted for Progression to Phase 12) · Complete Synthesis (`EXP_G01–G14`, `O01/VC01`, `F20/T20`, `P04-UQ06`, `A09 & A23 OPEN`).** Documents BOTH the Phase 10 audit (`P10-AUD-01..05`) and Phase 11 audit (`P11-AUD-01..04` in [audit_and_correction_register.csv](data/audit_and_correction_register.csv)), records exact local development host boundaries (`zero invalid mobile/TV claims`), specifies **14 preregistered unexecuted benchmarks (`EXP_G01–G14` + `EXP_B13/B16`)**, resolves Phase 01 graphics questions as evidence-scoped hypotheses, hands compatibility envelopes to **Phase 12**, and transfers full hardware validation plus unselected engine finalists to **Phase 15 (`NO stack, MVP, or pricing committed`)**.

[Phase 11 Audit Register](data/audit_and_correction_register.csv) · [Phase 11 Benchmark Protocols & Handoffs CSV](data/benchmark_protocols_and_handoffs.csv) · [Phase 10 Audit Register](../10-nexnodes/data/audit_and_correction_register.csv) · [Assumptions Register](../00-program-foundation/research-assumptions-register.csv) · [Sources `GR01–GR28`](data/sources.csv)

---

## 1. Mandatory Phase 10 Pre-Execution Audit Synthesis (`ACCEPTED FOR PROGRESSION`)

Prior to conducting Phase 11, Phase 10 (`NexNodes`) underwent full formula, source, and P&L reconciliation while preserving all pre-audit baseline numbers side by side ([audit_and_correction_register.csv](../10-nexnodes/data/audit_and_correction_register.csv)):

- **`P10-AUD-01` Concurrency Corrected (`8,400` -> `5,444.44` Little's Law `true_avg_ccu`):** Replaced `peak * 0.42` with exact `monthly_sessions * avg_sess_min / 43,200` (`5,444.44 CCU` @ `SWL-1M`) and isolated a separate `1.25×` elastic headroom factor (`6,805.56` provisioned CCU / `63,677` vCPU-hrs vs `77,183` baseline).
- **`P10-AUD-02` Voice Traffic Reconciled (`2.7 MB/min` unmuted vs `0.6003 MB/min` VAD/TURN):** Fixed the contradictory `45 KB/s -> 0.45 MB/min` comment by explicitly deriving `Opus 32+16=48 kbps` (`0.36 MB/min`) × `1.45` weighted VAD fan-out + `15%` NAT TURN double-relay = `0.6003 MB/min` (`42,357 GB/mo` @ `SWL-1M` vs `31,752` baseline; `190,512 GB/mo` logged as no-VAD `45 KB/s` ceiling).
- **`P10-AUD-03` CDN Hits, Origin Misses, `22 vs 25 MB` & `OCI 10 TB` Deduction:** Reconciled the `<25 MB` initial ceiling (`25 MB * (1 - 12% local cache) = 22 MB` wire), split `cdn_edge_asset`, `origin_miss (15%)`, `sync`, and `voice`, and deducted OCI's `10,000 GB/mo` free outbound transfer in `ARCH-08` (`ARCH-02` `$68,622/mo`; `ARCH-08` `$19,659/mo`).
- **`P10-AUD-04` Full Company GPU Sensitivity & Zero Double-Counting:** Added Phase 06 (`S04/S13`) & Phase 09 (`HS05`) non-infra COGS, S&M/R&D/G&A (`deducting $92k SRE strictly ONCE`), CapEx, and cash tax to `SS-GPU-*` (`-$126.6k/mo` FCF on `SS-GPU-5` @ `$485k` rev vs `+$213.6k/mo` FCF on `SS-GPU-5-S13-RECON` @ `$3.43M` rev), **qualifying the `5–8%` GPU bound strictly as an unvalidated `D0` hypothesis**.
- **`P10-AUD-05` Phase 10 Accepted:** Updated Phases `06–10` verification suites (`all passing non-mutating`) and marked Phase 10 **`ACCEPTED FOR PROGRESSION`** with `A08, A21, A22` preserved `OPEN`.

---

## 2. Local Host Audit & Epistemic Boundary Declaration

| Environment Component | Directly Observed Local Host Fact | Strict Scope & Non-Extrapolation Rule |
|---|---|---|
| **Local Hardware Audited** | `Apple MacBook Air` · `Apple M5` (`10` CPU cores, `16 GB` Unified RAM, `8`-core `Metal 4` GPU, `2560 × 1664` Retina Display) | Representative of **`DQT-05` premium developer/agency Mac (`macOS`)** ONLY (`PROPOSED targets unmeasured at 60 FPS`). |
| **Unmeasured Target Devices** | `4 GB` Android Go/Entry (`DQT-01`), Midrange Android (`DQT-02`), iPhone Safari `WKWebView` (`DQT-03`), Windows iGPU (`DQT-04`), Smart TV (`DQT-07`), Optional XR (`DQT-08`), `AWS L4` (`EXP_G12`) | **ZERO** mobile, TV, Windows, or cloud-GPU runtime telemetry was executed in Phase 11. All frame times (`p50/p95/p99`), RAM/VRAM ceilings, thermals & battery metrics remain strictly `PROVISIONAL / NOT EXECUTED`. |

---

## 3. Core Graphics Conclusions & Phase 01 Traceability (`F20, O01, P04-UQ06, A09`)

1. **Which Visual Compromises Preserve Real-World Utility (`O01/VC01` & `F20`)?** Dropping dynamic GI ray-tracing (`GT02`), soft cascaded shadows (`GT03`), ambient cloth physics beyond `3` neighbors (`GT12`), and crowds beyond `12–20` detailed meshes (`GT11` / instanced impostors) preserves functional shopping, learning, and social turn-taking cleanly while cutting mobile fill-rate and VRAM `4x–5x`. **Conversely (`FB10` Accuracy Locks)**, blurring calibrated `AP05` gauges/hazard indicators, losing millimeter CAD clearances (`AP01/02`), distorting product colors (`UASTC` required on hero SKUs `AP13`), hiding buttons inside `<canvas>` pixels (`GR13`), or forcing slow walkable 3D hubs onto `2D`-superior forms (`37%` of ISIC classes `AP06/07/11/16`) destroys usability outright.
2. **Which Cost Drivers Dominate (`model.py` Proof)?** Real-time **cloud GPU server rendering + video egress (`$0.61–$1.18/user-hr`, `101–198 Wh/hr`)** dominates everything else by `35×–67×` over local `glTF+KTX2+meshopt` rendering (`$0.005–$0.0175/user-hr`, `4.2 Wh/hr`). Second only to cloud GPU is **uncompressed scene egress (`OPT-01 98 MB` vs `OPT-03 22 MB`)** and broken edge caching (`SS-R2-INDIA-98`), directly making Phase 10's **`EXP_B13` & `EXP_B16`** first-priority technical gates!
3. **Traceability to Phase 01 & Program Assumptions (`OPEN` Preserved):**
   - **`O01 (VC01)` & `F20 (T20)`:** Mapped to **`DQT-01..08` + `FB10` + `EXP_G07/G08`** (`Cross-tier task accuracy parity & VRM expression legibility`). Remains `OPEN` pending device trials.
   - **`P04-UQ06` (`4 GB` India Android Heat/Data Cliff):** Mapped to **`OPT-03/04` (`22 MB` / `12 MB` mobile caps) + `EXP_G01/G02/G14`**. Remains `OPEN`.
   - **`A09` (`Realism Broadly Accessible`) & New `A23` (`Shader Compile & Cross-Tier Accuracy`):** Preserved `OPEN` inside [research-assumptions-register.csv](../00-program-foundation/research-assumptions-register.csv).

---

## 4. Preregistered Benchmarks (`EXP_G01–G14`) & Downstream Handoffs

- **All 14 Phase 11 Protocols (`benchmark_protocols_and_handoffs.csv`) Remain Strictly `PROPOSED / NOT EXECUTED`:** Covers `EXP_G01` (`4GB` Android 30m thermal/LMK), `EXP_G02/03` (`meshopt+KTX2` VRAM & IndexedDB hit coupled cleanly to Phase 10 **`EXP_B13/B16`**), `EXP_G04` (`O02` cold wake + progressive mesh), `EXP_G05` (`O03` 80-peer skinning/instancing), `EXP_G06` (`6%` loss reconnect), `EXP_G07/G08` (`O01/F20` visual accuracy parity & VRM visemes), `EXP_G09` (`WebGPU p99` compile stutter), `EXP_G10/G11` (`WCAG/XAUR` + Smart TV D-pad), `EXP_G12` (`AWS L4` Pixel Streaming calibration), `EXP_G13` (`Godot 4 vs Babylon.js vs Three.js vs PlayCanvas` engine finalist bake-off), and `EXP_G14` (`DEV-13` <500ms shared-device storage purge).
- **Phase 12 (`Cross-Platform Tech`) Handoffs (`HO-P12-01..03`):** Inherits the `8`-platform compatibility envelope (`Chrome 121+ Android WebGPU split GR16`, `iOS WKWebView Jetsam`, `Smart TV D-pad watch mode`), weak-network checkpoint/reconnect rules (`<=22 MB` wire + `<15s` cellular resume), and OS-level `TalkBack/VoiceOver/prefers-reduced-motion` accessibility bindings.
- **Phase 15 (`Technology Selection & Experiments`) Handoffs (`HO-P15-01..03`):** Inherits all `14` unexecuted protocols (`EXP_G01–G14` + `EXP_B13/B16`), unselected open engine finalists (`Three.js / Babylon.js / PlayCanvas` web shell + `Godot 4 / Filament` native comparators + optional L4 streaming), and unresolved assumptions (`A09, A23`). **Phase 11 stands `ACCEPTED FOR PROGRESSION` (`Audit P11-AUD-01..04 complete: RCM-* synced algebraically to Phase 10 eval_arch(), RCM-05 corrected $0.1190->$0.1015/hr, DQT-01 DRS portrait aligned`), carrying forward `A09, A23` and `EXP_G01–14` cleanly into Phases `12–15`.**
