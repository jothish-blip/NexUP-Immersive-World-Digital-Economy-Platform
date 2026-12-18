# Q10 · Cross-engine interoperability

## Research date

13 December 2026 • P101 P081 P111

## Key finding

Import success says little about which imported fields reach the shader. A narrowly defined compatibility check can start from a known constraint and a control asset.

## Objective

Locate the smallest contract that Unity, Unreal, Godot and a browser application could share.

## Technology landscape

Unity glTFast uses build-dependent shader variants (RA11). Unreal export matches simple material expressions before baking more complex inputs (RA13). Godot can expose extras through an extension (RA08). Web projects using three.js GLTFLoader need a separately registered plugin for animation pointers (RA14). These are different directions and configuration choices.

## Existing infrastructure

Importer add-ons, baking and per-engine plugins.

## Developer workflow

Port a training prop in layers. Compare mesh, UVs, transforms and textures first. Map logical action names onto runtime bindings and select the engine plugin and graphics backend (B15, C03). Recreate collision layers, constraints, grab callbacks and authority rules in each engine. Compare observable behavior such as release position and event order. Identical mesh coordinates give no guarantee of identical solver steps.

## Documented problems

P101 isolates a documented mismatch. Unity glTFast accepts up to eight UV sets while its shaders consume two (RA12). A successful import could therefore leave the intended material untested. P081 shows where metadata can be lost, while P111 includes an unresolved node path for animation playback (RA15). These cases do not establish a single engine defect.

## Root cause analysis

Shader consumes subset of imported fields.

## Existing alternatives

Engine hooks already cover many custom properties and simple materials.

## Counterevidence

Two sets may suffice.

## Recurring requirements

Share expected attributes and outcomes, with small per-engine readers. Keep native interaction and physics implementations. A general middleware layer would need continuous plugin version maintenance and evidence that this beats local tests.

## Potential infrastructure opportunity

Per-target compatibility check.

## Evidence and confidence

Four engine routes. Corroboration for related field loss only. High for scoped constraints, low for demand. Public records establish neither incidence rates nor willingness to pay.

## Research limitations

No port labor measurements or equivalent physics benchmark.

## NexUP implications

O6 should test a declared minimum across players. Middleware that emulates every shader would expand maintenance before proving value.

## Proposed future experiment

Port the same prop to two players, then add the web loader. Compare a two-set control and a material relying on set three. Measure missing attributes, behavioral differences, adaptation time and changes after an SDK upgrade. Reject if checks remain bespoke.

## Search method

Reviewed earlier NexUP evidence alongside public web and issue searches. Selected product-specific descriptions with identifiable boundaries or reproducible steps. Excluded generic roadmaps and unsupported prevalence claims. Counted each issue with replies and linked fixes once. Documentation from one provider counts as a single source family. Indexed passages support only the described features. No product tests were run.

- `site:dev.epicgames.com Unreal gltf exporter limitations materials animation`
- `site:docs.godotengine.org gltf node extras metadata import extension`
- `site:threejs.org/docs GLTFLoader KHR_animation_pointer external`
- `site:github.com Unity-Technologies gltfast supported glTF extensions materials Unity shader variants`
- `site:github.com glTF extras missing on export Godot blender metadata properties issue`

## References

- [RA06 · Preserve properties when using gltf exporter](https://github.com/godotengine/godot-proposals/issues/6751)
- [RA07 · Extras not imported for animations through gltf2](https://github.com/KhronosGroup/glTF-Blender-IO/issues/2581)
- [RA08 · Import configuration — Godot Engine (latest) documentation in English](https://docs.godotengine.org/en/latest/tutorials/assets_pipeline/importing_3d_scenes/import_configuration.html)
- [RA11 · glTFast project setup](https://github.com/Unity-Technologies/com.unity.cloud.gltfast/blob/main/Packages/com.unity.cloud.gltfast/Documentation~/ProjectSetup.md)
- [RA12 · glTFast features](https://github.com/Unity-Technologies/com.unity.cloud.gltfast/blob/main/Packages/com.unity.cloud.gltfast/Documentation~/features.md)
- [RA13 · How the glTF Exporter Handles Unreal Engine Content](https://dev.epicgames.com/documentation/en-us/unreal-engine/how-the-gltf-exporter-handles-unreal-engine-content)
- [RA14 · GLTFLoader - Three.js Docs](https://threejs.org/docs/pages/GLTFLoader.html)
- [RA15 · Missing Animation Tracks on Imported GLTF File that has UV animation (KHR_animation_pointer)](https://github.com/godotengine/godot/issues/104728)
- [B15 · OpenXR Prerequisites in Unreal Engine | Unreal Engine 5.9 Documentation | Epic Developer Community](https://dev.epicgames.com/documentation/unreal-engine/openxr-prerequisites-in-unreal-engine?lang=en-US)
- [C03 · Setting up XR — Godot Engine (stable) documentation in English](https://docs.godotengine.org/en/stable/tutorials/xr/setting_up_xr.html)

[Discovery index](../README.md) · [Coverage and queries](../../03-datasets/research-coverage-matrix.csv)
