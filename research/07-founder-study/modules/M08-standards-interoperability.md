# M08 · Standards and Interoperability

[Previous module](M07-databases-networking-persistence.md) · [Study library](../README.md) · [Next module](M09-developer-pain-points.md)

## 2. Related research report

[R08 · Standards and Interoperability](../../01-research-reports/R08-standards-interoperability.md)

## 3. Prerequisites

Review how the operating system exposes a session in M03, how a model becomes an image in M05 and how an anchor differs from an application record in M07.

## 4. Learning objectives

Choose a standard for each transfer task. Describe the difference between a specification and an installed capability. Write a testable claim about content, input, permissions and location across two platforms.

## 5. Beginner-friendly introduction

The university opens its pump mesh in a web browser. The geometry looks right. A student cannot select the inlet or reopen the annotation. The asset transfer worked. The instructor asked for a lesson that still works. Those are different acceptance criteria.

If every model author had to target each renderer separately, adding one viewer could require another conversion path for every author. A common format reduces that coordination work. It also needs an agreed subset, a reader that implements it and permission to redistribute the content.

## 6. Essential terminology

- A **standard** specifies shared behavior or representation. An **implementation** supplies working software for a particular environment.
- **Conformance** covers the requirements tested for a specification. **Interoperability** asks whether independent systems complete a task together.
- An **extension** adds a named capability. Being listed in an SDK does not make it available on every runtime.
- An **input binding** connects a logical action to a device signal. An **adapter** translates a shared request to an available interface.
- **Portability** describes what survives a move. State the unit of transfer, destination and acceptable losses.

## 7. Foundational concepts

An open specification can coexist with proprietary operating systems, closed runtime implementations and licensed assets. A manufacturer can provide a standard session interface while controlling access to room imagery. An asset license can allow classroom display but exclude redistribution to another institution. Treat those as separate questions for the relevant contract.

### Six boundaries

|Technology|Job|Still outside that job|
|---|---|---|
|OpenXR [B17 B33]|Native application and XR runtime coordination, including session state|Automatic entitlement, identical devices or universal accounts|
|WebXR [B20]|Browser-managed XR sessions and reference spaces|Support in every browser and access to every native feature|
|OpenUSD [C06]|Compose layered scene descriptions|Execution of another engine’s application logic|
|glTF [B22]|Deliver supported model, material and animation data|Room membership, backend policy or arbitrary source behavior|
|Vulkan [B24]|Expose native graphics and compute operations|Physical alignment and user identity|
|WebGPU [B21 C07]|Expose GPU work through a web interface|A guarantee that a particular XR presentation path works|

An application may use several boundaries at once. A native engine can submit graphics through Vulkan while coordinating views through OpenXR. A browser client must check its available graphics and session paths independently.

## 8. Technical mechanisms

Suppose the lesson records a logical action called “select inlet.” A controller trigger can request it on one device. A system-mediated hand or gaze selection can request it on another. An accessible keyboard action can request it in a desktop viewer. The lesson can share the rule that selection reveals the current label. Each target must map input, expose feedback and respect focus changes [B17 B32].

A device abstraction translates the common part. It must also report when a capability is absent. If the target only provides confirmed selections, a feature requiring a continuous eye trajectory cannot be recreated reliably from those selections. Replace the interaction or declare it unsupported.

For a shared location, check scope separately. OpenXR 1.1.65 documents local anchor persistence limited to the same device, user and application, alongside a system-managed read-only scope [B29]. Google describes separate Android XR extensions for persistence and sharing with running applications subject to permission [B33]. A reference crossing a process boundary may still stop at a device boundary.

## 9. System architecture

**Illustrative comparison.** A Unity headset client and a Godot headset client could consume the same lesson data and revision protocol. Their scene importers, runtime initialization and input bindings require separate checks [B31 C03 B16]. A browser viewer might consume the same content while offering only a non-immersive fallback. A visionOS implementation can follow native SwiftUI and RealityKit routes [B06]. An account identifier may be shared by agreement. Each target must obtain its own authorized session.

## 10. Technology diagrams

```mermaid
flowchart TD
A[Authored scene] --> B[Delivery asset]
B --> C[Target importer]
C --> D[Target scene]
E[Runtime and bindings] --> D
D --> F[Check lesson behavior]
G[Authorized account] --> F
H[Verified landmark] --> F
F --> I[Report each result]
```

## 11. Real-world examples

A pump model with a red inlet on its left and a blue outlet on its right helps reveal reflection errors. Check three named, non-collinear landmarks against reference measurements and inspect handedness with a known surface orientation. A perfectly symmetric model may hide a reversed axis. If a source measurement of 120 centimetres becomes 120 metres, the shader can still make it look plausible in an automatically fitted preview.

## 12. Existing technologies and providers

Khronos maintains OpenXR, glTF and Vulkan [B25 B22 B24]. W3C publishes WebXR and WebGPU work [B20 B21]. AOUSD announced Core Specification 1.0 in December 2025 [B30]. The separate OpenUSD implementation documentation uses its own numbering [C06]. Google’s Cloud Anchors offers cross-mobile sharing within a provider ecosystem [B07]. None of those records confirms that two unspecified school devices interoperate.

## 13. Practical application workflow

1. List required behaviors, including an accessible fallback and a policy for unsupported placement.
2. Record the build SDK, installed runtime, enabled extensions, granted permissions and actual input device.
3. Compare asset size, axes, materials, named landmarks and animations after import.
4. Reauthenticate the student. Verify the right to read the note and deny a revoked role. Never copy live credentials into a scene file.
5. Reopen from a second device. Distinguish unavailable, unsupported, denied and physically unverified results.
6. Publish the outcome per task. A defensible statement might read “Model scale preserved, selection unavailable, placement unverified on this build.”

## 14. Technical limitations

Even a readable file can depend on missing layers, texture references or unsupported extensions. A scientific simulation may depend on units, solver behavior and initial state beyond rendered geometry. Importer evidence for Blender [C48] was only partially verified. Review the actual target and license before claiming coverage.

## 15. Research evidence and uncertainty

**Verified publication evidence.** B25 lists SDK 1.1.65 and B33 describes Android XR support for OpenXR 1.1. The distinction matters because an SDK identifies development materials. Runtime behavior remains a device question. No transfer trials were conducted for this fictional lab.

## 16. Relationship to NexUP

NexEngine could investigate a shared action vocabulary. NexNodes could examine portable revisions. The hardest dependencies include provider-specific references and authorization to move data. A school may already have sufficient compatibility through native tools. A new adapter needs evidence of reduced rework.

## 17. Practical exercises

Complete **E08** in [module exercises](../practical-exercises/module-exercises.md) on paper. Separate what the evidence actually confirms from what a shared standard makes plausible.

## 18. Founder reasoning exercises

Which result would justify saying the lesson is portable for a remote observer but unsuitable for an on-site instructor?

## 19. Knowledge assessment

Use the five prompts under **M08** in [module assessments](../assessments/module-assessments.md). Explain your assumptions before consulting any solution.

## 20. Module summary

State precisely what transferred, why it was permitted, which capabilities were tested and what failed. A cross-platform claim should survive a change of device, user or provider only within its declared scope.

## 21. Completion criteria

Complete E08, justify each matrix cell, explain one technical and one contractual barrier, and attempt the assessment.

## 22. References and further reading

[Source verification register](../../03-datasets/source-verification-register.csv) · Citations refer to the 13 December 2026 research snapshot. Check status and scope before generalizing.

- B06 · [Apple — Creating your first visionOS app | Apple Developer Documentation](https://developer.apple.com/documentation/visionOS/creating-your-first-visionos-app)
- B07 · [Google — Cloud Anchors developer guide for iOS | ARCore | Google for Developers](https://developers.google.com/ar/develop/ios/cloud-anchors/developer-guide?hl=en)
- B16 · [Godot contributors — Deploying to Android — Godot Engine (stable) documentation in English](https://docs.godotengine.org/en/stable/tutorials/xr/deploying_to_android.html)
- B17 · [Khronos — OpenXR-Docs/specification/sources/chapters/session.adoc at main · KhronosGroup/OpenXR-Docs · GitHub](https://github.com/KhronosGroup/OpenXR-Docs/blob/main/specification/sources/chapters/session.adoc)
- B20 · [W3C — WebXR Device API](https://www.w3.org/TR/2026/CRD-webxr-20261204/)
- B21 · [W3C — WebGPU publication history | Standards | W3C](https://www.w3.org/standards/history/webgpu/)
- B22 · [Khronos — Khronos glTF Registry - The Khronos Group Inc](https://registry.khronos.org/glTF/)
- B24 · [Khronos — Vulkan Documentation :: Vulkan Documentation Project](https://github.khronos.org/Vulkan-Site/)
- B25 · [Khronos — Releases · KhronosGroup/OpenXR-SDK · GitHub](https://github.com/KhronosGroup/OpenXR-SDK/releases)
- B29 · [Khronos — The OpenXR 1.1.65 Specification (with all ratified extensions)](https://registry.khronos.org/OpenXR/specs/1.1-khr/pdf/xrspec.pdf#page=742)
- B30 · [AOUSD — Alliance for OpenUSD Announces Core Specification 1.0: The Universal Language For Building 3D Worlds - The Alliance for OpenUSD (AOUSD)](https://aousd.org/news/core-spec-announcement/)
- B31 · [Unity — Unity - マニュアル: XR Interaction Toolkit](https://docs.unity3d.com/ja/current/Manual/com.unity.xr.interaction.toolkit.html)
- B32 · [Apple — Privacy](https://developer.apple.com/design/human-interface-guidelines/privacy/)
- B33 · [Google — Build with supported OpenXR extensions](https://developer.android.com/develop/xr/openxr/extensions)
- C03 · [Godot — Setting up XR — Godot Engine (stable) documentation in English](https://docs.godotengine.org/en/stable/tutorials/xr/setting_up_xr.html)
- C06 · [OpenUSD — Introduction to USD — Universal Scene Description 26.11 documentation](https://openusd.org/release/intro.html)
- C07 · [W3C — GPU for the Web Working Group Charter](https://www.w3.org/2025/01/gpuweb-charter.html)
- C48 · [Blender Foundation — Universal Scene Description - Blender 5.0 Manual](https://docs.blender.org/manual/en/5.0/files/import_export/usd.html)

[Previous module](M07-databases-networking-persistence.md) · [Study library](../README.md) · [Next module](M09-developer-pain-points.md)
