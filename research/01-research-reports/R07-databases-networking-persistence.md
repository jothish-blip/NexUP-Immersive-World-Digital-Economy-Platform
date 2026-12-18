# R07 — Spatial databases, networking and persistence

**Research date** · 13 December 2026 · [Program index](../README.md)

## Research objectives

Determine how independent devices can recover the same object, agree on authorized changes and place it correctly after disconnection. Evaluate whether a new storage or networking substrate is warranted.

## Executive summary

**TECHNICAL INFERENCE · Medium.** Treat persistence as three contracts. A durable identifier locates a record. An authority decides which version is valid. A localization method places that version in a physical scene. Existing databases and transports cover much of the first two. The third depends on evidence about the environment [C24, C34, C44]. A failure investigation workflow is more plausible to test than a new database.

## Scope and methodology

Compared database primitives, transport standards, commercial replication, public localization documentation and academic privacy evidence. The worked example follows a shared annotation left on a desk. Proposed policies are analytical options. No applications or datasets were deployed.

## Foundational concepts

Think of a saved note, its revision history and a landmark. The note may survive in storage after the desk moves. Two users can retrieve identical content and still disagree about the desk's location. A virtual room can use a shared authored origin. A physical room requires a fresh relationship between each device's tracking coordinates and the landmark [C27, C44].

## Current technology landscape

|Representation|Fits|Boundary and evidence|
|---|---|---|
|Relational objects with PostGIS|Tenant, owner, revision, spatial filtering|ST_3DDWithin compares geometry in a common reference system and can use an indexed bounding-box prefilter [C24]. It cannot discover that two rooms coincide.|
|Distributed relational service|Cross-region transactions|Spanner offers external consistency [C34]. Measure commit delay and geography before using this for frequent changes.|
|Scene hierarchy and object storage|Versioned geometry, parent transforms, materials|OpenUSD layers provide composition [C06]. Resolve permissions separately.|
|Graph database or relational edges|Relationships such as containment, references and delegated rights|Analytical option for deep traversal. Check cycles, revocation and query cost before adding a second system.|
|Time-series store|Aggregate drift, latency and device health|Useful for diagnosis. Limit retention and avoid reconstructable personal traces [C35].|
|In-memory spatial grid|Fast recipient filtering|Photon Fusion demonstrates area-based replication [C32]. Visibility is a separate access decision.|

## Detailed technical analysis

### Eight independent acceptance tests for one saved annotation

|Contract|Mechanism or example|Failure despite another layer succeeding|
|---|---|---|
|Digital object persistence|Versioned asset and immutable application ID [C06 T04]|The model opens but its annotation is missing|
|Application state persistence|Durable document or reconstructed events [T02 C37]|Progress loads against a superseded model|
|Anchor persistence|Provider retains a reference under lifetime rules [B07]|Reference expires before the lesson record|
|Physical relocalization|Device matches observed features to stored reference [C44]|Valid identifier, insufficient matching features|
|Coordinate alignment|Frame transform, unit convention and known landmarks [C27]|Correct reference but mirrored application axes|
|Shared synchronization|Document listener for edits or room replication for rapid motion [T03 C32]|A late joiner sees an old revision|
|Identity and permissions|Authentication plus tenant and role policies [B27 C25]|A prior participant still has a cached copy|
|Distributed consistency|Transaction ordering or a defined merge policy [C34 C42]|Replicas eventually agree after an instructor’s intent was discarded|

A recorded observation, persisted object and authorized display have independent lifetimes. A later successful restore therefore requires evidence for each relevant row. For a purely authored VR lesson the physical reference rows may be inapplicable. Document that explicitly before comparing success rates.

### 1. Resolve space before applying a transform

A candidate record contains tenant, space, stable object ID, parent ID, schema and asset versions, local transform, anchor provider and opaque reference, map revision, owner, access policy, last accepted revision and deletion state. Keep user identity independent of temporary session IDs. Separate authorization to edit from temporary simulation control.

Under a column-vector convention, multiply device-world-from-anchor by anchor-from-object to obtain device-world-from-object. For children include each parent transform in order. Record scale units, axes, handedness, time and tracking confidence. A coordinate reference ID alone does not convert degrees into metres or establish a vertical datum. Use a documented local metric frame for a room and a surveyed transform when integrating a geographic model. Filter by tenant, site and floor before testing exact proximity.

**ASSUMPTION.** An orientation error of one degree displaces an object about 14 cm at eight metres, from 8 × sin(1°). Google advises keeping objects near anchors [C27]. A synchronized pose can be precisely wrong. Evaluate translation and angle separately, across lighting, furniture rearrangement, tracking loss and map changes. Suppress uncertain overlays and offer a list or manual alignment option.

### 2. Select consistency by consequence

|Update|Candidate rule|Failure response|
|---|---|---|
|Hand pose|Sequence, timestamp, short buffer, newest useful sample|Drop late packets and fade stale presence.|
|Exclusive grab|Authority grants a short lease with a generation checked at commit|Reject stale generation even after reconnection. Reconcile predicted movement.|
|Shared tags|A conflict-free replicated data type with explicit add/remove semantics [C42]|Show concurrent edits. Verify merge and deletion behavior across offline replicas.|
|Annotation relocation|Compare expected revision and map generation in a transaction|If either changed, request review instead of averaging incompatible frames.|
|Access revocation or ownership transfer|Serialize on trusted service and recheck authorization|Deny disputed writes during partitions. Invalidate subscriptions and cached grants.|

Convergence only means replicas eventually agree under the merge assumptions. A last-writer rule can discard valid intent. Blending rotations from two people may produce a state neither requested. A graph of relationships may require coordinated validation even when individual fields merge cleanly.

### 3. Recover a session

Begin with transactional current state and an operation ID for deduplication. If reconstruction is necessary, atomically persist the accepted revision and change record. Acknowledge after the declared durability boundary. Publish updates with gap detection. On reconnect, authenticate again, load a consistent snapshot at revision k, then apply authorized later events once by operation ID and sequence. Buffer concurrent changes during catch-up. Refresh from a new snapshot on missing history. Resolve current anchors before displaying restored objects. Treat stale local operations as proposals requiring authorization again. Snapshots accelerate recovery but schema evolution and event retention add migration obligations [C37].

## Existing technologies and solutions

ARCore Cloud Anchors use hosted feature information to resolve a shared location [C44]. Google's v1.20 history describes one-to-365-day lifetimes [C26]. Recheck current authorization mode, TTL, quota and regional terms before relying on a particular lifetime. Microsoft records Azure Spatial Anchors retirement on 21 November 2024 [C33]. Retaining an opaque provider ID alone supplies no replacement localization method.

## Architecture and technology diagrams

```mermaid
flowchart LR
  D[Device] --> A[Identity and room policy]
  A --> R[Session authority]
  R --> T[Transactional object versions]
  T --> E[Optional history and snapshots]
  R --> F[Authorized interest filtering]
  F --> D
  D <--> L[Permitted localization service]
  T --> M[Map revision and binding]
  M --> L
```

Conceptual information dependencies only. Keep physical map data separate from broadly replicated scene content.

## Industry and developer evidence

**VERIFIED FACT · High.** In a study of 55,541 VR users, five minutes of training data per person enabled 94.33% identification accuracy from 100 seconds of head and hand motion in that study [C35]. That is a cohort-specific result. It establishes that stripping names may leave identifying signals. It supplies no universal identification rate.

## Comparative analysis

|Transport or topology|Documented capability|Design trade-off|
|---|---|---|
|WebRTC data channels [C28]|Ordered or unordered messages with full or partial reliability|Useful between peers. Evaluate signaling, relay costs and trust. Full mesh requires n(n−1)/2 pair connections.|
|WebTransport [C43]|Streams and datagrams in the 30 July 2026 W3C Candidate Recommendation Snapshot|Consider browser-to-service communication. Test browser support and fallback separately.|
|QUIC DATAGRAM [C30]|Unreliable messages within a QUIC connection alongside reliable streams|Negotiate support. Choose which updates can expire. Congestion still matters.|
|Managed replication [C32]|Area-based culling in Fusion|Reduces custom relevance logic. Test engine coupling, reconnect and out-of-area state.|

**ASSUMPTION.** With 100 participants sending 64-byte updates 20 times per second, server delivery to 99 peers each requires 12.672 MB/s of outbound payload. Limiting each sender to ten recipients yields 1.28 MB/s in aggregate. Protocol overhead, retransmission, audio and assets are excluded. Dense crowds can eliminate these savings. Use hysteresis at cell boundaries and send a baseline on entry.

## Existing limitations

Durable storage cannot force a changed room to match an old map. Physical co-location alone cannot grant access. A disconnected device may retain previously authorized data after revocation. Keep offline caches minimal and bound their validity.

## Unresolved technical problems

How should a team distinguish incorrect but confident localization from stale map state? Can provider replacement preserve alignment without a fresh authorized scan? Which legal and operational constraints permit retaining enough evidence for diagnosis?

## Commercial implications

Purchasers may care about avoided site revisits and fewer failed collaborative sessions. A buyer with static VR spaces may need only ordinary application persistence. Estimate value from observed incidents × avoidable recovery cost, less integration and ongoing governance costs.

## Relevance to NexUP

NexNodes could investigate revision-aware recovery. NexEngine could expose engine-specific binding checks. NexHousing would require explicit tenancy, sharing, export and deletion controls. A cross-provider contract should disclose unsupported operations and manual re-enrollment.

## Potential opportunities

**RESEARCH HYPOTHESIS · Low.** A diagnostic record linking a pseudonymous session, map version, permission state, provider status, last revision and resolution outcome could distinguish access failure from drift without uploading imagery. Compare against native logging and a short runbook.

## Counterarguments and contradictory evidence

Existing transaction services, anchor SDKs and replication packages already provide substantial building blocks [C34, C44, C32]. A managed vendor may integrate diagnostics. Custom workflows may be too heterogeneous for a repeatable product. Retirement evidence establishes dependency risk, with no direct evidence of migration budgets.

## Technical and commercial risks

Treat maps, access graphs, physical locations and motion as sensitive. Prefer on-device processing, explicit purpose, short retention and tenant-scoped encryption. Restrict map access separately, audit exports and apply deletion to derived indexes, backups and restored replicas. PostgreSQL owners normally bypass row security [C25]. Test with non-owner application roles and denial cases. Protect API writes against retries and stale authorization. Validate identifiers, bound payloads and rate-limit joins. Obtain jurisdiction-specific review before handling biometric or bystander information.

## Research limitations

No site survey, provider parity test, privacy impact assessment, implementation benchmark or customer budget. Historical API limits require fresh checks. The study population in C35 differs from many industrial settings.

## Key findings

A successful database restore is only one test. Verify authorization, latest accepted revision, alignment and safe handling of uncertainty independently.

## Recommendations for further investigation

Use permitted test spaces and synthetic edits. Vary lighting, model version, reconnect order, duplicated requests, revoked access and service expiry. Record incorrect placements, unresolved placements, time to recover, duplicate effects and bytes retained. Compare native tools first. Stop if the service cannot materially improve diagnosis without collecting disproportionate spatial data.

## Confidence assessment

High for specified transport behaviors, lifecycle dates and the study result within its sample. Medium for the proposed contracts because device access varies. Low for defensibility and purchase intent.

## References

- B27 · [Firebase Pricing](https://firebase.google.com/pricing)

- B07 · [Cloud Anchors developer guide for iOS | ARCore | Google for Developers](https://developers.google.com/ar/develop/ios/cloud-anchors/developer-guide?hl=en)

- T04 · [Understand Firebase Security Rules for Cloud Storage](https://firebase.google.com/docs/storage/security)

- T03 · [Get realtime updates with Cloud Firestore](https://firebase.google.com/docs/firestore/query-data/listen)

- T02 · [Transactions and batched writes](https://firebase.google.com/docs/firestore/manage-data/transactions)

[Unified technology map](../02-architecture/unified-spatial-computing-technology-map.md) · [Verification register](../03-datasets/source-verification-register.csv)

[Source register and limitations](../03-datasets/source-verification-register.csv)

- C06 · [Introduction to USD — Universal Scene Description 26.11 documentation](https://openusd.org/release/intro.html)
- C24 · [ST_3DDWithin](https://www.postgis.net/docs/manual-3.3/ST_3DDWithin.html)
- C25 · [PostgreSQL: Documentation: 19: 5.10. Row Security Policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)
- C26 · [What's new in ARCore  |  Google for Developers](https://developers.google.com/ar/whatsnew-arcore)
- C27 · [Working with Anchors  |  ARCore  |  Google for Developers](https://developers.google.com/ar/develop/anchors)
- C28 · [RFC 8831: WebRTC Data Channels](https://www.rfc-editor.org/rfc/rfc8831.html)
- C30 · [RFC 9221: An Unreliable Datagram Extension to QUIC](https://www.rfc-editor.org/rfc/rfc9221.html)
- C32 · [Photon Fusion 2 | Area of Interest - Sync What Players Need](https://doc.photonengine.com/fusion/v2/video-tutorials/area-of-interest)
- C33 · [Azure Spatial Anchors - Microsoft Lifecycle | Microsoft Learn](https://learn.microsoft.com/en-us/lifecycle/products/azure-spatial-anchors)
- C34 · [TrueTime and external consistency  |  Spanner  |  Google Cloud Documentation](https://docs.cloud.google.com/spanner/docs/true-time-external-consistency?hl=en)
- C35 · [Unique Identification of 50,000+ Virtual Reality Users from Head & Hand Motion Data](https://www.usenix.org/conference/usenixsecurity23/presentation/nair-identification)
- C37 · [Event Sourcing Pattern - Azure Architecture Center | Microsoft Learn](https://learn.microsoft.com/azure/architecture/patterns/event-sourcing?WT.mc_id=DT-MVP-10953)
- C42 · [CRDT Glossary • Conflict-free Replicated Data Types](https://crdt.tech/glossary)
- C43 · [WebTransport](https://www.w3.org/TR/webtransport/)
- C44 · [Cloud Anchors allow different users to share AR experiences  |  ARCore  |  Google for Developers](https://developers.google.com/ar/develop/cloud-anchors)

---

**Continue** · [R08 · standards interoperability](../01-research-reports/R08-standards-interoperability.md) · [All reports](../README.md)
