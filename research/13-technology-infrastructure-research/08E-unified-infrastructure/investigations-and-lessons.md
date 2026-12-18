# Unified infrastructure · investigations and founder lessons

All NexUP applications here are hypothetical. A host is the application running the experience. State means recorded facts. The authority decides which changes count.

## 08E.01 · System context

Architecture assigns work and determines what can fail independently. A runtime connects a running application with device capabilities. Think of a building with private rooms and optional shared utilities.

**Example and mechanism.** A tablet draws a scene through its host engine. An embedded check uses the local file. A hosted room adds a remote decision owner. A future regional network could assign different rooms to nearby sites.

**Proposed Unified infrastructure decision.** Leave shared services optional. A shared service facilitates agreement but adds outage, migration and custody risk. Distribute only after evidence that one site fails a stated need. A third-party app can buy one function independently of either experience.

**Review.** Leave shared services optional. Compare with Device OS, OpenXR, Godot and managed databases. Prior material and documentation · R03 S01 DUAL · M03.

**Research gap.** Which workloads require independent hosting?

**Check yourself.** Which layer can disappear during an offline preview?

## 08E.02 · Communication contracts

A request asks for work. A response reports acceptance or failure. An event describes an accepted change so other components can react. Think of a numbered order and a collection receipt.

**Example and mechanism.** NexWorld asks NexEngine to interpret a move. NexNodes could check the expected revision and current role, commit the result then publish a notification. A lost notification leads to a state request. NexHousing subscribes only with specific consent, never by default.

**Proposed Unified infrastructure decision.** Keep decisions separate from notification. Direct calls are simple but block on their dependency. Asynchronous delivery tolerates delay yet permits duplicates. Reuse the original operation identifier after uncertain completion. Never assign authority by arrival order.

**Review.** Keep decisions separate from notification. Compare with Library calls, HTTPS and WebSocket. Prior material and documentation · X10 V02 X13 · M07.

**Research gap.** What retry windows are safe per action?

**Check yourself.** Can a disconnected client infer failure?

## 08E.03 · Information architecture

A schema names fields and meanings. Stable identity lets a reference survive a rename. A revision distinguishes successive accepted changes. Think of a catalogue number and an edition.

**Example and mechanism.** An environment contains object IDs, parent links, local position and frame, rule versions and a policy reference. A separate restricted binding relates the frame to a site. An old reader can display known safe data but must refuse edits involving unknown semantics.

**Proposed Unified infrastructure decision.** Partition records by authority and sensitivity. A single file simplifies copying but may leak a map. Export a filtered package with units, schemas and omissions. Stage migration on a copy, compare intended relationships, preserve a rollback point and propagate deletion across restored copies.

**Review.** Partition records by authority and sensitivity. Compare with glTF, SQLite and PostgreSQL. Prior material and documentation · R08 X11 X13 · M08.

**Research gap.** Which schema changes preserve meaning?

**Check yourself.** Why keep a frame identifier?

## 08E.04 · Developer integrations

An interface tells a caller what to supply, what comes back and how errors are represented. A kit adds tools and examples. Think of a socket with a documented rating.

**Example and mechanism.** An artist selects exporter settings and pins a reader pair. A local command checks one field. A host library may later validate a restore. A service client must handle expired access, conflicting revisions and network failures. Document setup, errors, upgrades and removal for each.

**Proposed Unified infrastructure decision.** Adopt the least binding interface. A local command is removable but incurs startup. A plugin offers live feedback but tracks host versions. Require independent setup, change, export and removal before expanding. X14 used synthetic clients.

**Review.** Adopt the least binding interface. Compare with Command line, native plugin, SDK and HTTP API. Prior material and documentation · X14 S13 X01 · M04.

**Research gap.** Can independent teams integrate and leave?

**Check yourself.** When is an SDK excessive?

## 08E.05 · Trust and privacy

A trust boundary is a crossing where data or claims require fresh checks. Classification determines how carefully a record must be handled. Think of a reception desk between public and staff rooms.

**Example and mechanism.** An uploaded model enters a restricted parser. A request enters a tenant-specific policy check. An AI hint gets only an allowed step. A response passes an audience filter. Store a minimal decision trace without a room scan.

**Proposed Unified infrastructure decision.** Verify inputs and outputs independently. Isolation limits propagation but cannot rescue wrongly classified data. Review package origins, updates and revocations. Stop exports on suspected exposure, preserve restricted evidence and reassess affected people before reopening.

**Review.** Verify inputs and outputs independently. Compare with OS isolation, encrypted transport and managed keys. Prior material and documentation · NA05 X02 X13 · M04.

**Research gap.** Can tenant isolation withstand independent review?

**Check yourself.** Why review the response after checking the request?

## 08E.06 · Identity and access

Authentication establishes who is acting. Authorization decides whether that actor may perform this action now. Think of a staff badge plus a current shift assignment.

**Example and mechanism.** An organization admits a developer, registers an application and assigns a service identity. A signed-in user joins a room as reviewer. A server checks intended audience, organization, membership, room, object and operation. Log the policy version and outcome. Revoke subscriptions and reassess pending changes when the role ends.

**Proposed Unified infrastructure decision.** Share identity proof, localize permissions. Central sign-in reduces repeated enrollment but concentrates recovery risk. An old grant cannot restore home access. Disconnect sensitive operations when policy freshness cannot be established.

**Review.** Share identity proof, localize permissions. Compare with Account directory and OAuth access tokens. Prior material and documentation · NE02 X12 ND04 · M03.

**Research gap.** How fast must revocation propagate?

**Check yourself.** Does control of an application imply control of user content?

## 08E.07 · Capacity and scaling

Capacity means completing useful work within a time and resource budget. A queue holds pending work when arrivals outpace workers. Think of a checkout line growing faster than service.

**Example and mechanism.** Twenty participants sending five 200-byte updates per second generate 20,000 input bytes per second. Relaying each to nineteen peers implies 380,000 payload bytes per second before protocol costs. Restrict recipients by relevance before adding servers.

**Proposed Unified infrastructure decision.** Model hot rooms separately from total accounts. Partitioning distributes independent rooms but cannot split a contested object without coordination. Measure tail delays, recovery bursts and cost per useful task before adopting a more complex layout.

**Review.** Model hot rooms separately from total accounts. Compare with Queue, worker and partitioned rooms. Prior material and documentation · R06 X10 · M06.

**Research gap.** Where does contention first dominate?

**Check yourself.** What changes when twice as many people share one room?

## 08E.08 · Dependency ownership

Ownership here means responsibility for design and maintenance. External licences determine separately what may be redistributed. Think of a workshop using rented machinery and its own drawings.

**Example and mechanism.** A studio keeps its object mapping while changing database providers. Export state, identifiers, policy references and format versions. Compare reconstructed behavior and record what cannot travel before retiring the old service.

**Proposed Unified infrastructure decision.** Preserve an exit path for each critical dependency. Managed tools save operations but may impose incompatible terms or formats. Track support windows, transitive packages and exit costs. A documented format alone cannot recreate provider-specific behavior.

**Review.** Preserve an exit path for each critical dependency. Compare with Engine plugins, storage providers and standards. Prior material and documentation · R08 R10 S15 · M10.

**Research gap.** Which provider contracts allow exit?

**Check yourself.** What can remain locked in after exporting geometry?

## 08E.09 · Build versus integrate

An integration connects existing systems. A specialized component owns a missing behavior whose value merits maintenance. Think of buying a scale and designing a specific inspection procedure.

**Example and mechanism.** A format validator can check structure. A team can add expected lesson properties using a script. Compare that script with a reusable two-reader report under the same information and maintenance budget.

**Proposed Unified infrastructure decision.** Build only against a demonstrated gap. A custom check can express team intent yet lose to a shared preset. Reject a replacement engine when a narrow adapter meets the same requirement. Independent users must benefit after maintenance is included.

**Review.** Build only against a demonstrated gap. Compare with Validators, native components and adapters. Prior material and documentation · X01 S04 Q08 · M12.

**Research gap.** Do native controls already suffice?

**Check yourself.** Does passing a format check prove application intent?

## 08E.10 · Engineering responsibilities

Engineering requires people who design a change, review its effects and recover failures. A runbook describes who does what during an incident. Think of a theatre crew with a stage manager and understudy.

**Example and mechanism.** An artist defines expected assets. A tools engineer maintains adapters. A reviewer checks exit and negative cases. A hosted change adds a backend owner, security review and an on-call rotation. A physical feature adds device and perception specialists.

**Proposed Unified infrastructure decision.** Assign operational duties before shared use. A small team can learn quickly but may lack independent review or relief coverage. Pause service commitments when critical duties have no backup. Founder study does not confer operational readiness.

**Review.** Assign operational duties before shared use. Compare with Issue tracking, version control and runbooks. Prior material and documentation · R13 S16 · M13.

**Research gap.** Who independently covers each critical duty?

**Check yourself.** Who decides whether an ambiguous import is acceptable?

## 08E.11 · Resource accounting

A one-time cost establishes a capability. Recurring costs keep it usable. Economic cost includes the value of unpaid time. Think of buying a projector versus staffing each showing.

**Example and mechanism.** A borrowed machine may require no new cash. At an assumed $50 per hour, 180 hours still consume $9,000 of time. Add equipment, review and recurring support separately. Estimate hosted traffic, retained copies and incident cover under different workloads.

**Proposed Unified infrastructure decision.** Separate assumptions from procurement. Unit estimates expose major drivers but are unreliable without workload and supplier terms. A small hosting bill can hide large support obligations. Compare total costs for the same service level.

**Review.** Separate assumptions from procurement. Compare with Local workstation, hosted compute and storage. Prior material and documentation · R13 CV-06 S16 · M11.

**Research gap.** What are actual usage and supplier terms?

**Check yourself.** Is donated labor free in a feasibility comparison?

## 08E.12 · Conditional expansion

Expansion adds obligations when multiple users depend on a stable promise. Different capabilities can grow independently. Think of adding a shared workshop only when teams need it.

**Example and mechanism.** A repeated file check might justify a toolkit. Separately, recurring save failures could justify checked local returns. A shared owner is sensible only when independent parties need agreement. Physical return needs calibration even if digital return succeeds.

**Proposed Unified infrastructure decision.** Treat each expansion as a new decision. Reuse can lower duplication while increasing compatibility obligations. Compare a native or managed substitute each time. Require voluntary repeat use and a funded maintenance path. Stop an experience independently if it lacks value.

**Review.** Treat each expansion as a new decision. Compare with Plugin ecosystems and managed services. Prior material and documentation · R14 DUAL X14 · M14.

**Research gap.** What separate evidence supports each expansion?

**Check yourself.** Does a popular local check justify operating shared worlds?


[Separate answers](../founder-notes/answers.md) · [Evidence guide](../final-reports/research-coverage.md) · [Blueprint](unified-infrastructure-blueprint.md)
