# 02 · Creation Tools, Application Development, and Scripting Architecture

**Phase 08 · 23 December 2026 · Capability & Sandbox Architecture.** Evaluates all `17` requested authoring capabilities (`CAP01–CAP09` spanning `CR01–CR28`) alongside visual/no-code/sandboxed scripting (`CAP10–CAP14`), mapping what mature open-source tools already solve cleanly versus where **NexUP-specific domain engineering** is genuinely needed.

[Authoring & Scripting CSV](data/authoring_and_scripting_capabilities.csv) · [Architecture Mechanisms](../architecture/mechanisms.md) · [Wasmtime (`NE13`) / Luau (`NE12`) Sources](data/sources.csv)

---

## 1. Progressive Authoring Ladder & Runtime Isolation Architecture (`CAP01–CAP14`)

NexEngine separates **how content is edited** (tiered UX from no-code room templates up to headless CLI/Git code) from **how logic executes safely inside shared multi-user spaces** (restricted declarative graphs & capability-gated VM sandboxes — never allowing unvalidated raw scripts to access network secrets or crash client devices):

```mermaid
flowchart LR
  subgraph Tier1 ["Authoring Surface (Matches Creator Skill)"]
    NC["No-Code Room Presets\n(CS01 Merchants / Teachers)"]
    VS["Visual Node Graph\n(CS02/06 KHR_interactivity Model)"]
    PRO["Sandboxed SDK & CLI\n(CS05/10 External APIs / Git)"]
  end
  subgraph Compile ["Deterministic Validation & Compilation Gate"]
    VAL["Unit Normalize 1u=1m + Auto-LOD\n+ XAUR/2D Check + Malware/Quota Scan"]
  end
  subgraph Exec ["Isolated Runtime Boundary (INT01 / CAP11-13)"]
    VM["Restricted Graph / Wasm-Luau VM\n(CPU Tick Cap + Zero Direct OS I/O)"]
    PROXY["NexNodes API Allowlist & Secrets Vault\n(ERP / Inventory / LMS LTI)"]
  end
  NC --> VAL
  VS --> VAL
  PRO --> VAL
  VAL -->|Immutable signed release_id| VM
  VM <-->|Scoped capability tokens only| PROXY
```

---

## 2. Authoring Capabilities: Existing Tool Reuse vs. Original NexUP Engineering (`CAP01–CAP09`)

| Capability Area | Core Functionality (`CR01–CR22`) | Mature Existing Ecosystem Tools | Original NexUP Engineering Required |
|---|---|---|---|
| **Modular World & Interior Design (`CAP01–03`)** | Magnetic snapping, parametric shells, customizable furniture sizing (`O18`), real-world metric scale | PlayCanvas/Godot gizmo patterns; Blender Geometry Nodes | Cross-system **`NexHousing` slot metadata (`INT08`)**, metric normalization (`1u=1m`), & SKU catalog-bound parametric constraints |
| **Materials, Avatars & Animation (`CAP04–05`)** | PBR swatches, baked lighting presets, standard wearable/avatar skeletal slots, emote clips | glTF PBR standard + `KTX2/Draco` (`NE08`); VRM/Blender Rigify | Heuristic fallback shader downgrade profiles targeting desktop PBR -> mobile light presets (`unvalidated PL04`) + wearable copyright/complexity audit gates (`W04`) |
| **Physics, Audio & Accessibility (`CAP06–07`)** | Convex/box collision hulls, navmeshes, HRTF spatial zones, `XAUR` teleport paths, captions | `KHR_physics_rigid_bodies` (`NE09`), Rapier/Jolt, WebAudio | Separation of authoritative physics colliders from high-poly visuals (`O67`; physics parity untested `EXP_E04`) + **pre-publish `XAUR/2D` accessibility check gate (`W01`)** |
| **Multiplayer Editing & Previews (`CAP08–09`)** | Prefabs, live shared scene cursors, undo/redo, multi-device viewport & FPS/memory estimator | Yjs/CRDT state patterns; browser DevTools profiles | Integrated tenant-lock awareness (`SD04`) + heuristic pre-publish telemetry estimator (`device performance unvalidated until EXP_E05`) |

---

## 3. Application Scripting, External Integrations & Distribution Pathways (`CAP10–CAP14`)

1. **No-Code & Visual Node Logic (`CAP10`, `NE09`):** Merchants (`CS07`) and teachers (`CS08`) build practical apps (quiz gates, product color swatches, hinged cabinets, booking triggers) using curated interactive templates and visual node graphs modeled on **`KHR_interactivity`** JSON graph proposals (`NE09`). Declarative graphs are intended to reduce syntax errors cleanly (`O73`), though beginner authoring completion within `<30` min remains an **unexecuted hypothesis (`EXP_E01`)**.
2. **Sandboxed Pro Scripting (`CAP11`, `NE12–NE14`):** Professional developers (`CS05/06/10`) require full general-purpose logic, state persistence, and external inventory integration. Phase 08 identifies **two defense-in-depth sandboxing patterns** (neither proven breach-proof without red-teaming `EXP_E09`):
   - **WebAssembly + WASI (`Wasmtime`, `NE13`):** Linear memory hardware guard pages, hidden call stacks, and zero-by-default capability WASI narrow the attack surface for deterministic application modules written in TypeScript, Rust, or C#.
   - **Memory-Safe Embedded VM (`Luau`, `NE12`) / Time-Sliced Execution (`UEFN Verse`, `NE14`):** Strips host filesystem I/O yet explicitly requires external host CPU fuel/tick interrupts (`NE12`, `NE14`) so runaway scripts abort safely rather than hanging shared `NexWorld` rooms.
3. **External APIs, Packaging & Three-Way Distribution (`CAP12–CAP14`):** External ERPs, retail stock feeds, and university LMS gradebooks connect strictly through an authenticated **`NexNodes` outbound proxy (`CAP12`)** — keeping credentials encrypted server-side rather than bundled inside downloadable 3D client packages! Crucially, a single compiled NexEngine `release_id` deploys uniformly across **three complementary channels** (`CAP14`):
   - *Embedded Web Widgets (`Approach C`):* Instant lightweight `<script>/iframe` product or seat viewer inside an existing merchant Shopify/Web page.
   - *Native Immersive World Scenes (`Approach D`):* Connected multi-user classrooms, co-buying lounges, and venues inside `NexWorld` (`S13`).
   - *Portable Interchange Objects:* Exportable `glTF/OpenUSD` geometry packages guaranteeing clean user exit without recreating assets from scratch.
