# 04 · 3D Asset Pipeline, Interoperability, and AI-Assisted Creation

**Phase 08 · 23 December 2026 · Interoperability, Pipeline & Generative AI Assessment.** Maps the end-to-end asset lifecycle across **`glTF 2.0`, `OpenUSD`, `FBX`, `OBJ`, `IFC` (`openBIM`), and `STEP` (`ISO 10303`)**, distinguishes **portable appearance geometry from non-portable scripts/shaders**, and evaluates **9 generative AI capabilities (`AI01–AI09`)** under verified commercial licensing (`NE16`) and U.S. Copyright Office human-authorship rules (`NE15`).

[Asset Formats & Pipeline CSV](data/asset_pipeline_formats.csv) · [AI Capabilities & Workflows CSV](data/ai_generation_and_workflows.csv) · [Khronos glTF (`NE08/09`) & USCO (`NE15`) Sources](data/sources.csv)

---

## 1. End-to-End Asset Ingestion, Optimization, Validation & Exit Pipeline (`FMT01–FMT10`)

Successful cross-tool workflows depend on normalizing raw CAD, DCC, and photogrammetry inputs automatically at ingestion rather than asking busy merchants or teachers to fix axis systems or GPU texture memory manually:

```mermaid
flowchart LR
  SRC["External Inputs\n(Blender .glb / Revit .ifc / CAD .step / FBX / AI .obj)"] --> NORM["Step 1 · Normalize (`FMT06`)\nEnforce 1u=1m, Y-up, Ground Origin"]
  NORM --> OPT["Step 2 · Multi-Tier Optimize (`FMT07`)\nDraco Mesh + KTX2 Textures + Box Colliders"]
  OPT --> SCAN["Step 3 · Security & Schema Gate (`FMT08/09`)\nStrip Unsafe Scripts + XAUR Alt Text + Hash Sign"]
  SCAN -->|Desktop PBR Tier| OUT_HI["Tier A High Fidelity\n(PBR + Full Rig/LOD0)"]
  SCAN -->|Mobile Browser Tier| OUT_LO["Tier B Lightweight Mode\n(Baked Light + LOD1/2)"]
  SCAN -->|Universal Parity| OUT_2D["Tier C 2D Accessible Card\n(Orthographic Renders + Form)"]
  SCAN -->|1-Click Creator Exit| EXIT["Creator Migration Bundle (`FMT10`)\nOpen glTF/OpenUSD + Readable Script Source"]
```

### Critical Portability Boundary: Appearance Geometry vs. Application Behavior

**Importing a 3D file cleanly NEVER automatically preserves application logic (`Section 8`, `A06`):**
- **Highly Portable (`glTF 2.0 / GLB` `NE08`, `OpenUSD` `NE11`):** Triangle meshes, PBR baseColor/metallic-roughness textures, skeletal joints, keyframe animations, camera anchors, and standardized units travel reliably across Blender, Babylon.js, Three.js, Godot, and mobile viewers when compressed via **Draco** and **KTX2/BasisU**.
- **Partially Portable (`IFC` / `STEP` / `KHR_physics` `NE09/11`):** Rigid-body boxes (`KHR_physics_rigid_bodies`), BIM wall/door class names (`IFC` -> `IfcOpenShell`), and NURBS cad shells require explicit translation rules so metadata doesn't flatten silently (`NE11`) and multi-million-poly engineering assemblies tessellate safely for web delivery (`FMT05`).
- **Non-Portable Across Engines Without Translation (`A06`):** Custom HLSL/GLSL shaders, Unity C# Monobehaviours, Unreal Blueprints, proprietary Python Omniverse scripts, and platform-specific multiplayer netcode **fail silently or abort** across boundaries. Only restricted declarative behavior graphs (**`KHR_interactivity`** pattern `NE09`) run cross-platform safely; full imperative code targeting NexUP's runtime exports as readable creator source (`FMT10`) paired with transparent documentation rather than claiming magical zero-edit cross-engine execution.

---

## 2. Artificial Intelligence & Procedural Assistance Governance (`AI01–AI09`)

AI assistance can sharply compress SMB onboarding below `30` minutes (`FPT-04` *Meshy* benchmark) *only* if treated strictly as an **optional assistive accelerator subject to deterministic QA, scale locking, and intellectual-property rules** (`CR18`, `AI01–AI09`):

| AI Capability Cluster | Highest-Value Use Case (`AI01–AI09`) | Unit Economics & Platform Licensing | Mandatory Human & Legal Guardrails |
|---|---|---|---|
| **Product Capture & PBR Synthesis (`AI02`, `AI03`, `AI06`)** | 4-photo smartphone furniture/eyewear capture & tileable swatches (`KTX2`) | Low marginal compute; eliminates `$30–$1,500` manual modeling barrier for `CS07` SMEs | Merchant MUST lock true physical dimensions (`cm`) manually before retail fit claims (`RK09`); blur faces/plates on photogrammetry (`AI03`) |
| **Text-to-3D & Avatar Drafting (`AI01`, `AI05`)** | Rapid hobby props & starter room variations (`<2` min drafts) | External API credits (e.g. Meshy Paid vs Free `CC BY 4.0` attribution `NE16`) | Automatic non-manifold retopology + logo/trademark/NSFW filter; block zero-disclosure AI impersonation avatars (`VRChat` review-bomb warning `FPT-04`) |
| **Automated Layouts & NL Logic (`AI04`, `AI07`, `AI08`)** | Natural-language request -> editable modular room OR inspectable `visual node graph` | Generates reusable parameterized prefabs (`avoids monolithic uneditable blobs`) | **NEVER deploy raw AI-written runtime scripts uninspected (`AI07/08`)!** Validate `XAUR` corridor widths (`AI04`) & sandbox secret safety (`CAP12`) |
| **Automated Retopo / LOD / Alt-Text QA (`AI09`)** | Automatic mesh decimation, texture compression & suggested `WCAG` alt descriptions | Zero copyright controversy (pure utility transformation of user assets) | Creator reviews visual diff so optimization never blurs critical instrument gauges (`O67`, `AP02/05`) |

> **Intellectual Property Warning (`U.S. Copyright Office Part 2` `NE15`, Jan 2025):** Under official USCO guidance (`NewsNet 1060`), pure text prompts **do not establish human authorship or copyright protection** over raw generated 3D meshes (`AI01`), regardless of paid SaaS terms (`NE16`). Commercial studios (`CS12`) and B2B clients seeking defensible IP protection must integrate substantive human sculpting, arrangement, or authored interactive logic, cleanly tagged via NexEngine provenance metadata (`PUB04`).
