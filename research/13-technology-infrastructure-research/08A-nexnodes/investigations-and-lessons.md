# NexNodes · twelve investigations and founder lessons

Read M06 for computing and M07 for shared records. Follow a practical example throughout. Two students arrange a virtual laboratory, close it, then return from different devices. A room is a named unit of shared work. State means its recorded facts. An authority decides which changes count. The following NexNodes decisions are hypothetical. Evidence codes identify earlier reports, measured work and the source register. The revision lines are memory aids, and answers are separate.

## 08A.01 · Cloud Computing Architecture

Cloud computing rents capacity on demand. Picture renting workshop space with a choice between an empty room and a staffed facility. A physical server supplies processors, working memory and disks. A virtual machine gives a tenant a separate operating system on that hardware. Containers package applications that typically share a host kernel. Infrastructure as a service rents resources such as virtual machines. Platform as a service runs application deployments while the provider handles more of the operating environment.

A region is a geographic hosting area. Multiple availability zones within it let designers separate failures. [AWS documents the grouping](https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-availability-zones.html) (NA01). An application using a single writer still needs a recovery plan. Storage services can hold models while computing services handle short invitations or a long-lived room process. Those workloads have different lifetimes and quotas (R06, C21).

**Lab decision.** For one student, keep the file local. For cross-device return, compare a managed database and asset store with a rented machine maintained by the school. Managed operation saves patching effort but adds transfer costs and migration constraints. NexNodes might supply the rule for accepting a versioned lab save. Owning hardware would require enforceable control needs or sustained utilization sufficient to fund facilities, redundancy and staff.

**Remember** — Renting space still leaves someone responsible for the contents. **Check** — Why might two zones fail to protect a saved lesson?

## 08A.02 · Edge Computing

The edge is computing near the user, such as a school server or nearby provider site. A branch library can lend a popular book faster than a distant archive. Latency measures waiting time. Bandwidth limits how much can cross a link per second. A nearby server with a long queue can lose to an idle distant one.

    Proposed placement with existing device, cache and remote storage
    Head movement → device runtime → immediate local view
    Model request → nearby versioned cache → origin on miss
    Accepted change → optional NexNodes check → remote record

Keep head movement and private sensor processing local when resources allow. A device may overheat or lack memory. Cache permitted immutable models near the class using an ordinary delivery network such as CloudFront (C40). Keep protected access checks current. Reserve remote capacity for shared records or heavy jobs that tolerate delay. Offline users can draft changes but cannot declare a shared change accepted.

**Decision.** NexNodes should compare upload, queue, compute, return and freshness checks at equal output quality. Drop the edge tier if a cold cache or failed route erases savings (Q22). **Remember** — Count the whole journey. **Check** — Why can faster processing still give a slower response?

## 08A.03 · Distributed Systems

Several computers cooperate by passing messages and replicating records. Copies help reads survive failure. Consistency governs which decisions different readers may observe. Availability concerns whether requests receive useful service. Imagine two reception desks issuing a single lab key when their phone line fails. Both cannot promise exclusive possession while granting it independently.

| Model | Coordination | Relevant limit |
|---|---|---|
| Centralized | One app or server assigns the next revision | Failure pauses shared writes |
| Managed distribution | One operator runs replicas, possibly using a voting majority to select a writer | A disconnected minority may have to wait |
| Independent operators | Separate institutions agree on signers, ordering, disputes and removal | Conflicting authority and delayed revocation carry governance cost |

A revision is a version number assigned at acceptance. Network arrivals can be late or reordered. A logical writer can serialize moves and reject stale requests. During a handover a higher leadership generation must invalidate the old writer at storage. Otherwise both can accept conflicting moves. S07 and X10 favor comparing an existing managed room or database before independent operators. Require documented refusal of common control and a viable dispute process to revisit that choice.

**Remember** — Two regions can share one operator. **Check** — What should a disconnected replica do with a request for exclusive control?

## 08A.04 · Computing Resource Management

A scheduler assigns queued jobs to machines like a dispatcher assigning deliveries to vehicles. The CPU handles general instructions. A GPU performs many similar operations in parallel. Working memory holds active data. Storage persists inputs and results. Scheduling must consider all four. A job can fit the processor budget yet exhaust memory.

For a batch of model previews, NexNodes could estimate memory, cap each school's active jobs, reserve capacity for interactive work and cancel expired jobs. Queue retry needs a stable job identifier to avoid billing twice. Separate worker identities, storage permissions and per-tenant limits reduce interference. A quota alone cannot isolate confidential inputs.

A local worker pool is simplest for predictable small jobs. Managed queues reduce administrative work for bursts. [Kubernetes resource requests and limits](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/) (NA02) provide placement and consumption controls with cluster maintenance costs. Compare rented GPU time against CPU processing at equal quality and cost per useful result, including idle time and transfers. A fleet needs sustained demand and staff (Q22).

**Remember** — Cheap jobs that expire still consume resources. **Check** — Why cap background previews during class?

## 08A.05 · AI Infrastructure and Processing

A model maps inputs to predictions. Training adjusts its parameters using examples. Inference uses those parameters on a new case. Think of a tutor learning from past lessons, then offering a hint. The hint can be wrong even when it arrives quickly.

X07 used a tiny nearest-centroid classifier, matching each input to its closest class representative. With no added delay, historical median request time was 0.002437 ms locally versus 0.083625 ms split. All variants classified 96 of 96 requests correctly. Serial distribution missed the speed objective. This says little about large models, sustained parallel queues or a real wide-area connection.

    Proposed optional NexNodes path over an existing inference runtime
    Allowed fields + revision + expiry → local model or permitted worker
    → proposed hint → current policy and context check → user choice
    → ordinary NexEngine action request, or discard

Local inference preserves offline use. Remote inference can admit a larger model but discloses inputs and incurs variable fees. Separate workers can process independent requests. Splitting one request adds intermediate transfers. Exclude personal maps unless necessary and permitted. Bind a suggestion to the current task, model version and recipient. Discard stale outputs, constrain possible actions and offer human override and ordinary rules. Require better task outcomes after error, latency and privacy costs before adding AI (Q20).

**Remember** — A prediction grants no permission. **Check** — What if a correct hint arrives after the lesson changes?

## 08A.06 · Spatial Data Storage

A database organizes records. Object storage holds large files by key. A spatial index narrows searches by location, like a library floor map pointing to relevant shelves. A scene graph describes relationships such as a vial attached to a tray. An index answers “what is nearby?” while the graph helps explain “what moves with the tray?”

| Existing approach | Useful role | Boundary |
|---|---|---|
| SQLite relational tables | Check identities, relationships and accepted revisions together | A local file does not coordinate disconnected owners |
| Firestore documents | Group related fields for remote access | Transaction retries require care with effects, and transactions need connectivity (T02) |
| Versioned object store | Hold meshes, textures and exports by stable reference | Publishing the reference before the file is readable risks a broken scene |
| Spatial database or tree index | Narrow candidate objects for a regional query | Recheck exact geometry, permitted visibility and coordinate frame |
| Event history | Explain changes by replay | Old operations require interpretable versions and retention rules |

NexNodes could describe a lab item using environment ID, permanent object ID, parent, units, reference frame, pose, asset version and record revision. A pose combines position and orientation. Detect missing parents and cycles before publication. A changed display name should leave identity intact. Compare ordinary queries first. Require a repeated spatial query bottleneck before adding an index. X05 supplies no case for a new database engine.

**Remember** — Coordinates require a reference. **Check** — Why can two objects with identical local positions appear apart?

## 08A.07 · Persistent Environments

Persistence means information survives a session. A snapshot captures a complete arrangement, like a photograph. An event log records moves, like a notebook. A checkpoint labels a known recovery point so the next session can start from that snapshot and apply only later accepted events.

    Proposed return using a database or versioned files
    Save → commit lab ID, revision, object graph and history boundary
    Reopen → validate schema → rebuild relationships → replay later moves
           → apply current rights → expose a limited NexEngine view

A schema defines expected record fields. Migrate an older lab on a copy, verify units and relationships and keep the prior generation until acceptance. Refuse unknown newer schemas. An interrupted session may contain drafts that must remain separate from the accepted checkpoint. X05 supports controlled single-writer recovery. X13 required restricting visible identifiers even when restored values looked correct.

A remembered timer can store a deadline and calculate the result on return. If an action must affect other users while everyone is absent, a scheduler or explicit catch-up policy is needed. X06 and V01–V02 support limited replay with retained action identities. They do not settle late events. Prefer a deadline when equivalent and protect against untrusted clocks.

**Remember** — Saving an activity does not run it. **Check** — When would a deadline alone fail?

## 08A.08 · Real-Time Networking

A network moves pieces of information called packets. Live interaction values freshness. Background transfer values completeness. Imagine a spoken update about a moving pointer and a signed attendance register. An old pointer can be skipped. Losing a recorded submission changes the outcome.

TCP provides an ordered reliable byte stream while the connection works. Loss can delay subsequent bytes. UDP carries separate datagrams without built-in delivery or ordering guarantees. HTTP suits model downloads and request–response operations. WebSocket supports a persistent two-way message stream. WebRTC can link peers, sometimes through relays, and its [data channels](https://www.rfc-editor.org/rfc/rfc8831.html) allow different ordering policies (C28). Direct communication reduces some server traffic but complicates connectivity and privacy.

    Proposed NexNodes model using existing transports
    Client → protected HTTP → versioned model or permitted snapshot
    Client ↔ WebSocket room → numbered requests and receipts
    Peer ↔ optional WebRTC channel ↔ peer → expiring pointer only

After interruption, reconnect with current credentials, report the last accepted revision and retrieve missing changes or a complete snapshot. Bound pending messages, expire old pointer positions and retry durable requests by identity. Use ordinary client-server operation unless real network evidence favors peers (Q12). No delay target has been demonstrated.

**Remember** — Receipt of bytes cannot prove a save. **Check** — Which of a pointer update and a submission requires durable confirmation?

## 08A.09 · Data Synchronization

Synchronization brings copies toward an agreed state. Think of two students revising the same diagram. If both start from version 5 and place the same object differently, the second edit needs a decision. A client can submit its expected revision. The writer accepts one matching edit atomically, records the request identity and returns a receipt. A repeated identical request can reuse its result after authorization. A reused identity with different content must be refused.

[Colyseus](https://docs.colyseus.io/state) (NA04) puts room mutation on the server. The Photon Fusion 2 sample (RC02) illustrates requesting control during a grab. Firestore transactions (T02) suit record edits if retry handling is safe. Ordinary replication may suffice for live positions. Independent tags can sometimes merge by union, but that rule could reinstate a removed grant. Keep exclusive moves and permissions under explicit authority.

Corrected X10 challenges rose from 6/10 to 10/10, including expected failures. Two copies at revision 5 held 10 and 99. Repair at 5 left them split. An authoritative 6 settled the fixture. Quarantine equal-version disagreement, preserve both observations and request a newer adjudicated revision. Re-fetch after lost repair. A number alone cannot prove a writer's legitimacy.

**Remember** — Equal counters can hide different content. **Check** — Why is inventing revision 6 locally unsafe?

## 08A.10 · System Recovery

Recovery restores a trustworthy working state after a crash, corruption or outage. Like a bank balancing a statement against receipts, the reader needs a starting balance, continuous history and proof of where to stop.

- **Device.** Keep an earlier complete local generation until the next transaction commits. After interrupted writes ignore partial output and preserve unresolved drafts.
- **Application.** Check schema, object graph, checkpoint, tail count, consecutive revisions, final revision and digest. Reject missing events. V03 bound previously unchecked event bytes into the recovery record. V01 preserves same-time actions in a declared order. V02 persists accepted identities and arguments with the time cursor. Refuse unknown late actions until replay or compensation is specified.
- **Service.** Retain separate backups with tested access and key recovery as future requirements. Restore into isolation, reconcile deletions and permissions, verify counts and known examples, fence the old writer and then redirect traffic. Migration also needs a portable export and reversible cutover before retiring the original.

A digest is a compact fingerprint. It helps detect an accidental edit. A privileged writer can replace both history and fingerprint. Require a separately protected trusted reference to detect replacement, including rollback to an older valid copy. Ordinary database recovery is the first comparison (X05, X06). Extra history earns its cost only for explicit audit or reconstruction needs.

**Remember** — A replica may copy corruption. **Check** — What evidence must exist outside a writer's control?

## 08A.11 · Infrastructure Security

Authentication establishes identity. Authorization determines whether that identity may perform this action now. Imagine a valid school badge with no permission to inspect another class. A tenant is the organization whose information and access rules must stay separate. [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final) rejects trust based solely on network location (NA05).

    Proposed boundaries using existing identity and key services
    External app or NexWorld or NexHousing → encrypted connection
    ── caller boundary ── verify identity, tenant and allowed action
    Scoped NexNodes worker → current policy → limited record or denial
    ── storage boundary ── tenant-filtered data and encrypted backups
    Separate operator access → audited support decision → minimal view

Developers need scoped credentials and documented deletion. First-party clients need the same checks and explicit consent for sensitive spatial data. Operators need separate service identities, managed secret storage, key rotation and restricted emergency access. Verify package provenance, pin dependencies and review updates. Avoid raw maps and private IDs in logs. Monitor unexpected access and export volume. On suspected exposure, isolate the affected scope, revoke credentials, preserve restricted evidence, assess impact and verify recovery before reopening.

X12 and X13 cover synthetic permission and output cases. Their process boundaries cannot prove service isolation. Prefer established identity providers. Reject a shared deployment if required tenant separation cannot be demonstrated.

**Remember** — Check outputs as well as requests. **Check** — How can an apparently harmless event label disclose private activity?

## 08A.12 · Scalability and Reliability

Vertical scaling adds power to a machine. Horizontal scaling adds machines. A load balancer distributes work, like directing classes to separate labs. Adding rooms does little for one crowded experiment that everyone must edit in sequence. Keep a single decision owner per room and route unrelated rooms separately. Cache immutable assets, reserve headroom and isolate noisy tenants.

**Illustrative arithmetic only.** Assume 10 participants per room, each producing 5 updates per second of 100 bytes each, forwarded individually to the other 9 participants. One room receives 50 messages per second and sends 450, or 45,000 payload bytes per second. At 100 identical rooms this becomes 4.5 MB/s outbound. One room with 1,000 participants instead implies 499.5 MB/s under the same assumptions. Headers, encryption, retries, compression and filtering are excluded. Consider relevance filtering before additional hosts. These are traffic demands, never server ratings.

Local operation relies on device recovery. A managed service adds provider failures and shared monitoring. Multiple regions add replica lag, failover coordination and staffing. Track join success, accepted-save latency, restore age and unresolved conflicts. An illustrative 99.9% time availability objective permits 43.2 minutes unavailable in a 30-day month. It says nothing about lost work. Set a separate recovery time and acceptable data-loss window with users. S07 and X10 cannot establish either.

**Remember** — Participants per room matter as much as total users. **Check** — Why might a second region increase failure risk?

[Separate answers](../founder-notes/answers.md) · [Evidence guide](../final-reports/research-coverage.md) · [Blueprint](nexnodes-blueprint.md)
