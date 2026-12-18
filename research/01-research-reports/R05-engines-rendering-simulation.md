# R05 — Spatial engines, rendering and simulation

**Research date** · 13 December 2026 · [Program index](../README.md)

## Research objectives

Determine which parts of a shared immersive application require an engine, which can travel between engines and where existing tooling could make a NexEngine investment redundant.

## Executive summary

**TECHNICAL INFERENCE · Medium.** Integrate the frame loop and physics. Investigate whether a small layer mapping stable object identities, spatial frames and revisions into existing scenes would save repeat work. The strongest evidence supports reuse [C01, C03, C38, C47]. Evidence that developers would buy another dependency is insufficient.

## Scope and methodology

Compared vendor guidance, a frame-loop tutorial, interchange documentation and simulation backends. The analysis follows a user grabbing a shared virtual valve. Recommendations and budgets below are engineering inferences or labeled assumptions, independent of any chosen implementation.

## Foundational concepts

An engine repeatedly decides what changed, what should move and what each eye should see. A scene graph stores objects relative to parents. If a valve is attached to a pipe, it moves with the pipe. A runtime coordinates the headset's timing and views. A renderer turns the scene into pixels. A simulation predicts behavior. A visually correct valve can still turn the wrong way on a second device if axes differ [C06, C50].

## Current technology landscape

Unity's URP guidance addresses mobile GPU work, Unreal documents instanced stereo and Godot exposes OpenXR initialization [C38, C01, C03]. Blender creates content and OpenUSD composes scenes [C48, C06]. NVIDIA positions Omniverse libraries for simulation and digital twins [C45]. CloudXR moves image generation across a network [C08]. These operate at different points in one workflow.

## Detailed technical analysis

### What a rendering comparison can establish

Imagine a valve that displays correctly in the authoring tool but rotates around the pipe centre after import. A mesh checksum can match despite a changed parent transform. Check the pivot and local axes in the authored scene [C06], the imported hierarchy [C48], and the simulation joint before changing shaders or networking. If only the second participant sees the error, compare object version and coordinate frame before blaming the solver.

**Illustration.** Two 2,000 × 2,000 targets at four bytes per color pixel require 32 MB of color storage per image pair. Adding four bytes of depth per pixel doubles that to 64 MB. Buffering three independent pairs would require 192 MB before textures, meshes or multisampling. Real backends can reuse attachments, compress data or keep tiles on chip. A memory estimate cannot establish GPU frame time.

|Option|Outcome that would justify it|Counterevidence|
|---|---|---|
|Use native importer and profiling|Transform tests and stereo performance already satisfy the lesson|No need for a persistent adapter|
|Investigate an offline identity and pivot comparison|Equivalent conversion errors recur across several importers|An ordinary model validation rule may suffice|
|Replace rendering or simulation|A measured requirement fails across available backends and cannot be addressed through plugins|No such demonstration in this review [C01 C03 C04]|

NexEngine could be evaluated against that middle case without entering the render loop. The value of the comparison depends on avoided work after native validation.

### One frame, several clocks

1. Use the runtime's predicted display time to locate views. The OpenXR tutorial describes waiting for frame state, beginning a frame and ending it with submitted layers. Respect the render flag. Asset fetches and database commits on this path can miss the compositor deadline [C50].
2. Map an input action to an object. In a candidate interaction model, preview the grab locally while the authoritative session checks permissions and competing grabs. Apply the committed angle separately from hand animation. The local pose can keep updating during network delays.
3. Advance physics in fixed increments. Broad phase narrows possible collisions using bounds. Narrow phase computes actual contacts. Constraints limit the valve's rotation. A fixed step improves repeatability but does not establish identical simulation across platforms [C47, C09]. Interpolate for display and cap catch-up work to avoid a cascade after a long frame.
4. Evaluate animations, world transforms and visibility. Submit visible geometry, lights and shadows to the GPU. For stereo, the eyes require different views. Instancing can reduce repeated submission while fragment shading still consumes work. Forward shading may reduce base cost at the expense of some features. On tile GPUs, unnecessary intermediate buffers and full-screen passes deserve measurement [C01, C38].
5. Spend less shading work outside a priority region when supported. Fixed foveation can soften peripheral text. Gaze-dependent foveation requires a compatible path and timely gaze estimates. Compare legibility for users who move their eyes more readily than their head. Pair directional audio with visible cues and alternatives to physical reach [C38, C11].

### Performance envelope

**ASSUMPTION.** At 90 Hz the interval is 11.11 ms, at 72 Hz it is 13.89 ms. Reserving 20% as a planning margin at 90 Hz leaves 8.89 ms for the bottleneck stage in an overlapped pipeline. CPU and GPU times can overlap or block each other. These intervals do not measure motion-to-photon time. Two 2000 × 2000 views at 90 Hz imply 720 million pixel positions per second before overdraw, sampling, hidden areas or foveation. Record p50/p95/p99 CPU, GPU, missed frames, resource uploads, memory and temperature over a sustained session. A short average can conceal thermal throttling.

## Existing technologies and solutions

|Layer|Existing option and evidence|Engineering implication|
|---|---|---|
|Authoring|Blender 5.0 supports a subset of USD data [C48]. OpenUSD layers and references compose assets [C06].|Compare hierarchy, units, instancing, material sidedness and identifiers after importing. Preserve the source separately.|
|Mobile runtime|Unity URP advises multiview and foveation [C38].|Profile device builds and unsupported-feature fallbacks.|
|High-detail scenes|Unreal offers stereo optimizations and procedural graphs at authoring time or runtime [C01, C49].|Bake stable content where possible. Version generator, seed and dependencies when reproducing scenes.|
|Alternative runtime|Godot's Vulkan path needs early OpenXR setup [C03].|Test startup failure and desktop fallback before promising a common adapter.|
|GPU backends|Direct3D 12 in DirectX, Metal and Vulkan are native targets named in the W3C GPU charter. WebGPU abstracts such targets [C07].|Prefer engine backends. Browser GPU exposure alone provides no headset session, sensor permission or timing guarantee.|
|Remote|CloudXR recommends substantial network headroom [C08].|Evaluate only where local detail limits justify encoding, transmission and decoding. See [R06](R06-cloud-edge-distributed-computing.md).|

## Architecture and technology diagrams

```mermaid
flowchart LR
  A[Authored assets] --> B[Scene and identities]
  I[Inputs] --> P[Interaction and simulation]
  P <--> B
  P <--> S[Optional session authority]
  B --> V[Visibility and stereo rendering]
  T[Runtime view prediction] --> V
  V --> G[GPU]
  G --> D[Compositor and display]
  B --> U[Audio and accessible cues]
```

See the [stack map](../02-architecture/spatial-computing-stack.md). The network is asynchronous to presentation.

## Industry and developer evidence

**CORROBORATED FINDING · High.** Epic and Unity independently emphasize stereo optimizations [C01, C38]. **VERIFIED FACT · High.** Blender documents fidelity boundaries, including treatment of mesh sidedness [C48]. These are concrete developer constraints. Their frequency and financial impact remain unmeasured.

## Comparative analysis

|Simulation strategy|Strength|Failure mode to test|
|---|---|---|
|Engine rigid bodies, e.g. Unity PhysX [C09, C47]|Interactive contact, familiar profiling|Divergence on long replays and variable loads|
|GodotPhysics3D or Jolt option in Godot 4.4 [C46]|Alternative solver within a scene workflow|Check contact tolerances and joint behavior after backend changes|
|Isaac Lab with Isaac Sim PhysX or Newton [C04]|Specialized simulation backends, including a path independent of Isaac Sim|Validate supported features, fidelity and compute per simulated second independently|
|Application-specific state machine, analytical option|A valve can have bounded angle and allowed transitions with no general solver|Insufficient for deformable objects or training validated against physical forces|

For a digital twin, compare sensor timestamps, calibration, measurement units, residual error and model version against the physical system. A 3D replica alone supplies no predictive accuracy [C45, C04].

## Existing limitations

Streaming nearby grid cells reduces loaded content [C10]. It leaves unanswered who simulates an unseen machine, how a moving object crosses servers and which edits survive regeneration. In dense scenes many bodies may interact simultaneously despite spatial partitioning.

## Unresolved technical problems

How should an engine adapter preserve an authored object's identity after reimport, splitting or merging? Can it detect incompatible pivots and conventions before a session? What correction magnitude can users tolerate after prediction? Each depends on task and content.

## Commercial implications

An integration customer may value fewer failed releases or shorter investigations. Measure adapter maintenance per engine update against hours saved across projects. An engine vendor can bundle similar validation. Distribution and support can overwhelm low seat prices.

## Relevance to NexUP

**Integrate** rendering, XR session control, physics, animation, audio, asset import and profilers. **Investigate internally** a supported subset of portable object metadata, migration checks, trace correlation and reproducible failure examples. **Defer** a renderer, editor, scripting language or general simulator. Review plugin distribution, asset rights and SDK terms for each target before any redistribution.

## Potential opportunities

**RESEARCH HYPOTHESIS · Low.** A preflight report might flag unit mismatches, missing anchor bindings and conflicting scene revisions. Unity users could map component IDs, Unreal users actor references and Godot users node paths to stable application identifiers. Keep engine-native behaviors local. Test if existing import validation and source control already catch these errors.

## Counterarguments and contradictory evidence

Teams shipping one engine on one platform may gain little from abstraction. OpenUSD may suffice for composition [C06]. A constrained workflow can exchange finished assets and simple messages without any new runtime. That alternative should serve as the baseline.

## Technical and commercial risks

A plugin can introduce allocation spikes, stale reference mappings or privileged access to sensitive content. Prefer offline validation before adding frame-time callbacks. Test malformed assets in isolated tooling, pin dependencies, restrict paths, and exclude raw gaze or room meshes from diagnostics.

## Research limitations

No device benchmark, solver validation, engine license opinion or willingness-to-pay study. Version-specific examples show capability, never parity. A published backend does not establish production suitability for a given headset.

## Key findings

The best boundary for investigation is the transition from an authored asset to an identified live object. Frame timing remains device-specific. Shared state requires explicit semantics [R07](R07-databases-networking-persistence.md).

## Recommendations for further investigation

Compare a stock importer against a manual checklist on the same licensed scene in two engines. Seed errors in scale, pivot, hierarchy, sidedness and regenerated IDs. Count silent errors, false alarms, time to diagnosis, frame impact and upgrade burden. Stop if native tooling catches consequential errors equally well.

## Confidence assessment

High for documented interfaces and narrow limitations. Medium for integration feasibility because backends differ. Low for commercial differentiation because neither incident frequency nor buyer budgets were established.

## References

[Unified technology map](../02-architecture/unified-spatial-computing-technology-map.md) · [Verification register](../03-datasets/source-verification-register.csv)

[Source register and limitations](../03-datasets/source-verification-register.csv)

- C01 · [XR Performance Features in Unreal Engine](https://dev.epicgames.com/documentation/en-us/unreal-engine/xr-performance-features-in-unreal-engine)
- C03 · [Setting up XR — Godot Engine (stable) documentation in English](https://docs.godotengine.org/en/stable/tutorials/xr/setting_up_xr.html)
- C04 · [Physics Backends | Isaac Lab](https://docs.nvidia.com/isaaclab/concepts/physics-backends)
- C06 · [Introduction to USD — Universal Scene Description 26.11 documentation](https://openusd.org/release/intro.html)
- C07 · [GPU for the Web Working Group Charter](https://www.w3.org/2025/01/gpuweb-charter.html)
- C08 · [Network Setup — NVIDIA CloudXR SDK](https://docs.nvidia.com/cloudxr-sdk/release/6/requirement/network_setup.html)
- C09 · [Unity - マニュアル: Manually set physics simulation](https://docs.unity3d.com/ja/current/Manual/physics-optimization-cpu-manual-simulation.html)
- C10 · [Streaming and HLODs in Unreal Editor for Fortnite | Fortnite Documentation | Epic Developer Community](https://dev.epicgames.com/documentation/en-us/fortnite/streaming-and-hlods-in-unreal-editor-for-fortnite)
- C11 · [Unity - Scripting API: AudioSource.spatialBlend](https://docs.unity3d.com/cn/current/ScriptReference/AudioSource-spatialBlend.html)
- C38 · [Unity - 매뉴얼: Optimize for untethered XR devices in URP](https://docs.unity3d.com/kr/current/Manual/xr-untethered-device-optimization.html)
- C45 · [Omniverse Libraries | NVIDIA Developer](https://developer.nvidia.com/omniverse)
- C46 · [ProjectSettings — Godot Engine (4.4) documentation in English](https://docs.godotengine.org/en/4.4/classes/class_projectsettings.html)
- C47 · [Unity - マニュアル: Optimize physics performance](https://docs.unity3d.com/jp/current/Manual/physics-optimization.html)
- C48 · [Universal Scene Description - Blender 5.0 Manual](https://docs.blender.org/manual/en/5.0/files/import_export/usd.html)
- C49 · [Procedural Content Generation Framework Node Reference in Unreal Engine | Unreal Engine 5.9 Documentation | Epic Developer Community](https://dev.epicgames.com/documentation/unreal-engine/procedural-content-generation-framework-node-reference-in-unreal-engine)
- C50 · [3 Graphics — OpenXR Tutorial documentation](https://openxr-tutorial.com/linux/vulkan/3-graphics.html)

---

**Continue** · [R06 · cloud edge distributed computing](../01-research-reports/R06-cloud-edge-distributed-computing.md) · [All reports](../README.md)
