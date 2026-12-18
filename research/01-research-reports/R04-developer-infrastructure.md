# R04 · Developer infrastructure, APIs and SDKs

[Program](../README.md) · Research date 13 December 2026 · Public desk research

## Research objectives

Identify what a team can buy or reuse and what it must connect when moving from local interaction to a deployed, recoverable shared application.

## Executive summary

**CORROBORATED FINDING · High.** Managed services already cover room ownership, server allocation, diagnostics, cross-phone alignment and message delivery [B10, B09, B27, B07, B12]. Those service contracts leave decisions about edit authority, physical validity and safe recovery with the application. Demand for a common service is unmeasured.

## Scope and methodology

Trace five [workflows from onboarding through operations](../02-architecture/developer-workflows.md) against the [tool matrix](../03-datasets/developer-tools.csv). Use documented rates where scope is known. All workload estimates are assumptions. The examples are independent alternatives.

## Foundational concepts

An API defines a callable contract. An SDK supplies tools and libraries to use one or more contracts. A runtime manages the active experience. A backend keeps records or coordinates participants beyond one process. Consider a teacher moving a model. The controller supplies intent, the room decides who can move it and a database decides what tomorrow’s class sees.

## Current technology landscape

| Job | Available route | Work retained |
|---|---|---|
| Native experiences | SwiftUI and RealityKit, Jetpack XR and Studio, Meta XR Core [B06, B19, B03] | Scene modes, device permissions, signing |
| Engine interactions | Unity interactors, Unreal OpenXR plugin, Godot export [B31, B15, B16] | Input, packaging, plugin compatibility |
| Browser delivery | WebXR with reference spaces [B20] | Browser feature gates and fallback |
| Shared location | ARKit collaboration, ARCore Cloud Anchors, Meta spatial anchors [B28, B07, B03] | Exchange, permission, recovery |
| Sessions and hosting | Normcore, Photon Fusion, PlayFab servers [B10, B08, B09] | Authority, tenancy, capacity |
| Application operations | Firebase authentication and analytics, Supabase Realtime, Test Lab [B27, B12, B11] | Access policy, billing controls, real-device matrix |
| Content | OpenUSD composition and glTF delivery, optional CloudXR [B23, B22, B13] | Conversion, rights, quality and transport |

## Detailed technical analysis

### End-to-end service inventory · two ways to teach the same pump lesson

**Design comparison, not tested configurations.** A private VR exhibit uses a bundled model and no shared progress. A visiting instructor instead leaves annotations for another authenticated mobile user to recover later. The second case needs shared records and a physical reference. It does not require live voice or continuously replicated hand motion. Named suppliers illustrate one way to meet each requirement. Equivalent services could replace them.

|Stage|Local VR exhibit|Returning shared AR annotation|Retained engineering responsibility|
|---|---|---|---|
|Build|Godot OpenXR and Android export [C03 B16]|ARCore Android and iOS interfaces [C44 B07]|Pin SDK, provider and build tools, confirm capabilities and manage signing|
|Authenticate|No personal record in this example|Firebase Authentication [B27] and application membership|Keep user authorization distinct from the app credential for Cloud Anchors|
|Load assets|Read a packaged model with an immutable revision|Cloud Storage for Firebase with per-path Security Rules [T04]|Verify rights, hash, size, units and permitted site before use|
|Connect|No room service|Firestore document snapshot listener [T03]|Handle changes, stale caches and disconnection. Show pending and confirmed states separately|
|Place and save|Use a fixed scene origin and local checkpoint|ARCore Cloud Anchor, plus a Firestore document with object ID, anchor ID, relative transform and revision [C44 T02]|Check physical reference quality, manage lifetime and reject stale authorization|
|Collaborate|One operator|Firestore transaction for a low-rate edit [T02]. Optional Normcore ownership for a separate live variant [B10]|Define conflicts and instructor override. A room lease cannot replace durable policy|
|Test|Headset launch, action remapping, sustained frame times|Two mobile clients, offline return, room changes, revoked membership, expired reference|Pair a real site check with replay. Repeating an AR recording may change results [D45]|
|Deploy|Signed controlled headset build [B16]|Staged mobile release through each approved distribution channel|Record package and backend schema compatibility, pause release on unrecognized revisions|
|Monitor|Local failure counts with an approved manual export|Crashlytics if permitted [B27], plus separate aggregate counts of failed and incorrect placements|A crash-free session can put the note in the wrong place. Minimize stored context|
|Maintain|Revalidate input, tracking and thermal behavior on runtime update|Review quotas, expiry, rules, pricing and support notices|Assign owners and document rollback procedures including schema reads|
|Migrate|Carry original assets and checkpoint schema, rebuild for target|Export authorized logical objects, reconcile principals and revisions, recreate or reverify physical references|Demonstrate retained access and correct placement separately before retiring the old provider|

**A failure between two writes.** Hosting a provider anchor and committing an application document are separate operations. The anchor can exist even if an offline Firestore transaction fails [T02]. Retrying the transaction may also run its function more than once. Avoid repeating a chargeable or external operation inside a retried edit. Record a pending operation, reconcile its outcome by a stable operation ID and distinguish an orphaned provider reference from an approved note. An authorization or expiry failure requires a different remedy from a changed physical landmark. These are proposed checks, with no observation about incident rates.

**What remains a research question.** Installing platform packages, assigning roles, versioning content and reconciling retries are ordinary engineering duties. A provider withholding information needed for correct recovery, or two supported tools disagreeing on a reference with no export path, would be a narrower infrastructure limitation. Establish which information is actually unavailable, how often it matters and whether manual recovery already meets the task. The existence of integration work alone supports no purchase inference.

**TECHNICAL INFERENCE · Medium.** Trace a shared edit through four checks.

1. Bind the signed-in identity to an organization, role and expiring room membership. Reject a stale classroom link even if its anchor resolves.
2. Load a content revision and its coordinate convention. Resolve the provider reference. In a purely virtual class use a common scene origin. No physical anchor is required.
3. Give an editor temporary control. Send replaceable pose samples for smooth feedback. Commit the final transform against an expected revision, with a retry-safe operation ID. Reject conflicting revisions and offer a reload. Room ownership enforcement [B10] is useful but grading and durable access remain distinct.
4. Reconnect by loading an authorized snapshot, applying newer operations and validating alignment. Test the case in which network recovery succeeds but localization fails. Suppress misplaced content until a guided reset.

For onboarding, pin engine and package versions, separate development and release projects, provision the least-privileged test identity and document console setup. Automate repeatable export with the platform’s supported command-line tools. Keep signing material outside the repository. Compare simulator, tethered and standalone logs using a build identifier. Collect timing and failure codes before considering sensor traces.

## Existing technologies and solutions

A team can use managed sign-in and crash reporting [B27], server-controlled room ownership [B10] and a separate application store. Another can operate authoritative server builds [B09] where policy must run independently. Remote rendering is a separate decision with client and bandwidth requirements [B13].

## Architecture and technology diagrams

```mermaid
flowchart LR
  U[Input and scene] --> R[Local runtime]
  U --> A[Identity and membership]
  A --> S[Room authority]
  S --> T[Transient updates]
  S --> D[Durable commits]
  P[Anchor provider] --> L[Local alignment]
  D --> L
  L --> U
```

The presentation path stays local in this example. The networked path can recover asynchronously.

## Industry and developer evidence

Meta’s sample includes both a Photon PUN2 path and a separate PUN-free colocation path [B03]. That sample does not establish a Fusion dependency. Unreal documents competing plugins [B15]. Godot describes vendor loader packaging [B16]. These are concrete integration steps. Their frequency as causes of project failure is unknown.

## Comparative analysis

**ASSUMPTION · illustrative cost comparison.** If an application on Supabase Pro records 12 million billable Realtime messages in a month, the documented 5 million allowance and $2.50 per excess million imply $17.50 incremental message cost [B12]. Add subscription, peaks and applicable data services. Measure billed messages because one logical update may reach many recipients.

Photon’s listed free Fusion plan covers one game app, 100 simultaneous users and 0.3 TB monthly [B08]. PlayFab counts server resources and egress, with standby capacity affecting efficiency [B09]. A concurrent-user cap cannot be compared with a message allowance without a workload trace. Set cost alerts per environment and measure spend per completed session.

## Existing limitations

A simulated controller can test logic [B14]. It cannot validate optical alignment. General device-test quotas [B11] do not establish headset availability. Full Space permissions and enterprise entitlements can change the feasible release path [B32, B05].

## Unresolved technical problems

How should a new client interpret an old room schema, a revoked anchor or a delayed offline edit? Test migrations on a copy, maintain rollback revisions and expose explicit unresolved states. Measure incorrect restores alongside success rate.

## Commercial implications

**TECHNICAL INFERENCE · Medium.** Teams with one local application may have little recurring infrastructure need. Multi-site operators may value reduced rework if they can show incident costs. A developer-friendly evaluation should allow a small local dataset and transparent usage caps.

## Relevance to NexUP

Integrate the existing services first in a paper dependency review. Each adapter brings version and testing obligations. Require a named owner for support and a measurable benefit per integration.

## Potential opportunities

**RESEARCH HYPOTHESIS · Low.** Compare a common release and recovery checklist with current onboarding. A paid tool warrants investigation only if manual checks repeatedly miss expensive failures across providers.

## Counterarguments and contradictory evidence

Working vendor samples and managed ownership may already suffice [B03, B10]. An organization may prefer a consultant for a single migration. The cheapest solution may be documenting its existing stack.

## Technical and commercial risks

Failing to isolate tenants, retaining children’s movement data or budgeting an ineligible free plan can eliminate a deployment. Require consent review, limited telemetry, offline fallback and an agreed incident owner. Profile idle server and GPU time before scaling.

## Research limitations

No accounts, builds, contracts or invoices were obtained. Prices are public snapshots. The Unity simulator example is version-specific [B14]. Actual package availability must be checked against the selected editor [B31].

## Key findings

The strongest direct evidence concerns required steps and service boundaries. Neither a new database nor a new engine follows from those requirements.

## Recommendations for further investigation

Observe teams installing a clean project, deploying to a second target and recovering a failed session. Compare unaided completion, configuration time, binding failures, incorrect placements and full monthly costs. Ask who pays for repeated incidents.

## Confidence assessment

High for documented configuration and billing rules. Medium for inferred complexity across the five workflows. Insufficient evidence for savings or willingness to pay.

## References

- D45 · [Record and play back an AR session on Android](https://developers.google.com/ar/develop/java/recording-and-playback/developer-guide)

- C44 · [Cloud Anchors allow different users to share AR experiences  |  ARCore  |  Google for Developers](https://developers.google.com/ar/develop/cloud-anchors)

- C03 · [Setting up XR — Godot Engine (stable) documentation in English](https://docs.godotengine.org/en/stable/tutorials/xr/setting_up_xr.html)

- T04 · [Understand Firebase Security Rules for Cloud Storage](https://firebase.google.com/docs/storage/security)

- T03 · [Get realtime updates with Cloud Firestore](https://firebase.google.com/docs/firestore/query-data/listen)

- T02 · [Transactions and batched writes](https://firebase.google.com/docs/firestore/manage-data/transactions)

[Unified technology map](../02-architecture/unified-spatial-computing-technology-map.md) · [Verification register](../03-datasets/source-verification-register.csv)

[Source register and limitations](../03-datasets/source-verification-register.csv)

- B03 · Meta · [GitHub - oculus-samples/Unity-SharedSpatialAnchors](https://github.com/oculus-samples/Unity-SharedSpatialAnchors)
- B05 · Apple · [Building spatial experiences for business apps with enterprise APIs for visionOS | Apple Developer Documentation](https://developer.apple.com/documentation/visionos/building-spatial-experiences-for-business-apps-with-enterprise-apis?changes=latest_major)
- B06 · Apple · [Creating your first visionOS app | Apple Developer Documentation](https://developer.apple.com/documentation/visionOS/creating-your-first-visionos-app)
- B07 · Google · [Cloud Anchors developer guide for iOS | ARCore | Google for Developers](https://developers.google.com/ar/develop/ios/cloud-anchors/developer-guide?hl=en)
- B08 · Photon · [Photon Fusion Pricing – Free 100 CCU & Plans | Photon Engine](https://www.photonengine.com/fusion/pricing)
- B09 · Microsoft · [Billing for PlayFab Multiplayer Servers 2.0 - PlayFab | Microsoft Learn](https://learn.microsoft.com/en-my/gaming/playfab/multiplayer/servers/billing-for-thunderhead)
- B10 · Normal · [Ownership + Lifetime Flags | Normcore](https://docs.normcore.io/room/ownership-and-lifetime-flags)
- B11 · Google · [Usage levels, quotas, and pricing for Test Lab | Firebase Test Lab](https://firebase.google.com/docs/test-lab/usage-quotas-pricing)
- B12 · Supabase · [Realtime Pricing | Supabase Docs](https://supabase.com/docs/guides/realtime/pricing)
- B13 · NVIDIA · [Network Setup — NVIDIA CloudXR SDK](https://docs.nvidia.com/cloudxr-sdk/latest/requirement/network_setup.html)
- B14 · Unity · [Class XRDeviceSimulator | XR Interaction Toolkit | 2.0.1](https://docs.unity3d.com/ja/Packages/com.unity.xr.interaction.toolkit%402.0/api/UnityEngine.XR.Interaction.Toolkit.Inputs.Simulation.XRDeviceSimulator.html)
- B15 · Epic Games · [OpenXR Prerequisites in Unreal Engine | Unreal Engine 5.9 Documentation | Epic Developer Community](https://dev.epicgames.com/documentation/unreal-engine/openxr-prerequisites-in-unreal-engine?lang=en-US)
- B16 · Godot contributors · [Deploying to Android — Godot Engine (stable) documentation in English](https://docs.godotengine.org/en/stable/tutorials/xr/deploying_to_android.html)
- B19 · Google · [Develop with the Jetpack XR SDK | Android XR for Jetpack XR SDK | Android Developers](https://developer.android.com/develop/xr/jetpack-xr-sdk)
- B20 · W3C · [WebXR Device API](https://www.w3.org/TR/2026/CRD-webxr-20261204/)
- B22 · Khronos · [Khronos glTF Registry - The Khronos Group Inc](https://registry.khronos.org/glTF/)
- B23 · OpenUSD contributors · [Introduction to USD — Universal Scene Description 27.02 documentation](https://openusd.org/dev/intro.html)
- B27 · Google · [Firebase Pricing](https://firebase.google.com/pricing)
- B28 · Apple · [Creating a collaborative session | Apple Developer Documentation](https://developer.apple.com/documentation/ARKit/creating-a-collaborative-session)
- B31 · Unity · [Unity - マニュアル: XR Interaction Toolkit](https://docs.unity3d.com/ja/current/Manual/com.unity.xr.interaction.toolkit.html)
- B32 · Apple · [Privacy](https://developer.apple.com/design/human-interface-guidelines/privacy/)

---

**Continue** · [R05 · engines rendering simulation](../01-research-reports/R05-engines-rendering-simulation.md) · [All reports](../README.md)
