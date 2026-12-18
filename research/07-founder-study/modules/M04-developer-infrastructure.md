# M04 · Developer Infrastructure, APIs and SDKs

## 2. Related research report

[R04 · Developer infrastructure, APIs and SDKs](../../01-research-reports/R04-developer-infrastructure.md) · [Source verification](../../03-datasets/source-verification-register.csv)

## 3. Prerequisites

Read [M03](M03-operating-systems.md) first. Recall the distinction between permission to use a sensor and permission to edit a lesson.

## 4. Learning objectives

- Describe the journey from an empty project to a supported release.
- Identify which parts of five different applications need a service and who remains accountable.
- Follow a persistent edit through credentials, access checks, storage, retries and recovery.
- Decide whether a proposed dependency removes enough work to justify its operating cost and exit risk.

## 5. Beginner-friendly introduction

An independent developer has a pump model, a headset and a week to prepare a demonstration. An instructor can walk around the model and highlight the inlet. A second school then asks for twenty students to share the same lesson, see each other’s changes, leave notes on a real model and retrieve them next term.

What changed? The same drawing may be reusable. The second request introduces identity, competing edits, physical alignment, maintenance and data governance. A technical supplier can help with parts of that job. The developer must still define a correct outcome for the school.

## 6. Essential terminology

|Term|Meaning in the pump lab|
|---|---|
|Application programming interface (API)|A defined way for software to ask for a capability and interpret the result. An example is requesting the latest note revision.|
|Software development kit (SDK)|Libraries, examples and tools for using capabilities on a supported target.|
|Framework|An organizing structure into which a developer adds application behavior, such as handling a selection.|
|Provider|The implementation behind an interface. A provider must exist for the target feature to work.|
|Developer console|An administrative surface for configuration, service access, usage and billing.|
|Authentication|Establishing which identity is making a request.|
|Authorization|Deciding whether that identity may perform this operation on this object now.|
|Backend|The remote application services that enforce shared rules and retain accepted state.|
|Telemetry|Operational observations such as failures, frame timing and version identifiers.|

## 7. Foundational concepts

A useful way to examine an SDK is to ask what happens **after a successful call**. Receiving an anchor identifier does not tell another user where to find it. A successful login does not grant edit rights. A room connection does not recover yesterday’s notes. An asset download does not guarantee that a local importer preserves its scale.

Write the intended result in the user’s terms. “The next authorized class can reopen the approved note on this pump” implies more obligations than “the save API returned success.” It requires an accepted revision, access control, compatible assets, a recoverable location and a way to display uncertainty.

## 8. Technical mechanisms

### Follow an edit from one device to another

**1. Identify the participants.** The developer registers the application for its service environment. The signed-in instructor separately authenticates. The application’s service credential and the human user’s identity serve different purposes. Administrative credentials should stay outside distributable client packages. The backend checks organization, class membership, role and expiry before accepting the change.

**2. Identify the content.** Give the pump and inlet stable identifiers independent of their screen positions. A note can reference the inlet, the lesson revision, its placement offset and the applicable reference. For an AR installation, establish a suitable physical reference through the provider. For an entirely virtual room, an agreed model origin may suffice [B07 C44].

**3. Separate immediate feedback from acceptance.** The instructor may see a local preview while dragging. The final published edit can carry an operation identifier and the revision the instructor observed. A trusted service can reject an old revision if another participant changed it in the meantime. A duplicate delivery should not award a second grade.

**4. Deliver the result.** A document listener can supply the initial state and later updates [T03]. The student’s client checks the approved content version, resolves the physical reference if required and chooses whether to display the arrow or only the note. A stream of hand movements has different timing and loss requirements from a saved edit. Keep these decisions separate.

### When one write succeeds and the next fails

Suppose the provider hosts a reference, then the app loses connectivity before saving its note. There may be an unused anchor with no approved record pointing to it. Cloud Firestore client transactions fail offline and their functions can run repeatedly during contention [T02]. A repeated function that charges a card or hosts a new anchor each time could duplicate external work.

A possible design keeps the external action separate from the retried transaction, marks unresolved work as pending and reconciles by operation identifier after reconnect. Verify the accepted outcome before repeating an external action. Surface a confirmed, rejected or still uncertain result. The example describes a reasoning pattern, without promising that separate providers share a single transaction.

## 9. System architecture

Think of the lab as a set of responsibilities. The client draws the scene and receives input. A membership service supplies identity evidence. A storage service can hold versioned assets. A session service can distribute live changes. A durable record allows recovery after the live session disappears. A localization provider may be needed to align the result to a physical model. Monitoring crosses these boundaries.

Each supplier will expose different identifiers, errors and timing guarantees. The lab team needs a correlation method that links a failure to an approved operation without retaining unnecessary audio, imagery or motion data.

## 10. Technology diagrams

```mermaid
flowchart TD
A[Signed lab application] --> B[User identity]
B --> C[Membership and edit policy]
A --> D[Model revision]
A --> E[Optional physical reference]
D --> F[Proposed edit]
E --> F
C --> G[Check allowed revision]
F --> G
G --> H[Committed lesson record]
H --> I[Authorized second client]
I --> J[Confirm local placement]
G --> K[Minimal outcome log]
```

## 11. Real-world examples

The Meta shared anchor example [B03] illustrates why locating a shared reference and communicating among participants require distinct work. AWS describes nDreams using managed GameLift servers and a custom scale-testing approach using Fargate [D27]. The case establishes that one team used these capabilities and still needed its own test logic. It does not estimate an average testing budget.

Unity’s diagnostics migration guidance [D21] illustrates an operations question. After an engine upgrade, where will the old failure reports live, and which version generated each result?

## 12. Existing technologies and providers

|Need|Examples from the revised evidence|Developer retains|
|---|---|---|
|Create and export|Godot OpenXR [C03 B16], Unity XR Interaction Toolkit [B31], Unreal [B15]|Project configuration, interactions, build and target support.|
|Platform-native scenes|SwiftUI and RealityKit [B06], Jetpack XR [B19]|Lifecycle behavior, fallback and release channel.|
|Asset exchange|OpenUSD and glTF [C06 B22]|Units, original content rights and object identity.|
|Sign-in and asset policy|Firebase Authentication and Cloud Storage rules [B27 T04]|Role mapping and protection of the correct storage path.|
|Shared placement|ARKit collaboration, ARCore Cloud Anchors, Meta examples [B28 B07 B03]|Site identity, reference distribution, expiry and correction.|
|Room and authority|Nakama, Normcore or PlayFab [D33 B10 B09]|Conflict policy, reconnection and who can publish.|
|Deployment and visibility|ArborXR, device tooling, system traces [D20 D40]|Rollout policy, version compatibility, privacy and response.|

The choices are illustrative. This table makes no claim that every combination works together. Unity AR Foundation’s provider distinction is also described in the partially verified manual extract D42. Confirm the specific package version before relying on a target feature.

## 13. Practical application workflow

### A developer’s release cycle

1. **Write the acceptance condition.** Name the learner, target hardware, supported inputs, state to preserve, acceptable offline behavior and what counts as failure.
2. **Prepare the project.** Choose an editor and target route. Pin the runtime provider, compatible packages and build tools. Keep source assets, units, transforms and permitted distribution terms with the project.
3. **Onboard a second developer.** Document console settings, allowed identities, environment separation, required permissions, quotas, error examples and a minimal successful interaction. A tutorial should explain how to recover from denial as well as how to start.
4. **Implement the lesson contract conceptually.** Map selection to a stable object ID. Distinguish temporary motion from a published edit. Specify whether an offline action is permitted, pending or refused.
5. **Plan tests.** Use simulated inputs for repeatable logic [B14]. Reserve tracking, comfort, denied permissions, interruptions and sustained performance for supported physical configurations. AR playback can produce different results on repeated runs [D45].
6. **Package and release.** Produce a signed target build through an authorized release process. Track its engine, SDK and model revisions. Stage updates to a limited group and define when to pause or restore a compatible build.
7. **Operate.** Logs tell the story of an individual failure. Aggregate monitoring can reveal rising error rates. Analytics can measure eligible attempts and successful returns with suitable consent. Include an explicit check for misplaced content. A crash-free lesson can still teach the wrong location.
8. **Maintain or leave.** Inspect invoices, service changes, credential expiry and support notices. Preserve exportable lesson data and test the meaning of imported records. Restoring an old client may fail if the server now writes a newer format. An exit policy should state who will reverify references.

### Five illustrative workflows

These are walkthroughs on paper. No deployment, contract or cost was incurred. USD rates are scoped supplier snapshots from R1, not guaranteed quotes.

#### 1. Standalone VR exhibit

**Build.** Use an authored pump scene, local controller interaction, a fixed scene origin and a bundled model. An illustrative route uses Godot, OpenXR and an Android-compatible headset with the appropriate runtime [C03 B16]. Save a local checkpoint only if needed.

**Release and operate.** Validate the actual input profile, local reset and frame timing. Distribute a signed package through the approved device route. Keep a known-good copy and check behavior after runtime updates. A public exhibit may need a reset between visitors. Anonymous offline operation avoids a required account or server. Device purchase, content production, support and update time still cost money.

#### 2. Multiplayer VR classroom

**Build.** Give all headsets the same virtual model revision. Map instructor and student identities to an authorized class. A room service such as Nakama can relay messages or run authoritative logic [D33]. Define who controls the pump, which actions other users see immediately and how late joiners receive the current state. Commit grades separately from transient gestures.

**Release and operate.** Coordinate headset versions and server compatibility. Allow reconnection after a Wi-Fi interruption. Monitor peak class size, duration, rejected edits and outbound traffic. Include hosting and operator labor if self-hosted. Photon’s listed game plans [B08] cannot simply be assumed to cover education. A classroom worth supporting still needs a permitted commercial route.

#### 3. Persistent AR equipment notes

**Build.** A maintenance trainee uses a compatible phone to read a note on the teaching pump. Use a mobile tracking provider, a shared reference such as ARCore Cloud Anchors [B07], an authorized note store and a fallback list. Choose expiry and authentication deliberately. Longer-lived references have authorization requirements.

**Release and operate.** Stage signed mobile builds. Check a second device, a return on the following day, changed lighting and a replacement model. Keep manual verification separate from a successful API response. Budget for requests within provider quotas, storage, support and any site visits. A visit can dominate the cost even if the API is inexpensive. Exact local costs remain unknown.

#### 4. Collaborative 3D design review

**Build.** Designers author a replacement housing on workstations. OpenUSD can compose layers and glTF can carry an agreed delivery subset [C06 B22]. A desktop reviewer and headset reviewer need compatible identities, versioned model files, a coordinate convention and a shared annotation service. Preserve the approved source model independently of imported representations.

**Release and operate.** Publish a versioned model and compatible viewer together. Check appearance, object IDs and dimensions on each route. Reject notes against the wrong revision. Plan storage, transfer and message costs. For illustration, 12 million billable Realtime messages against a five-million allowance at $2.50 per additional million imply $17.50 incremental charges [B12]. Subscription, peaks, storage and transfer remain separate.

#### 5. Enterprise spatial training

**Build.** Managed headsets deliver an approved course to named employees at multiple sites. The developer integrates approved sign-in, organization-specific access, a training content store, completion records and a device management route. Test data separation across sites. Where recording is prohibited, rely on minimal approved outcomes.

**Release and operate.** Version the course, signed client and acceptance rules together. Assign a pilot fleet, support offline restrictions, revoke departed staff and verify rollback. Monitor unsupported builds and failed completions separately from headset health. At the published ArborXR Starter rate of $7 per device per month billed annually, 20 devices imply $1,680 annually [D20]. This is arithmetic on a listed tier. Enterprise controls may require another plan. Hardware, identity integration, training content and support are additional.

## 14. Technical limitations

A service can eliminate some implementation and operations work while introducing quotas, changing contracts, unavailable signals and migration risk. Teams normally handle role assignment, documentation, release testing and recovery. A recurring integration burden becomes a candidate for reusable infrastructure only if it persists after suitable existing remedies, matters to multiple organizations and can be reduced reliably.

The operational test is what happens after the happy path. If the provider retires, an exported reference ID may retain no useful location on the replacement platform. Azure Spatial Anchors retired in November 2024 [C33]. A service exit is historical evidence of dependency risk. It supplies no estimate of recurring recovery spending.

## 15. Research evidence and uncertainty

**Verified at the documentation level.** T02 describes transaction behavior, T03 listener updates and T04 path-level access rules. D40 was corroborated through another Meta documentation route. **Illustrative.** The five combinations, shared edit policy and classroom examples are teaching tools. Their interoperability, permitted use and costs require independent checks. No buyer demand for a new service follows from a list of technical tasks.

## 16. Relationship to NexUP

An infrastructure supplier exposes a reusable capability, documents its limits and accepts specific maintenance obligations. Firebase can spare a developer from designing a sign-in system. A managed room service can reduce server operations. Both leave the school’s own definitions of valid work intact.

A developer might hypothetically use NexEngine to compare supported provider behavior or NexNodes to inspect whether a saved object can be recovered. A useful output would distinguish a denied edit from an unresolved reference and supply an actionable next check. A developer could prefer it if the time and support saved outweighed setup, telemetry review and migration costs. If a native diagnostic and a short checklist give the same result, another integration is hard to justify.

## 17. Practical exercises

**E04 · Paper exercise.** Turn the offline exhibit into a shared returning AR lesson. Draw a table with columns for role, provider option, retained school responsibility and failure response. Include identity, model, placement, shared edit and maintenance. Assume the anchor is hosted but the document commit times out.

**Expected outcome** — Trace a cross-provider failure and distinguish an accepted edit from an ambiguous outcome. [Exercise collection](../practical-exercises/module-exercises.md).

## 18. Founder reasoning exercises

Extend E04. Using the school’s point of view, name a supplier you could replace without losing lesson content. What evidence would you need to prove that physical registration and access rights also survived?

## 19. Knowledge assessment

Attempt the five [module assessment prompts for M04](../assessments/module-assessments.md) before using the separate answer guide. Draw the flow from memory and identify one assumption.

## 20. Module summary

Start with the user’s required outcome. Assign identity, delivery, authority, placement, monitoring and recovery deliberately. The developer remains responsible for the complete user experience across suppliers.

## 21. Completion criteria

Explain the five workflows, trace a published edit including a partial failure, and name a recurring obligation that a third-party API leaves with the developer. Retain your exercise and assessment responses for review. Record your own progress in the [study tracker](../study-tracker.md).

## 22. References and further reading

- B03 · [Meta — GitHub - oculus-samples/Unity-SharedSpatialAnchors: Unity-SharedSpatialAnchors was built to demonstrate how to use the Shared Spatial Anchors API, available in the Meta XR Core SDK for the Unity game engine. · GitHub](https://github.com/oculus-samples/Unity-SharedSpatialAnchors)
- B07 · [Google — Cloud Anchors developer guide for iOS | ARCore | Google for Developers](https://developers.google.com/ar/develop/ios/cloud-anchors/developer-guide?hl=en)
- B16 · [Godot contributors — Deploying to Android — Godot Engine (stable) documentation in English](https://docs.godotengine.org/en/stable/tutorials/xr/deploying_to_android.html)
- B27 · [Google — Firebase Pricing](https://firebase.google.com/pricing)
- T02 · [Google — Transactions and batched writes](https://firebase.google.com/docs/firestore/manage-data/transactions)
- T03 · [Google — Get realtime updates with Cloud Firestore](https://firebase.google.com/docs/firestore/query-data/listen)
- T04 · [Google — Understand Firebase Security Rules for Cloud Storage](https://firebase.google.com/docs/storage/security)
- D33 · [Heroic Labs — Nakama: The leading open source game backend for studios and publishers - Heroic Labs](https://heroiclabs.com/nakama/)
- D20 · [ArborXR — ArborXR Pricing: XR Device Management Plans](https://arborxr.com/pricing)
- D45 · [Google — Record and play back an AR session on Android](https://developers.google.com/ar/develop/java/recording-and-playback/developer-guide)

[Glossary](../terminology-glossary.md) · [Study library](../README.md) · [Continue to M05](M05-engines-rendering-simulation.md)
