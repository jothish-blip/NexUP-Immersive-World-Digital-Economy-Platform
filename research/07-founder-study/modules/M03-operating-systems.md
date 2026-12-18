# M03 · Spatial Operating Systems

## 2. Related research report

[R03 · Spatial operating systems and architectures](../../01-research-reports/R03-operating-systems-architecture.md) · [Source verification](../../03-datasets/source-verification-register.csv)

## 3. Prerequisites

Read [M02](M02-hardware.md) first. Recall that a sensor measurement and a usable tracking estimate are different things.

## 4. Learning objectives

- Distinguish the operating system, runtime, engine and backend by the decisions each can make.
- Follow an application from launch through its first interactive view.
- Reason about focus, permission, tracking and ownership during interruption.

## 5. Beginner-friendly introduction

A student starts to move a virtual label. A system panel opens over the lesson. Behind the panel the pump is visible. The student closes it and discovers that a classmate has already moved the label. Which position should the app display? Who was receiving the student’s input? Could the student still edit the lesson?

There are several independent answers because several pieces of software are involved. A stable picture says very little about which program controls an interaction.

## 6. Essential terminology

- **Kernel** means the privileged core of the operating system (OS). It manages resources including processor time and memory.
- A **process** is a running instance of a program. Isolation limits its access to other programs’ memory and data.
- A **driver** handles communication with a device component. Hardware abstraction presents common operations above component-specific details.
- A **session** connects an app to an XR runtime. **Focus** affects whether it may interact.
- A **coordinate frame** has an origin and directions for its axes. An **anchor** is a reference used to maintain placement.

## 7. Foundational concepts

A desktop OS already launches processes, isolates applications, coordinates files and routes input. A spatial platform also has to handle moving viewpoints, input from tracked devices and several visible surfaces. A window can occupy a location in space. A volume can contain an interactive model. An immersive scene can change the user’s surroundings. Available modes and access rules depend on the platform [B04 B06 B32].

The system manages which applications are visible together. A lesson engine separately organizes the contents of its own scene. Moving the application window and rotating the pump inside that window are different operations.

## 8. Technical mechanisms

1. **Start.** The OS launches the installed app under its identity and policies. Its process loads engine libraries and assets into memory. A managed school device may limit installation or account access.
2. **Connect.** A compatible runtime establishes a session. The app checks supported features, requested actions and required permissions. An optional extension can expose additional functions [B33].
3. **Locate.** Tracking services provide a pose relative to a reference frame. Environment understanding may add surfaces. The app obtains the pump’s current relationship to that frame. It should distinguish a missing reference from a reference at the origin.
4. **Draw.** The runtime supplies view timing and information needed for each eye. The engine determines where the inlet appears and draws the appropriate views. The app submits layers. A compositor assembles the layers for display [B17 C50].
5. **Interact.** A permitted selection becomes an application action. The app maps it to the inlet. Committing a shared change requires a separate check of current membership and revision.

## 9. System architecture

|Layer|Decision or output|Boundary in the lesson|
|---|---|---|
|Operating system|Process, isolation, permission|Can this app use a sensor?|
|Spatial runtime|Session, input actions, views and timing|When should a view be submitted?|
|Graphics engine|Scene representation and drawing|Which model and material appear?|
|Middleware|Adapts differences between interfaces|How can several input methods express select?|
|Software development kit (SDK)|Libraries, tools and documentation|How does the developer call a capability?|
|Cloud platform|Remote compute, storage and network services|Where can a shared record run or reside?|
|Application backend|App-specific rules and accepted state|Who may publish an edit?|

## 10. Technology diagrams

```mermaid
flowchart TD
O[OS policies and tracking] --> R[Runtime session]
R --> E[Engine and lesson]
E --> C[Compositor]
O --> C
C --> D[Display]
E --> A[Shared edit request]
A --> B[Backend policy and revision]
B --> E
```

## 11. Real-world examples

The OpenXR session specification distinguishes a visible session from a focused one [B17]. In a running session the application may still owe frame handling even after focus changes. A lesson can suspend a grab while continuing the required session calls and honoring the runtime’s rendering instructions.

## 12. Existing technologies and providers

- **Apple visionOS** offers SwiftUI and RealityKit scenes. Full Space ARKit use and enterprise camera access have separate conditions [B06 B32 B05].
- **Android XR** describes Home Space and Full Space and supports specific OpenXR extensions [B04 B33]. Check the actual runtime and permissions.
- **Meta Horizon OS** supports a native mobile OpenXR development route [B18]. Quest camera access has its own version and permission requirements [A03].
- **Monado** illustrates a Linux runtime with options for a separate service [B02]. OpenXR describes the interface, while a runtime implements it.

## 13. Practical application workflow

For the interrupted grab, preserve the intended object identifier and last accepted revision. Stop accepting uncertain gestures. On return, recheck focus, tracking, authorization and current ownership. Fetch the newest authorized record. If the reference is uncertain, offer a permitted list view. If the role has expired, withhold protected content. If another editor won, disclose the change and require an explicit new selection.

This is a classroom policy example. An actual application must follow the relevant runtime’s lifecycle and any institutional rules.

## 14. Technical limitations

Local app memory may disappear when a process ends. A saved selection may point into an old scene or represent rights that have expired. Tracking can resume in another room. Middleware should represent these cases explicitly where the underlying interface allows it. An unsupported capability and a denied permission can require different remedies.

## 15. Research evidence and uncertainty

B17 supports the visibility distinction. B10 documents ownership behavior in an existing room service. Neither establishes that a particular school deployment has reliable recovery. The [platform comparison](../../03-datasets/platform-comparison.csv) lists verification questions. No interoperation trial is implied.

## 16. Relationship to NexUP

NexEngine could study how adapters report observable session changes. A shared service could retain authorized revisions. An independent OS would additionally require drivers, process isolation, updates, compositor support and device integration. Even such an OS would need cooperation to use restricted hardware. The lab case alone gives no reason to accept those obligations.

## 17. Practical exercises

**E03 · Paper exercise.** Create a four-row return-to-class table. In each row change just one condition from a fully working lesson. Remove input focus, tracking, edit authority or the current revision. Describe what the student may still see and do.

**Expected outcome** — Reason separately about session, placement and shared authority. [Exercise collection](../practical-exercises/module-exercises.md).

## 18. Founder reasoning exercises

Extend E03. What specific missing observation would prevent an adapter from resolving the interruption? Explain whether a backend change could reveal it.

## 19. Knowledge assessment

Attempt the five [module assessment prompts for M03](../assessments/module-assessments.md) before using the separate answer guide. Draw the flow from memory and identify one assumption.

## 20. Module summary

A visible scene, an interactive session, a valid physical pose and a permitted edit can each change independently. Restoration must check each dependency.

## 21. Completion criteria

Trace launch through the first selection and justify a response to revoked permission even when the room remains visible. Retain your exercise and assessment responses for review. Record your own progress in the [study tracker](../study-tracker.md).

## 22. References and further reading

- B17 · [Khronos — OpenXR-Docs/specification/sources/chapters/session.adoc at main · KhronosGroup/OpenXR-Docs · GitHub](https://github.com/KhronosGroup/OpenXR-Docs/blob/main/specification/sources/chapters/session.adoc)
- B04 · [Google — Foundations | XR Headsets & wired XR Glasses | Android Developers](https://developer.android.com/design/ui/xr/guides/foundations?hl=en)
- B06 · [Apple — Creating your first visionOS app | Apple Developer Documentation](https://developer.apple.com/documentation/visionOS/creating-your-first-visionos-app)
- B33 · [Google — Build with supported OpenXR extensions](https://developer.android.com/develop/xr/openxr/extensions)
- B18 · [Meta — OpenXR Mobile SDK | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/native/android/mobile-intro/)
- B02 · [Monado — Monado - Getting Started](https://monado.freedesktop.org/getting-started.html)
- B05 · [Apple — Building spatial experiences for business apps with enterprise APIs for visionOS | Apple Developer Documentation](https://developer.apple.com/documentation/visionos/building-spatial-experiences-for-business-apps-with-enterprise-apis?changes=latest_major)

[Glossary](../terminology-glossary.md) · [Study library](../README.md) · [Continue to M04](M04-developer-infrastructure.md)
