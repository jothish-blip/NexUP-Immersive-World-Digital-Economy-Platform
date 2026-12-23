# 02 · Tier 1 Foundations: Modules A, B & C (`Virtual Worlds, Graphics & 3D Assets`)

> **Tier Overview (`~10 Hours`):** Teaches everyday intuition first (`how a 3D scene persists offline without drawing pixels`), then quantifies rendering, compression, and hardware trade-offs before trusting visual fidelity demos. No study credit is awarded here; complete exercises in your own words before checking rubrics in [Report 08](08-practical-labs-assessments-rubrics-and-glossary.md).

---

## Module A · Virtual worlds and metaverse fundamentals (`Area A` · `~3.0h` · Phases `01, 03, 07`)

1. **Prerequisites:** None (Entry module).
2. **Beginner-Friendly Definitions:**
   - **Virtual World:** A persistent digital place with explicit spatial layout, rules of access, and durable outcomes shared across sessions.
   - **Persistence:** Which exact facts survive after the last user leaves (`room geometry, item state, ownership`), distinct from transient live voice/gestures that disappear cleanly.
   - **Approach A -> D Continuum:** (`A`) Conventional `2D` websites/chat; (`B`) Standalone `3D` tools; (`C`) Modular connected `3D` spaces entered via direct URL (`zero walkable city`); (`D`) Single continuous walkable persistent world.
   - **Voluntary Exit (`FB12`):** Ability to mute, leave, switch to `2D`, or close your account in `1` tap with zero social-streak guilt or trapped personal assets.
3. **Mechanism (`How a World Persists Without Always Running`):** Beginners often picture a virtual city like a film projector running `24/7` on massive servers (`"Approach D` server-GPU trap`). In reality, a room exists calmly as small saved data (`JSON` manifest + `.glb` links in cold object storage). Only when User `1` opens a direct URL does a shared worker hydrate state (`<2s` target), while User `1`'s own phone/PC GPU draws frames locally. When everyone exits, live audio closes immediately and durable state returns to hibernation.
4. **Annotated Diagram:**

```mermaid
flowchart LR
    COLD["Cold Storage (Room Plan + Saved Inventory: Near-Zero Compute)"] -->|"User Opens URL"| HYD["On-Demand Session Wake (Shared Worker Pool)"]
    HYD --> CLIENT["Local Phone / PC GPU Draws 3D Frames (Or 2D DOM Fallback)"]
    CLIENT -->|"Last User Exits (1-Tap FB12)"| SAVE["Save Approved Changes -> Hibernate Immediately"]
```

5. **Source-Linked Examples (`[DOCUMENTED EVIDENCE]`):**
   - **Phase 03 Timeline (`W18`, `S04`, `P04`):** Roblox reached scaled ecosystem revenue (`\$4.89B` FY2025), proving demand on *Roblox* specifically (`still D0 for NexUP`), while standalone **Rec Room** announced shutdown citing operating costs exceeding income, **Meta Workrooms** shut down (`Feb 2026`), and **Spatial** consolidated away from consumer metaverses (`Phase 03/04`).
   - **Brand-World Rejection (`Phase 04` / `CAND-10`):** Public survey/usage benchmarks cited in Phase 04/06/17 report `~85%` consumer indifference to forced walkable brand shopping cities vs instant checkout links (`Approach A/C`).
6. **Negative Evidence:** Compulsory login streaks, forced avatar walking across empty halls (`+4 min` setup), and mixed adult/minor voice lobbies drive immediate abandonment or severe Trust & Safety losses (`Rec Room` / `Walmart Land`).
7. **Quantitative Worked Example `[HYPOTHETICAL SCENARIO · AUDITED P09/P10 INPUTS]`:** Keeping `100,000` personal virtual homes **hibernated** on compressed R2 cold storage with `8,500` active monthly sessions costs `\$7,746.55/mo` (`\$0.0775/registered home` — dominated by `\$4.7k` voice relays, Phase 09 `HS02`), whereas holding those same `100,000` homes warm `24/7` explodes to **`\$424,108.60/mo` (`54.7×` more expensive)**.
8. **Trade-Offs (`C` vs `D`):** Approach `C` (Direct URL spaces sharing Identity + Asset Library + Ledger) beats Approach `D` on launch speed, zero walking friction, and `$0` idle burn — whereas `D` wins **only** when unscheduled pedestrian discovery creates more realized value than walking/hosting friction destroys.
9. **Practical Exercise (`LAB-05`):** Pick one real service (`furniture showroom AP14` or `university lab AP05`). Trace what survives offline (`receipt, syllabus score`), what disappears (`voice chat`), and what breaks if a school revokes a visitor overnight.
10. **Expected Answer & Rubric Summary:** Must separate durable storage from active rendering, keep `L4` receipts intact offline, and apply immediate revocation on next wake (`revocation_epoch`).
11. **Knowledge Check (`Unattempted — Answer Before Rubric in Report 08`):** See [`Q-A1..Q-A2`](08-practical-labs-assessments-rubrics-and-glossary.md#area-a).
12. **Founder Decision & Alternatives:** Revoke a paid university classroom subscription mid-semester: preserve student `L4` lab exports for `30–90` days vs hard purge immediately (`Reversal trigger: consumer statutory loss under EU 2019/770 / CPA 2019`).

---

## Module B · Game development and computer graphics (`Area B` · `~3.5h` · Phases `01, 08, 11, 15`)

1. **Prerequisites:** Area A.
2. **Beginner-Friendly Definitions:**
   - **Rasterization:** Projecting `3D` triangles onto pixels quickly on a user's GPU (`fast, cheap local hardware`).
   - **Cloud / Pixel Streaming:** Running an expensive data-center GPU (`e.g. AWS L4`) to draw images remotely and streaming video back (`high latency, extreme cost`).
   - **Frame Time (`p95`/`p99`/`max`):** How many milliseconds it takes to finish drawing `1` frame (`33.3 ms` = `30 FPS`; `16.7 ms` = `60 FPS`). Averages hide stutters that sicken or drop mobile users.
   - **Level of Detail (`LOD`):** Swapping nearby crisp `3D` shapes for simpler lightweight silhouettes automatically as objects move farther away.
3. **Mechanism (`Local Client vs Cloud GPU`):** On local devices, only small compressed scene data (`<=22 MB` over the wire) travels across the network once; the user's phone draws `30`–`60` frames every second for virtually `$0` cloud compute (`\$0.005–\$0.0175/user-hr`). In cloud Pixel Streaming, the server renders every frame continuously (`\$0.61–\$1.18/user-hr` + `101–198 Wh/hr`), turning every casual browser click into a continuous marginal cash burn (`35×–67×` costliest).
4. **Annotated Diagram:**

```mermaid
flowchart TD
    SCENE["Scene Manifest (25 MB Raw / <=22 MB Wire)"] --> BRANCH{"Client WebGPU / WebGL2 Capable?"}
    BRANCH -->|"Yes (4GB+ Mobile / PC)"| LOCAL["Local Device Renders at DQT Tier ($0.005-$0.0175/hr) + DOM Buttons"]
    BRANCH -->|"Blocked / Low RAM OOM / User Choice"| FALL["Graceful 2D Semantic HTML Spec + Static Views ($0 Cloud GPU)"]
    BRANCH -.->|"NEVER Default (<10% Paid Pro Only)"| CLOUD["Cloud L4 GPU Video Stream ($0.61-$1.18/hr -> Insolvency Risk!)"]
```

5. **Source-Linked Examples (`[DOCUMENTED EVIDENCE + TELEMETRY]`):**
   - **Phase 06 (`S06`) vs Phase 11/16 (`DOWN-04`):** Streaming `45%` of world hours via cloud GPUs drives monthly infrastructure alone to **`\$6.50M/mo` (`-125.7%` gross margin, `-\$6.54M/mo` FCF)**; forcing even `10%` cloud fallback after mobile failure (`DOWN-04`) adds **`+\$219,383/mo`**, wiping out a `<\$2M` seed round inside `6` months.
   - **Phase 15 Compiler Precision (`X09` Extension):** Identical `clang++ -O3` C++ builds drifted in deterministic `world_hash` (`6659abce...`) vs Python/Node (`1030e5ae...`) until recompiled cleanly with **`-ffp-contract=off`** (`eliminating fused multiply-add variance`).
6. **Negative Evidence (`Provisional Host Boundary`):** Phase 11 documented Apple `M5 16GB` macOS (`DQT-05`) ONLY — **zero physical `4GB` Android (`DQT-01`), iPhone Safari `WKWebView`, or Smart TV GPU timings have been measured yet (`BLK-HW-ANDROID-IOS-TV`)**. Relying on laptop speeds to predict budget Android frame rates fails immediately.
7. **Quantitative Worked Example (`[AUDITED P11 MODEL]`):** At `5,000` user-hours/month, local client rendering (`\$0.01/hr` CDN proxy) costs `\$50/mo`, whereas AWS L4 GPU streaming (`\$0.90/hr` midpoint) burns `\$4,500/mo` — `90×` more on raw delivery alone before SRE overhead.
8. **Trade-Offs:** Photorealism (`Dynamic GI`, soft shadows, large simulated crowds) vs universal `4GB` phone battery, `220 MB` mobile browser tab RAM limits, and **`FB10` Visual Accuracy Locks** (`dropping GI/crowds works cleanly, whereas blurring industrial valve labels or shoe/wood finishes breaks functional utility`).
9. **Practical Exercise (`LAB-01`):** Compare `OPT-01` (`98 MB` uncompressed scene) vs `OPT-03` (`22 MB` quantized `KTX2/Meshopt` scene) across a budget `4G` cellular user loading on `4 GB` Android.
10. **Expected Answer & Rubric:** Uncompressed `98 MB` exhausts browser RAM tabs (`Jetsam/LMK`) and wastes costly Indian cellular data; must compress cleanly AND preserve semantic `2D` HTML fallbacks outside `<canvas>`.
11. **Knowledge Check & Founder Decision:** See [`Q-B1..Q-B2`](08-practical-labs-assessments-rubrics-and-glossary.md#area-b). Choose whether to ship an eye-catching lighting shader that drops `<\$145` phones below `15 FPS` vs tiered simplification (`Answer must enforce DQT tiering + FB10 accuracy check`).

---

## Module C · 3D modelling, assets and simulation (`Area C` · `~3.5h` · Phases `01, 07, 08, 11, 15`)

1. **Prerequisites:** Area B (`Mesh`, `Shader`, `Frame Time`).
2. **Beginner-Friendly Definitions:**
   - **Mesh & Texture:** Triangles defining shape (`Mesh`) and wrapped images defining color/roughness/bump (`Textures` — usually `70%–85%` of download size!).
   - **`glTF 2.0` + `Meshopt` + `KTX2`:** The universal open "JPEG of 3D" for browsers, paired with vertex quantization (`Meshopt`) and GPU-ready compressed textures (`KTX2/BasisU`).
   - **Scene Graph & Coordinate Frame (`1u = 1m`):** Parent-child tree (`if a cabinet moves, drawers move with it`) standardized to meters (`preventing miniature 1cm vs giant 100m import bugs`).
   - **Geometry Portability vs Behavior Portability:** Importing a door mesh cleanly (`geometry`) does **NOT** mean its locking rule, script, or physics simulation (`behavior`) survived across software engines (`A06`).
3. **Mechanism (`From CAD/Blender to Safe Web Asset`):**
   An architect exports `IFC` or `Blender` -> NexEngine's ingestion queue strips malware/zip bombs, converts units to **`1u = 1m` Y-up**, runs `Meshopt` + `KTX2` to generate `3` automatic variants (`Desktop LOD0`, `Mobile <=22MB LOD1`, `2D Orthographic Spec Tier C`), freezes the bundle under an immutable `SHA-256` hash (`avoiding cache staleness`), and attaches creator licensing metadata (`L1`) separate from buyer data (`L4`).
4. **Annotated Diagram:**

```mermaid
flowchart LR
    RAW["Author Upload (.glb / .usd / .ifc)"] --> SAN["Ingest Validator: Magic Byte + Zip Bomb Strip + 1u=1m Check"]
    SAN --> OPT["Meshopt + KTX2 Compression (-87.1% Proxy Size)"]
    OPT --> T0["Desktop LOD0 + Mobile <=22MB LOD1 + 2D Spec Tier C"]
    T0 --> HASH["Immutable SHA-256 Bundle in Object Store + Layer 1 Provenance Tag"]
```

5. **Source-Linked Examples (`[PHASE 15 TEST + PHASE 08]`):**
   - **Binary Geometry Pack (`Phase 15 P15-EXP-ASSETS-CACHE`):** Float32-to-int16 quantization + zlib shrank test vertex payloads by **`87.13%` (`540,000 B -> 69,484 B`)**, while decompression-bomb & magic-byte guards rejected `5/5` poisoned uploads.
   - **BIM/CAD Semantic Flattening (`Phase 08 NE11`, `A06`):** Flattening rich industrial `IFC`/`STEP` assemblies into viewer triangles strips parametric tolerances & collision metadata unless extracted explicitly into sidecar JSON specs.
6. **Negative Evidence:** Unsupervised AI Text-to-3D meshes (`NE15–16`) often generate distorted topology (`n-gons`, missing collision boxes, massive draw calls) alongside unsettled commercial copyright provenance — unsuitable as drop-in unvetted enterprise tools today.
7. **Quantitative Worked Example (`[AUDITED P10/P11 BUDGET]`):** Unpacked `25 MB` initial room manifest × `(1 - 12% browser cache hit)` = **`22.0 MB` wire download**. If raw authoring adds `4x` unquantized `4K PNG` maps (`~98 MB OPT-01`), Indian `10 TB` CDN bursts inflate per-user egress bandwidth `4.45×` and breach mobile memory ceilings.
8. **Trade-Offs:** Open standards (`glTF 2.0` fast runtime vs `OpenUSD` deep layered studio composition) and curated deterministic templates (`BP-03 <30 min` onboarding) vs open uncurated AI generation quality risk.
9. **Practical Exercise (`LAB-01`):** Inspect [`bench_assets_cache_tenant_gdpr.py`](../15-technology-selection-experiments/harness/bench_assets_cache_tenant_gdpr.py) or design a `22 MB` wire asset budget splitting `1` room (`6 MB`) + `8` furniture SKUs (`1.5 MB` each) + UI/audio (`4 MB`). Show how one `4K` uncompressed texture blows the budget.
10. **Expected Answer & Rubric:** Uncompressed RGBA `4K` (`4096×4096×4 = 64 MB` raw / `~18–25 MB` PNG) singlehandedly consumes the entire budget; `KTX2/UASTC` hero SKUs + `ETC1S` room walls bring it cleanly inside `22 MB`.
11. **Knowledge Check & Founder Decision:** See [`Q-C1..Q-C2`](08-practical-labs-assessments-rubrics-and-glossary.md#area-c). Choose between commissioning curated modular store templates (`\$1.5k–\$4k/pack`) vs relying on unvetted AI meshes at Stage-1 launch.
