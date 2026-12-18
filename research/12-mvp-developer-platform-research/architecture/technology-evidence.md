# Technical evidence and its limits

**Desk review on 14 December 2026.** The [source register](../../03-datasets/source-verification-register.csv) preserves the earlier versions, dates, limitations and historical observations. These checks support a workflow description. They do not certify the compatibility, performance, license position or availability of a future NexUP release.

| Reference | What was checked | Decision boundary |
|---|---|---|
| RA18 · [Khronos Blender I/O project manual](https://raw.githubusercontent.com/KhronosGroup/glTF-Blender-IO/main/docs/blender_docs/scene_gltf2.rst) | The main branch describes exported custom properties for most objects when the option is enabled | Inspect settings before claiming a missing importer feature. The separate latest Blender manual route was inaccessible |
| RA14 · [Three.js GLTFLoader](https://threejs.org/docs/pages/GLTFLoader.html) | glTF 2.0 loading and separately registered extension plugins | Live documentation is not a guarantee for the X01 pin |
| MP02 · [Babylon.js loader](https://doc.babylonjs.com/features/featuresDeepDive/importers/glTF/) | The documented loader package supplies glTF import | A deeper URL failed. This page and X01 establish only the scoped loading route |
| MP01 · [Unity XR Interaction Toolkit 3.0.11](https://docs.unity3d.com/Packages/com.unity.xr.interaction.toolkit@3.0/manual/index.html) | Input is connected to interactive objects through components | Native components are a strong MC baseline. No Unity installation was tested |
| B15 · [Epic prerequisites](https://dev.epicgames.com/documentation/unreal-engine/openxr-prerequisites-in-unreal-engine?lang=en-US) | Unreal 5.9 documentation identifies target runtime and plugin dependencies | The overview was inaccessible. The prerequisite page does not demonstrate hardware access |
| C03 · [Godot stable setup](https://docs.godotengine.org/en/stable/tutorials/xr/setting_up_xr.html) | XR setup includes a runtime and rendering configuration | Stable branch is mutable. No packaged build observed |
| B20 · [W3C WebXR](https://www.w3.org/TR/webxr/) | Candidate Recommendation Draft dated 4 December 2026 describes a browser device interface | No browser support guarantee |
| C06 · [OpenUSD 26.11](https://openusd.org/release/intro.html) | Layers and references compose scene information | Resolved scene intent needs its own mapping. No USD adapter is proposed initially |
| T02 · [Cloud Firestore transactions](https://firebase.google.com/docs/firestore/manage-data/transactions) | Transaction work may be retried and cannot succeed offline | Do not perform irreversible effects inside retryable work. No provider selection |

The earlier [environment register](../../03-datasets/environment-and-dependency-register.csv) identifies PY, SQ, JS, PM and L051–L055. The research used Python 3.15.2, SQLite 3.53.4, Node 26.13.1, npm 11.20.0, Three.js 0.185.1, Babylon.js 8.0.0 and glTF Validator 2.0.0-dev.3.10. Check actual notices, distribution terms, security support and customer versions before any later adoption. No claim is made that these pins are current recommendations.

### Evidence map

* [R01–R14 and program index](../../README.md) describe device, standard, rendering and business boundaries. Q01–Q22 address adoption obstacles, including [transfer](../../08-problem-opportunity-discovery/investigations/Q08-data-portability.md), [engine differences](../../08-problem-opportunity-discovery/investigations/Q10-cross-engine-interoperability.md), [persistence](../../08-problem-opportunity-discovery/investigations/Q03-state-persistence.md) and [testing](../../08-problem-opportunity-discovery/investigations/Q15-testing-infrastructure.md).
* [CV-01–CV-12](../../09-commercial-validation/README.md) cover segmentation through prioritization. Comparable tooling, procurement and bundled services cannot establish independent willingness to buy.
* [X01–X14](../../03-datasets/r1-workload-reassessment.csv), [V01–V05](../../03-datasets/independent-finding-register.csv) and [the corrected report](../../10-experimental-research/validation-r1/independent-validation-report.md) take precedence over earlier local interpretations. IDs for gaps such as DUAL and WORLD map to [strategic requirements](../../03-datasets/strategic-requirement-traceability.csv).
* [S01–S18](../../03-datasets/strategic-decision-register.csv) are proposed choices. The [Phase 06 decision packet](../../11-strategic-direction/selection/decision-status.md) controls the remaining founder and developer gates. No older roadmap statement supersedes the new research-only authorization.
