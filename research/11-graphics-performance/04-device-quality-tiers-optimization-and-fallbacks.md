# 04 · Eight Device Quality Tiers, Optimization Strategies, and Graceful Fallbacks

**Phase 11 · 23 December 2026 · Cross-Device Envelope (`DQT-01..08`), Compression Targets (`OPT-01..04`) & User-Visible Fallbacks (`FB01–12`).** Defines provisional resource budgets (`frame-time p50/p95/p99, stutter, CPU/GPU %, RAM/VRAM, cache, thermals, battery, bandwidth`) across **all `8` target platforms** (`explicitly marking EVERY budget UNMEASURED — never extrapolating Apple M5 host specs to 4GB Android or TVs`), evaluates LODs, compression, upscaling (`FSR / MetalFX`), and specifies mandatory non-silent fallback behavior and **Accuracy-Critical Locks**.

[8 Device Quality Tiers CSV](data/device_quality_tiers.csv) · [12 Fallback & Accuracy Rules CSV](data/fallback_and_accuracy_rules.csv) · [Phase 04 Device Accessibility](../04-consumer-business-demand/28-datasets/device-affordability-register.csv) · [Sources `GR10–GR20`](data/sources.csv)

---

## 1. Eight-Platform Quality Tier Matrix (`PROVISIONAL TARGETS — UNMEASURED`)

> **Strict Measurement Warning:** Zero mobile Android, iOS, Windows laptop, Smart TV, or XR headset frame captures were executed in Phase 11 (`status = PROVISIONAL TARGET ONLY`). `DQT-05` records the development host spec (`Apple MacBook Air M5 16GB Retina Metal 4`), which **MUST NEVER** be extrapolated to `4 GB` Indian Android devices or living-room TVs!

| Tier (`ID`) | Target Hardware & API (`Web / Native`) | Render Res & FPS | Provisional `p50 / p95 / p99` (`ms`) | CPU / GPU Caps | RAM / VRAM / Cache (`MB`) | Thermal (`Min`) / Battery | Wire / Sync (`MB/hr`) |
|---|---|---|---|---|---|---|---|
| **`DQT-01` Low Android** | `4GB RAM` (`Helio G81/Unisoc`, `64GB`, Android 12–14 `WebGL2`) | `360×800 CSS` (`0.65–0.75× DRS` ~`468×1040`–`540×1200`) @ `30 FPS` | `26.0 / 33.0 / 46.0` | `65% / 75%` | `550 / 180 / 65` | `15 min` / `18%/hr` | `12 MB` (`14/hr`) |
| **`DQT-02` Mid Android** | `6–8GB` (`Snapdragon 6/7`, `WebGPU Ch121+` / `WebGL2`) | `720p–900p` DRS @ `30 FPS` | `22.0 / 31.0 / 40.0` | `60% / 78%` | `950 / 380 / 120` | `28 min` / `15%/hr` | `22 MB` (`18/hr`) |
| **`DQT-03` iOS / iPadOS** | `4–8GB` (`A15–M2`, Metal 3 / `WKWebView` Jetsam cap) | `0.75–1.0×` MetalFX @ `60 FPS` | `13.5 / 16.6 / 24.0` | `55% / 72%` | `850 / 360 / 120` | `35 min` / `14%/hr` | `22 MB` (`18/hr`) |
| **`DQT-04` Windows PC** | `8GB Iris iGPU (Base)` to `RTX 3060+ (Ultra)` (`WebGPU/DX12`) | `1080p (FSR2)`–`1440p` @ `60 FPS` | `13.0 / 16.6 / 25.0` | `50% / 75%` | `1800 / 1100 / 350` | `120 min` / `22%/hr` | `25 MB` (`22/hr`) |
| **`DQT-05` macOS** | Apple Silicon `M1–M5` (`Host Spec: M5 16GB`, Metal/WebGPU) | `1440×900+` MetalFX @ `60 FPS` | `11.0 / 16.0 / 22.0` | `45% / 68%` | `2200 / 1400 / 400` | `180 min` / `12%/hr` | `25 MB` (`22/hr`) |
| **`DQT-06` Browser Shell** | Zero-install Chrome (`~70% global/>90% IN`) / Safari / Firefox | Adaptive `720p–1080p` @ `30–60` | `18.0 / 32.0 / 45.0` | `55% / 75%` | `750 / 300 / 100` | `30 min` / `16%/hr` | `22 MB` (`18/hr`) |
| **`DQT-07` Smart TV** | `1.5–2GB` ARM TV SoC (`Android TV/Tizen/webOS`), **D-Pad ONLY** | `1080p` Guided Cast @ `30 FPS` | `28.0 / 33.0 / 50.0` | `70% / 80%` | `380 / 140 / 40` | `240 min` (`AC`) | `10 MB` (`12/hr`) |
| **`DQT-08` Optional XR** | Standalone Quest 3S/3 (`8–12GB`) / Vision Pro (`WebXR Opt`) | `~1832×1920/eye` FFR @ `72 FPS` | `11.0 / 13.8 / 17.5` | `65% / 82%` | `1600 / 750 / 250` | `45 min` / `38%/hr` | `25 MB` (`24/hr`) |

---

## 2. Streaming, Compression & Upscaling Lever Assessment (`OPT-01..04`)

1. **Why Unoptimized 3D Breaks Budget Mobile Instantly (`OPT-01` vs `OPT-03`):** A naive GLB export (`98 MB` payload, `1,250k` triangles, `1,450` draw calls, `RGBA8` PNG maps -> `420 MB VRAM`) triggers `39s` loads on `20 Mbps` Wi-Fi (`>6.5 min` on weak `2 Mbps` India rural 4G) and immediate **Android `LMK` (`GR18`) process termination**. Compressing assets cleanly through **`meshopt` (`EXT_meshopt_compression` `GR04/05`) + `KTX2 BasisU` (`GR03`) + `3` static LODs + GPU instancing (`GR06`)** compresses an identical showroom scene down to **`25.0 MB` raw (`22.0 MB` wire via `12%` IndexedDB skip, `82 MB VRAM`, `140` draw calls)** — unlocking a **`12 MB` (`38 MB VRAM`, `55` draw call) `DQT-01` light package (`OPT-04`)** without sacrificing clickable clarity.
2. **Progressive Loading, IndexedDB Caching & Dynamic Resolution (`DRS / FSR / MetalFX`):** Rather than blocking on all `22 MB`, progressive room loading mounts the **critical interaction collider, walkable shell, hero item LOD1 & ARIA DOM prices first (`<1.5–3s` target)**, streaming higher textures and neighbor store signage lazily. **Content-addressed `SHA-256` IndexedDB bundles** reuse static room/mall walls cleanly (`>=12%–25%+` repeat-visit skip), while **`DRS` + `AMD FidelityFX FSR` (`MIT` `GR20`) / `Apple MetalFX` (`GR19`)** keep internal fill-rate crisp inside `30/60 FPS` caps (`preventing smartphone skin heat throttling >42°C` `GR17`).

---

## 3. Adaptive Degradation Flow & Non-Silent Accuracy Locks (`Mermaid Diagram 2` · `FB01–12`)

```mermaid
flowchart TB
  MON["Runtime Client Telemetry Monitor<br/>Frame p95 >33ms | RAM >75% LMK | Thermal | Loss >5%"]
  ACT{"Is Task / Element Flagged<br/>CRITICAL_LOCKED (FB10)?"}
  STEP1["Step 1: Graceful Visual Trim (FB01/03/04)<br/>Clamp 30 FPS, DRS 0.65x, Drop Shadows & Cloth,<br/>Cap Visible Avatars (80 -> 20 Real + Impostors)"]
  STEP2["Step 2: Structural Mode Switch (FB02/05)<br/>Save OCC Cart/Draft State -> Shift to Simplified 12MB LOD2<br/>or Accessible 2D Plan/Catalog Card (1-Tap Recovery)"]
  LOCK["HARD ACCURACY PRESERVATION (FB10 / FB08)<br/>NEVER degrade: Lab Dials/Hazards (AP05), CAD mm Clearances (AP01/02),<br/>Product Albedo/Dimensions/DOM Prices (AP13/14) or Shared-Phone Exit (FB12)"]

  MON --> ACT
  ACT -->|"Ambient Decor / Crowd (AP08/12)"| STEP1 -->|"Still Overloaded / Reconnecting"| STEP2
  ACT -->|"Critical Inspection Object"| LOCK
  LOCK -->|"Always Keep Crisp DOM/Hero Mesh"| STEP1
```

**Critical User-Facing Protection Rules (`fallback_and_accuracy_rules.csv`):**
- **Explicit Notice + Zero Silent Failure (`FB01–06`):** Users see clear lightweight status pills (`"Battery & cooling saver active"` / `"Reconnecting — cart saved"`) rather than frozen canvases, invisible teleport resets, or lost checkout state.
- **No Unusable Hardware Errors (`FB06/12`):** Missing `WebGPU` (`Android <12` `GR16`) drops cleanly to `WebGL 2.0` or instant responsive `2D` HTML without blocking access; **`FB12` (`DEV-13` Shared Family Android)** provides a `<500ms` 1-tap privacy purge clearing IndexedDB textures/caches cleanly when switching to private 2D tasks.
- **Accuracy-Critical Locks (`FB10`):** Graphics degradation is strictly prohibited from blurring calibration dials/hazard labels (`AP05`), flattening millimeter clashes (`AP01/AP02`), shifting calibrated fabric finishes (`UASTC` preserved `AP13`), or hiding unit prices behind canvas failures (`DOM ARIA` parity mandatory `GR13–15`).
