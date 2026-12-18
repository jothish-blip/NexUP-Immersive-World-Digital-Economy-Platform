# NexUP · Spatial computing for founders

**NEXUP-RD-002 · Phase 02 · 13 December 2026**

An instructor leaves a note at the red inlet of a model pump. The following morning a student opens the right lesson, sees yesterday’s text and finds the arrow pointing at a different part. Which part of the system failed? Keep a list of possible answers as you study. Each chapter should let you rule out one explanation or identify evidence you still need.

The fictional laboratory combines an authored VR room, a phone AR view where supported, signed-in instructors and students, interactive models, a communication channel, shared edits and persistent annotations. The school controls access and releases. A remote service may store revisions. The devices still need to draw immediate feedback and verify placement. Examples are for reasoning, never reported experiments.

## How to read the course

Start with the [system views](../02-architecture/spatial-system-dependencies.md). Use levels 1–2 to explain and sketch the concept, 3–4 to reconstruct the mechanism and identify existing suppliers, 5–6 to challenge limits and the proposed divisions, and 7–8 to apply and assess. Each module starts gently and returns to the diagram as the mechanism becomes clearer. Revisit the diagram before attempting the practical task. Abbreviations and common mistakes appear in the [glossary](terminology-glossary.md).

The authoritative module files are linked below. This reading edition brings their text together. The [workbook](practical-exercises/README.md), [assessments](assessments/README.md) and [tracker](study-tracker.md) are separate so you can keep responses private. Use a Markdown viewer with Mermaid support or open the typeset PDF. No paid resources or device access are required.

## How to interpret the evidence

Source IDs lead to the [verified register](../03-datasets/source-verification-register.csv). A documented feature is an offer with conditions. An issue is an observation at a particular date. A derived explanation needs a test. A score is a judgment. None alone proves a buyer will pay. Examples and calculations with invented inputs are illustrative. All four division names describe hypotheses. Consult the [audit](../04-evidence/evidence-verification-report.md) before relying on a specific date or version.

## Contents

1. [M01 · Spatial Computing Fundamentals](modules/M01-spatial-computing-fundamentals.md)
2. [M02 · AR, VR, MR and XR Hardware](modules/M02-hardware.md)
3. [M03 · Spatial Operating Systems](modules/M03-operating-systems.md)
4. [M04 · Developer Infrastructure, APIs and SDKs](modules/M04-developer-infrastructure.md)
5. [M05 · Engines, Rendering and Simulation](modules/M05-engines-rendering-simulation.md)
6. [M06 · Cloud, Edge and Distributed Computing](modules/M06-cloud-edge-distributed-computing.md)
7. [M07 · Spatial Databases, Networking and Persistence](modules/M07-databases-networking-persistence.md)
8. [M08 · Standards and Interoperability](modules/M08-standards-interoperability.md)
9. [M09 · Developer Pain Points](modules/M09-developer-pain-points.md)
10. [M10 · Competitors and Existing Technologies](modules/M10-competitors.md)
11. [M11 · Markets and Business Models](modules/M11-markets-business-models.md)
12. [M12 · Technological Innovation and Differentiation](modules/M12-technological-differentiation.md)
13. [M13 · Engineering Feasibility and Resources](modules/M13-engineering-feasibility.md)
14. [M14 · Future of Spatial Computing](modules/M14-future-spatial-computing.md)

# The pump lab · seven system views

**Illustrative models** · See the [provider and layer map](../02-architecture/unified-spatial-computing-technology-map.md). A solid arrow means a signal, dependency or handoff. It need not mean a direct network connection. Read each branch independently. Some paths are optional. The operating system mediates sensor access and the runtime coordinates display timing.

## 01 · Follow one class session

```mermaid
flowchart TD
H[Hardware and display] --> S[Sensors] --> T[Tracking systems]
O[Operating system] --> T
O --> R[Spatial runtime]
T --> R --> L[Application logic]
K[Developer SDKs] --> L
L <--> P[Physics and simulation]
L --> G[Graphics engine] --> C[Compositor] --> H
H --> E[End-user experience] --> L
L --> N[Networking] --> I[Authentication and identity]
I --> Y[Authorized real-time synchronization]
Y --> D[Spatial database] --> B[Persistence and recovery]
Y --> N
N --> X[Optional edge compute] --> W[Cloud computing]
W --> Y
Q[Testing] --> V[Deployment] --> L
L --> M[Monitoring and observability] --> Q
```

**The immediate loop** begins when a headset observes movement. Tracking estimates a new viewpoint. The runtime makes permitted views and input available to the application. Its lesson rules may advance simulation, and the graphics engine submits images for composition. Physical displays complete the loop. Losing the network need not stop a local head turn.

**The shared loop** begins when the instructor asks to move a note. Networking carries the request. Identity establishes who is acting, and authorization decides whether that person can change that object at that revision. A service accepts or rejects the edit. The database can index nearby notes, while persistence also requires durable storage, versions, backups and a way to recover. Replicas receive accepted changes. A later reader still needs a fresh physical reference.

**The delivery loop** connects tests, deployment and observations. SDKs expose operations to developers across these layers. Operations staff compare errors against a signed release and minimize sensitive records. Cloud workers can run rooms and durable services. A nearby edge node could reduce part of the path, with a cost for idle capacity. No diagram implies a requirement to own servers.

## 02 · Standalone VR application

```mermaid
flowchart TD
D[Headset tracking] --> R[Local runtime] --> E[Engine and lesson] --> F[Two eye views] --> C[Compositor and display]
I[Accessible input] --> E
E <--> S[On-device checkpoint]
```

A student manipulates a virtual model. A signed package already contains assets. Frame delivery and a local checkpoint can work without a network. Removing the headset may suspend the session. Local storage alone cannot restore the checkpoint on a different headset. See R03 and R05.

## 03 · Multiplayer VR classroom

```mermaid
flowchart TD
A[Student intent] --> G[Membership check]
B[Teacher intent] --> G
G --> R[Room authority] --> Q[Accepted revision]
Q --> D[Replica on each client] --> L[Independent local rendering]
V[Voice channel] --> L
```

A replica is a local working copy. The room decides whose edit becomes revision 18. Voice may arrive earlier and does not grant control. A local preview can be corrected. A disconnected student needs an authorized snapshot and any later edits. See R07.

## 04 · Persistent AR equipment annotation

```mermaid
flowchart TD
S[Read authorized note] --> O[Object and site revision]
T[Track current surroundings] --> A[Resolve reference]
O --> C{Identity and position verified}
A --> C
C -->|Yes| P[Place annotation]
C -->|No| H[Hold placement and show list]
```

In a fictional maintenance viewer, reading a note and locating the intended equipment are independent checks. A changed physical model requires human verification before rebinding. Never turn an unavailable landmark into a guessed placement. See B07, C27 and C33.

## 05 · Cloud-backed laboratory

```mermaid
flowchart TD
D[Client] --> I[Authenticate and check role] --> A[Application service]
A --> B[Durable revision store]
A --> R[Room updates] --> D
C[Model store] --> N[Content cache] --> D
A --> M[Restricted operational metrics]
```

Large model files move through a cache. Small durable changes pass through a service that validates identity, rights and revision. A cache hit says nothing about current permission. On outage show pending and confirmed states separately. See T02–T04 and C40.

## 06 · Cross-platform design review

```mermaid
flowchart TD
S[Common object ID and asset revision] --> A[Headset adapter]
S --> B[Mobile AR adapter]
S --> C[Browser adapter]
A --> R[Native session and controllers]
B --> P[Provider tracking and touch]
C --> W[Browser capability check and 2D fallback]
```

Exchange a model with agreed units and test behavior separately. An adapter translates an intent such as select. It cannot manufacture a sensor or transfer a license. Verify orientation with an asymmetric object. See B17, B20, B22 and B29.

## 07 · Possible NexUP relationships · conceptual only

```mermaid
flowchart TD
T[Third-party application] -.-> E[NexEngine integration hypothesis]
W[NexWorld shared activity] -.-> E
H[NexHousing private roles] -.-> E
E -.-> N[NexNodes managed coordination hypothesis]
E -.-> X[Existing engines and runtimes]
N -.-> C[Existing hosting and storage]
T --> X
```

Dotted arrows represent optional relationships. A school could use its own identity service, existing room middleware or a direct engine integration. A private workspace could be saved project settings. No component or supplier is mandatory. This sketch is neither an implemented system nor an approved architecture.

[Architecture exercises](practical-exercises/architecture-exercises.md) · [Evidence](../03-datasets/source-verification-register.csv)


# M01 · Spatial Computing Fundamentals

## 2. Related research report

[R01 · History and current state of spatial computing](../01-research-reports/R01-history-current-state.md) · [Source verification](../03-datasets/source-verification-register.csv)

## 3. Prerequisites

Start here. The examples use an imaginary university laboratory and a small model pump. You need only paper or a text editor.

## 4. Learning objectives

- Explain a spatial interaction by naming what stays fixed and what moves.
- Separate the experience a learner sees from the infrastructure that supports it.
- Read a shipment statistic without turning a device count into an estimate of software demand.

## 5. Beginner-friendly introduction

An instructor places a digital note beside the red inlet on a tabletop model pump. Walk to the other side of the table. A reminder pinned to the screen follows you. A label registered to the inlet must move across your view to appear stationary beside the model. A note attached to the table will stay there even if the instructor picks up the pump.

All three can show the same words. What distinguishes them is the relationship the software promises to preserve. Ask **“fixed relative to what?”** before discussing headsets or servers.

## 6. Essential terminology

- **Human–computer interaction (HCI)** concerns how people communicate intentions to computers and interpret feedback.
- **Position** says where something is. **Orientation** says which way it faces. Together they describe a **pose**.
- **Registration** is the alignment of digital content with a chosen reference. **Tracking** updates estimates of where things are as time passes.
- **Immersion** describes how extensively a system surrounds the senses. **Presence** describes a person’s feeling of being there. The second cannot be read from a device specification.
- **Persistence** means some information survives the current session. Always name which information.

## 7. Foundational concepts

A desktop designer rotates a three-dimensional model with a mouse. The model has width, height and depth, yet the designer’s actual location can be irrelevant. A spatial application can use movement through space as input. Leaning around the pump reveals a hidden connector. A floating window is one possible interface. A system can also use distance, direction and reach to change what happens.

|Mode|Pump lesson|What must line up?|
|---|---|---|
|Augmented reality (AR)|A phone shows the physical model with an added arrow.|The arrow and inlet.|
|Virtual reality (VR)|The entire laboratory is computer generated.|The student’s viewpoint and the virtual scene.|
|Mixed reality (MR)|A virtual cutaway occupies a real tabletop and can disappear behind a real surface.|Virtual placement, estimated physical geometry and viewpoint.|
|Extended reality (XR)|An umbrella term covering these experiences.|Depends on the particular experience.|

The AR and MR labels overlap. Specify behavior when comparing suppliers. The term *metaverse* often implies interconnected, social or persistent worlds. A single offline spatial lesson needs no such world. Conversely a shared virtual world can be accessible on a flat screen.

## 8. Technical mechanisms

Sketchpad demonstrated interactive drawing in 1963 [A13]. Later VR systems coupled virtual viewpoints to physical motion [A14]. Marker-based and mobile AR added the problem of lining up graphics with real surroundings [A21]. These interactions coexist. A keyboard can still be the most accessible way to edit a label.

Follow one selection. A sensor observes movement. Device software estimates a pose. The application uses an input action to select the inlet. It looks up the associated note. Drawing software computes how the inlet should appear from the latest viewpoint. The display presents feedback and the student moves again. Even a local lesson must repeat the parts affected by movement.

## 9. System architecture

The **application** decides that the red inlet is part of today’s exercise. Shared **infrastructure** might authenticate a student, retain a permitted edit and distribute it to another device. Each device still draws its own view. A second class tomorrow adds recovery, and a second physical location may require a new reference.

In the diagram, the dashed branch is optional. Removing it leaves a self-contained demonstration. The arrows represent information dependencies, not a choice of software vendor.

## 10. Technology diagrams

```mermaid
flowchart TD
A[Head and room observations] --> B[Estimate viewpoint]
B --> C[Place and draw label]
D[Lesson rules and note] --> C
C --> E[Student sees and acts]
E --> A
E --> D
D -. Approved edits .-> F[Shared record]
F -. Authorized return .-> D
```

## 11. Real-world examples

**Reported deployment.** Apple described KLM’s engine-shop workflow [A17]. It illustrates a professional setting for spatial visualization. The provider’s account cannot establish a typical customer return.

**Illustrative comparison.** Audio glasses could read a reminder when class starts. A display can present text. A spatial headset or compatible phone might register the note against a physical object. Each step changes the required evidence and device capability.

## 12. Existing technologies and providers

ARCore documents surface estimation [A28]. Apple documents spatial scenes [B06]. Existing tools can supply building blocks while the lab defines the lesson. HoloLens and Glass Enterprise support histories [A15 A16] also show why maintenance and an exit route matter when selecting a platform.

## 13. Practical application workflow

1. Define observable success. A returning student identifies the intended part and reads the correct approved note.
2. Compare a printed label, desktop viewer, virtual pump and registered physical overlay.
3. For each, identify the necessary device, the information that must survive and the person allowed to change it.
4. Specify a fallback. If alignment becomes uncertain, a list of named parts can preserve reading while withholding the arrow.

## 14. Technical limitations

Commercial tracking on supported hardware is practical for bounded tasks. Long sessions can be limited by comfort [A31], cost, content quality, unreliable placement and staff support. A successful demonstration says little about how many people return. A discontinued device proves a particular support window ended. The cause of the business decision may be unknown.

## 15. Research evidence and uncertainty

IDC reported 35.3% annual shipment growth in its broad Q2 2026 grouping [A23]. Scale the reported mix to 1,000 illustrative units. About 703 would be display-less audio glasses, 143 display glasses and 154 headsets. The separate 5.1% growth figure [A22] also includes a category of glasses. It cannot be assigned to those 154 headsets.

AI can be a feature on several devices. Enterprise describes a buyer context. Neither is an additional exclusive shipment category. Activation, repeated task completion, developer adoption and payment each require their own observations.

## 16. Relationship to NexUP

NexWorld could describe a shared lesson. NexHousing could describe private access to the student’s work. A reusable service associated with NexNodes or NexEngine would need to help other developers across more than one lesson. That reuse is a hypothesis. A school may need only a printed label.

## 17. Practical exercises

**E01 · Paper exercise.** Sketch three labels for the same pump. Attach one to the screen, one to the table and one to the inlet. Predict what happens when the student walks around the table and the instructor moves the pump.

**Expected outcome** — Identify the reference that must remain stable for each interaction. [Exercise collection](practical-exercises/module-exercises.md).

## 18. Founder reasoning exercises

Extend E01. Which measured learning outcome would justify adding physical registration? State when you would prefer the printed alternative.

## 19. Knowledge assessment

Attempt the five [module assessment prompts for M01](assessments/module-assessments.md) before using the separate answer guide. Draw the flow from memory and identify one assumption.

## 20. Module summary

Specify the reference, interaction, persistence and user before selecting technology. Physical alignment, shared content and commercial demand are independent questions.

## 21. Completion criteria

Without notes, distinguish the four XR terms and explain what changes when tomorrow’s student uses another device. Retain your exercise and assessment responses for review. Record your own progress in the [study tracker](study-tracker.md).

## 22. References and further reading

- A13 · [Computer History Museum — Evans and Sutherland Computer Corporation | Selling the Computer Revolution | Computer History Museum](https://www.computerhistory.org/brochures/d-f/evans-and-sutherland-computer-corporation/)
- A14 · [Frontiers in Psychology — The Past, Present, and Future of Virtual and Augmented Reality Research: A Network and Cluster Analysis of the Literature](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2018.02086/full)
- A21 · [Frontiers in Human Neuroscience — Moving from Virtual Reality Exposure-Based Therapy to Augmented Reality Exposure-Based Therapy: A Review](https://www.frontiersin.org/journals/human-neuroscience/articles/10.3389/fnhum.2014.00112/full)
- A28 · [Google — Fundamental concepts  |  ARCore  |  Google for Developers](https://developers.google.com/ar/develop/fundamentals)
- A15 · [Google — Glass Enterprise Edition Announcement FAQ - Glass Enterprise Edition Help](https://support.google.com/glass-enterprise/customer/answer/13417888?hl=en)
- A22 · [IDC — IDC - Augmented and Virtual Reality Headsets Market Insights: Q2 2026](https://www.idc.com/promo/arvr/)
- A23 · [IDC — IDC - Smart Glasses Market Share - IDC Q2 2026](https://www.idc.com/resource-center/blog/smart-glasses-growth-cools-to-35-as-meta-doubles-down-on-distribution/)

[Glossary](terminology-glossary.md) · [Study library](README.md) · [Continue to M02](modules/M02-hardware.md)


---

# M02 · AR, VR, MR and XR Hardware

## 2. Related research report

[R02 · Hardware, tracking and application access](../01-research-reports/R02-hardware-ecosystem.md) · [Source verification](../03-datasets/source-verification-register.csv)

## 3. Prerequisites

Read [M01](modules/M01-spatial-computing-fundamentals.md) first. Recall the difference between a fixed screen reminder and a label on the inlet.

## 4. Learning objectives

- Trace movement from a sensor measurement to an updated display.
- Compare device specifications with the capabilities a developer may actually use.
- Diagnose a target-specific difference without assuming that the cloud caused it.

## 5. Beginner-friendly introduction

Two students retrieve the same lesson revision. One sees a steady note over the red inlet. The other sees it slide across the table. Imagine that the first camera sees a patterned surface and the second sees a glossy blank patch. Equal notes in storage do not imply equal visual evidence at the devices.

A second difference can appear after fifteen minutes. A device that drew the lesson smoothly at first might slow down as it warms. Time since launch belongs in a useful description of the problem.

## 6. Essential terminology

- **Three degrees of freedom (3DoF)** cover turning, looking up or down and tilting sideways. **Six degrees of freedom (6DoF)** add moving sideways, vertically and forward or backward. Leaning around the pump needs translation.
- **Inertial measurement unit (IMU)** combines motion sensors. A gyroscope measures angular velocity. An accelerometer measures specific force, which requires orientation and gravity handling to estimate movement.
- **Depth** estimates distance to visible surfaces. **Occlusion** occurs when one surface hides another.
- **CPU** means central processing unit. **GPU** means graphics processing unit. They handle different kinds of computational work.

## 7. Foundational concepts

Three questions are easily confused. Where is the student looking from? Which physical surfaces are visible? Which object is the intended pump? A pose estimate answers the first. A depth map can help with the second. Neither identifies a particular piece of equipment by itself.

A **surface** may be detected by grouping visual observations that appear to lie on a plane. A tabletop estimate is useful for placing a model. It may extend past the edge or change as the device sees more of the room [A28]. Placement should reflect that uncertainty.

## 8. Technical mechanisms

**Motion and vision.** The device can estimate fast movement using its IMU. Small biases accumulate as measurements are combined over time. Cameras observe distinctive image features across views. Matching the features helps correct motion estimates. Simultaneous localization and mapping (SLAM) estimates a device’s location while building a representation of its surroundings. If the map changes, the estimated coordinates can change too [A28].

**Depth and input.** LiDAR uses light to measure range. A phone may instead estimate depth from movement and combine available sensor data [A12]. A hand tracker can estimate joint positions, while input software can interpret a pinch as selection. Eye tracking may support indirect selection without revealing raw gaze to the lesson [B06 B32]. A controller, keyboard or list selection may be needed when a gesture is inaccessible [D29].

**Output.** Lenses direct display light toward each eye. Different views provide depth cues. Spatial audio can locate a sound near the inlet. Haptics can provide tactile feedback on a compatible controller. A lesson should also confirm success visually or through another accessible channel.

## 9. System architecture

The CPU coordinates lesson logic and submits work. The GPU draws the views. Device memory must hold active models, textures and image buffers. A battery supplies energy. Heat can lead to lower processing limits [A29]. Wireless networking can deliver a shared edit while local tracking keeps updating. A faster connection alone cannot restore lost visual detail or increase available device memory.

Compare the paths below. Video passthrough puts the view of the room through a camera and display. Transparent glasses let the real scene reach the eye optically. In the latter, hiding real light behind a virtual object may require additional optical controls [R02].

## 10. Technology diagrams

```mermaid
flowchart TD
A[Room light] --> B[Passthrough cameras]
B --> C[Combine captured and rendered views]
D[Tracking and graphics] --> C
C --> E[Headset display and lenses]
A --> F[Transparent optical path]
D --> G[Projected overlay]
G --> F
F --> H[Combined view at eye]
E --> I[Reconstructed view at eye]
```

## 11. Real-world examples

A phone may support AR depth without dedicated LiDAR. A headset connected to a PC can have different input or feedback features from the same headset connected to its original console [A07]. A lightweight pair of glasses may still require a separate computing unit [A06]. An AI assistant answering spoken questions may need no registered display.

## 12. Existing technologies and providers

|Device or class|Documented capability|What remains to check|
|---|---|---|
|Vision Pro M5 [T01 A02]|Cameras and LiDAR|Enterprise entitlement and license for main-camera access.|
|Quest 3 and 3S [A03]|Passthrough camera API on supported versions|Permission and runtime version on the school fleet.|
|Galaxy XR [A05]|Depth and eye and hand sensing|Which streams the app can request.|
|PS VR2 [A07]|Eye tracking on PS5 unavailable through the documented PC route|Alternative controls and tactile feedback by host.|
|XREAL AURA [A06]|Transparent display with separate compute|Cable, battery and permitted app workflow.|
|Display eyewear [A04]|Glanceable navigation features|Whether an external app can place arbitrary labels.|

## 13. Practical application workflow

1. Record headset or phone, host, OS, runtime, input mode and app build.
2. Identify each requirement. Reading a note and registering an arrow impose different constraints.
3. Separate installed sensor, exposed interface, granted permission and sustained result.
4. Predict behavior when tracking falls below acceptable quality or the network disconnects. A locally cached permitted lesson can continue only within its access rules.
5. Reserve physical alignment, heat and comfort claims for authorized target testing.

## 14. Technical limitations

Software can reduce visible model detail, request a simpler interaction or report degraded tracking. It cannot add an absent sensor, enlarge a lens, guarantee reliable depth on every surface or override a denied capability. Device makers control thermal policy and access to many measurement streams. An operator may additionally restrict them.

## 15. Research evidence and uncertainty

The [hardware comparison](../03-datasets/hardware-comparison.csv) records published capabilities and caveats. A01 was corroborated using T01 from the same manufacturer. The source family does not supply independent benchmarks. The two-student scenario is hypothetical. No device testing took place.

## 16. Relationship to NexUP

A proposed NexEngine adapter might surface capability differences. A NexNodes record could associate a sanitized failure with its exact device and runtime. Neither can restore an unavailable sensor. Whether this saves effort beyond existing device tools depends on how often these distinctions change the remedy.

## 17. Practical exercises

**E02 · Paper exercise.** Compare an AR phone with depth from motion and a headset with a depth sensor but no raw camera permission. For each, classify reading a note, estimating a table and inspecting camera pixels as possible, conditional or unavailable. List assumptions.

**Expected outcome** — Distinguish a hardware feature from an application capability. [Exercise collection](practical-exercises/module-exercises.md).

## 18. Founder reasoning exercises

Extend E02. Which support promise could a software supplier honestly make across both configurations? What evidence would require help from a manufacturer?

## 19. Knowledge assessment

Attempt the five [module assessment prompts for M02](assessments/module-assessments.md) before using the separate answer guide. Draw the flow from memory and identify one assumption.

## 20. Module summary

Separate sensing, estimation, interpretation and permission. Check the complete host configuration over time before attributing inconsistent behavior to a common service.

## 21. Completion criteria

Explain why orientation alone cannot support leaning and identify one software fallback and one physical constraint. Retain your exercise and assessment responses for review. Record your own progress in the [study tracker](study-tracker.md).

## 22. References and further reading

- A28 · [Google — Fundamental concepts  |  ARCore  |  Google for Developers](https://developers.google.com/ar/develop/fundamentals)
- A12 · [Google — Depth adds realism  |  ARCore  |  Google for Developers](https://developers.google.com/ar/develop/depth)
- T01 · [Apple — Apple Vision Pro - Technical Specifications](https://www.apple.com/apple-vision-pro/specs/)
- A02 · [Apple — Accessing the main camera | Apple Developer Documentation](https://developer.apple.com/documentation/visionos/accessing-the-main-camera?changes=la___4____8%2Cla___4____8)
- A03 · [Meta — Passthrough Camera API Overview | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/unity/unity-pca-overview/)
- A07 · [Sony Interactive Entertainment — Differences between PS VR2 on PC and on PS5 console](https://www.playstation.com/en-us/support/hardware/ps-vr2-console-pc-difference/)
- A29 · [Meta — CPU and GPU levels | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/unreal/os-cpu-gpu-levels/)

[Glossary](terminology-glossary.md) · [Study library](README.md) · [Continue to M03](modules/M03-operating-systems.md)


---

# M03 · Spatial Operating Systems

## 2. Related research report

[R03 · Spatial operating systems and architectures](../01-research-reports/R03-operating-systems-architecture.md) · [Source verification](../03-datasets/source-verification-register.csv)

## 3. Prerequisites

Read [M02](modules/M02-hardware.md) first. Recall that a sensor measurement and a usable tracking estimate are different things.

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

B17 supports the visibility distinction. B10 documents ownership behavior in an existing room service. Neither establishes that a particular school deployment has reliable recovery. The [platform comparison](../03-datasets/platform-comparison.csv) lists verification questions. No interoperation trial is implied.

## 16. Relationship to NexUP

NexEngine could study how adapters report observable session changes. A shared service could retain authorized revisions. An independent OS would additionally require drivers, process isolation, updates, compositor support and device integration. Even such an OS would need cooperation to use restricted hardware. The lab case alone gives no reason to accept those obligations.

## 17. Practical exercises

**E03 · Paper exercise.** Create a four-row return-to-class table. In each row change just one condition from a fully working lesson. Remove input focus, tracking, edit authority or the current revision. Describe what the student may still see and do.

**Expected outcome** — Reason separately about session, placement and shared authority. [Exercise collection](practical-exercises/module-exercises.md).

## 18. Founder reasoning exercises

Extend E03. What specific missing observation would prevent an adapter from resolving the interruption? Explain whether a backend change could reveal it.

## 19. Knowledge assessment

Attempt the five [module assessment prompts for M03](assessments/module-assessments.md) before using the separate answer guide. Draw the flow from memory and identify one assumption.

## 20. Module summary

A visible scene, an interactive session, a valid physical pose and a permitted edit can each change independently. Restoration must check each dependency.

## 21. Completion criteria

Trace launch through the first selection and justify a response to revoked permission even when the room remains visible. Retain your exercise and assessment responses for review. Record your own progress in the [study tracker](study-tracker.md).

## 22. References and further reading

- B17 · [Khronos — OpenXR-Docs/specification/sources/chapters/session.adoc at main · KhronosGroup/OpenXR-Docs · GitHub](https://github.com/KhronosGroup/OpenXR-Docs/blob/main/specification/sources/chapters/session.adoc)
- B04 · [Google — Foundations | XR Headsets & wired XR Glasses | Android Developers](https://developer.android.com/design/ui/xr/guides/foundations?hl=en)
- B06 · [Apple — Creating your first visionOS app | Apple Developer Documentation](https://developer.apple.com/documentation/visionOS/creating-your-first-visionos-app)
- B33 · [Google — Build with supported OpenXR extensions](https://developer.android.com/develop/xr/openxr/extensions)
- B18 · [Meta — OpenXR Mobile SDK | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/native/android/mobile-intro/)
- B02 · [Monado — Monado - Getting Started](https://monado.freedesktop.org/getting-started.html)
- B05 · [Apple — Building spatial experiences for business apps with enterprise APIs for visionOS | Apple Developer Documentation](https://developer.apple.com/documentation/visionos/building-spatial-experiences-for-business-apps-with-enterprise-apis?changes=latest_major)

[Glossary](terminology-glossary.md) · [Study library](README.md) · [Continue to M04](modules/M04-developer-infrastructure.md)


---

# M04 · Developer Infrastructure, APIs and SDKs

## 2. Related research report

[R04 · Developer infrastructure, APIs and SDKs](../01-research-reports/R04-developer-infrastructure.md) · [Source verification](../03-datasets/source-verification-register.csv)

## 3. Prerequisites

Read [M03](modules/M03-operating-systems.md) first. Recall the distinction between permission to use a sensor and permission to edit a lesson.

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

**Expected outcome** — Trace a cross-provider failure and distinguish an accepted edit from an ambiguous outcome. [Exercise collection](practical-exercises/module-exercises.md).

## 18. Founder reasoning exercises

Extend E04. Using the school’s point of view, name a supplier you could replace without losing lesson content. What evidence would you need to prove that physical registration and access rights also survived?

## 19. Knowledge assessment

Attempt the five [module assessment prompts for M04](assessments/module-assessments.md) before using the separate answer guide. Draw the flow from memory and identify one assumption.

## 20. Module summary

Start with the user’s required outcome. Assign identity, delivery, authority, placement, monitoring and recovery deliberately. The developer remains responsible for the complete user experience across suppliers.

## 21. Completion criteria

Explain the five workflows, trace a published edit including a partial failure, and name a recurring obligation that a third-party API leaves with the developer. Retain your exercise and assessment responses for review. Record your own progress in the [study tracker](study-tracker.md).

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

[Glossary](terminology-glossary.md) · [Study library](README.md) · [Continue to M05](modules/M05-engines-rendering-simulation.md)


---

# M05 · Engines, Rendering and Simulation

## 2. Related research report

[R05 · Spatial engines, rendering and simulation](../01-research-reports/R05-engines-rendering-simulation.md) · [Source verification](../03-datasets/source-verification-register.csv)

## 3. Prerequisites

Read [M04](modules/M04-developer-infrastructure.md) first. Recall how a signed build gets a model and an input action on a target device.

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

**Expected outcome** — Separate a mistaken scene relationship from an overloaded drawing stage and calculate the deadline for a fresh view pair. [Exercise collection](practical-exercises/module-exercises.md).

## 18. Founder reasoning exercises

Extend E05. Which part of the lesson requires engineering accuracy? What would persuade you that a tool outside the existing engine would improve that specific outcome?

## 19. Knowledge assessment

Attempt the five [module assessment prompts for M05](assessments/module-assessments.md) before using the separate answer guide. Draw the flow from memory and identify one assumption.

## 20. Module summary

Trace object hierarchy, simulation, view creation, GPU work and presentation separately. Visual quality, physical validity and accepted shared state answer different questions.

## 21. Completion criteria

Draw the two independent branches of the pump and explain a timing calculation, a placement error and a simulation limitation without confusing their causes. Retain your exercise and assessment responses for review. Record your own progress in the [study tracker](study-tracker.md).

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

[Glossary](terminology-glossary.md) · [Study library](README.md) · [Continue to M06](modules/M06-cloud-edge-distributed-computing.md)


---

# M06 · Cloud, Edge and Distributed Computing

[Previous module](modules/M05-engines-rendering-simulation.md) · [Study library](README.md) · [Next module](modules/M07-databases-networking-persistence.md)

## 2. Related research report

[R06 · Cloud, Edge and Distributed Computing](../01-research-reports/R06-cloud-edge-distributed-computing.md)

## 3. Prerequisites

Revisit the local frame interval in M05 and the difference between an application and its backend in M04. You will need multiplication, division and a distinction between bits and bytes.

## 4. Learning objectives

Place a workload by its deadline and data needs. Compare web and spatial infrastructure. Explain what a rented host includes, calculate the cost of idle capacity and identify what a restoration test should show.

## 5. Beginner-friendly introduction

A student turns toward the pump. A classmate edits an annotation. The instructor publishes a new model for next week. Which actions can wait? Updating the view must feel immediate. The edit needs a trustworthy shared decision. The new model could arrive overnight. The word “cloud” hides these differences.

Imagine disconnecting the lab’s network. A headset with a local model can still show it if the usage policy allows offline use. It cannot promise that an unseen classmate has accepted a change. This distinction helps identify what belongs on each side of the connection.

## 6. Essential terminology

- A **server** is a program that provides a service, or the machine hosting it. A **client** requests that service.
- A **virtual machine** provides a computer-like environment with its own operating system. A **container** packages a program and dependencies while using the host kernel.
- A **region** groups computing resources in an area. An **edge** site is closer to particular users or network routes. Distance on a map is only one factor.
- **Bandwidth** describes carrying capacity. **Latency** is delay. **Jitter** measures variation in timing.
- A **cache** holds a reusable copy. **Egress** means outbound traffic. **Utilization** describes how much provisioned capacity does useful work.

## 7. Foundational concepts

### Web foundations and spatial additions

|Job|Common web application|Additional lab question|
|---|---|---|
|Sign in|Authenticate and authorize|Who may reopen a private room after a device switch?|
|Deliver content|Cache versioned assets|Can large models arrive before class and fit in memory?|
|Change a document|Validate and persist the edit|Which landmark, coordinate frame and scene revision did the author see?|
|Present live changes|Push updates to connected clients|Can old movements expire without losing confirmed edits?|
|Observe performance|Track errors and delay|Are missed frames local or did the shared service stall?|

Distributed systems split work across computers. The connection can fail while both machines keep running. Each participant therefore needs a rule for what it can still decide. A solo VR lesson may omit external hosting entirely. A shared class needs an agreement mechanism even if the instructor’s machine hosts it.

## 8. Technical mechanisms

In **infrastructure as a service**, a developer rents resources and manages much of the software stack. **Platform as a service** provides a managed environment for deploying logic. **Serverless** execution delegates provisioning and often meters calls or execution time. Underlying servers remain, with limits such as request durations [C21]. A short invitation check and a continuously running simulation have different lifetimes.

A load balancer directs requests to available instances. An orchestrator starts and replaces workloads. For a live room, keep track of which process can accept edits. Sending two simultaneous edits to unrelated empty replacements would break the lesson’s history. If that process fails, a replacement needs state and exclusive write authority. M07 examines how to recover it.

**High availability** asks how often users can complete the job. **Fault tolerance** asks which failures the system can endure while continuing correctly. Replicating an accidental deletion to several servers demonstrates why distributed storage also needs independent recovery copies and tested restoration [C22].

## 9. System architecture

**Illustrative design.** Keep tracking, immediate input cues and normal drawing local. Retrieve model files through a content delivery network (CDN). A regional room validates edits and publishes accepted changes to authorized participants. Each update sent to several recipients creates several deliveries, called fan-out. A heavily attended single classroom may remain a bottleneck even if there are many idle servers.

Protect the room with short-lived access, encrypted transport, scoped storage permissions and limits on request rates. Monitor session joins, frame misses, rejected edits and recovery time by release. Use aggregated measurements where possible. Motion capture can reveal identity [A30].

## 10. Technology diagrams

```mermaid
flowchart TD
H[Headset] --> L[Local input and drawing]
H --> C[Cached lesson]
C --> O[Origin on cache miss]
H --> R[Authorized regional room]
R --> S[Durable revisions]
R --> B[Classmate]
H -. Optional pose stream .-> G[Nearby GPU]
G --> V[Encoded personal frames]
V --> H
```

## 11. Real-world examples

CloudFront documents origin and cache delivery [C40]. PlayFab describes standby servers [C15]. Imagine provisioned rooms taking 45 seconds to become ready while two new classes start every second. Ninety starts could arrive in that interval. A 90-room buffer covers that simple steady-rate example before variability, failures and existing free capacity. It is a teaching assumption.

## 12. Existing technologies and providers

AWS GameLift estimates separate compute and data transfer [C12]. Google documents game-server orchestration with Agones on Kubernetes [C14]. Wavelength zones depend on region and carrier [C13]. NVIDIA CloudXR provides a streaming path [C08]. A rented GPU, an encoder and a qualified network each perform different work.

## 13. Practical application workflow

1. Decide which actions need immediate feedback and which need remote confirmation.
2. Estimate peak groups and measure the path for the least well-connected classmate.
3. Compare local rendering with sending each user a compressed personal view. A CDN can reuse a model file. It cannot predict the exact future viewpoint.
4. Calculate billed capacity, transfer and support separately. Track cost per successful lesson alongside availability.
5. Trace an outage on paper. Identify the last accepted change, the observable degraded mode and the evidence needed before resuming.

## 14. Technical limitations

**Worked hypothetical.** A 40 Mbps average stream for one hour transfers 40 × 3,600 ÷ 8,000 = 18 decimal GB, excluding overhead. At an assumed $2 per host-hour, a single-seat GPU available for eight hours costs $16 even if used for two. That is $8 per delivered hour before traffic, storage and operations. At four delivered hours it falls to $4. Local rendering could have different visual quality and energy costs.

Round-trip network delay excludes rendering, encoding, decoding and display work. Bringing a server closer cannot fix a congested headset link. Averages can conceal frequent pauses. Report the 95th percentile of the complete observed path, and count failed sessions separately.

## 15. Research evidence and uncertainty

**Verified guidance.** CloudXR 6 recommends 200 Mbps available downstream and 20–30 ms from pose to frame receipt [C08]. Those numbers describe a specific vendor envelope. They do not predict average billed traffic or the time until pixels are seen. The lab has no measured network traces or capacity contract.

## 16. Relationship to NexUP

**Research hypothesis.** NexNodes could coordinate placement and recovery using rented hosts. Owning physical facilities would add financing, geographic utilization and operational responsibilities. Whether a managed layer does enough beyond existing services to justify a separate fee remains unknown.

## 17. Practical exercises

Complete **E06** in [module exercises](practical-exercises/module-exercises.md) on paper. Separate idle capacity from actual traffic and state one limitation of the comparison.

## 18. Founder reasoning exercises

Would a cheaper remote lesson still serve a school with an unreliable link? Name the failure that would change your view.

## 19. Knowledge assessment

Use the five prompts under **M06** in [module assessments](assessments/module-assessments.md). Explain your assumptions before consulting any solution.

## 20. Module summary

Choose placement by deadline, authority and recovery requirement. Compare cost per delivered outcome at realistic occupancy. A classroom can share its edits without streaming every view.

## 21. Completion criteria

Explain one offline fallback, one room recovery dependency and the difference between billed and delivered hours. Complete E06, attempt the five questions and record any gaps.

## 22. References and further reading

[Source verification register](../03-datasets/source-verification-register.csv) · Citations refer to the 13 December 2026 research snapshot. Check status and scope before generalizing.

- A30 · [Nair et al. — Unique Identification of 50,000+ Virtual Reality Users from Head & Hand Motion Data](https://www.usenix.org/conference/usenixsecurity23/presentation/nair-identification)
- C08 · [NVIDIA — Network Setup — NVIDIA CloudXR SDK](https://docs.nvidia.com/cloudxr-sdk/release/6/requirement/network_setup.html)
- C12 · [AWS — Generate Amazon GameLift Servers pricing estimates - Amazon GameLift Servers](https://docs.aws.amazon.com/gameliftservers/latest/developerguide/gamelift-calculator.html)
- C13 · [AWS — Available Wavelength Zones - AWS Wavelength](https://docs.aws.amazon.com/wavelength/latest/developerguide/available-wavelength-zones.html)
- C14 · [Google — Isolate the Agones controller in your GKE cluster  |  Google Kubernetes Engine (GKE)  |  Google Cloud Documentation](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/isolate-agones-controller-gke)
- C15 · [Microsoft — Scaling Standby - PlayFab | Microsoft Learn](https://learn.microsoft.com/en-us/xbox/playfab/multiplayer/servers/scaling-standby)
- C21 · [AWS — Configuring Lambda Web Functions - AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-configuration.html)
- C22 · [AWS — REL13-BP02 Use defined recovery strategies to meet the recovery objectives - AWS Well-Architected Framework (2023-04-10)](https://docs.aws.amazon.com/wellarchitected/2023-04-10/framework/rel_planning_for_recovery_disaster_recovery.html)
- C40 · [AWS — How CloudFront delivers content - Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/HowCloudFrontWorks.html)

[Previous module](modules/M05-engines-rendering-simulation.md) · [Study library](README.md) · [Next module](modules/M07-databases-networking-persistence.md)


---

# M07 · Spatial Databases, Networking and Persistence

[Previous module](modules/M06-cloud-edge-distributed-computing.md) · [Study library](README.md) · [Next module](modules/M08-standards-interoperability.md)

## 2. Related research report

[R07 · Spatial Databases, Networking and Persistence](../01-research-reports/R07-databases-networking-persistence.md)

## 3. Prerequisites

Recall the coordinate frame and anchor from M03, the lab’s separate model and lesson record from M04, and regional hosting from M06.

## 4. Learning objectives

Explain seven distinct responsibilities behind a shared return. Read a simple transform, identify conflicting updates and distinguish missing data, denied access and uncertain physical placement. Give an observable outcome for each failure.

## 5. Beginner-friendly introduction

On Monday the instructor opens note 17. The text is correct. Its arrow points at an empty patch of bench. Someone moved the model over the weekend. The room anchor might be accurate. Whether the software failed depends on what the instructor intended the note to follow.

If the note means “put equipment here,” a bench attachment may be correct. If it means “inspect this inlet,” it should follow the identified model or ask for review. The designer must settle that distinction before choosing a database.

## 6. Essential terminology

- **State** is the information needed to describe an object or session now. A **revision** names a particular accepted version.
- A **pose** combines position and orientation. A **transform** converts coordinates between frames. A **spatial anchor** supplies a reference used in placement.
- **Mapping** builds a representation of surroundings. **Localization** estimates the device’s position and orientation in a frame. **Relocalization** finds that relationship again after interruption.
- **Authority** decides which changes count. **Replication** gives other participants copies. **Consistency** describes what versions readers may observe.
- **Authentication** establishes identity. **Authorization** evaluates the allowed operation. Control of a simulated object need not confer ownership or permanent edit rights.

## 7. Foundational concepts

|Question|Illustrative mechanism|How success could mislead|
|---|---|---|
|What was saved?|Store note ID, text and model version|The model asset opens without the note|
|Where was it placed?|Keep parent ID, reference provider, anchor ID, units, orientation and relative offset|A valid offset can refer to a retired map|
|Which lesson returns?|Read a snapshot plus later accepted events [C37]|An offline edit was never accepted|
|Where is the model today?|Resolve the anchor and independently check the intended landmark [C44]|A room can match after the model moves|
|What do peers see?|Publish accepted changes and reconcile late joiners [T03]|A subscriber could lag one revision|
|What if edits collide?|Compare the expected revision inside a transaction [T02]|A perfectly ordered write can still violate a lesson rule|
|Who may act?|Check current tenant, group and role on the trusted service [C25]|An old session may outlive the instructor’s grant|

A purely virtual classroom can use an authored origin. Its users may still need common object revisions and permissions, even though no participant needs to rediscover a physical bench.

## 8. Technical mechanisms

### Storage by question

A relational database joins tables such as lessons, objects and memberships by identifiers. A graph represents nodes joined by relationships. It can express a chain from school to class to user to grant. Ordinary relational tables can also represent that chain. A spatial database adds geometry and operations such as distance. Geospatial work additionally needs a defined relation to Earth. Campus latitude and longitude in degrees cannot be subtracted from a room’s position in metres.

A spatial index narrows a query to candidates. PostGIS ST_3DDWithin can use a bounding-box comparison and then check actual 3D distance [C24]. Restrict the query to an authorized site and compatible frames before interpreting distance. Two buildings may each define their own local origin as zero. A query can be mathematically correct and operationally meaningless.

### Worked transform

Assume the anchor origin is 2 m to the right of the device origin. The arrow is 0.3 m along the anchor’s positive horizontal axis. If axes agree, its device position is 2.3 m right. Turn the anchor frame 180 degrees about its vertical axis while keeping its origin fixed. Its positive direction now points left. The same stored offset yields 1.7 m right. Apply the anchor rotation to the local offset before adding translation.

For a child attached to a pump, transform from inlet to model, then model to reference, then reference to the viewer. Each headset independently supplies the last relationship. If the reference is uncertain, agreement between database replicas cannot restore it [C27].

## 9. System architecture

Consider a client-server lesson. Clients propose changes and draw immediate previews. A trusted service checks membership, permission, map generation and expected revision. It records an accepted edit with an operation identifier before acknowledging it. When the client retries after losing the acknowledgment, the service recognizes the operation and reports its recorded disposition subject to current access.

An event-driven design lets a committed change trigger a notification. A late joiner can load a snapshot and subsequent changes, detecting gaps by revision. Interest management limits frequent updates to relevant nearby objects [C32]. A distance filter is no substitute for an access check. A private note across the table must remain private.

Motion samples can expire. Buffering a few samples can smooth jitter at the cost of delay. For a durable note, dropping an unacknowledged update is a different failure. WebRTC data channels allow different delivery policies [C28]. The application still decides the meaning of success.

## 10. Technology diagrams

```mermaid
flowchart TD
U[Identity and current grants] --> A{Authorized}
A -->|No| X[Withhold protected data]
A -->|Yes| S[Accepted note revision]
S --> K[Resolve reference]
K --> P{Intended model confirmed}
P -->|Yes| D[Display verified arrow]
P -->|Uncertain| L[Authorized text only]
S --> R[Replicate permitted changes]
R --> B[Other participants]
```

## 11. Real-world examples

Cloud Anchors supports shared physical references on supported mobile clients [B07 C44]. Expiry or insufficient matching evidence can prevent a later return. Google documents that separately anchored objects can move relative to one another as tracking evolves [C27]. A hosted reference and an application record therefore have different lifetimes.

## 12. Existing technologies and providers

Firestore transactions can retry when concurrent changes occur and fail offline [T02]. Listeners deliver snapshots and updates [T03]. Spanner describes externally consistent transaction ordering [C34]. Conflict-free replicated data types offer defined merge rules [C42]. A shared set of labels might allow independent additions. An exclusive assessment turn requires stronger rules. Choosing a merge method requires specifying what must never happen.

## 13. Practical application workflow

### Seven disruptions in the fictional lab

|Event|What to do in this illustrative policy|Evidence of a correct outcome|
|---|---|---|
|A student disconnects during a save|Mark the change pending and reconnect with the same operation ID|One accepted revision or an explicit rejection|
|The class returns tomorrow|Reauthorize, restore the latest accepted scene and verify the model|Record, reference and chosen attachment agree|
|Two users move one arrow from revision 7|Accept one change as 8, require the other to reload and reconcile|The losing edit is visible as a conflict|
|Tracking is lost|Hide the spatial cue and retain permitted text|No unverified point appears certain|
|A student changes device|Obtain a fresh session, check supported providers and establish a new device frame|Correct role and independent landmark alignment|
|The anchor provider is unavailable|Keep the logical object, expose unresolved status and defer reattachment|No silent substitution of the coordinate origin|
|The room server fails|Recover durable changes, grant a newer generation to a replacement, reject writes from the old owner|Only the current owner commits changes|

A client that made an edit while offline might have lost permission meanwhile. Recheck the grant before accepting it. Removing access to a service cannot guarantee erasure of previously exported copies.

## 14. Technical limitations

A location can be wrong despite a successful provider response. Test angle, translation and whether the intended physical object was identified. Include unresolved returns in the denominator. During a network partition, permitting both isolated groups to commit an exclusive turn risks conflicting owners. Blocking that change temporarily may be the correct educational trade-off.

## 15. Research evidence and uncertainty

**Evidence boundary.** P01 describes a resolved June 2026 service incident [D01]. Azure Spatial Anchors retired in November 2024 [C33]. Each shows a distinct type of dependency. Neither establishes how often today’s lab would fail, what recovery would cost or whether a new supplier is needed. The policies above are technical inferences, without deployment results.

## 16. Relationship to NexUP

NexNodes could be examined against recovery and distribution. NexWorld raises questions about simultaneous interaction. NexHousing raises questions about long-lived access and private organization spaces. These are research hypotheses. A school might meet all three needs with an existing provider and modest application rules.

## 17. Practical exercises

Complete **E07** in [module exercises](practical-exercises/module-exercises.md) on paper. Separate confirmed state from pending changes, physical verification and permission.

## 18. Founder reasoning exercises

Compare a private workspace with a shared lesson. Which changes may merge, and which require an exclusive decision?

## 19. Knowledge assessment

Use the five prompts under **M07** in [module assessments](assessments/module-assessments.md). Explain your assumptions before consulting any solution.

## 20. Module summary

Name the object, the approved revision, the physical reference and the current user rights independently. Never infer the last three from a successful file read.

## 21. Completion criteria

Trace both possible commit orders in E07, explain the transform example without notes, attempt the questions and identify a failure that a database cannot repair.

## 22. References and further reading

[Source verification register](../03-datasets/source-verification-register.csv) · Citations refer to the 13 December 2026 research snapshot. Check status and scope before generalizing.

- B07 · [Google — Cloud Anchors developer guide for iOS | ARCore | Google for Developers](https://developers.google.com/ar/develop/ios/cloud-anchors/developer-guide?hl=en)
- C24 · [PostGIS — ST_3DDWithin](https://www.postgis.net/docs/manual-3.3/ST_3DDWithin.html)
- C25 · [PostgreSQL Global Development Group — PostgreSQL: Documentation: 19: 5.10. Row Security Policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)
- C27 · [Google — Working with Anchors  |  ARCore  |  Google for Developers](https://developers.google.com/ar/develop/anchors)
- C28 · [IETF — RFC 8831: WebRTC Data Channels](https://www.rfc-editor.org/rfc/rfc8831.html)
- C32 · [Exit Games — Photon Fusion 2 | Area of Interest - Sync What Players Need](https://doc.photonengine.com/fusion/v2/video-tutorials/area-of-interest)
- C33 · [Microsoft — Azure Spatial Anchors - Microsoft Lifecycle | Microsoft Learn](https://learn.microsoft.com/en-us/lifecycle/products/azure-spatial-anchors)
- C34 · [Google — TrueTime and external consistency  |  Spanner  |  Google Cloud Documentation](https://docs.cloud.google.com/spanner/docs/true-time-external-consistency?hl=en)
- C37 · [Microsoft — Event Sourcing Pattern - Azure Architecture Center | Microsoft Learn](https://learn.microsoft.com/azure/architecture/patterns/event-sourcing?WT.mc_id=DT-MVP-10953)
- C42 · [CRDT.tech — CRDT Glossary • Conflict-free Replicated Data Types](https://crdt.tech/glossary)
- C44 · [Google — Cloud Anchors allow different users to share AR experiences  |  ARCore  |  Google for Developers](https://developers.google.com/ar/develop/cloud-anchors)
- D01 · [JamJarCreative — Cloud Anchor resolve broken since ~June 18 2026: GetAnchor returns HTTP 400, ResolveAnchorAndLocalize never reaches terminal state (CloudAnchorState stuck at None) · Issue #256 · google-ar/arcore-unity-extensions · GitHub](https://github.com/google-ar/arcore-unity-extensions/issues/256)
- T02 · [Google — Transactions and batched writes](https://firebase.google.com/docs/firestore/manage-data/transactions)
- T03 · [Google — Get realtime updates with Cloud Firestore](https://firebase.google.com/docs/firestore/query-data/listen)

[Previous module](modules/M06-cloud-edge-distributed-computing.md) · [Study library](README.md) · [Next module](modules/M08-standards-interoperability.md)


---

# M08 · Standards and Interoperability

[Previous module](modules/M07-databases-networking-persistence.md) · [Study library](README.md) · [Next module](modules/M09-developer-pain-points.md)

## 2. Related research report

[R08 · Standards and Interoperability](../01-research-reports/R08-standards-interoperability.md)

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

Complete **E08** in [module exercises](practical-exercises/module-exercises.md) on paper. Separate what the evidence actually confirms from what a shared standard makes plausible.

## 18. Founder reasoning exercises

Which result would justify saying the lesson is portable for a remote observer but unsuitable for an on-site instructor?

## 19. Knowledge assessment

Use the five prompts under **M08** in [module assessments](assessments/module-assessments.md). Explain your assumptions before consulting any solution.

## 20. Module summary

State precisely what transferred, why it was permitted, which capabilities were tested and what failed. A cross-platform claim should survive a change of device, user or provider only within its declared scope.

## 21. Completion criteria

Complete E08, justify each matrix cell, explain one technical and one contractual barrier, and attempt the assessment.

## 22. References and further reading

[Source verification register](../03-datasets/source-verification-register.csv) · Citations refer to the 13 December 2026 research snapshot. Check status and scope before generalizing.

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

[Previous module](modules/M07-databases-networking-persistence.md) · [Study library](README.md) · [Next module](modules/M09-developer-pain-points.md)


---

# M09 · Developer Pain Points

[Previous module](modules/M08-standards-interoperability.md) · [Study library](README.md) · [Next module](modules/M10-competitors.md)

## 2. Related research report

[R09 · Developer Pain Points](../01-research-reports/R09-developer-pain-points.md)

## 3. Prerequisites

Review the release workflow in M04, placement dependencies in M07 and compatibility claims in M08. Keep the [revised 15-record problem register](../03-datasets/developer-problem-register.csv) open alongside this lesson.

## 4. Learning objectives

Read a complaint as a limited observation. Distinguish a technical symptom from its cause, establish lifecycle status, compare the best remedy and describe what evidence would support a reusable service. Preserve uncertainty even when the issue sounds expensive.

## 5. Beginner-friendly introduction

Three instructors say their labels disappeared on Monday. Were there three outages? Perhaps all classes depended on the same service during one interruption. Perhaps one instructor lost permission, another used the wrong group and the third moved the pump. The same sentence could describe one cause or several. A count of messages answers only how many reports were received.

The founder’s first useful question is “What task failed, for whom, on which installation, and what happened next?” A missing label on an exam day and a small delay in a configuration panel differ in consequence even if both appear in the same tracker.

## 6. Essential terminology

- A **symptom** is what someone observed. A **defect** is a particular failure of expected software behavior.
- An **incident** is an event or interruption. **Recurrence** needs evidence of repeated burden beyond duplicated accounts.
- An **architectural limitation** follows from how a system works, such as needing new evidence to locate an object in a changed room.
- **Fragmentation** means equivalent tasks require different integrations across systems. **Residual effort** is the burden remaining after a reasonable remedy.
- A **commercial hypothesis** identifies a possible payer for a specific improvement. Actual demand needs evidence of purchase behavior at relevant terms.

## 7. Foundational concepts

A ticket can be closed after a fix, a configuration explanation, a duplicate report or an administrative decision. An open ticket can contain a useful workaround. Preserve both the status and the reasons for assigning it.

The research uses six lifecycle categories. Active describes an open report or ongoing documented requirement. Recurring describes repeated workflow difficulty. Partially resolved means improvement with limitations. Resolved names a specific outcome. Historical denotes a past event or case. Unverified keeps the unresolved inference visible. Commercial importance is a separate judgment.

## 8. Technical mechanisms

### Trace the fictional lab before interpreting a complaint

Start with the exact version of the device OS, engine, provider SDK and deployed package. Compare a known working combination. The editor may supply simulated input while the headset depends on permissions and a different runtime. A successful network connection may still deliver a stale scene. A fast database reply can accompany a lost spatial reference.

A short diagnostic record might contain the phase reached, build IDs, coarse time, result category and whether access was available. Avoid raw names, room images, credentials and trajectories when a coarser signal answers the question. Collection itself can carry risk [A30 D35]. A missing explanation in documentation might be addressed through a better example or support response at much lower cost than another permanent service.

## 9. System architecture

Separate the event timeline from the release timeline. Establish whether the affected version is still used, whether the fix applies to it and whether the same failure appears after the fix. Only then consider engineering repetition across independent teams. A classroom losing connection during a shared outage may need better degraded behavior, yet the broadest solution could be a local message and retry procedure.

## 10. Technology diagrams

```mermaid
flowchart TD
S[Reported symptom] --> V[Check version and timeline]
V --> D{Known remedy}
D -->|Yes| R[Assess remaining labor]
D -->|Unclear| U[Identify missing evidence]
R --> T{Repeated on independent cases}
T -->|Unknown| U
T -->|Supported| B[Check cost and budget owner]
B --> Q[Demand still needs separate proof]
```

## 11. Real-world examples

### Fifteen records, fifteen bounded conclusions

The following cases use the corrected snapshot. Each row explains why it belongs in the register and what the evidence leaves open.

|ID and source|Lifecycle|Observation and interpretation|
|---|---|---|
|P01 D01|Resolved|Cloud Anchor lookups timed out after a partial service deployment. The June correction is covered below. A shared interruption cannot establish a continuing defect.|
|P02 D02|Unverified|A group worked within one app but failed across deployed packages. A reply flagged inconsistent identifiers. The thread cannot establish the root cause.|
|P03 D03|Partially resolved|A shared-anchor load returned a generic error. Reset reportedly helped some users while intermittent failures remained. There is no universal remedy here.|
|P04 D04|Partially resolved|A mobile developer reported less shifting after adopting anchors. Accurate use of an existing feature may reduce a complaint. Remaining error was unmeasured.|
|P05 D05|Unverified|One Quest 2 developer reported about 15 frames per second. A scene-specific report cannot isolate the GPU, code or network as cause.|
|P06 D06|Partially resolved|Body tracking over Link varied across versions. Reports describe improvement with OS 2.4 and Link 85 and continued trouble with Link 83. Record both versions.|
|P07 D07 D19|Recurring|Desktop simulation leaves interaction-testing gaps. Older survey data and later expert remarks support repeated iteration, without measuring current commercial demand.|
|P08 D08|Historical|A package-view delay was classified as by design. A frustrating task can have a low-cost process workaround and limited standalone value.|
|P09 D09|Partially resolved|Controller-axis inversion drew advice about targeting API 1.1.53. Reports on plugin 1.16.1 differ. Avoid generalizing across package sets.|
|P10 D10|Resolved|Netcode 2.13.3 documented fixes for interpolation timing and reduced-precision jitter. Other apparent motion faults need their own diagnoses.|
|P11 D31|Resolved|An additional window retained monitor synchronization behavior. Configuration explained the frame limit. The ticket closed in October 2026.|
|P12 D32|Active|A PICO 4 Ultra runtime startup crash remained open. Disabling a rendering feature was suggested without a confirmed outcome. An open ticket gives no incidence rate.|
|P13 C33|Historical|Azure Spatial Anchors retired in November 2024. A documented exit supports continuity planning. No migration cost was established.|
|P14 D27|Historical|nDreams used custom simulated clients and cloud resources to test a multiplayer launch. This shows engineering effort and an existing solution within one studio.|
|P15 D21|Active|Unity 6.2 and later direct fresh reports to Diagnostics. Legacy retention depends on plan. Migration work does not establish a market for privacy review.|

### One timeline, several dates

P01 reportedly began around 18 June 2026. The issue opened on 21 June. The maintainer described a rollout starting 22 June, believed the problem resolved by 23 June, and the tracker closed on 25 June UTC. Keep those dates separate. The infrastructure dependency survived the incident. The defect was resolved.

## 12. Existing technologies and providers

Existing remedies span package updates [D10], configuration review [D31], runtime comparison [D06], simulator checks [D19] and migration guidance [D21]. Measure the work left after these alternatives. An internal checklist belongs in the comparison even when it is free.

## 13. Practical application workflow

1. Describe one user action and the expected result.
2. Record source, date, version and what was directly observed.
3. Identify duplicates, fixes, remaining uncertainty and contrary examples.
4. Measure failures against attempted tasks, including successful returns. Separate visits from incidents and paid hours from elapsed interruption.
5. Identify the payer, existing remedy and repeated work a third party could remove. If any is unknown, keep it unknown.

## 14. Technical limitations

The register has two active, one recurring, four partially resolved, three resolved, three historical and two unverified records. It is a selected collection. Two active rows out of fifteen cannot estimate how many developers have active difficulties. The [six-row historical subset](../03-datasets/historical-incident-register.csv) combines resolved and historical entries and adds no new cases.

## 15. Research evidence and uncertainty

D08 and D09 were only partially verifiable. D07’s 117-person survey took place in 2019–20, followed by expert remarks in 2024 and publication in 2026. No current population frequency, verified monetary loss or independent proof of willingness to pay follows from this sample.

## 16. Relationship to NexUP

Removing P01 as an active defect weakens O2 anchor recovery demand. P07 covers testing and P15 covers migration. Neither directly supports O3 privacy procurement. M12 examines revised scores. No new opportunity is selected in this lesson.

## 17. Practical exercises

Complete **E09** in [module exercises](practical-exercises/module-exercises.md) on paper. Distinguish lifecycle evidence from the evidence needed for an infrastructure purchase.

## 18. Founder reasoning exercises

Which conclusion would change if all reports came from one institution using the same obsolete build?

## 19. Knowledge assessment

Use the five prompts under **M09** in [module assessments](assessments/module-assessments.md). Explain your assumptions before consulting any solution.

## 20. Module summary

Read the original complaint, the latest disposition and the alternative explanation together. A specific fix can remove part of a commercial argument while preserving a useful lesson about dependencies.

## 21. Completion criteria

Complete E09 and the assessment. Explain all six status classes, reconstruct the four dated milestones from opening through closure for P01, and state why neither P07 nor P15 validates O3.

## 22. References and further reading

[Source verification register](../03-datasets/source-verification-register.csv) · Citations refer to the 13 December 2026 research snapshot. Check status and scope before generalizing.

- A30 · [Nair et al. — Unique Identification of 50,000+ Virtual Reality Users from Head & Hand Motion Data](https://www.usenix.org/conference/usenixsecurity23/presentation/nair-identification)
- C33 · [Microsoft — Azure Spatial Anchors - Microsoft Lifecycle | Microsoft Learn](https://learn.microsoft.com/en-us/lifecycle/products/azure-spatial-anchors)
- D01 · [JamJarCreative — Cloud Anchor resolve broken since ~June 18 2026: GetAnchor returns HTTP 400, ResolveAnchorAndLocalize never reaches terminal state (CloudAnchorState stuck at None) · Issue #256 · google-ar/arcore-unity-extensions · GitHub](https://github.com/google-ar/arcore-unity-extensions/issues/256)
- D02 · [Meta forum contributors — Issue with Shared Spatial Anchors Between Applications - Failure_GroupNotFound Error | Meta Community Forums - 1310775](https://communityforums.atmeta.com/discussions/dev-unity/issue-with-shared-spatial-anchors-between-applications---failure-groupnotfound-e/1310775)
- D03 · [Meta forum contributors — Spatial Anchor LoadUnboundSharedAnchorsAsync Error -1006 - Need Help | Meta Community Forums - 1260359](https://communityforums.atmeta.com/discussions/dev-unity/spatial-anchor-loadunboundsharedanchorsasync-error--1006---need-help/1260359/replies/1324651)
- D04 · [Stack Overflow contributors — android - Unity ARCore Object Tracking And Shifting Issue - Stack Overflow](https://stackoverflow.com/questions/72677734/unity-arcore-object-tracking-and-shifting-issue)
- D05 · [r/Unity3D contributors — Issues with VR Build FPS](https://www.reddit.com/r/Unity3D/comments/1qb612t/issues_with_vr_build_fps/)
- D06 · [Unity Movement contributors — Quest Pro body tracking over Link broken on Quest OS v2.3 (works on v2.1.1034) · Issue #136 · oculus-samples/Unity-Movement](https://github.com/oculus-samples/Unity-Movement/issues/136)
- D07 · [Frontiers in Virtual Reality — XR application development in the 21st century: a survey spanning two decades of XR developers, applications, and challenges](https://www.frontiersin.org/journals/virtual-reality/articles/10.3389/frvir.2026.1769463/full)
- D08 · [Unity — Unity Issue Tracker - Android & Android XR: “Build Profiles &gt; Packages” section loads with several-second delay](https://issuetracker.unity3d.com/issues/android-and-android-xr-build-profiles-packages-section-loads-with-several-second-delay)
- D09 · [Unity — Unity Issue Tracker - XR Interaction Toolkit XR Controllers are inverted by Y-axis when using Meta Quest 3 with OpenXR Plugin](https://issuetracker.unity3d.com/issues/xr-interaction-toolkit-xr-controllers-are-inverted-by-y-axis-when-using-meta-quest-3-with-openxr-plugin)
- D10 · [Unity — Releases · Unity-Technologies/com.unity.netcode.gameobjects · GitHub](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/releases?after=v12.1.2)
- D19 · [Varjo — Developer tools in Varjo Base | Varjo for developers](https://developer.varjo.com/docs/get-started/developer-tools-in-varjo-base)
- D21 · [Unity — Migrate to Diagnostics in the Unity Dashboard • Cloud Diagnostics](https://docs.unity.com/en-us/cloud-diagnostics/migration)
- D27 · [AWS — Launching Ghostbusters: Rise of the Ghost Lord – How nDreams scale tested with AWS Fargate | AWS for Games Blog](https://aws.amazon.com/blogs/gametech/launching-ghostbusters-rise-of-the-ghost-lord-how-ndreams-scale-tested-with-aws-fargate/)
- D31 · [Godot contributors — Godot drops frames using OpenXR with Vulkan on Wayland when at least one non embedded subwindow is open at application launch · Issue #120089 · godotengine/godot · GitHub](https://github.com/godotengine/godot/issues/120089)
- D32 · [GodotVR contributors — PICO 4 Ultra: SIGSEGV inside PICO's XRRuntime on the first system query (xrGetSystem / xrGetSystemProperties) · Issue #525 · GodotVR/godot_openxr_vendors · GitHub](https://github.com/GodotVR/godot_openxr_vendors/issues/525)
- D35 · [Vivek Nair et al. — Inferring Private Personal Attributes of Virtual Reality Users from Head and Hand Motion Data](https://arxiv.org/abs/2305.19198)

[Previous module](modules/M08-standards-interoperability.md) · [Study library](README.md) · [Next module](modules/M10-competitors.md)


---

# M10 · Competitors and Existing Technologies

[Previous module](modules/M09-developer-pain-points.md) · [Study library](README.md) · [Next module](modules/M11-markets-business-models.md)

## 2. Related research report

[R10 · Competitors and Existing Technologies](../01-research-reports/R10-competitor-ecosystem.md)

## 3. Prerequisites

Use M04 for developer workflows, M06 for hosting choices, M08 for platform boundaries and M09 for the distinction between a report and a purchase.

## 4. Learning objectives

Map an organization to the job it performs. Compare substitutes and complements, identify which party controls a dependency and interpret supplier evidence without assuming partnership or an unserved market.

## 5. Beginner-friendly introduction

A school asks why its pump label vanished after an update. The technician already has a device console, an engine, a checklist and a support contract. A developer offers a dashboard that gathers the same information. The school asks whether it would have reached a better decision sooner.

The school’s current workflow is a competitor even if nobody sells it. Compare the proposed improvement with the best combination already available. A gap in a feature table calls for checking how a buyer currently performs the task.

## 6. Essential terminology

- A **substitute** can perform the same job. A **complement** helps another tool perform a different part of the task.
- A **supplier** provides a dependency. An **integrator** combines technologies into a working deployment. A **partner** implies an actual relationship requiring evidence.
- An **ecosystem** includes developers, distribution channels, tools, services, examples and support surrounding a technology.
- **Switching costs** include moving data, retraining people, renegotiating rights and retesting behavior. **Vendor dependency** means another party can change a condition on which the workflow relies.

## 7. Foundational concepts

Classify offerings before classifying companies. A headset maker can control a sensor, publish a runtime interface and distribute a diagnostic tool. A cloud provider can sell computing capacity and a higher-level multiplayer service. An application vendor can purchase all these components while retaining responsibility for the teaching experience.

A standards organization occupies another role. Khronos specifies shared interfaces such as OpenXR and glTF [B25 B22]. An implemented runtime must still support the required use. An application cannot buy uptime from a specification. The [competitor comparison](../03-datasets/competitor-comparison.csv) profiles 23 organizations and projects. Standards bodies supply context beyond those rows.

## 8. Technical mechanisms

### How a developer ecosystem works

An engine lets a team author a scene. A sample and SDK let it add input. A console connects the application to an account and billing plan. The team ships to approved devices, stores operational records, asks support questions and updates dependencies. Each additional integration can lower the effort of starting another project. It can also make changing supplier harder.

Imagine that the school changes its backend. If it controls logical lesson IDs, versions and export records, much application state may travel. If placement depends on a provider-specific map, copying those records alone may not recover the physical lesson. A useful comparison therefore includes an exit exercise on paper, covering identifiers, data format, grants, saved references and deployment rights.

## 9. System architecture

In this conceptual lab, a fleet service installs the signed lesson. A test system checks release behavior. Device traces record whether a delayed frame coincides with a busy system. A mapping provider estimates placement. A shared backend decides which note revision applies. The instructor receives one outcome after those dependencies interact.

A single provider may cover several boxes. Conversely, the same box may be implemented locally, through a cloud contract or with a combination of both. Follow the arrow from the user’s complaint back to the party holding the missing evidence.

## 10. Technology diagrams

```mermaid
flowchart TD
F[Fleet management] --> D[Installed lesson]
Q[Automated checks] --> D
D --> M[Location service]
D --> R[Shared room]
D --> P[System timeline]
M --> I[Instructor support decision]
R --> I
P --> I
```

## 11. Real-world examples

A studio example illustrates three distinct responsibilities. In the nDreams launch account [D27], a studio delivered a multiplayer VR application, AWS supplied managed infrastructure and the team used specialized load testing. The account documents a deployment. It does not establish savings for a school or disclose what a third-party testing subscription could command.

## 12. Existing technologies and providers

### Reading the supplier landscape

|Organization or project|Documented role|Question for the lab|
|---|---|---|
|Google|Android XR interfaces, ARCore shared references and Firestore [B33 B07 T02]|What depends on the map provider rather than the saved document?|
|Apple|Vision Pro hardware, visionOS, RealityKit and entitlements [T01 B06 B05]|Which inputs and data are actually available to the app?|
|Meta|Quest devices, Horizon interfaces and performance tracing [A03 B18 D40]|Can the native trace already explain the delay?|
|Microsoft|PlayFab server allocation and a historical anchor service [C15 C33]|What is still available and what requires migration?|
|Amazon Web Services|GameLift hosting and CloudFront delivery [C12 C40]|Which cost belongs to live rooms and which to downloads?|
|NVIDIA|CloudXR streaming, simulation and digital twin tools [C08 C04 C45]|Does extra visual quality justify link and compute demands?|
|Unity|Interaction tooling, networking and diagnostics [B31 D14 D21]|Does the editor workflow already solve the reported difficulty?|
|Epic Games|Unreal Engine XR rendering and runtime setup [C01 B15]|Which plugins and platform capabilities must be retested?|
|Godot and PostGIS|Engine support and spatial queries respectively [C03 C24 D36]|Who maintains integrations, backups and license review?|
|Photon, Normcore and Heroic Labs|Interest filtering, ownership controls and hostable multiplayer services [C32 B10 D33]|Who resolves contested edits and operates the server?|
|Immersal and Niantic Spatial|Mapping and visual localization [D18 D30]|What data leaves the room and which export terms are known?|
|GameDriver, Varjo and ArborXR|Automated tests, device simulation and fleet management [D39 D19 D20]|Can a release record establish that the physical cue still works?|

A managed multiplayer plan such as Photon [B08] and self-hosted Nakama [D33] can be alternatives for some room duties. The price comparison needs game eligibility, peak use, maintenance labor and reliability requirements. A fleet manager and a mapping service normally solve different jobs. Compare each against a relevant baseline.

## 13. Practical application workflow

1. Write the desired outcome in the instructor’s words. For example, a permitted learner sees the correct inlet after an update.
2. Identify the existing installation path, device version, session authority and mapping provider.
3. Compare automation with the existing technician’s checklist. A recorded session can support repeatable review [D41], although ARCore warns that playback can vary [D45].
4. For each additional supplier, ask which responsibility disappears, which remains, how billing changes and what evidence the school can export.
5. Mark unresolved claims explicitly. A public integration example cannot establish contractual partnership, coverage or support.

## 14. Technical limitations

A supplier’s published price can exclude support, bandwidth, private deployment or another usage category. Self-hosted software can require staff for updates, monitoring and restoration. An open-source license still has terms. Access to API documentation is different from permission to redistribute the underlying data.

## 15. Research evidence and uncertainty

**Research limits.** The comparison records public offerings rather than measured performance or market share. D40 was corroborated through an alternate Meta route. D26 offers partial evidence of collaboration between vendors, without establishing current commercial terms. Treat unknown fields as unknown.

## 16. Relationship to NexUP

NexEngine could depend on engine integrations while competing with test automation. NexNodes could purchase compute while competing with managed infrastructure. NexWorld and NexHousing would face end-user alternatives such as existing shared classrooms or saved project folders. None of these hypothetical relationships is an agreement with a named supplier.

## 17. Practical exercises

Complete **E10** in [module exercises](practical-exercises/module-exercises.md) on paper. Compare complete workflows without assuming that an advertised feature solves the user’s task.

## 18. Founder reasoning exercises

If two suppliers offer the same test, when could better export rights matter more than a lower monthly price?

## 19. Knowledge assessment

Use the five prompts under **M10** in [module assessments](assessments/module-assessments.md). Explain your assumptions before consulting any solution.

## 20. Module summary

Compare jobs, evidence, cost and control. A useful market map shows which task is already covered, what the customer must still do and what could be lost on exit.

## 21. Completion criteria

Complete E10 and the assessment, name the owner of each major lab dependency and explain why a listed API does not establish an agreed partnership.

## 22. References and further reading

[Source verification register](../03-datasets/source-verification-register.csv) · Citations refer to the 13 December 2026 research snapshot. Check status and scope before generalizing.

- A03 · [Meta — Passthrough Camera API Overview | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/unity/unity-pca-overview/)
- B05 · [Apple — Building spatial experiences for business apps with enterprise APIs for visionOS | Apple Developer Documentation](https://developer.apple.com/documentation/visionos/building-spatial-experiences-for-business-apps-with-enterprise-apis?changes=latest_major)
- B06 · [Apple — Creating your first visionOS app | Apple Developer Documentation](https://developer.apple.com/documentation/visionOS/creating-your-first-visionos-app)
- B07 · [Google — Cloud Anchors developer guide for iOS | ARCore | Google for Developers](https://developers.google.com/ar/develop/ios/cloud-anchors/developer-guide?hl=en)
- B08 · [Photon — Photon Fusion Pricing – Free 100 CCU & Plans | Photon Engine](https://www.photonengine.com/fusion/pricing)
- B10 · [Normal — Ownership + Lifetime Flags | Normcore](https://docs.normcore.io/room/ownership-and-lifetime-flags)
- B15 · [Epic Games — OpenXR Prerequisites in Unreal Engine | Unreal Engine 5.9 Documentation | Epic Developer Community](https://dev.epicgames.com/documentation/unreal-engine/openxr-prerequisites-in-unreal-engine?lang=en-US)
- B18 · [Meta — OpenXR Mobile SDK | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/native/android/mobile-intro/)
- B22 · [Khronos — Khronos glTF Registry - The Khronos Group Inc](https://registry.khronos.org/glTF/)
- B25 · [Khronos — Releases · KhronosGroup/OpenXR-SDK · GitHub](https://github.com/KhronosGroup/OpenXR-SDK/releases)
- B31 · [Unity — Unity - マニュアル: XR Interaction Toolkit](https://docs.unity3d.com/ja/current/Manual/com.unity.xr.interaction.toolkit.html)
- B33 · [Google — Build with supported OpenXR extensions](https://developer.android.com/develop/xr/openxr/extensions)
- C01 · [Epic — XR Performance Features in Unreal Engine](https://dev.epicgames.com/documentation/en-us/unreal-engine/xr-performance-features-in-unreal-engine)
- C03 · [Godot — Setting up XR — Godot Engine (stable) documentation in English](https://docs.godotengine.org/en/stable/tutorials/xr/setting_up_xr.html)
- C04 · [NVIDIA — Physics Backends | Isaac Lab](https://docs.nvidia.com/isaaclab/concepts/physics-backends)
- C08 · [NVIDIA — Network Setup — NVIDIA CloudXR SDK](https://docs.nvidia.com/cloudxr-sdk/release/6/requirement/network_setup.html)
- C12 · [AWS — Generate Amazon GameLift Servers pricing estimates - Amazon GameLift Servers](https://docs.aws.amazon.com/gameliftservers/latest/developerguide/gamelift-calculator.html)
- C15 · [Microsoft — Scaling Standby - PlayFab | Microsoft Learn](https://learn.microsoft.com/en-us/xbox/playfab/multiplayer/servers/scaling-standby)
- C24 · [PostGIS — ST_3DDWithin](https://www.postgis.net/docs/manual-3.3/ST_3DDWithin.html)
- C32 · [Exit Games — Photon Fusion 2 | Area of Interest - Sync What Players Need](https://doc.photonengine.com/fusion/v2/video-tutorials/area-of-interest)
- C33 · [Microsoft — Azure Spatial Anchors - Microsoft Lifecycle | Microsoft Learn](https://learn.microsoft.com/en-us/lifecycle/products/azure-spatial-anchors)
- C40 · [AWS — How CloudFront delivers content - Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/HowCloudFrontWorks.html)
- C45 · [NVIDIA — Omniverse Libraries | NVIDIA Developer](https://developer.nvidia.com/omniverse)
- D14 · [Unity — UGS Pricing](https://unity.com/products/gaming-services/pricing)
- D18 · [Immersal — Pricing - Immersal](https://immersal.com/pricing)
- D19 · [Varjo — Developer tools in Varjo Base | Varjo for developers](https://developer.varjo.com/docs/get-started/developer-tools-in-varjo-base)
- D20 · [ArborXR — ArborXR Pricing: XR Device Management Plans](https://arborxr.com/pricing)
- D21 · [Unity — Migrate to Diagnostics in the Unity Dashboard • Cloud Diagnostics](https://docs.unity.com/en-us/cloud-diagnostics/migration)
- D26 · [SmartBear — BitBar's Collaboration with GameDriver | BitBar Support | SmartBear](https://support.smartbear.com/bitbar/docs/mobile-app-tests/automated-testing/appium-support/running-server-side-appium-tests/automated-game-testing/bitbar-s-collaboration-with-gamedriver/)
- D27 · [AWS — Launching Ghostbusters: Rise of the Ghost Lord – How nDreams scale tested with AWS Fargate | AWS for Games Blog](https://aws.amazon.com/blogs/gametech/launching-ghostbusters-rise-of-the-ghost-lord-how-ndreams-scale-tested-with-aws-fargate/)
- D30 · [Niantic Spatial — Visual Positioning System (VPS) | Niantic Spatial Platform](https://www.nianticspatial.com/docs/nsdk/features/lightship_vps/)
- D33 · [Heroic Labs — Nakama: The leading open source game backend for studios and publishers - Heroic Labs](https://heroiclabs.com/nakama/)
- D36 · [PostGIS project — Will the GPL license used by PostGIS force me to release my source code? | PostGIS](https://postgis.net/documentation/faq/gpl-license/)
- D39 · [GameDriver — Pricing](https://www2.gamedriver.io/en-us/pricing)
- D40 · [Meta — How to Take Perfetto Traces with Meta Quest Developer Hub | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/unity/ts-perfettoguide/)
- D41 · [Apple — Recording and Replaying AR Session Data | Apple Developer Documentation](https://developer.apple.com/documentation/arkit/recording-and-replaying-ar-session-data)
- D45 · [Google — Record and play back an AR session on Android](https://developers.google.com/ar/develop/java/recording-and-playback/developer-guide)
- T01 · [Apple — Apple Vision Pro - Technical Specifications](https://www.apple.com/apple-vision-pro/specs/)
- T02 · [Google — Transactions and batched writes](https://firebase.google.com/docs/firestore/manage-data/transactions)

[Previous module](modules/M09-developer-pain-points.md) · [Study library](README.md) · [Next module](modules/M11-markets-business-models.md)


---

# M11 · Markets and Business Models

## 2. Related research report

[R11 · Market Opportunities and Business Models](../01-research-reports/R11-market-business-models.md)

## 3. Prerequisites

Read [M10](modules/M10-competitors.md) on substitute services and [M06](modules/M06-cloud-edge-distributed-computing.md) on workload placement. Be able to multiply a count by a price per unit.

## 4. Learning objectives

Identify the person who benefits, the person who can spend and the unit actually billed. Calculate two possible monthly outcomes for the same subscription. Explain what new evidence would change a market estimate.

## 5. Beginner-friendly introduction

A hundred students enter the virtual laboratory for an hour. The class goes well. Has the supplier found a hundred paying customers? The school may own a single license, the students may have free accounts and one technician may be doing unpaid recovery work. Start with who pays for what. Then ask how often the activity repeats and what it costs to support.

## 6. Essential terminology

- **Revenue** is the amount earned for supplying a service over a stated period. A contract signature and a cash receipt can occur at different times.
- **Recurring revenue** comes from continuing access or repeated consumption. Renewal risk remains even under an annual contract.
- **Contribution** here means revenue less the incremental costs assigned to serving one more team. **Gross margin** is revenue less the accounting cost of delivering service, divided by revenue. Shared delivery costs can make these measures differ.
- **Acquisition cost** is the expense of winning a paying account. **Retention** measures which customers or how much recurring revenue remains from the same starting group. Lost accounts are called churn.

## 7. Foundational concepts

### Three ways to draw the service boundary

A department using **software as a service** (SaaS) opens a finished teaching dashboard. Its developer might use **platform as a service** (PaaS) to manage user sessions through an API. An operator renting virtual machines under **infrastructure as a service** (IaaS) manages more software directly. The important difference for a buyer is who has to recover the service on exam day.

An API business may charge per call, while a developer subscription charges for ongoing access. Enterprise licensing can bundle usage, audit obligations and support. A private deployment can require separate updates for each institution. Managed services charge for work the operator continues to perform. With an open-core approach, a freely available core may support paid team features if the license and customer need allow it. A marketplace may take a share of sales in return for access to buyers. These are model choices. No particular combination has been validated for NexUP.

## 8. Technical mechanisms

### Two bills for the same fictional lab

All figures below are **illustrative assumptions in USD**, independent of published vendor rates. A 30-day month contains 720 hours. With 100 simultaneous users for just one hour, peak concurrency is 100 and average concurrency is 100 user-hours divided by 720 hours, about 0.139. A provider charging by peak load sees a very different workload from one charging by time.

|Hypothetical supplier cost|Quantity and unit price|Monthly amount|
|---|---|---:|
|API|200,000 calls at $0.00005|$10|
|Storage|100 GB retained on average at $0.02 per GB-month|$2|
|Compute|40 server-hours at $0.20|$8|
|Transfer and account operations|Assumed allocation|$20|
|Support|Two hours at $50|$100|

Now assume the customer pays $300 per month. Delivery costs total $140. Contribution is $160, or 53.3% of revenue. The same non-labor cost can be modeled in R11 as $20 plus 400 test runs at $0.05. These are alternative descriptions of the $40, so use only one.

At six support hours with unchanged usage, cost rises to $340 and contribution falls to −$40. Before fixed costs the break-even support time is ($300 − $40) ÷ $50 = 5.2 hours. With $20,000 of monthly fixed expense and $160 per team, operating break-even requires 125 such teams. At $2,400 acquisition cost, one team takes 15 months to repay acquisition from contribution, assuming unchanged service cost and uninterrupted retention. Tax, financing, discounts, expansion and incident reserves are excluded.

## 9. System architecture

A payment system needs trustworthy usage counts. In this hypothetical design, the application sends an account identifier, billing period, event type and unique operation identifier to a meter. It counts a retried logical operation once if the contract charges for success. A supplier might still charge for both underlying attempts. The billing service applies allowances and rates. Finance reconciles billed units with upstream invoices and support records. A meter can count sessions without retaining pupils’ raw movements (A30).

## 10. Technology diagrams

```mermaid
flowchart TD
A[Lab session] --> B[Approved usage events]
B --> C[Account meter]
C --> D[Contract rules]
D --> E[Customer invoice]
A --> F[Cloud and support costs]
E --> G[Monthly contribution]
F --> G
A --> H[Teaching outcome]
H --> I[Department renewal decision]
```

Read the paths independently. A correct invoice cannot tell you whether the department found the session useful. A popular class may consume more support than the invoice covers.

## 11. Real-world examples

The R1 review recorded Photon game-plan concurrency pricing (B08), Unity Relay average concurrency and traffic charges (D14), and ArborXR device-based administration plans (D20). These units cover different functions. A quoted game entitlement may be unsuitable for a commercial training class. Recheck allowed use, regions, peak calculations and minimums before comparing.

## 12. Existing technologies and providers

A free mapping allowance from Immersal (D18) lets developers explore a bounded task. Supabase lists message-based Realtime allowances (B12). Unity’s filing documents subscriptions, support and consumption services (D23). AWS describes one studio using managed infrastructure and custom scale tests (D27). A published price demonstrates supply. A deployment shows use. A service provider’s revenue establishes payment for its own offering. None supplies a buyer for a new lab service.

## 13. Practical application workflow

### Follow one lesson through five buyer contexts

Each row is hypothetical. Determine which pain the payer actually bears before proposing any meter.

|Account|Need and possible payment trigger|Potential barrier|
|---|---|---|
|University student|Local practice, free sample data and capped usage|No purchasing authority or credit card|
|Independent developer|Predictable cost for an occasional release|A free simulator and manual check may suffice|
|Small startup|Managed room state to avoid operating servers|Traffic bursts and uncertain runway|
|Growing technology company|Multiple build targets, shared history and support|Switching and integration costs|
|Multinational enterprise|Regional controls, procurement evidence and a dedicated response agreement|Security review and private maintenance|

Suppose the last buyer pays $60,000 annually for a private instance. At $24,000 annual delivery overhead and 40 support hours per month costing $60 each, the remainder is $7,200 before acquisition and other expenses. A one-time $10,000 migration would consume that first-year remainder. Ask whether the same work returns at renewal.

## 14. Technical limitations

Averages hide bursts. Device counts hide shared use. A regional deployment can duplicate idle capacity. A free tier can teach developers while generating support costs even if no one upgrades. A local-only sample, spending alerts and a hard trial limit can bound exposure. A limit also needs a graceful failure mode during a lesson.

## 15. Research evidence and uncertainty

**Market sizing exercise, entirely hypothetical.** Total addressable market (TAM) counts distinct eligible organizations times plausible annual spend. With 1,000 organizations at $3,600, that gives $3.6 million. Serviceable available market (SAM) applies supported regions, integrations and procurement filters. At 20% eligibility it is $720,000. Serviceable obtainable market (SOM) adds a practical sales and retention constraint. Twenty retained accounts would imply $72,000 annualized. These R11 assumptions illustrate arithmetic only. One institution may buy once for many labs.

The broad IDC category included 70.3% display-less audio glasses in Q2 2026 (A23). Shipment counts cannot supply the organization denominator. Direct evidence would include approved budgets, invoices linked to the specific problem, observed support hours and renewal decisions.

## 16. Relationship to NexUP

NexNodes might incur variable hosting charges while a hypothetical NexEngine integration uses fixed team licenses. The team would carry consumption risk if usage grew without a fee change. Affordable self-service might coexist with paid institutional support if measured support and retention justified that split. No pricing recommendation follows.

## 17. Practical exercises

**[E11 · Paper exercise](practical-exercises/module-exercises.md)** — A fictional lab pays $360 each month. Suppliers bill 300,000 calls at $0.00004 each, 200 GB-month at $0.03 and 60 server-hours at $0.20. Support costs $60 per hour. Ignore other costs except $12,000 monthly fixed expense. Compare two and six support hours. Calculate the zero-contribution threshold and account count needed to cover fixed expense in the two-hour case. Identify an omitted cost and a renewal signal.

**Expected outcome** — Distinguish metered expenses, labor, fixed costs and evidence of repeated value.

## 18. Founder reasoning exercises

Use your E11 work. Which payer would notice a missed lab? What if the university values predictable spending more than the cheapest average price? Explain which cost the provider would absorb and how the budget holder could compare it with retaining the current arrangement.

## 19. Knowledge assessment

Complete the five [M11 questions](assessments/module-assessments.md) independently. Use the diagram here for the architecture item. Record unresolved assumptions in the [tracker](study-tracker.md).

## 20. Module summary

Trace each number back to a user action, delivery obligation or contract. Track outcomes and renewal separately. A feasible positive contribution for one account still leaves acquisition, overhead and repeatability unresolved.

## 21. Completion criteria

Demonstrate a dimensionally correct calculation, identify the real decision maker and explain one scenario in which higher usage reduces contribution. State which numbers need buyer evidence.

## 22. References and further reading

[Verification register](../03-datasets/source-verification-register.csv) · Evidence status at the R1 review on 13 December 2026. Check claim scope and limitations before applying any example.

- A23 · [IDC — IDC - Smart Glasses Market Share - IDC Q2 2026](https://www.idc.com/resource-center/blog/smart-glasses-growth-cools-to-35-as-meta-doubles-down-on-distribution/) · Directly verified
- A30 · [Nair et al. — Unique Identification of 50,000+ Virtual Reality Users from Head & Hand Motion Data](https://www.usenix.org/conference/usenixsecurity23/presentation/nair-identification) · Directly verified
- B08 · [Photon — Photon Fusion Pricing – Free 100 CCU & Plans | Photon Engine](https://www.photonengine.com/fusion/pricing) · Directly verified
- B12 · [Supabase — Realtime Pricing | Supabase Docs](https://supabase.com/docs/guides/realtime/pricing) · Directly verified
- D14 · [Unity — UGS Pricing](https://unity.com/products/gaming-services/pricing) · Directly verified
- D18 · [Immersal — Pricing - Immersal](https://immersal.com/pricing) · Directly verified
- D20 · [ArborXR — ArborXR Pricing: XR Device Management Plans](https://arborxr.com/pricing) · Directly verified
- D23 · [Unity Software — unity-20251231](https://www.sec.gov/Archives/edgar/data/1810806/000181080626000011/unity-20251231.htm) · Directly verified
- D27 · [AWS — Launching Ghostbusters: Rise of the Ghost Lord – How nDreams scale tested with AWS Fargate | AWS for Games Blog](https://aws.amazon.com/blogs/gametech/launching-ghostbusters-rise-of-the-ghost-lord-how-ndreams-scale-tested-with-aws-fargate/) · Directly verified

[Study library](README.md) · [Glossary](terminology-glossary.md) · [Next · M12](modules/M12-technological-differentiation.md)


---

# M12 · Technological Innovation and Differentiation

## 2. Related research report

[R12 · NexUP's Potential Technological Differentiation](../01-research-reports/R12-technological-differentiation.md)

## 3. Prerequisites

Review [M09](modules/M09-developer-pain-points.md) on incident history, [M10](modules/M10-competitors.md) on substitutes and [M11](modules/M11-markets-business-models.md) on paying accounts.

## 4. Learning objectives

Recognize six different claims about innovation. Reconstruct the five R1 score changes, identify what the evidence supports and explain how uncertainty in a single input affects ranking.

## 5. Beginner-friendly introduction

The instructor’s note has disappeared. One proposed tool adds forty charts. A second tells the technician that the record is intact, the physical reference is uncertain and the lesson needs manual confirmation. The second sounds more useful. Now suppose the technician already reaches that conclusion from one familiar status page. The new comparison is with what the technician can already do on a busy morning.

## 6. Essential terminology

- A **primitive** is a small reusable operation, such as checking whether a saved revision is still current.
- **Middleware** connects different components while respecting the limits of their interfaces.
- **Prior art** includes earlier disclosures relevant to a claim of invention. **Intellectual property** can include patent, copyright or other rights. A similar published idea warrants investigation. Its presence alone cannot determine legal freedom to operate.
- A **baseline** is the existing method against which performance is judged. **Defensibility** asks how long an advantage can persist as competitors respond.

## 7. Foundational concepts

### What changed for the user?

|Type of claim|Fictional lab example|Evidence that would matter|
|---|---|---|
|Fundamental invention|A new way to estimate pose from observations|Prior work, independent accuracy and failure analysis|
|Improvement|Lower drift from an existing method|Matched scenes and error distributions|
|Combination|Join a version record to an anchor lookup result|Reliability of the join after a provider change|
|Workflow simplification|Replace manual cross-checks with one signed report|Net time saved after setup and errors|
|Commercial differentiation|Independent evidence accepted across multiple suppliers|Renewals, procurement acceptance and delivery cost|
|Superficial variation|Recolor the same report without changing its meaning|No demonstrated task improvement yet|

A workflow improvement can be commercially important without a new mathematical discovery. Conversely, a better algorithm may be unusable if apps lack access to the sensor stream it needs (B05).

## 8. Technical mechanisms

### Read the eleven ratings

The Phase 01 model assigns each dimension a rating from one to five. Weight percentages sum to 100. Compute the score by multiplying each rating by its weight in percentage points, summing, then dividing by five.

|Dimension|Weight|Question the rating tries to answer|O2 revised|
|---|---:|---|---:|
|Severity|15|How harmful is the residual failure?|4|
|Demand|15|How strong is the purchase evidence for this job?|2|
|Existing solution gap|10|What remains after the best alternative?|3|
|Differentiation|10|Would users measure a distinct advantage?|3|
|Commercial potential|10|Could recurring value cover delivery costs?|2|
|Feasibility|10|Can permitted technology deliver it?|3|
|Small team suitability|10|Can a small team sustain the scope?|3|
|Scale|5|Can volume rise without proportional labor?|3|
|Portability|5|How much can transfer across targets?|4|
|Defense|5|Could the advantage survive imitation?|3|
|Vision fit|5|Does it fit the proposed infrastructure ambition?|4|

For O2 the weighted terms are 60 + 30 + 30 + 30 + 20 + 30 + 30 + 15 + 20 + 15 + 20 = 300. Divide by five to obtain 60. The minimum possible score is 20. This is a judgment scale, not a predicted probability. A two-step reduction on a ten-point dimension removes four points. A one-step change on demand moves three points. O1 and O2 differ by just three points.

## 9. System architecture

An evaluation depends on the same underlying event, two realistic workflows and an independently established outcome. If the baseline engineer sees a partial log while the candidate gets the known fix, the comparison is biased. Include successful releases and occasions when the correct response is to admit uncertainty.

## 10. Technology diagrams

```mermaid
flowchart TD
A[Authorized historical example] --> B[Native tools and checklist]
A --> C[Hypothetical alternative]
B --> D[Compare setup time and decision]
C --> D
E[Independently established outcome] --> D
D --> F[Residual technical value]
F --> G[Separate check of buyer and margin]
```

A technician may reach the right decision quickly yet lack a budget for a permanent service. Keep the two judgments separate.

## 11. Real-world examples

The ARCore service incident P01 illustrates why timing matters. Google’s maintainer reported rollout on 22 June 2026 and expected recovery on 23 June. The issue closed on 25 June (D01). A service can have failed historically without leaving a standing defect. Azure Spatial Anchors retirement P13 (C33) involves a different remedy, migration. Grouping both events as repeated unresolved recovery failures would overstate the evidence.

## 12. Existing technologies and providers

GameDriver advertises automated XR tests (D39), Meta documents Perfetto tracing (D40), and Apple describes session playback (D41). Google warns that repeated playback can differ (D45). A test that demands identical pose samples may generate misleading failures. Earlier publications discuss linked references (D22, partially verified) and AR recording (D25). This limited review cannot establish originality or patent clearance.

## 13. Practical application workflow

### Five inherited hypotheses applied to the lab

**O1 · Cross-device release diagnostics, 72 → 63.** An update changes interaction. A team could benefit from identifying the affected configuration faster. Compare with existing automated tests, native traces and a checklist. P11 was resolved through configuration and P06 has partial recovery reports (D31, D06). Opaque signals and access to physical devices still constrain comparison. Demand fell one step, solution gap and differentiation each fell one step, and small-team suitability fell one. These changes cost nine points. Repeated paid diagnostic work remains unverified.

**O2 · Spatial anchor recovery and continuity auditing, 74 → 60.** The lesson survives, but the saved location may be uncertain. Native resolution, checking identifiers and supervised placement are alternatives (B07, D02, D04). A useful review might avoid a return visit without silently accepting a wrong location. P01 resolved, P02 is uncertain and P03–04 have partial remedies. Severity and demand each fell one step, gap and differentiation each fell one, and commercial potential fell two. The fourteen-point reduction reflects unmeasured harm, recovery costs and repeat need.

**O3 · Spatial telemetry privacy review, 64 → 59.** A lab may want proof of which fields leave a device. Existing controls and manual inspection set the baseline. D24 illustrates how transmission can occur before discard. Removing fields can weaken diagnosis. A30 and D35 demonstrate motion-related risks in specific studies. P07 covers testing and P15 covers migration. Neither supports a purchase. Demand and commercial potential each fell one step. Risk confidence remains high, while a separate buyer remains unverified.

**O4 · Managed shared spatial state, 58 → 53.** Two students edit one annotation while disconnected. Existing room services and authoritative servers can carry updates (B10, D33), but the app must decide who may overwrite whom. A reusable reconciliation rule might reduce lost work. P10 was fixed upstream (D10), and P14 is a historical testing case (D27). Demand and commercial potential each fell one step. No recurring conflict rule requiring a new paid service was established.

**O5 · Dedicated GPU edge infrastructure, 46 → 38.** The class sees dropped frames. Local optimization and rented remote rendering already offer alternatives (C08, C19). Streaming might help a demanding scene while adding transport delay and idle costs. P05 remains unverified and P11 concerned configuration. Neither demonstrates too little edge capacity. Severity, demand and commercial potential each fell one step. Utilization, feasible network coverage and contractual demand remain unknown.

## 14. Technical limitations

A score can count correlated judgments more than once. A lack of deployment access may depress feasibility, team suitability and portability together. A weighted sum also lets a high vision-fit score partly offset an unavailable data right. In practice, an essential inaccessible signal can invalidate a proposed approach regardless of the total.

## 15. Research evidence and uncertainty

The [score audit](../03-datasets/opportunity-scoring-revised.csv) shows O3 ahead of O2 under small-team emphasis but behind O4 under demand emphasis. The five hypotheses represent a limited sample. The [22 investigation categories](../03-datasets/opportunity-discovery-backlog.csv) are questions for a later phase. No hypothesis here has verified NexUP purchase demand.

## 16. Relationship to NexUP

A hypothetical NexEngine adapter could reuse engines while preserving explicit unknowns. NexNodes might retain only authorized results. A **network effect** would require one participant to benefit when others join, for example through genuinely transferable, rights-cleared fixtures. More accounts alone do not establish this. Integration work also creates **switching costs** that can hinder adoption of NexUP itself. Useful documentation, stable interfaces and credible exit routes could matter more than a proprietary format.

## 17. Practical exercises

**[E12 · Paper exercise](practical-exercises/module-exercises.md)** — Imagine a fictional lab where an existing vendor adds a free diagnostic. Hold all else constant and lower O1’s revised solution-gap rating from two to one. Separately suppose a new dated commercial record justifies raising O2 demand from two to three. Recompute both scores, compare ranks when both changes apply and name the evidence that would make each input change credible. The hypothetical events have not occurred.

**Expected outcome** — Use weights transparently and recognize that changed assumptions can reverse rank without establishing commercial readiness.

## 18. Founder reasoning exercises

Use your E12 work. Would the strongest substitute improve simply by publishing a better checklist? Which result would change a technical rating while leaving willingness to pay unchanged?

## 19. Knowledge assessment

Complete the five [M12 questions](assessments/module-assessments.md) independently. Use the diagram here for the architecture item. Record unresolved assumptions in the [tracker](study-tracker.md).

## 20. Module summary

Score a specific residual task. Trace ratings to evidence, compare with a capable incumbent and keep purchase evidence distinct from technical risk. A higher numerical rank is insufficient for product selection.

## 21. Completion criteria

Explain all five revisions, reproduce the O2 calculation, name a credible substitute for each case and identify one decisive uncertainty a weighted total cannot settle.

## 22. References and further reading

[Verification register](../03-datasets/source-verification-register.csv) · Evidence status at the R1 review on 13 December 2026. Check claim scope and limitations before applying any example.

- A30 · [Nair et al. — Unique Identification of 50,000+ Virtual Reality Users from Head & Hand Motion Data](https://www.usenix.org/conference/usenixsecurity23/presentation/nair-identification) · Directly verified
- B05 · [Apple — Building spatial experiences for business apps with enterprise APIs for visionOS | Apple Developer Documentation](https://developer.apple.com/documentation/visionos/building-spatial-experiences-for-business-apps-with-enterprise-apis?changes=latest_major) · Directly verified
- B07 · [Google — Cloud Anchors developer guide for iOS | ARCore | Google for Developers](https://developers.google.com/ar/develop/ios/cloud-anchors/developer-guide?hl=en) · Directly verified
- B10 · [Normal — Ownership + Lifetime Flags | Normcore](https://docs.normcore.io/room/ownership-and-lifetime-flags) · Directly verified
- C08 · [NVIDIA — Network Setup — NVIDIA CloudXR SDK](https://docs.nvidia.com/cloudxr-sdk/release/6/requirement/network_setup.html) · Directly verified
- C19 · [Google — GPU pricing | Google Cloud](https://cloud.google.com/products/compute/gpus-pricing?hl=en) · Directly verified
- C33 · [Microsoft — Azure Spatial Anchors - Microsoft Lifecycle | Microsoft Learn](https://learn.microsoft.com/en-us/lifecycle/products/azure-spatial-anchors) · Historical but valid
- D01 · [JamJarCreative — Cloud Anchor resolve broken since ~June 18 2026: GetAnchor returns HTTP 400, ResolveAnchorAndLocalize never reaches terminal state (CloudAnchorState stuck at None) · Issue #256 · google-ar/arcore-unity-extensions · GitHub](https://github.com/google-ar/arcore-unity-extensions/issues/256) · Directly verified
- D02 · [Meta forum contributors — Issue with Shared Spatial Anchors Between Applications - Failure_GroupNotFound Error | Meta Community Forums - 1310775](https://communityforums.atmeta.com/discussions/dev-unity/issue-with-shared-spatial-anchors-between-applications---failure-groupnotfound-e/1310775) · Directly verified
- D04 · [Stack Overflow contributors — android - Unity ARCore Object Tracking And Shifting Issue - Stack Overflow](https://stackoverflow.com/questions/72677734/unity-arcore-object-tracking-and-shifting-issue) · Directly verified
- D06 · [Unity Movement contributors — Quest Pro body tracking over Link broken on Quest OS v2.3 (works on v2.1.1034) · Issue #136 · oculus-samples/Unity-Movement](https://github.com/oculus-samples/Unity-Movement/issues/136) · Directly verified
- D10 · [Unity — Releases · Unity-Technologies/com.unity.netcode.gameobjects · GitHub](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/releases?after=v12.1.2) · Directly verified
- D22 · [Microsoft Technology Licensing — Sharing of sparse SLAM coordinate systems](https://patents.google.com/patent/CN114201050B/en) · Partially verified
- D24 · [Cognitive3D — Session Details - Cognitive3D - Documentation](https://docs.cognitive3d.com/dashboard/session-details/) · Directly verified
- D25 · [Google Patents — Shared Augmented Reality Session Recording and Playback](https://patents.google.com/patent/US20220398844A1/en) · Historical but valid
- D27 · [AWS — Launching Ghostbusters: Rise of the Ghost Lord – How nDreams scale tested with AWS Fargate | AWS for Games Blog](https://aws.amazon.com/blogs/gametech/launching-ghostbusters-rise-of-the-ghost-lord-how-ndreams-scale-tested-with-aws-fargate/) · Directly verified
- D31 · [Godot contributors — Godot drops frames using OpenXR with Vulkan on Wayland when at least one non embedded subwindow is open at application launch · Issue #120089 · godotengine/godot · GitHub](https://github.com/godotengine/godot/issues/120089) · Directly verified
- D33 · [Heroic Labs — Nakama: The leading open source game backend for studios and publishers - Heroic Labs](https://heroiclabs.com/nakama/) · Directly verified
- D35 · [Vivek Nair et al. — Inferring Private Personal Attributes of Virtual Reality Users from Head and Hand Motion Data](https://arxiv.org/abs/2305.19198) · Directly verified
- D39 · [GameDriver — Pricing](https://www2.gamedriver.io/en-us/pricing) · Directly verified
- D40 · [Meta — How to Take Perfetto Traces with Meta Quest Developer Hub | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/unity/ts-perfettoguide/) · Verified through corroborating sources
- D41 · [Apple — Recording and Replaying AR Session Data | Apple Developer Documentation](https://developer.apple.com/documentation/arkit/recording-and-replaying-ar-session-data) · Directly verified
- D45 · [Google — Record and play back an AR session on Android](https://developers.google.com/ar/develop/java/recording-and-playback/developer-guide) · Directly verified

[Study library](README.md) · [Glossary](terminology-glossary.md) · [Next · M13](modules/M13-engineering-feasibility.md)


---

# M13 · Engineering Feasibility and Resources

## 2. Related research report

[R13 · Technical Feasibility, Resources and Team Requirements](../01-research-reports/R13-technical-feasibility-resources.md)

## 3. Prerequisites

Review [M07](modules/M07-databases-networking-persistence.md) on restoration, [M11](modules/M11-markets-business-models.md) on support economics and [M12](modules/M12-technological-differentiation.md) on evaluating technical claims.

## 4. Learning objectives

Distinguish seven kinds of work by the evidence and obligations they create. Identify engineering dependencies a small team could rent or integrate. Explain how a delay, security requirement or added region changes the cost of a service.

## 5. Beginner-friendly introduction

A student restores the pump annotation from a backup on a laptop. The instructor asks whether a hundred remote classrooms can now depend on the service every morning. To answer, list the conditions that made the demonstration work. Someone supplied the right account, knew which backup to choose, recognized the pump and could physically check it. Every one of those conditions becomes an operating question.

## 6. Essential terminology

- **Dependency** means a capability, permission or resource that another task requires. Some dependencies can be substituted, others block the work.
- **Recovery time objective** (RTO) is a target for how long a defined service may be unavailable. **Recovery point objective** (RPO) concerns how much recent data loss is tolerable, expressed as a time window (C22).
- **Loaded labor cost** includes the costs assigned to employing someone in addition to pay. A **person-month** is one person’s effort for a month. It says little about which tasks can run concurrently.
- **Contingency** is a budget allowance for unexpected costs. **Runway** estimates how long available cash can cover net spending under explicit assumptions.

## 7. Foundational concepts

### Seven different claims

These categories explain levels of evidence and obligation. They do not prescribe a sequence of NexUP projects.

|Work|Lab illustration|What could reasonably be claimed|
|---|---|---|
|Founder learning exercise|Explain an interrupted save on paper|The explanation can be assessed|
|Technical experiment|Under approved conditions, compare two recovery methods with matching inputs|A narrow effect under stated controls|
|Proof of concept|Demonstrate one authorized device reopening one known lesson|The connection can work under favorable conditions|
|Research prototype|Vary room, firmware and network conditions and preserve observations|A measured range of behavior within the sample|
|Minimum viable product (MVP)|Provide the smallest usable workflow for a defined customer group|Actual use can reveal value, support burden and abandonment|
|Production infrastructure service|Offer a maintained contract with recovery, security and customer support|Customers can judge performance against documented commitments|
|Large-scale platform|Support regional operation, external integrations and migrations across many tenants|Operational quality must hold across customer and infrastructure changes|

A small release may still require substantial privacy and reliability work if real people rely on it. The MVP label does not weaken those responsibilities.

## 8. Technical mechanisms

### Follow the longest dependency

Consider an illustrative sequential recovery. Finding a usable snapshot takes two minutes, restoring it takes eight, checking permission takes five and confirming the physical reference takes 45. The record is available in ten minutes. The authorized, physically verified task takes 60 minutes. A 15-minute commitment for access to the record could be met, while a 15-minute commitment for lesson recovery fails. Define the service boundary before quoting an RTO.

If snapshots occur every hour and there is no later event log, failure just before the next snapshot could lose almost an hour of edits. A five-minute RPO would require a different persistence assumption. Improving restore speed alone cannot supply missing changes.

## 9. System architecture

Research engineering isolates uncertain causes and designs comparisons. Software engineering turns an agreed behavior into maintainable interfaces and tests. Systems engineering checks how these parts compose when a dependency fails. For the lab, distinguish the team operating the database, the team maintaining the client and the person able to inspect a changed room. A managed provider may restore storage while the customer must still verify placement.

## 10. Technology diagrams

```mermaid
flowchart TD
I[Interrupted lesson] --> S[Restore accepted revision]
I --> P[Check current authorization]
I --> L[Verify location on target device]
S --> G[Check all conditions]
P --> G
L --> G
G --> D{All conditions satisfied}
D -->|Yes| Y[Resume spatial lesson]
D -->|No| N[Explain limitation and offer safe fallback]
```

These arrows show prerequisites. Some checks may run in parallel. If location verification needs an anchor identifier stored in the recovered record, that step must wait for the record. Staffing alone cannot remove the dependency.

## 11. Real-world examples

Godot documents OpenXR integration (C03), Nakama offers an authoritative multiplayer option (D33), and PostGIS performs distance checks on comparable geometries (C24). A team can integrate all three and still lack a reliable physical verification procedure. The PostGIS licensing discussion (D36) separates ordinary database use from broader distribution questions. Operating an open-source dependency also consumes engineering time.

## 12. Existing technologies and providers

|Responsibility|Example expertise and failure to watch|
|---|---|
|Graphics and performance engineering|Separate CPU, GPU and display delays. A profiler can alter timing.|
|Computer vision|Measure registration against an independent physical reference. A convincing overlay can be misplaced.|
|Networking and distributed systems|Handle disconnection, stale writers, duplicate messages and clock differences.|
|Database and cloud engineering|Test restoration, capacity, replication and the cost of idle resources.|
|Cybersecurity and operations|Recheck authorization, maintain updates, record incidents and revoke obsolete credentials.|
|Developer experience and quality assurance|Explain setup, build reproducible examples, test denied access and preserve known-good configurations.|
|Product management|Define acceptable outcomes with operators and distinguish infrequent setup from recurring support.|

These are responsibilities. One person may cover several in a narrow comparison. Independent review becomes especially important where the author could overlook a serious error.

## 13. Practical application workflow

### Compare five fictional organizations

Assume existing engines, access to documented APIs and approved representative operating environments. These examples describe capacity under favorable assumptions, not promised delivery times.

1. **Solo founder.** Existing computer and published examples suffice for diagramming the lesson. Independent field validation, continuous support and broad compatibility claims exceed this evidence.
2. **Small founding team.** Three people with XR, systems and customer knowledge might compare two configurations. They still need hardware access, a known physical reference, signing rights and specialist review.
3. **Funded startup.** Seven people with approved site access might support a multi-site research prototype. Testing more targets can absorb the entire extra budget.
4. **Growing infrastructure company.** A team with dedicated operations, quality assurance and support could bound service hours in selected regions. Travel, incident cover and independent reviews compete with feature work.
5. **Mature organization.** Regional teams may maintain compatibility labs, vendor escalation, migration tooling, replicated services and language support. Even an established operator needs local permissions, capacity and a sustainable customer base.

## 14. Technical limitations

**Illustrative budget from R13, USD.** Three people at $6,000 per person-month for three months cost $54,000. Add $5,000 equipment and $6,000 services and travel. Adding 20% contingency to $65,000 yields $78,000. One additional month at the same staffing adds $18,000 labor, or $21,600 after the same contingency with other inputs fixed. An unplanned $2,000 monthly hosting obligation would change both totals. These are planning assumptions, not vendor quotes or a hiring request.

Equipment includes suitable build machines, compatible devices and physical references. An unsupported sensor entitlement cannot be purchased by simply adding another month of engineering. A funding estimate must also allow for procurement waits and customer support after a demonstration.

## 15. Research evidence and uncertainty

Documented provider features establish integration possibilities. No R1 experiment establishes an achievable recovery target, team throughput or a regional operating budget. The [risk register](../03-datasets/risk-register.csv) names potential controls and owners. Its likelihood judgments remain assumptions. A security design or backup policy on paper needs separate operational evidence.

## 16. Relationship to NexUP

A proposed NexEngine adapter could rely on established rendering and runtime integration. A NexNodes service would take on a different obligation if remote classrooms depended on it for every authorized edit. NexWorld and NexHousing would need explicit responsibility for conflicting changes and access after a user departs. A novel tracking method or proprietary distributed database would add specialist research and maintenance obligations without evidence they are necessary.

## 17. Practical exercises

**[E13 · Paper exercise](practical-exercises/module-exercises.md)** — A fictional restoration begins at 09:00. State recovery takes 12 minutes. Authorization takes six minutes starting at 09:00. A location check takes 20 minutes and requires the restored record. The room can reopen only after all checks pass. Last usable state is from 08:40. A contract targets full task restoration within 25 minutes and at most 10 minutes of data loss. Draw the dependencies, compare both targets, assign review responsibilities and describe a permitted fallback.

**Expected outcome** — Separate elapsed recovery from recoverable history, and assign ownership to each dependency.

## 18. Founder reasoning exercises

Use your E13 work. If a buyer asks for continuous recovery across regions, which assumption in E13 would you question first? Explain whether a narrowly worded service boundary would still solve the buyer’s problem.

## 19. Knowledge assessment

Complete the five [M13 questions](assessments/module-assessments.md) independently. Use the diagram here for the architecture item. Record unresolved assumptions in the [tracker](study-tracker.md).

## 20. Module summary

A successful demonstration answers a bounded technical question. A service promise covers named outcomes, people, dependencies, data loss, support and cost. Estimate the most consequential missing dependency before relying on a staffing total.

## 21. Completion criteria

Explain all seven work types in your own words. Show a recovery timeline, name the responsible roles and distinguish a cost assumption from an observed price. Identify one task that more funding alone cannot solve.

## 22. References and further reading

[Verification register](../03-datasets/source-verification-register.csv) · Evidence status at the R1 review on 13 December 2026. Check claim scope and limitations before applying any example.

- C03 · [Godot — Setting up XR — Godot Engine (stable) documentation in English](https://docs.godotengine.org/en/stable/tutorials/xr/setting_up_xr.html) · Directly verified
- C22 · [AWS — REL13-BP02 Use defined recovery strategies to meet the recovery objectives - AWS Well-Architected Framework (2023-04-10)](https://docs.aws.amazon.com/wellarchitected/2023-04-10/framework/rel_planning_for_recovery_disaster_recovery.html) · Directly verified
- C24 · [PostGIS — ST_3DDWithin](https://www.postgis.net/docs/manual-3.3/ST_3DDWithin.html) · Directly verified
- D33 · [Heroic Labs — Nakama: The leading open source game backend for studios and publishers - Heroic Labs](https://heroiclabs.com/nakama/) · Directly verified
- D36 · [PostGIS project — Will the GPL license used by PostGIS force me to release my source code? | PostGIS](https://postgis.net/documentation/faq/gpl-license/) · Directly verified

[Study library](README.md) · [Glossary](terminology-glossary.md) · [Next · M14](modules/M14-future-spatial-computing.md)


---

# M14 · Future of Spatial Computing

## 2. Related research report

[R14 · Long-term evolution and research options](../01-research-reports/R14-long-term-industry-evolution.md)

## 3. Prerequisites

Review [M01](modules/M01-spatial-computing-fundamentals.md) on device categories, [M08](modules/M08-standards-interoperability.md) on portability and [M13](modules/M13-engineering-feasibility.md) on the obligations behind a service.

## 4. Learning objectives

Distinguish a documented capability from a prediction of adoption. Construct three plausible futures for the same laboratory lesson. Identify an observation that weakens each account and a technical capability that remains useful across them.

## 5. Beginner-friendly introduction

Imagine three universities ten years from now. One teaching team still holds a tablet near the pump. Another hands out lightweight glasses with a display. A third uses voice guidance with an occasional diagram. Each group can learn the same lesson, but the number of camera frames, synchronized objects and remote sessions may differ sharply. The task can outlast its interface.

## 6. Essential terminology

- A **scenario** is an internally consistent set of assumptions. An **indicator** is an observation that changes confidence in those assumptions. A **cohort** is a defined group tracked over time.
- **Multimodal interaction** combines signals such as speech and pointing. A **context-aware interface** adjusts its response to relevant circumstances such as the active lesson or user role.
- **Spatial AI** refers here to methods that interpret spatial relationships or act on them. An **agent** may propose or perform a sequence of actions within its authority.
- A **digital twin** in this lesson connects a digital representation to a particular physical system and its changing state. A static 3D drawing can help identify the inlet without providing that connection.

## 7. Foundational concepts

### Ask what exactly has been demonstrated

|Maturity|Claim that fits the evidence|Unsupported leap|
|---|---|---|
|Established in a bounded setting|Compatible phones can estimate pose and identify planes (A28)|Every room can be matched reliably months later|
|Emerging|Commercial display eyewear offers selected forms of visual assistance (A04, A06)|All glasses support immersive third-party applications|
|Research stage|Published optical work explores holographic displays and metasurface waveguides (A24, A25)|Manufacturing, comfort and outdoor brightness are economically solved|
|Speculative|One assistant might carry context across every operating system|Suppliers will grant equivalent data and delegation rights|

Maturity applies to the specific claim. A sensor can be commercial, a feature using it experimental and the business case for a related service speculative.

## 8. Technical mechanisms

### When the user says “that inlet”

Consider a hypothetical spatial assistant. The instructor points to a pump while asking a question. The device estimates a pointing direction and measures when it occurred. The app looks up objects near that direction in the correct coordinate frame. The assistant combines speech, visible objects and the lesson revision to propose a match. If two inlets remain plausible, it asks for clarification. A response that sounds certain provides no independent evidence of geometric accuracy.

A private preference might stay on the device. Shared lesson state might be checked against a regional service. A computationally expensive comparison could be processed near the site if permission, delay and cost permit it. This division of work is one possible form of distributed intelligence. If the link fails, preserving the local worksheet may be more useful than presenting a stale shared instruction.

The application must still check whether the instructor can edit the lesson. An assistant allowed to describe an object does not automatically have permission to move it. Proposed edits should preserve attribution and support human review.

## 9. System architecture

A future operating system might manage object references across apps and limit access to raw sensors. That could make a shared lesson easier to deliver and reduce demand for third-party middleware simultaneously. An open ecosystem would also need usable export formats, revocable access, documented capabilities and a way to verify placement on the target. Agreement on a file format alone cannot supply these rights (B22, B29, B05).

## 10. Technology diagrams

```mermaid
flowchart TD
S[Speech and pointing] --> L[Local context]
R[Current lesson revision] --> L
L --> C{Reference clear}
C -->|No| Q[Ask for clarification]
C -->|Yes| P[Check role and proposed action]
P --> H[Human review]
H --> U[Authorized revision if accepted]
U --> R
```

A clear reference answers which object is involved. The next two stages determine who may alter it and whether the change is appropriate. This illustrative diagram leaves the processing location open.

## 11. Real-world examples

Project Starline research (A20) combines multiple views, capture and display technology for remote presence. A volumetric call aims to convey three-dimensional appearance as viewpoint changes. It can add work for capture, alignment, compression, transport and reconstruction. Compare a remote instructor pointing to a fixed inlet using a shared model with a full volumetric call. The extra visual information is valuable only if it improves the task enough to justify its cost and accessibility burden.

## 12. Existing technologies and providers

NVIDIA Isaac Sim (A27) illustrates the use of simulation and synthetic data in robotics. A virtual pump can vary appearance and viewpoint systematically. Applying an inference from that model to the actual lab requires checking calibration, timing, unit conventions and differences from the real object. A polished simulation can hide a missing sensor or obsolete model revision.

ITU’s IMT-2030 framework (A26) includes immersive communication. A standards ambition alone supplies no latency guarantee. Headset processing, access networks, queueing, server work and display time still contribute to the experienced delay. CloudXR guidance (C08) describes a particular workload. Its network conditions should not be assigned automatically to a synchronized text annotation.

## 13. Practical application workflow

### Keep the teaching task constant while changing the world around it

All scenarios below are conditional. No probability or launch date is assigned.

|Scenario and assumption|Effect on the lab and infrastructure|Indicator and competing explanation|
|---|---|---|
|Slow adoption. Cost, heat, wearability or training burden restrict use.|Managed rooms and tablets dominate. Offline access, repair, export and local identity matter. Fixed regional GPU capacity is risky.|Specialized schools renew while broad active use stagnates. Renewals might cover hardware service alone.|
|Moderate adoption. Different device families coexist.|Learners move between phones, headsets and desktops. Cross-device checks, shared revisions and recovery matter.|Repeated transfers and paid maintenance across terms. One engine may already absorb the differences.|
|Rapid adoption. Comfortable devices and sustained use become common.|Frequent shared work raises synchronization, privacy, delegated identity and support requirements.|Growth in repeat third-party use and spending. Bundled OS services might capture most of the value.|

R14 examines one to three years, three to five, five to ten and beyond ten years. Nearer questions include repeat use after initial novelty. Later questions include whether device changes preserve authorization and context. Uncertainty grows when a scenario requires simultaneous progress in optics, networking, platform policies and purchasing behavior.

## 14. Technical limitations

Lightweight AR glasses face competing demands for brightness, useful viewing area, battery capacity and heat management. Better networking does not change lens efficiency. Persistent mixed reality also depends on reference stability after a room changes. A fast but incorrect match can be worse than an explicit request for confirmation. Assistive access, bystander privacy and the ability to decline capture are part of usability across scenarios.

## 15. Research evidence and uncertainty

IDC’s broad Q2 2026 group included 70.3% display-less audio glasses (A23). Counterpoint’s Q3 2026 public summary showed different directions for VR and AR units (A19). Different periods and baskets limit comparisons. Ask for repeat task completion among comparable users, accessible developer functions and spending on independently supplied services. A shipment count supplies none of those directly.

A24 and A25 are partially verified in R1. Their use here is limited to the existence and direction of optical research. Read the [evidence audit](../04-evidence/evidence-verification-report.md) before relying on any detailed performance assertion.

## 16. Relationship to NexUP

Versioned export, accessible fallback, revocable access, cost measurement and diagnosis of failed returns can be relevant across all three futures. They may be implemented by a customer, operating system or existing provider. NexNodes could be a question about coordination, NexEngine about integrations, NexWorld about shared tasks and NexHousing about private continuity. None of these possibilities commits NexUP to an implementation. A new infrastructure company would still need evidence of a distinct job and a payer.

## 17. Practical exercises

**[E14 · Paper exercise](practical-exercises/module-exercises.md)** — A fictional university consortium doubles its eyewear inventory. Most new units offer audio only. A small mixed-reality lab renews an annual maintenance agreement, while the device vendor introduces an included cross-device service. Construct slow, moderate and rapid adoption interpretations on paper. For each, give one supporting observation, one missing measurement and one rival explanation. Identify one capability useful in every interpretation.

**Expected outcome** — Reason about competing explanations without inferring developer demand from inventory or treating one scenario as inevitable.

## 18. Founder reasoning exercises

Use your E14 work. Which capability in E14 could become less valuable to an independent supplier as device adoption rises? Name one durable user need and two competing ways to satisfy it.

## 19. Knowledge assessment

Complete the five [M14 questions](assessments/module-assessments.md) independently. Use the diagram here for the architecture item. Record unresolved assumptions in the [tracker](study-tracker.md).

## 20. Module summary

Separate the persistence of a human task from the popularity of a device. A useful scenario identifies a causal chain, a conflicting explanation and a way to recognize a change. The most important uncertainty may be who controls the interface.

## 21. Completion criteria

Explain one opportunity and one reason for caution in each scenario. Distinguish actual adoption from a technical demonstration. Identify a shared capability without assuming NexUP must sell it. Leave unanswered questions for review.

## 22. References and further reading

[Verification register](../03-datasets/source-verification-register.csv) · Evidence status at the R1 review on 13 December 2026. Check claim scope and limitations before applying any example.

- A04 · [Meta — New Features for Meta Ray-Ban Display](https://about.fb.com/news/2026/09/new-features-for-meta-ray-ban-display-navigation-hologram/?noamp=mobile) · Directly verified
- A06 · [Google — XREAL AURA launches as first Android XR glasses](https://blog.google/products-and-platforms/platforms/android/xreal-aura/) · Directly verified
- A19 · [Counterpoint Research — Global AR/VR Market Insights and Development Trends, Q3 2026](https://counterpointresearch.com/en/reports/global-ar-vr-market-insights-and-development-trends-q3-2026) · Directly verified
- A20 · [Lawrence et al. — Project Starline: A high-fidelity telepresence system](https://research.google/pubs/project-starline-a-high-fidelity-telepresence-system/) · Historical but valid
- A23 · [IDC — IDC - Smart Glasses Market Share - IDC Q2 2026](https://www.idc.com/resource-center/blog/smart-glasses-growth-cools-to-35-as-meta-doubles-down-on-distribution/) · Directly verified
- A24 · [Gopakumar et al. — Full-colour 3D holographic augmented-reality displays with metasurface waveguides](https://www.nature.com/articles/s41586-024-07386-0) · Partially verified
- A25 · [Nature — Metasurface waveguides for all-day augmented reality glasses](https://www.nature.com/articles/s41586-026-11277-x) · Partially verified
- A26 · [ITU-R — IMT towards 2030 and beyond (IMT-2030)](https://www.itu.int/en/ITU-R/study-groups/rsg5/rwp5d/imt-2030/pages/default.aspx) · Directly verified
- A27 · [NVIDIA — Isaac Sim - Robotics Simulation and Synthetic Data Generation | NVIDIA Developer](https://developer.nvidia.com/isaac/sim/) · Directly verified
- A28 · [Google — Fundamental concepts  |  ARCore  |  Google for Developers](https://developers.google.com/ar/develop/fundamentals) · Directly verified
- B05 · [Apple — Building spatial experiences for business apps with enterprise APIs for visionOS | Apple Developer Documentation](https://developer.apple.com/documentation/visionos/building-spatial-experiences-for-business-apps-with-enterprise-apis?changes=latest_major) · Directly verified
- B22 · [Khronos — Khronos glTF Registry - The Khronos Group Inc](https://registry.khronos.org/glTF/) · Directly verified
- B29 · [Khronos — The OpenXR 1.1.65 Specification (with all ratified extensions)](https://registry.khronos.org/OpenXR/specs/1.1-khr/pdf/xrspec.pdf#page=913) · Directly verified
- C08 · [NVIDIA — Network Setup — NVIDIA CloudXR SDK](https://docs.nvidia.com/cloudxr-sdk/release/6/requirement/network_setup.html) · Directly verified

[Study library](README.md) · [Glossary](terminology-glossary.md)


# Spatial computing glossary

Use the linked module for mechanisms, evidence and exceptions. Each final column names a misconception to avoid.

## [M01 · Spatial Computing Fundamentals](modules/M01-spatial-computing-fundamentals.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Spatial computing | Space affects what an action means | Interaction depends on position or spatial relationships | Point at the model inlet | Registration, pose | Any 3D image qualifies |
| Augmented reality (AR) | Digital information accompanies the real scene | Virtual content overlays an observed world | A label on the pump | MR, registration | Always needs a headset |
| Virtual reality (VR) | The visible environment is simulated | Rendered views respond to a tracked viewpoint | Enter a virtual lab | Presence, pose | Requires online worlds |
| Mixed reality (MR) | Virtual objects respond to surroundings | A common usage involves sensing physical geometry for interaction | A real bench hides a virtual tool | AR, occlusion | Every vendor uses the same boundary |
| Extended reality (XR) | An umbrella for immersive modes | Groups AR, VR and related interfaces for discussion | A mixed fleet | AR, VR | A single device class |
| Presence | Feeling located in a scene | Perceptual outcome influenced by consistent cues | A student steps around a simulated bench | Latency, VR | Pixel count guarantees it |
| Registration | Lining up real and digital content | Relating content to a physical reference | Note points to inlet | Anchor, transform | Storage alone provides it |

## [M02 · AR, VR, MR and XR Hardware](modules/M02-hardware.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Pose | Where something is and which way it faces | Translation and orientation in a named frame | Head relative to bench | Transform, 6DoF | Universal coordinates |
| Degrees of freedom (DoF) | Ways movement can vary | 3DoF orientation, 6DoF adds translation on three axes | Lean to look behind a model | Pose, tracking | Rotation implies position |
| Inertial measurement unit (IMU) | Motion sensor package | Combines angular rate and specific force measurements | Estimate a rapid head turn | Tracking, drift | Measures absolute room location |
| Light detection and ranging (LiDAR) | Measure range with light | Active optical ranging supports depth estimates | Estimate distance to bench | Depth, occlusion | Identifies every object |
| Simultaneous localization and mapping (SLAM) | Learn a space while locating yourself | Joint estimation of map and pose from observations | Walk around a teaching model | Tracking, relocalization | Produces a permanent world map |
| Tracking | Follow movement over time | Update a pose from sensor observations | Keep inlet visible during motion | IMU, pose | Never loses confidence |
| Drift | Alignment error that accumulates | Estimated trajectory diverges from reference | Label slowly moves off target | SLAM, tracking | Always a network fault |
| Occlusion | A nearer surface hides a farther one | Depth or geometry determines visibility | Table hides lower pipe | Depth, rendering | Proves semantic understanding |
| Haptics | Feedback through touch | Actuator conveys a timed interaction cue | Controller buzz on selection | Input, simulation | Recreates real force accurately |
| Central processing unit (CPU) | Processor for general tasks | Executes logic, scheduling and simulation work | Advance lesson rules | GPU, frame | Always the cause of low FPS |
| Graphics processing unit (GPU) | Parallel processor | Executes graphics and compute workloads | Shade model surfaces | CPU, rendering | Fixes slow network updates |

## [M03 · Spatial Operating Systems](modules/M03-operating-systems.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Operating system (OS) | Device resource manager | Controls processes, memory, drivers and permissions | Suspend lesson on focus change | Kernel, runtime | The game engine |
| Kernel | Privileged core of an OS | Mediates access to resources and schedules execution | Allocate CPU time | OS, driver | A cloud service |
| Driver | Software connecting OS and hardware | Exposes device controls to the system | Submit graphics work | Kernel, GPU | Guarantees app permission |
| Runtime | Software supporting execution | An XR runtime manages sessions, views and timing | Obtain the next display pose | OpenXR, compositor | Always a graphics engine |
| Compositor | Combines image layers | Prepares submitted views and system layers for display | Show OS menu over lesson | Runtime, frame | Owns lesson physics |
| Entitlement | Platform-granted capability | Authorizes privileged functionality for eligible software | Enterprise camera access | Permission, OS | User consent automatically grants it |
| Middleware | Software connecting other components | Adapts interfaces or implements reusable services | Normalize selection events | SDK, runtime | Can bypass OS limits |

## [M04 · Developer Infrastructure, APIs and SDKs](modules/M04-developer-infrastructure.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Application programming interface (API) | Contract for asking software to do work | Specifies operations, inputs, results and failures | Resolve an anchor | SDK, backend | Always involves HTTP |
| Software development kit (SDK) | Tools for using a platform | Libraries, examples and tools for integration | Add a tracking provider | API, runtime | Provides every required service |
| Backend | Behind-the-scenes application services | Runs trusted state or business operations | Decide who can edit | Authority, database | Mandatory for offline use |
| Authentication | Establish identity | Validate a credential or session | Instructor signs in | Authorization, token | Automatically permits editing |
| Authorization | Decide what is allowed | Evaluate action against identity, resource and policy | Reject student edit | Authentication, tenant | Checked only at login |
| Token | Proof presented with a request | Credential with scope, audience and lifetime | Short-lived lab session | Authentication, authorization | Safe to copy into a log |
| Tenant | An isolated customer context | Boundary for data, policy and operations | Two schools sharing one service | Authorization, identity | A room name ensures isolation |
| Observability | Understand behavior from recorded signals | Correlate traces, metrics and logs to infer state | Compare permission and load phases | Testing, latency | Collecting every sensor stream |

## [M05 · Engines, Rendering and Simulation](modules/M05-engines-rendering-simulation.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Mesh | Shape built from small pieces | Vertices and faces encode a surface | Pump casing triangles | Material, scene graph | Includes interaction rules |
| Material | Description of surface appearance | Shading parameters govern response to light | Painted metal | Texture, rendering | Always an image |
| Texture | Data sampled across a surface | Image or field mapped to geometry | Warning label | Mesh, material | Extra geometry |
| Scene graph | Hierarchy of objects | Parent transforms influence child placement | Inlet rotates with pump | Transform, mesh | A database of user rights |
| Rendering | Produce a view | Convert scene data into output images | Draw a view per eye | GPU, camera | Solves physical dynamics |
| Foveated rendering | Concentrate detail in selected regions | Vary shading effort across the view | Lower peripheral work | GPU, gaze | Always needs gaze access |
| Frames per second (FPS) | Image production rate | Frames produced per unit time | 90 frames in a second | Hz, latency | An average reveals every stutter |
| Hertz (Hz) | Cycles per second | Frequency such as display refresh | 90 Hz gives 11.1 ms intervals | FPS, frame | Equals total response time |
| Digital twin | A representation tied to a real counterpart | Model linked to observations or asset state for a purpose | Record actual pump configuration | Simulation, data | Any attractive 3D replica |
| Physics solver | Computes motion under rules | Approximates constraints, contacts and integration over steps | Simulate a lever | Collision, timestep | Visual realism validates the model |

## [M06 · Cloud, Edge and Distributed Computing](modules/M06-cloud-edge-distributed-computing.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Virtual machine (VM) | A rented or local virtual computer | Virtualized hardware supports a guest OS | Run a room server | Container, IaaS | Billed only while players interact |
| Container | A packaged application environment | Isolates processes using shared OS facilities | Deploy a session worker | VM, orchestration | Provides high availability alone |
| Orchestration | Coordinate running workloads | Schedule, monitor and replace service instances | Allocate a classroom server | Scaling, container | Creates capacity without cost |
| Content delivery network (CDN) | Distributed asset caches | Replicates cacheable content near users | Deliver model revision 4 | Edge, egress | Arbitrates concurrent edits |
| Edge computing | Compute closer to use | Place workloads near clients or network access points | Regional render host | Cloud, latency | Always faster overall |
| Round-trip time (RTT) | Time to send and hear back | Elapsed request and response interval | Ping the classroom host | Jitter, latency | Same as motion-to-display delay |
| Jitter | Irregular timing | Variation in delivery intervals or delay | Uneven pose arrivals | RTT, interpolation | Only low bandwidth causes it |
| Bandwidth | Transfer capacity | Bits per unit time available to a flow | Carry a video stream | Latency, egress | More bandwidth removes distance |
| 95th percentile (p95) | A slow-end measurement | Value at or below which 95% of samples fall | Slow session startup | Latency, distribution | The worst case |
| Egress | Outbound data | Transfer leaving a service or billing boundary | Stream images to students | Bandwidth, CDN | All bytes cost the same |
| Recovery point objective (RPO) | Acceptable loss window | Target maximum age of restored state | Last minute of edits at risk | Backup, RTO | Time to restart |
| Recovery time objective (RTO) | Target time to restore service | Bound on acceptable interruption for a function | Room available within ten minutes | RPO, failover | Guarantees no data loss |

## [M07 · Spatial Databases, Networking and Persistence](modules/M07-databases-networking-persistence.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Coordinate frame | Origin and measuring axes | Reference with orientation, units and conventions | Bench-local metres | Pose, transform | Matching numbers imply same place |
| Transform | Convert between frames | Ordered mapping of points or poses | Bench coordinates to headset | Scene graph, pose | Order never matters |
| Spatial anchor | Tracked placement reference | Provider-managed relation to environmental evidence | Note relative to inlet | Relocalization, pose | A lifetime guarantee |
| Relocalization | Find a known place again | Estimate a current frame relative to prior references | Return to class tomorrow | Anchor, SLAM | Identical to reading a row |
| Visual positioning system (VPS) | Match a view to a location | Estimate pose against mapped visual features | Identify a known venue | Localization, mapping | Works equally everywhere |
| Spatial index | Shortcut for nearby searches | Narrows candidates before exact geometry checks | Find notes within a metre | Database, frame | Corrects drift |
| Authority | Decides accepted changes | Trusted owner of a state transition | Teacher controls the session | Replication, authorization | The fastest client wins |
| Replication | Keep working copies | Propagate accepted state to other participants | Students receive revision 18 | Consistency, authority | All replicas update instantly |
| Idempotence | Safe repeat effect | Reapplying the same operation preserves its resulting state | Retry an acknowledged save | Recovery, revision | Guarantees delivery |
| Interest management | Send relevant updates | Filter recipients by relevance or location | Only nearby tools update | Replication, bandwidth | Replaces authorization |
| Conflict-free replicated data type (CRDT) | Data with defined merge rules | Converges under its specified delivery and merge assumptions | Merge independent additions | Consistency, authority | Resolves exclusive ownership automatically |

## [M08 · Standards and Interoperability](modules/M08-standards-interoperability.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| OpenXR | Native XR interface standard | Common session, input and view operations | Bind select on supported devices | Runtime, extension | One binary runs everywhere |
| WebXR | Browser XR interface | Browser-mediated sessions and reference spaces | Open a web viewer | OpenXR, runtime | All browsers expose every feature |
| Universal Scene Description (USD) | Scene composition system | OpenUSD combines layers and references | Assemble a design review | glTF, scene graph | Transfers every behavior |
| GL Transmission Format (glTF) | 3D asset delivery format | Packages scene, geometry and supported materials | Export a portable model | USD, mesh | Transfers user permissions |
| Vulkan | Graphics interface | Explicit device and command control for graphics | Submit GPU work | WebGPU, OpenXR | Manages a multiuser room |
| WebGPU | Graphics and compute interface | Exposes GPU resources through a controlled API | Render in a compatible browser | WebXR, Vulkan | Replaces tracking |

## [M09 · Developer Pain Points](modules/M09-developer-pain-points.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Regression | Former behavior worsens | Comparable conditions show change against baseline | Controller works before an update | Test, configuration | Every bug is a regression |
| Incident | A bounded failure event | Related reports may share one cause and recovery window | June ARCore event | Recurrence, evidence | Every comment is an independent event |
| Telemetry | Signals about use or operation | Recorded measurements may expose behavior | Phase duration without raw motion | Privacy, observability | Removing names ensures anonymity |

## [M10 · Competitors and Existing Technologies](modules/M10-competitors.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Vendor dependency | Reliance on a supplier | Switching requires substitute access, data and integration | Rebind provider references | Portability, lifecycle | Open standards eliminate all dependence |

## [M11 · Markets and Business Models](modules/M11-markets-business-models.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Concurrent users (CCU) | Users present together | Count at a time, aggregated per billing convention | One class of 100 | Peak, average | Same as monthly accounts |
| Infrastructure as a service (IaaS) | Rent computing resources | Provider supplies compute, storage or networking | Hire a VM | PaaS, VM | Provider operates lesson logic |
| Platform as a service (PaaS) | Use a managed building block | Provider runs an application platform or service | Managed app backend | IaaS, API | No integration cost |
| Software as a service (SaaS) | Use a hosted application | Supplier operates end-user software | Fleet dashboard | PaaS, subscription | Always billed per user |
| Total addressable market (TAM) | Entire eligible opportunity | Qualified buying units times plausible annual spending | All qualifying labs | SAM, SOM | Total headset shipments |
| Serviceable available market (SAM) | Reachable portion | Filter by region, fit and supported requirements | Supported institutions | TAM, SOM | Already won business |
| Serviceable obtainable market (SOM) | Plausibly won portion | Bound by capacity, conversion and retention | Accounts a team could serve | SAM, retention | Guaranteed revenue |
| Contribution | Money left after incremental delivery | Revenue less assigned variable costs | Fee less compute and support | Margin, break-even | Net profit |

## [M12 · Technological Innovation and Differentiation](modules/M12-technological-differentiation.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Infrastructure primitive | Reusable basic operation | Stable contract consumed by multiple applications | Check an edit revision | API, dependency | Necessarily novel |
| Defensibility | Ability to sustain an advantage | Replication cost or hard-to-reproduce capability | Rights-cleared test corpus | Prior art, switching cost | A feature list is sufficient |

## [M13 · Engineering Feasibility and Resources](modules/M13-engineering-feasibility.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Proof of concept (PoC) | Demonstrate one possibility | Narrow evidence for a technical claim | One successful lab return | Prototype, MVP | Production readiness |
| Minimum viable product (MVP) | Smallest useful offer to learn from | Bounded usable product testing a customer assumption | One supported review task | PoC, validation | Excuses unsafe handling |

## [M14 · Future of Spatial Computing](modules/M14-future-spatial-computing.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Spatial AI | Inference about relationships in space | Models estimate geometry, meaning or action from context | Suggest which inlet is meant | Tracking, uncertainty | Confidence establishes truth |
| Volumetric communication | Share three-dimensional presence | Capture and reconstruct a subject for changing viewpoints | Remote lab instructor | Rendering, bandwidth | Ordinary flat video |
