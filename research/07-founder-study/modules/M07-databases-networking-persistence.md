# M07 · Spatial Databases, Networking and Persistence

[Previous module](M06-cloud-edge-distributed-computing.md) · [Study library](../README.md) · [Next module](M08-standards-interoperability.md)

## 2. Related research report

[R07 · Spatial Databases, Networking and Persistence](../../01-research-reports/R07-databases-networking-persistence.md)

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

Complete **E07** in [module exercises](../practical-exercises/module-exercises.md) on paper. Separate confirmed state from pending changes, physical verification and permission.

## 18. Founder reasoning exercises

Compare a private workspace with a shared lesson. Which changes may merge, and which require an exclusive decision?

## 19. Knowledge assessment

Use the five prompts under **M07** in [module assessments](../assessments/module-assessments.md). Explain your assumptions before consulting any solution.

## 20. Module summary

Name the object, the approved revision, the physical reference and the current user rights independently. Never infer the last three from a successful file read.

## 21. Completion criteria

Trace both possible commit orders in E07, explain the transform example without notes, attempt the questions and identify a failure that a database cannot repair.

## 22. References and further reading

[Source verification register](../../03-datasets/source-verification-register.csv) · Citations refer to the 13 December 2026 research snapshot. Check status and scope before generalizing.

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

[Previous module](M06-cloud-edge-distributed-computing.md) · [Study library](../README.md) · [Next module](M08-standards-interoperability.md)
