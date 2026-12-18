# R03 · Spatial operating systems and architectures

[Program](../README.md) · Research date 13 December 2026 · Public desk research

## Research objectives

Determine which responsibilities an independent provider can assume when several applications share a tracked physical space.

## Executive summary

**CORROBORATED FINDING · High.** The platform can withhold tracking data, input focus or the entire execution route [B32, B33, B17, B01]. NexUP can preserve application intent across interruptions. A guarantee of continuous sensor access would exceed its authority.

## Scope and methodology

Compare official lifecycle guidance, an open runtime and vendor samples. The [platform matrix](../03-datasets/platform-comparison.csv) separates release pathways from checks that still require devices. Technical design examples below are inferences.

## Foundational concepts

A desktop window occupies pixels. A spatial window can also have a pose, meaning a position and orientation relative to another coordinate frame. A volume contains 3D content. A scene graph relates objects through parent and child transforms, so moving the parent can move the group. An anchor is a tracked reference for placement, distinct from the object a user owns [B06, B07, B23].

## Current technology landscape

Apple offers SwiftUI scenes with RealityKit, with Shared Space privacy constraints [B06, B32]. Android XR has Home and Full Space and separate Jetpack and OpenXR routes [B04, B19, B33]. Horizon OS offers Android-targeted native OpenXR resources and a Meta-specific Unity sharing path [B18, B03]. Linux exposes a useful research boundary through Monado’s separate compositor service option [B02].

## Detailed technical analysis

### Worked interruption · the instructor opens system settings

|Boundary|Whose decision?|What survives?|
|---|---|---|
|Focus and display|Runtime chooses which process receives tracked input and when layers are presented [B17]|A running session can be visible without focus. Suspend new grabs, keep required frame calls and obey the render flag.|
|Simulation and representation|Engine and application [C01 C03]|The valve mesh can remain visible. Freeze a speculative grab until ownership is known.|
|Permission|OS and deployment policy [A02 A03]|A still-valid login cannot restore revoked camera access. Offer a supported input or stop the dependent step.|
|Shared authority|Room service or trusted application [B10]|Another participant may obtain control during the interruption. Recheck server ownership before committing.|
|Recovery|Application or authorized middleware [B07 C27]|Check room, user, revision and reference epoch before restoring placement.|

An adapter could translate lifecycle notifications into a common report. It could neither grant a missing entitlement nor change when the system compositor presents a frame. A complete OS would require control over drivers, boot and device distribution. The worked failure supplies no evidence that changing those layers is necessary. Treat this state table as a reasoning exercise, without a tested compatibility claim.

A conventional OS schedules processes, controls memory and mediates device access. In XR a runtime also supplies tracked views and schedules presentation. The compositor combines submitted layers for display. Even if these are separate processes, the application depends on their timing [B02, B17]. Model three independent states.

| State | Example transition | Safe application response |
|---|---|---|
| Presentation | OpenXR READY permits session start, FOCUSED to VISIBLE [B17] | Begin on READY, gate manipulations on focus, continue required frame handling while visible |
| Localization | Reference unavailable after a room change [B07, B20] | Keep the last logical revision, hide uncertain placement and request alignment |
| Authorization | User declines hand or room access [B32, B33] | Offer controller or panel input if available, avoid privileged capture |

A restore procedure should check tenant membership, fetch the last committed revision, resolve the anchor again and then enable edits. If any check fails, an accessible list of authorized objects may still be useful. An authenticated account alone supplies no evidence of physical alignment. An anchor ID alone supplies no evidence of membership.

## Existing technologies and solutions

ARKit can exchange collaboration data for nearby map merging. An app still needs a transport and users must observe overlapping areas [B28]. ARCore can resolve cloud references across supported mobile platforms [B07]. These solve different parts of recovery. Evaluate both before proposing independent mapping.

## Architecture and technology diagrams

```mermaid
flowchart BT
  S[Sensors and display drivers] --> R[Tracking and runtime]
  R --> P[OS permissions and input focus]
  P --> A[Application scene graph]
  A --> C[Compositor]
  R --> C
  C --> D[Display]
  A <--> M[Optional middleware]
  M <--> B[Authorized durable records]
```

Logical responsibilities only. The display loop must remain operable during backend loss. See [interoperability map](../02-architecture/interoperability-map.md).

## Industry and developer evidence

Apple describes system hover feedback without handing pre-selection gaze to the app. Main camera access through enterprise APIs entails an organizational entitlement process [B32, B05]. Meta’s sample flags tethered limitations [B03]. Approval and standalone testing belong early in feasibility work.

## Comparative analysis

| Route | Launch and resume | Restriction to test |
|---|---|---|
| visionOS | Open scene, enter Full Space for ARKit, recheck access on return | Shared Space data limits [B32] |
| Android XR | Start compatible panel, request immersive context where needed | Runtime permissions and extensions vary [B04, B33] |
| Horizon native | Load runtime, respond to OpenXR session changes | Standalone versus linked behavior [B17, B18, B03] |
| Linux | Select runtime, start service where configured | Driver and loader configuration [B02] |
| Windows legacy | Check installed OS before accepting a support contract | Microsoft specified 24H2 removal and Steam through November 2026 on 23H2. That window has passed. This concerns WMR specifically [B01] |

Spatial UI modes and OpenXR session states are independent concepts. Home Space is not an OpenXR focus state.

## Existing limitations

Raw sensor access, compositor control, signing and fleet policy are outside the reliable scope of portable application code. Review each release channel separately [B05, B16, B33].

## Unresolved technical problems

Can a session distinguish physical displacement from a reset in its tracking origin? Record frame changes and ask for confirmation when the system lacks sufficient observations. Persist content relative to a named frame with an epoch so stale coordinates cannot silently overwrite a newer placement.

## Commercial implications

**TECHNICAL INFERENCE · Medium.** Supporting one more OS multiplies interrupt, permission and recovery combinations. Price support against tested combinations and release windows. A vendor retiring a route can eliminate maintenance revenue as well as create migration work [B01].

## Relevance to NexUP

A full OS entails driver support, hardware distribution, compositor timing, security updates and application recruitment. No evidence here establishes privileged access or a channel for NexUP. Middleware operated inside existing application permissions is a more tractable research boundary.

## Potential opportunities

**RESEARCH HYPOTHESIS · Low.** A diagnostic report linking the visible symptom to focus, permission, localization or account state could reduce support time. Collect categorical transitions with local timestamps. Omit room meshes, gaze and raw movement by default [B20, B32].

## Counterarguments and contradictory evidence

OpenXR already gives applications meaningful lifecycle events [B17]. If a single vendor’s logs identify most incidents, a separately licensed diagnostic layer adds little.

## Technical and commercial risks

A middleware crash can interrupt rendering. A stale user binding on a shared device can expose previous work. On sign-out clear tenant caches, revoke credentials, release edit claims and verify local cleanup. Validate managed-device reset under an actual customer policy.

## Research limitations

No privileged OS inspection, entitlement request, fleet deployment or physical-device session was performed. The WMR sunset is vendor guidance, not proof every legacy installation stopped.

## Key findings

Platform control is well evidenced. Repeatable losses from cross-platform resume failures remain unquantified.

## Recommendations for further investigation

Compare default logs with a common event timeline for focus loss, permission refusal, account switch and room change. Measure median time to a correct diagnosis and incorrect edits after resume. Drop the middleware proposition if existing logs perform as well.

## Confidence assessment

High for documented API restrictions from direct vendor guidance. Medium for recovery design because implementations vary. Insufficient evidence for commercial adoption.

## References

- C27 · [Working with Anchors  |  ARCore  |  Google for Developers](https://developers.google.com/ar/develop/anchors)

- C03 · [Setting up XR — Godot Engine (stable) documentation in English](https://docs.godotengine.org/en/stable/tutorials/xr/setting_up_xr.html)

- C01 · [XR Performance Features in Unreal Engine](https://dev.epicgames.com/documentation/en-us/unreal-engine/xr-performance-features-in-unreal-engine)

- B10 · [Ownership + Lifetime Flags | Normcore](https://docs.normcore.io/room/ownership-and-lifetime-flags)

- A03 · [Passthrough Camera API Overview | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/unity/unity-pca-overview/)

- A02 · [Accessing the main camera | Apple Developer Documentation](https://developer.apple.com/documentation/visionos/accessing-the-main-camera?changes=la___4____8%2Cla___4____8)

[Unified technology map](../02-architecture/unified-spatial-computing-technology-map.md) · [Verification register](../03-datasets/source-verification-register.csv)

[Source register and limitations](../03-datasets/source-verification-register.csv)

- B01 · Microsoft · [Set up Windows Mixed Reality - Enthusiast Guide | Microsoft Learn](https://learn.microsoft.com/en-us/windows/mixed-reality/enthusiast-guide/set-up-windows-mixed-reality)
- B02 · Monado · [Monado - Getting Started](https://monado.freedesktop.org/getting-started.html)
- B03 · Meta · [GitHub - oculus-samples/Unity-SharedSpatialAnchors](https://github.com/oculus-samples/Unity-SharedSpatialAnchors)
- B04 · Google · [Foundations | XR Headsets & wired XR Glasses | Android Developers](https://developer.android.com/design/ui/xr/guides/foundations?hl=en)
- B05 · Apple · [Building spatial experiences for business apps with enterprise APIs for visionOS | Apple Developer Documentation](https://developer.apple.com/documentation/visionos/building-spatial-experiences-for-business-apps-with-enterprise-apis?changes=latest_major)
- B06 · Apple · [Creating your first visionOS app | Apple Developer Documentation](https://developer.apple.com/documentation/visionOS/creating-your-first-visionos-app)
- B07 · Google · [Cloud Anchors developer guide for iOS | ARCore | Google for Developers](https://developers.google.com/ar/develop/ios/cloud-anchors/developer-guide?hl=en)
- B16 · Godot contributors · [Deploying to Android — Godot Engine (stable) documentation in English](https://docs.godotengine.org/en/stable/tutorials/xr/deploying_to_android.html)
- B17 · Khronos · [OpenXR-Docs/specification/sources/chapters/session.adoc at main · KhronosGroup/OpenXR-Docs · GitHub](https://github.com/KhronosGroup/OpenXR-Docs/blob/main/specification/sources/chapters/session.adoc)
- B18 · Meta · [OpenXR Mobile SDK | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/native/android/mobile-intro/)
- B19 · Google · [Develop with the Jetpack XR SDK | Android XR for Jetpack XR SDK | Android Developers](https://developer.android.com/develop/xr/jetpack-xr-sdk)
- B20 · W3C · [WebXR Device API](https://www.w3.org/TR/2026/CRD-webxr-20261204/)
- B23 · OpenUSD contributors · [Introduction to USD — Universal Scene Description 27.02 documentation](https://openusd.org/dev/intro.html)
- B28 · Apple · [Creating a collaborative session | Apple Developer Documentation](https://developer.apple.com/documentation/ARKit/creating-a-collaborative-session)
- B32 · Apple · [Privacy](https://developer.apple.com/design/human-interface-guidelines/privacy/)
- B33 · Google · [Build with supported OpenXR extensions](https://developer.android.com/develop/xr/openxr/extensions)

---

**Continue** · [R04 · developer infrastructure](../01-research-reports/R04-developer-infrastructure.md) · [All reports](../README.md)
