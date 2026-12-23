# 01 · Graphics, Simulation, Avatars, Audio, and Accessible Realism Foundations

**Phase 11 · 23 December 2026 · Rendering Pipeline, Lighting, PBR, Physics, Avatars & Accessibility (`GT01–GT14`).** Evaluates modern client-first rasterization, baked vs dynamic lighting, shadows, PBR materials, mesh/texture compression, collision, skeletal animation, facial visemes, clothing atlasing, crowd instancing, spatial audio, and **WCAG 2.2 / W3C XAUR** screen/motion accessibility using open-licensed reference standards (`Khronos glTF 2.0/glTF-Sample-Assets` `GR01/08`, `VRM 1.0` `GR09`). **All hardware targets and budgets remain provisional (`UNMEASURED`); zero runtime engine is locked before Phase 15.**

[14 Graphics Technique Trade-Offs CSV](data/graphics_techniques_and_realism.csv) · [Sources `GR01–GR28`](data/sources.csv) · [Phase 08 Asset Pipeline](../08-nexengine/04-asset-pipeline-interoperability-and-ai-creation.md)

---

## 1. End-to-End Scene Delivery & Rendering Pipeline (`Mermaid Diagram 1`)

```mermaid
flowchart LR
  SRC["Licensed/Original Authoring Asset<br/>Blender / CAD IFC / KTX2 Tools (Phase 08)"]
  OPT["NexEngine Publish Optimization (GR02-06)<br/>meshopt Geometry + KTX2 ETC1S/UASTC + 3 LODs + Colliders"]
  CDN["Content-Addressed SHA-256 Edge CDN (EXP_B16)<br/><=25MB Ceiling / 22MB Wire / 12MB Budget Mobile"]
  INIT{"Client Capability & Net Probe<br/>(WebGPU Ch121+ vs WebGL2 vs 2D)"}

  LOW["Low-End Android / Weak 3G Tier (DQT-01)<br/>TBDR Single-Pass, 0.65x DRS, Blob Shadow,<br/>Nearest 12 Avatars, Zero Dynamic Lights"]
  MID["Midrange Mobile / Office iGPU (DQT-02..06)<br/>Vulkan/WebGPU PBR FP16, Baked GI,<br/>1 Directional Shadow, 15Hz Distant Rig"]
  ULT["High-End Desktop / Optional XR (DQT-04/05/08)<br/>Forward+ Clustered Lights, CSM Shadows,<br/>MetalFX / FSR2 Upscaling, VRM Spring Bones"]
  DOM["Mandatory Parallel Accessible DOM Layer (GR13-15)<br/>Prices, Clearances, Hazard Dials, Live Captions,<br/>prefers-reduced-motion Static Camera Toggle"]

  SRC --> OPT --> CDN --> INIT
  INIT -->|"4GB RAM / WebGL2"| LOW
  INIT -->|"Vulkan / M-Series / Iris"| MID
  INIT -->|"RTX / M-Pro / Optional HMD"| ULT
  INIT -.->|"100% Parity Always Active"| DOM
  LOW -.-> DOM
  MID -.-> DOM
```

---

## 2. Core Rendering, Simulation & Realism Trade-Offs (`graphics_techniques_and_realism.csv`)

1. **Rasterization, Lighting & Shadows (`GT01–GT03`):** Budget mobile ARM GPUs (`Adreno/Mali`) rely on **Tile-Based Deferred Rendering (`TBDR` `GR17`)**, keeping frame-buffer attachments inside fast on-chip GMEM. Classic multi-pass G-Buffer Deferred renderers and dynamic ray-traced global illumination (`Lumen` / path-tracing) flush tile memory repeatedly, triggering thermal throttling (`40–45°C`) and battery collapse on passive-cooled `₹7k–₹12k` phones (`DEV-01`). Therefore, indoor retail, classrooms, and homes should favor **Single-Pass Forward TBDR with baked lightmaps (`GT02`)** and blob/single-directional shadows (`GT03`), reserving clustered `Forward+` (`Godot GR23`), multi-cascade CSM, and real-time GI probes strictly for desktop/dGPU presets (`DQT-04/05`).
2. **PBR Materials, `meshopt` & `KTX2 BasisU` Compression (`GT04–GT07`):** Naive `PNG/JPEG` textures decompress inside GPU VRAM into bulky `RGBA8` (`20 MB JPG -> ~180 MB VRAM`), rapidly hitting **Android Low Memory Killer (`LMK` `GR18`)** or **iOS Safari WKWebView Jetsam** crashes. Enforcing **KTX2 (`KHR_texture_basisu` `GR03`)** (`ETC1S` for walls/props; `UASTC` strictly for metallic sheen, product finishes, UI dials, and normal maps) lets mobile GPUs transcode directly into hardware `ASTC` (`Android/iOS`) or `BC7` (`Desktop`) with `~4x–5x` lower VRAM footprint. Pairing **`EXT_meshopt_compression` (`GR04/05`)** (`~30 KB` SIMD-fast WASM decoder supporting skinning/morphs) with **`EXT_mesh_gpu_instancing` (`GR06`)** and **`KHR_materials_variants` (`GR07`)** keeps draw calls low and avoids long Draco parse stalls on arrival.
3. **Physics, Collision & Simulation Separation (`GT08`):** Running triangle-exact collision solvers across decorative store shelves wastes mobile main-thread budgets. NexUP separates simplified invisible box/capsule colliders for movement while validating critical dimensional clearances (`AP01/AP02`) deterministically against bounding constraints.
4. **Avatars, Facial Visemes, Clothing & Crowds (`GT09–GT12`, `F20`, `O01`):**
   - Adopting **`VRM 1.0` (`GR09`)** over glTF 2.0 provides standard humanoid rigging, eye-lookAt, license metadata, and lightweight `5–7` blendshape vowel **audio-amplitude visemes** — delivering recognizable conversational presence (`F20`) across phones and laptops without continuous front-camera tracking heat/privacy risks (`P07`).
   - Loose unbatched hats/jackets multiply draw calls quadratically across `25–80` avatars; modular clothing parts must atlas cleanly (`1–2` skinned draws/avatar) at room join, scaling via **LOD bone throttling** (`15 Hz` updates beyond `8m`, GPU-instanced billboards beyond `25m`, clamping spring-bone cloth/hair strictly to self + nearest `3` avatars on capable devices `GT11/12`).
5. **Screen-Size Realism, Spatial Audio & Inclusive Accessibility (`GT13–GT14`):** Visual fidelity changes meaning between a **`4.7"–6.5"` mobile viewport (`360×800 CSS`)**, **`27"` workstation monitor**, and **`55"` 10-foot Smart TV**: small screens need larger typographic contrast overlays and simplified silhouette readability rather than sub-millimeter brick bump maps. Spatial audio (`HRTF` `GT13`) should limit expensive binaural panning to the **nearest `8` active VAD speakers** (`Phase 10`), while **`W3C XAUR` (`GR13`)** and **`WCAG 2.2 SC 2.3.3` (`GR14/15`)** mandate a **parallel semantic HTML DOM layer** containing all buttons, product prices, hazard indicators, live captions, keyboard tab order, and one-click `prefers-reduced-motion` static-camera navigation so vestibular-sensitive and screen-reader users never get trapped inside an opaque WebGL `<canvas>`.
