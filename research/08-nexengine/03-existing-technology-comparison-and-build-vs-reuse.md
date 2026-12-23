# 03 · Existing Technology Comparison and Build-vs-Reuse Analysis

**Phase 08 · 23 December 2026 · Comparative Technology & Architecture Research.** Evaluates **15 distinct engines, web frameworks, DCC authoring tools, CAD/BIM systems, walled-garden creators, and AI generators (`TECH01–TECH15`)** across `12` consistent criteria, then compares **5 build-vs-reuse strategic pathways (`OPT1–OPT5`)**. Strictly **no final engine or technology stack is selected** — Phase 08 narrows strong evidence-backed candidates for controlled **Phase 15 benchmarking**.

[Technology Matrix CSV (`15` Rows)](data/technology_comparison.csv) · [Build vs Reuse CSV (`5` Rows)](data/build_vs_reuse_options.csv) · [Primary Licenses & Specs](data/sources.csv)

---

## 1. Comparative Technology Evaluation Across Roles (`TECH01–TECH15`)

Engines (`Unity/Unreal/Godot/O3DE`), web runtimes (`Babylon.js/Three.js/PlayCanvas`), desktop DCC suites (`Blender`), CAD/BIM tools (`Revit/SolidWorks/IfcOpenShell`), closed social platforms (`Roblox/UEFN`), and generative AI tools (`Meshy`) perform **non-interchangeable roles**. Evaluating them interchangeably leads directly to multi-year engineering traps (`OPT1/OPT2`):

| Role Category | Representative Technologies (`ID`) | License & Royalty Exposure | Strengths for NexUP | Disqualifying Limits if Misapplied as Core Platform |
|---|---|---|---|---|
| **Native Heavyweight Engines** | `TECH01` **Unreal Engine 5** · `TECH02` **Unity 6** · `TECH07` **O3DE** | UE `5%` gross >`$1M`; Unity `$2,310/yr` Pro >`$200k` (Runtime Fee cancelled); O3DE Apache `2.0` (`NE02`) | Unmatched desktop photoreal visuals (`Nanite/Lumen/Atom`), physics & XR toolchains | Multi-10s-of-MB/GB cold browser downloads break smartphone access; Unity 2023 trust damage (`FPT-04`); heavy C++ R&D (`F04`, `O3DE`) |
| **Permissive Native/Web OSS Engine** | `TECH03` **Godot Engine** | **100% MIT (`$0` fees, `$0` royalties `NE01`)** | Modular node-scene paradigm, native `glTF 2.0`, GDScript/C# & WASM build path | Browser export still trails lightweight native JS web frameworks on cold-start speed on low-end Android phones (`Phase 12/15` benchmark needed) |
| **Web-Native Frameworks & Editors** | `TECH09` **Babylon.js** · `TECH10` **Three.js** · `TECH11` **PlayCanvas** | **Apache `2.0` (`Babylon`) · MIT (`Three`, `PlayCanvas` core `NE03–05`)** | Zero-install instant HTTPS browser boot (`Approaches B/C/D`), first-class `glTF/Draco/KTX2/KHR_*`, TypeScript velocity | Require custom NexUP governance, persistence (`NexNodes`), multi-user room ACLs (`NexHousing`) & sandboxed runtime wrappers (`PlayCanvas` IDE has cloud SaaS tiers) |
| **External Authoring DCC & Industrial CAD** | `TECH04` **Blender** · `TECH08` **Omniverse/OpenUSD** · `TECH13` **Revit/SolidWorks/IFC** | Blender **GNU GPL** (art output `100%` creator-owned `NE06`); Omniverse Core Free / `$4.5k` SLA (`NE10`) | Zero `$0` Blender pro tools + industry-wide CAD/BIM ownership (`D5` Autodesk/IFC ecosystems) | **Not end-user consumer runtimes!** `bpy` GPL copyleft requires process isolation; raw BIM/RTX USD assets exceed budget mobile GPUs completely |
| **Closed Walled-Garden & Niche Tools** | `TECH05` **Roblox (`Luau`)** · `TECH06` **UEFN (`Verse`)** · `TECH14` **VRChat/SL** · `TECH12` **Web Configurators** | Proprietary ecosystem take rates (`~30.7%` DevEx `F02`; `40%` Fortnite pool `E04`) | Superb sandbox safety (`Luau NE12`, `Verse` tick limits `NE14`) & collaborative simple SaaS (`Spline`) | Total vendor/portal lock-in; **zero external retail storefront embeds, zero open export (`E10/ENGAGE XR` risks), and zero institution LMS ownership** |
| **AI 3D & Texture Generators** | `TECH15` **Meshy / Tripo** | Tiered credits; Free `CC BY 4.0` vs Paid commercial (`NE16`); USCO Part 2 limits (`NE15`) | Cuts SME photo-to-SKU drafting friction well under `<30` min (`FPT-04`) | Raw topological holes, missing exact centimeter scales & non-copyrightable pure prompt assets (`NE15`) without human editing |

---

## 2. Evaluation of Five Build-vs-Reuse Strategic Pathways (`build_vs_reuse_options.csv`)

| Strategic Option (`OPT1–OPT5`) | Core Architectural Thesis | Capital & R&D Burden | Creator Exit & Lock-In | Preliminary Assessment (Stack Remains Unselected) |
|---|---|---|---|---|
| **`OPT1` Custom Engine From Scratch** | Build bespoke renderer, physics, GUI IDE & format in-house | **Extreme** (`GDC 23%` failure rate; Unity `50.3%` R&D `F04` -> burn bankruptcy) | Proprietary unless rebuilt | **REJECT EARLY:** Destructive capital sink long before market demand validates |
| **`OPT2` Single Commercial Engine** | Wrap Unity or Unreal cleanly as mandatory client & IDE | Low-Mod desktop speed; high licensing risk | Vulnerable to vendor pricing / web bloat | **REJECT ALONE:** Violates zero-install mobile web parity (`RK12`) & fee stability (`FPT-04`) |
| **`OPT3` Composed Open-Source Platform** | Combine permissive OSS web/native render (`Babylon/Three/PlayCanvas/Godot`) + `Wasm/Luau` sandbox + `glTF/USD` | **Moderate:** Team focuses strictly on domain editors & multi-tenant safety | **Highest:** `$0` royalties + MIT/Apache + standard formats | **STRONG CORE CANDIDATE** for Phase 15 controlled benchmarks |
| **`OPT4` External DCC Import Only** | Skip visual NexEngine editor entirely; ingest Blender/Revit uploads | Lowest initial editor code (`zero GPL mix`) | Cleanest open-source artist separation (`NE06`) | **INSUFFICIENT ALONE:** Strands merchants, teachers & beginners (`CS01/07/08`) |
| **`OPT5` Hybrid Composed Studio + Open DCC/AI Bridges** | **Browser-first no-code/node studio (`OPT3`) PLUS open `glTF/OpenUSD/IFC/AI` ingest pipelines (`OPT4`)** | **Balanced Staged R&D:** Simplest templates first while pro tools import day 1 | **Full exit portability & `$0` vendor royalties** | **STRONGEST CANDIDATE PATHWAY** to test quantitatively in Phases `11`, `12` & `15` |
