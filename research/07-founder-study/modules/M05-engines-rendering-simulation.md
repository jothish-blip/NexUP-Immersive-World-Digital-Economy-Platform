# M05 · Engines, Rendering and Simulation

## 2. Related research report

[R05 · Spatial engines, rendering and simulation](../../01-research-reports/R05-engines-rendering-simulation.md) · [Source verification](../../03-datasets/source-verification-register.csv)

## 3. Prerequisites

Read [M04](M04-developer-infrastructure.md) first. Recall how a signed build gets a model and an input action on a target device.

## 4. Learning objectives

- Explain how a pump model becomes an interactive image from two viewpoints.
- Distinguish a scene hierarchy, animation, physics, rendering and display timing.
- Use a frame budget to reason about bottlenecks and decide what evidence would justify additional middleware.

## 5. Beginner-friendly introduction

The instructor opens a cutaway view of the model pump. A virtual impeller turns inside the housing. The arrow marking the inlet starts spinning with it. The student also notices that turning her head feels jerky.

There may be two unrelated errors. A scene hierarchy can rotate the label correctly according to a mistaken parent relationship. A correct virtual angle can arrive too late for the intended display interval. Before proposing a faster computer, separate what the software drew from when it appeared.

## 6. Essential terminology

|Term|Meaning in this lesson|
|---|---|
|Geometry and mesh|The object’s shape, often represented by vertices joined into triangles.|
|Material and texture|A rule for how a surface appears and sampled data such as a color pattern or surface detail.|
|Transform|A mapping of coordinates that can express translation, rotation and scale.|
|Scene graph|A hierarchy relating the transforms of parts, such as the housing and its children.|
|Camera|A mathematical viewpoint used to construct a view. It need not be a physical image sensor.|
|Simulation tick|One update of modeled behavior or physical state.|
|Rendered frame|A visual result prepared for presentation, potentially containing two views.|
|Shader|A program used in graphics processing to compute results such as surface appearance.|

## 7. Foundational concepts

The lesson needs at least three kinds of representation. A detailed mesh describes the visible shape of the pump. A simpler collision shape can determine whether a virtual hand overlaps the handle. A lesson record can remember that the student identified the inlet. More triangles do not improve every representation.

Arrange the housing as a parent. Place the impeller and the inlet label on separate branches. Moving the whole pump now moves both parts, while rotating the impeller changes only its own branch. An artist’s imported pivot determines where a rotation occurs. A conversion that moves the pivot can make the impeller orbit the housing instead of turning in place.

## 8. Technical mechanisms

### From scene to image

1. **Import.** Check units, axes, hierarchy and materials. A texture can make a model look familiar even if its physical size is wrong.
2. **Update.** Read input. Advance animation and simulation. Combine local transforms with their parents to place each object in the world.
3. **Choose the views.** Use runtime timing and estimated eye poses. The two eyes view the same model from slightly different locations. Stereoscopic rendering preserves those differences [C01 C50].
4. **Select and project.** Skip objects that cannot contribute to a view where possible. Transform visible geometry into each virtual camera’s coordinates and project it onto the image.
5. **Draw.** In a typical rasterization pipeline, determine the image samples covered by triangles. Use depth to establish which opaque surfaces are in front. Shading uses materials, textures and lighting to produce colors. The GPU can process many pieces of this work in parallel.
6. **Present.** Submit the views to the runtime. The compositor combines the submitted layers for display. A delivered frame says nothing by itself about whether the student’s edit was accepted.

### From interaction to movement

A scripted animation can prescribe the impeller angle over time. A simulated model updates its state using rules. A physics engine might first identify nearby collision candidates, then test their shapes more closely, then compute responses subject to constraints [C47]. The lesson can restrict a handle to one axis while preventing it from passing through a stop.

The physics update may use equal time steps [C09]. The display can run at a different cadence. Interpolating between two known states produces intermediate visual positions but may add delay. A sound source attached to the pump can vary with listener position [C11]. The position of a sound can help locate a part, yet the exercise should remain usable without hearing that cue.

## 9. System architecture

The **engine** integrates asset import, scene representation, behavior, physics and drawing. A **graphics API** exposes graphics operations. An **XR runtime** coordinates session state, actions, predicted views and presentation. A remote simulation might publish state that the local engine displays. Transmitting rendered video from a remote GPU is another option with a different cost and delay profile.

## 10. Technology diagrams

```mermaid
flowchart TD
A[Selection and controller input] --> B[Application rules]
B --> C[Animation or physics tick]
C --> D[Scene transforms]
D --> E[Visible geometry for each eye]
F[Runtime view and timing] --> E
E --> G[GPU drawing and shading]
G --> H[Compositor and display]
D --> I[Spatial audio source]
```

## 11. Real-world examples

**Illustrative industrial simulation.** A classroom animation may need to show only the direction of rotation. An engineering review of operating behavior needs parameters, boundary conditions, known measurements and an error tolerance. A digital twin can relate a model to the measured state and identity of a particular physical asset [D34 C45]. The reviewer still needs to know whether those measurements are current and whether the model is valid for this particular question.

**Illustrative multiplayer lesson.** Two students may render at different rates. They can each draw an impeller locally while a shared authority records which student controls it. Synchronizing the accepted angle and control state is distinct from making their images identical.

## 12. Existing technologies and providers

|Technology|Contribution|Boundary|
|---|---|---|
|Unity [C09 C38]|Physics stepping and rendering options for untethered devices.|Validate the device and rendering configuration.|
|Epic Unreal Engine [C01 C49]|Stereo optimizations and procedural scene tools.|Reduced duplicated work cannot eliminate all per-eye costs.|
|Godot [C03]|OpenXR and Vulkan integration.|Initialization order and runtime support matter.|
|OpenUSD and glTF [C06 B22]|Scene composition and asset delivery.|Recheck pivots, materials, behavior and import coverage.|
|Vulkan and WebGPU [B24 C07 B21]|Graphics interfaces across native or web routes.|Graphics access alone supplies neither session timing nor camera permission.|
|NVIDIA [C04 C08 C45]|Simulation tools, digital twin libraries and remote rendering.|A link suitable for transmitting edits may be unsuitable for personal video streams.|

## 13. Practical application workflow

**Worked example.** Assume a target of 90 display intervals per second. Each interval is 1,000 ÷ 90 ≈ 11.1 milliseconds. On a serial drawing path taking 13 milliseconds per view pair, the GPU cannot sustain 90 new pairs per second. Reducing its time to eight milliseconds leaves room in that stage. It does not guarantee that the complete system meets the deadline. CPU and GPU work can overlap across frames. Frame production rate differs from the time between head motion and the corresponding light reaching the eye.

An investigator would first compare CPU, GPU and presentation timing for the same build and view. Consider a version with simpler materials and another with fewer simulated contacts. A response to only one change helps isolate the cost. Profilers such as Perfetto on supported Meta routes can help place application work alongside system events [D40]. These are proposed comparisons. No performance trial was performed.

## 14. Technical limitations

**Foveated rendering** varies shading effort across a view. A fixed region can favor the center. A gaze-driven strategy depends on supported sensing and timely updates. Reduced peripheral work may affect text clarity. Inspect small labels and alternative viewing behavior [C38].

Remote drawing can access a more powerful GPU but adds encoding, transport, decoding and presentation dependencies [C08]. It cannot fix an incorrect pivot or an invalid physics model. A replacement engine would also assume years of content compatibility, authoring, platform adaptation and diagnostic obligations. The cost must be compared with a smaller change to the existing toolchain.

## 15. Research evidence and uncertainty

Engine documentation establishes the availability of specific features. The achievable frame rate, energy cost and educational benefit remain unmeasured here. C48 provides partial evidence for Blender import limitations. The appropriate evidence for a real scene would include a known asset, an expected transform, actual target versions and a repeatable comparison.

## 16. Relationship to NexUP

NexEngine could hypothetically compare the intended and imported inlet transform, preserve object identity across revisions or relate application events to presentation timing. Native import checks and profilers are strong alternatives. Replacing a renderer would require evidence of an unmet rendering requirement that an importer change or plugin could not address.

## 17. Practical exercises

**E05 · Paper exercise.** Draw a pump hierarchy with an inlet label and a rotating impeller. At a hypothetical 90 Hz, compare a 13 ms GPU view-pair time with an 8 ms time. Explain which symptom each proposed change could improve.

**Expected outcome** — Separate a mistaken scene relationship from an overloaded drawing stage and calculate the deadline for a fresh view pair. [Exercise collection](../practical-exercises/module-exercises.md).

## 18. Founder reasoning exercises

Extend E05. Which part of the lesson requires engineering accuracy? What would persuade you that a tool outside the existing engine would improve that specific outcome?

## 19. Knowledge assessment

Attempt the five [module assessment prompts for M05](../assessments/module-assessments.md) before using the separate answer guide. Draw the flow from memory and identify one assumption.

## 20. Module summary

Trace object hierarchy, simulation, view creation, GPU work and presentation separately. Visual quality, physical validity and accepted shared state answer different questions.

## 21. Completion criteria

Draw the two independent branches of the pump and explain a timing calculation, a placement error and a simulation limitation without confusing their causes. Retain your exercise and assessment responses for review. Record your own progress in the [study tracker](../study-tracker.md).

## 22. References and further reading

- C01 · [Epic — XR Performance Features in Unreal Engine](https://dev.epicgames.com/documentation/en-us/unreal-engine/xr-performance-features-in-unreal-engine)
- C03 · [Godot — Setting up XR — Godot Engine (stable) documentation in English](https://docs.godotengine.org/en/stable/tutorials/xr/setting_up_xr.html)
- C09 · [Unity — Unity - マニュアル: Manually set physics simulation](https://docs.unity3d.com/ja/current/Manual/physics-optimization-cpu-manual-simulation.html)
- C38 · [Unity — Unity - 매뉴얼: Optimize for untethered XR devices in URP](https://docs.unity3d.com/kr/current/Manual/xr-untethered-device-optimization.html)
- C11 · [Unity — Unity - Scripting API: AudioSource.spatialBlend](https://docs.unity3d.com/cn/current/ScriptReference/AudioSource-spatialBlend.html)
- C47 · [Unity — Unity - マニュアル: Optimize physics performance](https://docs.unity3d.com/jp/current/Manual/physics-optimization.html)
- C50 · [OpenXR Tutorial — 3 Graphics — OpenXR Tutorial documentation](https://openxr-tutorial.com/linux/vulkan/3-graphics.html)
- C08 · [NVIDIA — Network Setup — NVIDIA CloudXR SDK](https://docs.nvidia.com/cloudxr-sdk/release/6/requirement/network_setup.html)
- C45 · [NVIDIA — Omniverse Libraries | NVIDIA Developer](https://developer.nvidia.com/omniverse)

[Glossary](../terminology-glossary.md) · [Study library](../README.md) · [Continue to M06](M06-cloud-edge-distributed-computing.md)
