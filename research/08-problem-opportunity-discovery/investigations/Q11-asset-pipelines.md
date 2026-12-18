# Q11 · Spatial asset pipelines

## Research date

13 December 2026 • P111

## Key finding

An animated material can lose its motion even while the rest of the scene plays. The best test candidate is a clip with a measurable expected value at a specific frame.

## Objective

Find the gap between a well-formed file and a usable animated asset in the shipped player.

## Technology landscape

Blender derives glTF materials from recognized nodes. Unreal can bake inputs, with constraints on time or view dependence (RA18, RA13). The Khronos Validator produces reports and lists partial animation pointer checks (RA17). three.js supports compressed mesh and texture extensions, with animation pointer support via a plugin (RA14).

## Existing infrastructure

Khronos Validator, exporter baking, reference playback and build configuration.

## Developer workflow

Retain source revision, redistribution terms, attribution and dependency hashes. Export a baseline with known mesh counts and animated material values. Compare optimized variants after simplification, Draco and texture compression. Validate each file, pin decoder and importer versions and deliver content with its dependency manifest. Test cold loading, decoded memory and playback on the target build. Unity editor success can conceal omitted player shader variants (RA11).

## Documented problems

P111 combines two outcomes. A Godot 4.4.1 rigged model played without its blink and reported an unresolved UV offset path. Rearrangement helped and a PR was linked. In a Blender experimental branch the reporter described discarded texture offset animation on an unlit material while ordinary PBR worked (RA15–16). The affected target binding differs. Neither file was independently validated here.

## Root cause analysis

Unresolved track in Godot. Missing unlit socket reported in Blender.

## Existing alternatives

Blender maintainer cited a fix and a separate viewer displayed the sample correctly.

## Counterevidence

Correct playback reported in alternate viewer and comparison scene.

## Recurring requirements

Compare the imported track target and sampled UV values against the authored expectation. Asset-level structure checks remain the first filter. A transfer tool earns its place only if it catches consequential differences beyond existing viewer comparison. License compatibility requires a separate rights review.

## Potential infrastructure opportunity

Compare animation outcome after import.

## Evidence and confidence

Two independently supplied animation cases with differing implementation causes. Medium for failure pattern. Public records establish neither incidence rates nor willingness to pay.

## Research limitations

One case experimental. Current released behavior and frequency unknown.

## NexUP implications

O6 must distinguish equivalent baked output from an actual missing effect. Sampling a value is more specific than a full-frame image difference.

## Proposed future experiment

Use original synthetic lit and unlit assets with a known blink interval. Run structural validation, then compare a reference viewer and two release builds before and after compression. Count extra confirmed catches, review minutes and false image differences. Abandon if supported versions agree and ordinary viewer checks suffice.

## Search method

Reviewed earlier NexUP evidence alongside public web and issue searches. Selected product-specific descriptions with identifiable boundaries or reproducible steps. Excluded generic roadmaps and unsupported prevalence claims. Counted each issue with replies and linked fixes once. Documentation from one provider counts as a single source family. Indexed passages support only the described features. No product tests were run.

- `site:github.com/KhronosGroup glTF validator limitations validation extensions`
- `site:github.com/KhronosGroup/glTF-Blender-IO/issues export materials missing texture gltf`
- `site:github.com/godotengine/godot/issues gltf import animation missing material glb`
- `site:dev.epicgames.com Unreal gltf exporter limitations materials animation`
- `site:threejs.org/docs GLTFLoader KHR_animation_pointer external`
- `site:github.com Unity-Technologies gltfast supported glTF extensions materials Unity shader variants`
- `repo:KhronosGroup/glTF-Blender-IO "KHR_animation_pointer" in:title`

## References

- [RA11 · glTFast project setup](https://github.com/Unity-Technologies/com.unity.cloud.gltfast/blob/main/Packages/com.unity.cloud.gltfast/Documentation~/ProjectSetup.md)
- [RA13 · How the glTF Exporter Handles Unreal Engine Content](https://dev.epicgames.com/documentation/en-us/unreal-engine/how-the-gltf-exporter-handles-unreal-engine-content)
- [RA14 · GLTFLoader - Three.js Docs](https://threejs.org/docs/pages/GLTFLoader.html)
- [RA15 · Missing Animation Tracks on Imported GLTF File that has UV animation (KHR_animation_pointer)](https://github.com/godotengine/godot/issues/104728)
- [RA16 · Unlit : Animations get discarded since a socket is not found KHR_animation_pointer](https://github.com/KhronosGroup/glTF-Blender-IO/issues/2208)
- [RA17 · glTF-Validator/README.md at main · KhronosGroup/glTF-Validator · GitHub](https://github.com/KhronosGroup/glTF-Validator/blob/main/README.md)
- [RA18 · glTF-Blender-IO/docs/blender_docs/scene_gltf2.rst at main · KhronosGroup/glTF-Blender-IO · GitHub](https://github.com/KhronosGroup/glTF-Blender-IO/blob/main/docs/blender_docs/scene_gltf2.rst)
- [B22 · Khronos glTF Registry - The Khronos Group Inc](https://registry.khronos.org/glTF/)

[Discovery index](../README.md) · [Coverage and queries](../../03-datasets/research-coverage-matrix.csv)
