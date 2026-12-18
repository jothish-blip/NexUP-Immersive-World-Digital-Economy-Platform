# R08 · Standards and interoperability

[Program](../README.md) · Research date 13 December 2026 · Public desk research

## Research objectives

Locate the exact unit of portability for each standard, including counterexamples where a nominally compatible application fails.

## Executive summary

**CORROBORATED FINDING · High.** Runtime calls, browser tracking, graphics execution, scene composition and delivery have distinct specifications [B17, B20, B24, B23, B22]. A conforming asset does not grant access to its source room. Spatial persistence already has standards work [B26, B29]. Test provider scope before proposing new abstractions.

## Scope and methodology

Compare standards bodies, registries, implementation notes and release listings on the research date. Treat draft dates, SDK releases, implementation versions and installed coverage separately. See [platform matrix](../03-datasets/platform-comparison.csv).

## Foundational concepts

A standard is an agreement on a boundary. A file can travel while its scripts, accounts or physical location stay behind. A runtime translates application requests into device behavior. An extension supplies an additional capability that the target must expose.

## Current technology landscape

| Body and interface | Evidence snapshot | Portability delivered | Residual test |
|---|---|---|---|
| Khronos OpenXR | 1.1 Android support, SDK listing 1.1.65 dated 16 Oct 2026 [B33, B25] | Native session contract | Required extensions, profiles and permission |
| W3C WebXR | Candidate Recommendation Draft 4 Dec 2026 [B20] | Browser tracking and reference spaces | Browser mode, input and privacy |
| AOUSD and OpenUSD | Core 1.0 announced 17 Dec 2025, development implementation docs [B30, B23] | Scene description and composition | Layer dependencies, schema and importer |
| Khronos glTF | 2.0 family, 2.0.1 specification link [B22] | Runtime asset delivery | Required extensions and materials |
| Khronos Vulkan | 1.4.370 build dated 4 Dec 2026 [B24] | Graphics and compute API | Driver features and performance |
| W3C WebGPU | Candidate Recommendation Draft entry 16 Nov 2026 [B21] | Web graphics interface | Browser and XR presentation integration |

The AOUSD milestone does not establish the latest revision. None of these version observations measures market penetration.

## Detailed technical analysis

### Version and implementation boundary · 13 December 2026

The reviewed SDK release 1.1.65 is dated 16 October 2026 [B25]. Google lists OpenXR 1.1 and specific Android extensions [B33]. For example, `XR_ANDROID_anchor_sharing_export` describes sharing with other running applications under a scene-understanding permission. `XR_ANDROID_device_anchor_persistence` covers a separate device persistence operation. This is evidence of an existing inter-app path. It does not establish that a different provider can interpret that anchor on a replacement device.

Use a capability record with separate fields for the SDK used to build, runtime version, supported and enabled extension names, permissions actually granted, host mode and verified task outcome. For the same annotation, a file transfer might pass glTF validation [B22], a runtime might support placement, yet export could fail on permission or provider scope. Verify rights to move the model, map, metadata and user records separately.

The OpenUSD 26.11 project documentation [C06] describes layer composition. AOUSD Core 1.0 [B30] is a different version system. The announcement’s planned 1.1 work cannot certify a subsequent release. Likewise a W3C draft dates a document, and an Android extension listing documents a platform path. Neither proves that every deployed device implements the feature.

**TECHNICAL INFERENCE · Medium.** Suppose a model sits one metre above an anchor. Define T(X←Y) as a transform mapping Y coordinates into X. With column vectors, T(device←object) = T(device←anchor) × T(anchor←object). Store the second transform with units and frame metadata. Each client must independently obtain the first. A common numerical pose in unrelated local frames can produce two different physical placements.

Validate using an asymmetric object and three non-collinear surveyed points. Check orientation, reflected axes, scale, translation error and drift after reopening. A reflected coordinate convention requires a basis conversion. Treat a missing transform as unresolved. Substituting an identity transform could place content at the user’s origin. Report failures separately from error among successful resolves.

For input, preserve an intent like select and give each target an appropriate binding. On a platform that hides gaze before selection [B32], an application relying on continuous gaze history needs a different interaction design. For identity, retain an explicit link between source account and target principal, reissue authorization and test revocation. Do not transfer bearer tokens as scene content.

## Existing technologies and solutions

OpenXR spatial entity extensions address anchors, planes and persistence [B26]. OpenXR 1.1.65 distinguishes a read-only system-managed scope for correlating entities across contexts and reboots from a local anchor scope limited to the same device, user and application [B29, PDF page 913]. Enumerate supported scopes before relying on either. ARCore offers a concrete cross-mobile provider [B07]. Apple peer collaboration requires spatial overlap [B28]. A local persistence identifier cannot be assumed resolvable in another provider simply because both return identifiers.

## Architecture and technology diagrams

```mermaid
flowchart TD
  A[Target inventory] --> B{Required features}
  B -->|Supported| C[Bind inputs and load assets]
  B -->|Absent| D[Fallback or refuse]
  C --> E[Authorize user]
  E --> F[Resolve local frame]
  F --> G[Validate behavior and placement]
```

[Transfer and acceptance map](../02-architecture/interoperability-map.md)

## Industry and developer evidence

Google explicitly advises checking extension availability [B33]. Godot still requires target packaging work [B16]. Meta’s Unity sample adds provider services [B03]. These independent layers explain how a shared codebase can coexist with separate deployable packages.

## Comparative analysis

| Path | Reusable element | Do not assume |
|---|---|---|
| Android XR and Horizon OS [B33, B18] | OpenXR-facing logic | Same feature set or APK |
| Linux Monado [B02] | Native runtime contract | Equivalent device support |
| Apple spatial UI [B32] | Content and business logic subject to import | Direct gaze or identical native API |
| Mobile iOS and Android [B07] | Shared anchor through ARCore | Provider-independent persistence |
| Browser [B20] | Session logic where available | Universal immersive support |

Use OpenUSD for investigating layered authoring and glTF for testing reduced delivery assets. Flattening a composed scene may discard authoring choices, references or edit history. Preserve the source.

## Existing limitations

A rendering API cannot assure identical color management or frame pacing. A scene can load successfully while losing behavior. A draft can change. Standards maturity and device coverage should be tracked separately.

## Unresolved technical problems

How much semantic meaning survives transfer? Test material variants, constraints, interaction scripts, rights, links to external services, edit histories and revoked users. Require a loss report for each transfer.

## Commercial implications

**TECHNICAL INFERENCE · Medium.** Technical portability lowers some migration work. Commercial portability also requires redistribution rights, entitlement approval and data-export terms [B05, B23]. Review model licenses separately from library licenses.

## Relevance to NexUP

Use OpenXR where implemented, native adapters where required and WebXR where browser delivery fits. Investigate Monado for controlled runtime experiments [B02] and OpenUSD for scene inspection under its documented TOST terms [B23]. Verify exact dependency licenses before distribution.

## Potential opportunities

**RESEARCH HYPOTHESIS · Low.** Publish rights-cleared fixtures that reveal semantic loss and alignment failure across two supported targets. Submit reproducible gaps to the relevant Khronos, W3C or AOUSD group only after founder authorization. A private interchange format would add another conversion boundary.

## Counterarguments and contradictory evidence

Existing extensions and provider bridges directly weaken the case for an independent anchor API [B26, B07]. Vendors may close remaining gaps. A team shipping to one device family may gain nothing from portability.

## Technical and commercial risks

Compatibility claims expire with releases. Storing spatial data for tests creates privacy exposure because even movement can support profiling [B20]. Prefer synthetic frames and ephemeral local tests.

## Research limitations

No conformance suite, cross-device import, patent clearance or commercial-license review was executed. The reviewed PDF and SDK listing now both show 1.1.65 [B29, B25]. The version match says nothing about installed device support.

## Key findings

Share semantics and test fixtures where possible. Revalidate rights, localization and behavior on each target. The hardest unsupported claim is equivalent experience across arbitrary providers.

## Recommendations for further investigation

Round-trip an asymmetric scene through two readers, deny a required permission, reset tracking, revoke a user and repeat after an update. Record operator time, omitted features and placement error. Compare against vendor validators before investing.

## Confidence assessment

High for documented interface boundaries. Medium for portability failure predictions from those boundaries. Low for defensibility because standards bodies and engine vendors can absorb common checks.

## References

- C06 · [Introduction to USD — Universal Scene Description 26.11 documentation](https://openusd.org/release/intro.html)

[Unified technology map](../02-architecture/unified-spatial-computing-technology-map.md) · [Verification register](../03-datasets/source-verification-register.csv)

[Source register and limitations](../03-datasets/source-verification-register.csv)

- B02 · Monado · [Monado - Getting Started](https://monado.freedesktop.org/getting-started.html)
- B03 · Meta · [GitHub - oculus-samples/Unity-SharedSpatialAnchors](https://github.com/oculus-samples/Unity-SharedSpatialAnchors)
- B05 · Apple · [Building spatial experiences for business apps with enterprise APIs for visionOS | Apple Developer Documentation](https://developer.apple.com/documentation/visionos/building-spatial-experiences-for-business-apps-with-enterprise-apis?changes=latest_major)
- B07 · Google · [Cloud Anchors developer guide for iOS | ARCore | Google for Developers](https://developers.google.com/ar/develop/ios/cloud-anchors/developer-guide?hl=en)
- B16 · Godot contributors · [Deploying to Android — Godot Engine (stable) documentation in English](https://docs.godotengine.org/en/stable/tutorials/xr/deploying_to_android.html)
- B17 · Khronos · [OpenXR-Docs/specification/sources/chapters/session.adoc at main · KhronosGroup/OpenXR-Docs · GitHub](https://github.com/KhronosGroup/OpenXR-Docs/blob/main/specification/sources/chapters/session.adoc)
- B18 · Meta · [OpenXR Mobile SDK | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/native/android/mobile-intro/)
- B20 · W3C · [WebXR Device API](https://www.w3.org/TR/2026/CRD-webxr-20261204/)
- B21 · W3C · [WebGPU publication history | Standards | W3C](https://www.w3.org/standards/history/webgpu/)
- B22 · Khronos · [Khronos glTF Registry - The Khronos Group Inc](https://registry.khronos.org/glTF/)
- B23 · OpenUSD contributors · [Introduction to USD — Universal Scene Description 27.02 documentation](https://openusd.org/dev/intro.html)
- B24 · Khronos · [Vulkan Documentation :: Vulkan Documentation Project](https://github.khronos.org/Vulkan-Site/)
- B25 · Khronos · [Releases · KhronosGroup/OpenXR-SDK · GitHub](https://github.com/KhronosGroup/OpenXR-SDK/releases)
- B26 · Khronos · [OpenXR Spatial Entities Extensions Released for Developer Feedback](https://www.khronos.org/news/permalink/openxr-spatial-entities-extensions-released-for-developer-feedback)
- B28 · Apple · [Creating a collaborative session | Apple Developer Documentation](https://developer.apple.com/documentation/ARKit/creating-a-collaborative-session)
- B29 · Khronos · [The OpenXR™ 1.1.65 Specification (with all ratified extensions)](https://registry.khronos.org/OpenXR/specs/1.1-khr/pdf/xrspec.pdf#page=913)
- B30 · AOUSD · [Alliance for OpenUSD Announces Core Specification 1.0: The Universal Language For Building 3D Worlds - The Alliance for OpenUSD (AOUSD)](https://aousd.org/news/core-spec-announcement/)
- B32 · Apple · [Privacy](https://developer.apple.com/design/human-interface-guidelines/privacy/)
- B33 · Google · [Build with supported OpenXR extensions](https://developer.android.com/develop/xr/openxr/extensions)

---

**Continue** · [R09 · developer pain points](../01-research-reports/R09-developer-pain-points.md) · [All reports](../README.md)
