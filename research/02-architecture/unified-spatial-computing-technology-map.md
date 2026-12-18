# From a physical pump to a recoverable shared lesson

> **004-R1 · 14 December 2026** — This view illustrates a workload. Recovery, private roles and adapters illustrate only part of the four technologies. A Housing connection shown here is optional. [Current interpretation](../09-commercial-validation/strategic-reconciliation/conceptual-architecture.md).

**Phase 01 · 13 December 2026** · [Index](../README.md) · [Evidence](../03-datasets/source-verification-register.csv)

This is a teaching model of responsibilities. It makes no NexUP implementation choice. Read solid arrows as local information or service dependencies. Dotted connections represent optional network paths, controls or operations. A headset can complete an authored exercise locally. Reopening a shared physical note introduces additional dependencies.

```mermaid
flowchart TB
  subgraph Device
    H[1 Sensors and display] --> O[2 Device OS]
    O --> T[3 Tracking and environment]
    T --> R[4 Runtime and presentation]
    O --> R
    R --> E[5 Engine and simulation]
    E -->|Submit layers| R
    R -->|Composed view| H
    S[6 SDKs and APIs] --> L[7 Lesson logic]
    S --> E
    E <--> L
    L --> U[14 Learner experience]
    H --> U
    U -->|Action| L
  end
  subgraph Shared services
    N[8 Networking] --> D[9 Spatial database]
    N --> P[10 Persistence and recovery]
    P <--> D
    C[12 Cloud and edge] -.-> P
    C -.-> N
  end
  L -.-> N
  N -.-> L
  I[11 Identity and security] -.-> L
  I -.-> P
  I -.-> D
  X[13 Deployment and operations] -.-> L
  X -.-> C
  X -.-> I
```

The diagram compresses drivers, trust boundaries and intermediaries. Database access represents an authorized service or policy-enforced client. The end-user view combines the displayed image and application behavior. SDKs package access to other layers rather than running as a separate server.

|Layer|Task in the lesson and dependency|Representative provider or technology|
|---|---|---|
|1 · Hardware|Sense motion and light, display each view. Calibration and heat affect usable output.|Apple Vision Pro and Samsung Galaxy XR [T01 A05]|
|2 · Device OS|Manage processes, drivers, permissions and focus. A camera may be reserved for system use.|Apple visionOS, Meta Horizon OS [A02 A03]|
|3 · Tracking|Estimate the viewer pose and mapped surfaces from permitted observations. Recheck after movement.|Google ARCore, Apple ARKit [A28 B28]|
|4 · Runtime|Coordinate views, actions, frame timing and layer submission. The compositor combines imagery for display.|Android XR OpenXR and Linux Monado [B33 B02 B17]|
|5 · Engine|Convert the model and simulation into visible stereo geometry using runtime views and the GPU.|Epic Unreal, Godot, Unity [C01 C03 C38]|
|6 · SDKs and APIs|Expose interactions, anchor requests and platform capability checks to developers.|Unity XR Interaction Toolkit, Google Jetpack XR [B31 B19]|
|7 · Application logic|Decide which valve movement passes the lesson and what counts as completion. The developer owns this rule.|App-specific behavior above engine interactions and Normcore ownership [B10 B31]|
|8 · Networking|Transmit approved edits to the room. Discard obsolete motion independently of final assessment records.|Photon Fusion, WebRTC channels [C32 C28]|
|9 · Spatial database|Query nearby annotations in the same metric frame and site. Access control also limits what can be returned.|PostGIS with PostgreSQL policies [C24 C25]|
|10 · Persistence|Save application revision and reference separately. Recheck rights and physical alignment on return.|Google Firestore transactions and ARCore Cloud Anchors [T02 C44]|
|11 · Identity and security|Authenticate, authorize each operation and restrict object downloads. Device permissions remain separate.|Firebase Authentication and Storage Rules [B27 T04]|
|12 · Cloud and edge|Host room authority, assets or selected remote workloads. Measure regional demand and link quality.|Microsoft PlayFab, AWS CloudFront, NVIDIA CloudXR [C15 C40 C08]|
|13 · Deployment and operations|Coordinate device versions, signed releases and redacted failure records.|ArborXR, Firebase Crashlytics [D20 B27]|
|14 · End-user applications|Present the lesson, accessible alternatives and recovery states. Compare the illustrative lab with a documented enterprise training context.|KLM example reported by Apple [A17], accessibility needs [D29]|

## Trace the failure backward

A learner signs in and sees the correct note on the wrong pump. Correct text supports successful data recovery at layers 9–10. Check the asset revision at 7, reference and permissions at 3–4 and 11, and model pivot at 5. A fresh network connection at 8 cannot, by itself, repair registration. Show authorized text without an uncertain overlay and seek an independent physical check. If placement works yet the note disappears for a second user, inspect membership, provider sharing scope, replication and event history before adjusting the renderer.

## How the four concepts could overlap

|Preliminary concept|Layers to examine|Question to keep open|
|---|---|---|
|NexNodes|8–13|Would an existing room backend and database already meet recovery requirements?|
|NexEngine|4–7 and 13|Could an offline asset and lifecycle check help without controlling the compositor?|
|NexWorld|7–10 and 14|Does a shared exercise need anything beyond a temporary session and durable progress?|
|NexHousing|7, 9–11 and 14|What rights, private placements and contents should follow the user across sessions?|

No division owns a layer by assumption. See [device dependencies](hardware-software-dependencies.md), [stack](spatial-computing-stack.md), [workflows](developer-workflows.md), [infrastructure](infrastructure-architecture.md) and [transfer tests](interoperability-map.md).
