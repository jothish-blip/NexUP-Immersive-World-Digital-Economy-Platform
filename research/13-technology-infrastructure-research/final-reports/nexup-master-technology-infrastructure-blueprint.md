# NexUP Master Technology & Infrastructure Blueprint

**NEXUP-RD-008 · 14 December 2026 · Conceptual design for founder review**

## Executive explanation

A learner sets a sample on a tray in a virtual laboratory. A week later she opens the lesson on another device. She needs the right sample, the right step and the right access. The software must decide what survived, what time changed and what she may see now. If the tray is also meant to line up with a physical bench, someone must establish whether the bench is still there.

NexUP is a proposed spatial computing technology and infrastructure company. Its long-term purpose is to make spatial applications easier to create, operate and maintain. The opportunity to investigate is whether developers repeatedly need help preserving the meaning of objects, actions and permissions across tools, time and devices. Some teams may already do this well with an existing engine and database. Reuse must earn its cost.

**The most realistic starting architecture is local and optional.** A team could check a file without entrusting assets to a service. Another could use a checked return inside its application. Neither requires a shared world. Investigate the Asset Property Check problem first, subject to founder choice. Keep persistent environments and interaction authoring independent. No product, service or interface is approved or implemented.

## One company, four proposed technologies

    People and organizations                         Developers
          ↓                                                ↓
    NexWorld        NexHousing                      External applications
    shared activity private or organizational space        │
          └─────────────┴──────────────────────────────────┘
                         choose capabilities
                ┌───────────────┴──────────────────┐
           NexEngine                            NexNodes
     observe, create, interpret          place work, accept, recover
                ↕                                  ↕
     editors, runtimes, graphics         databases, networks, providers
                         Existing OS and devices

### NexNodes · where work happens and which result counts

A local owner or delegated service receives a scoped request. It checks current permission, expected revision and request identity. One logical writer accepts each contested change, records the new state with a receipt and sends each audience only the information it may see. A returning participant asks for missing changes or a fresh snapshot. An optional scheduler can request processing elsewhere. The result must still pass an acceptance decision. A protected recovery record must survive corruption of the primary store. [NexNodes blueprint](../08A-nexnodes/nexnodes-blueprint.md)

### NexEngine · how creation becomes behavior

An author assembles a scene in an existing editor, assigns object identities and exports a permitted version. A local observation could compare what a file says with what readers expose. At runtime an adapter could translate a native selection into an allowed change such as revealing a gauge. The host handles input, drawing, audio, physics and device timing. A lasting change goes to the application’s designated owner. A rule can propose a result without gaining rights to publish it. [NexEngine blueprint](../08B-nexengine/nexengine-blueprint.md)

### NexWorld · why people might return

A group could explore, assemble, annotate and revisit a workshop. Its experience layer would handle membership, accessible interaction, communication, approved releases, reports and support. A visit ends when presence expires. Work survives only when accepted. Returning users receive an updated permitted view. A frozen room is enough for many reviews. Continued simulation requires a separate reason. [NexWorld blueprint](../08C-nexworld/nexworld-blueprint.md)

### NexHousing · how arrangements relate to places

A private digital desk could retain a layout without scanning a home. An organization could share a permitted subset. Physical placement adds an independently refreshed association with a site, map, time and sensor evidence. A moved object or revoked grant changes what can be shown. Keep an unbound digital view when permitted. Never treat an anchor or entitlement as property title. [NexHousing blueprint](../08D-nexhousing/nexhousing-blueprint.md)

## From existing foundations to a working relationship

Hardware supplies display, input and optional sensing. The operating system controls device access. OpenXR or WebXR can provide a runtime route where supported. A host such as Godot, Unity or Unreal interprets the scene and draws through graphics facilities. Blender and asset formats support authoring. A database can preserve state. A network can carry requests. None of those dependencies alone determines what a particular lesson requires. See [foundations and system diagrams](../architecture/atlas.md) and the [technical evidence review](research-coverage.md).

A developer could use NexEngine alone through a local report, NexNodes alone through a state request from native code, or both through separate documented interfaces. Neither first-party application is mandatory. Start from an existing workflow, choose the smallest capability, specify errors and supported versions, keep an ordinary fallback, verify the intended result in the actual host and preserve export and removal. The [unified design](../08E-unified-infrastructure/unified-infrastructure-blueprint.md) traces an example from revision 41 to 42.

## Six decisions carried forward from Phase 07

### 1. Authority · who can accept a change?

| Model | Version and access | Export and removal | When to decline |
|---|---|---|---|
| File owner | Creator controls version, copy and local permissions | Keep original, remove tool and discard report | Multiple parties must agree on durable changes |
| Embedded application | App controls schema, current user and transaction | App exports a consistent generation and manages deletion | Independent organizations need shared adjudication |
| Independent service | Designated writer verifies tenant, current policy and base revision | Scoped export, key and identity migration, withdrawal and backup expiry | Service custody or costs exceed the need |

Select one owner for each decision. An outage does not transfer ownership. A change of provider requires a controlled transfer. No automatic cross-product trust.

### 2. Execution · what can travel?

Use native behavior for one host. Use an adapter for a repeated mapping. Consider a portable rule only where independent implementations agree on observable outcomes. Bind objects to environment, generation and parent. Require source frame, axes, handedness and units. A proposed exchange profile could use metres, right-handed axes and Y up. Refuse unknown transforms. Require finite typed values and tolerances defined by the task. A valid number can still describe the wrong place.

Give events scoped IDs, expected revisions, explicit payloads and rule versions. Use integer ticks with a declared duration for logical time. Specify endpoint and tie order per rule. Corrected X06 applied events in (start, end] and ordered tied identifiers locally. A late action may require reconstruction or a new compensating decision. Do not silently rewrite committed effects. Exclude arbitrary scripts, unmatched physics constraints and unverified numerical equivalence. X08 covered only finite headless behavior. X09 exceeded the test bound in 12 of 24 configurations.

### 3. Computation · where should work run?

Keep immediate input and private sensing on the device. Consider a nearby cache for repeatedly used permitted content. Consider managed storage when shared authority is needed. An optional cloud job must justify queueing, transfer, privacy and cost at equal quality. X07’s small serial classifier favored local work. A fixed rule should remain available when a model cannot safely improve a decision.

A worker receives a minimal context, permitted output set, revision and expiry. Recheck all four on return and require confirmation for consequential action. Drop stale suggestions. Retry uncertain operations with the same identity, consult the receipt and repair missing views. When equal revisions disagree, freeze contested work until a trusted owner establishes a newer revision. Never resolve by last arrival. [Placement comparison](../../03-datasets/phase08-placement.csv)

### 4. Experiences · what survives a return?

A returning NexWorld group needs current membership, accepted work, moderation decisions and a valid content version. Voice and presence can expire. A returning NexHousing user may still own private preferences while organizational access has ended. Remove restricted notes from the view even if a shelf resolves. When consent or location evidence fails, unbind the physical reference. Never transfer a room scan or membership between products by default.

A public report might need restricted evidence for review. A removed asset must not reappear on backup restore. Apply current deletion and access records before every reconstructed view. Test each experience separately against simpler tools. [Six journeys](../integrated-use-cases/six-journeys.md)

### 5. Portability · what can a team take away?

A standard asset may preserve structure but omit application expectations. A portable record should include stable IDs, parentage, versions, units, rules or accepted results and explicit omissions. A proprietary anchor may need reacquisition. Keep original files, dependency pins, notices, permitted use and support windows. If a provider retires a capability, freeze affected writes, migrate a copy, verify equivalence, transfer authority, revoke old access and document losses. Stop if required rights or semantics cannot transfer. [Standards](../../03-datasets/phase08-standards.csv) · [Ownership decisions](../../03-datasets/phase08-ownership.csv)

### 6. Dependable operations · what happens on failure?

| Alternative | Availability and loss assumption | Monitoring and recovery | People and failure cost |
|---|---|---|---|
| Local | Device may be unavailable. Changes after last recoverable copy may be lost | Detect invalid generations. Check separate copy and restore with current permissions | Owner or local support. Rework and possible loss of work |
| Managed | Shared writes pause if owner cannot be reached | Track receipt delay, rejected restores, backup age, denied views and grant freshness. Recover store, assets and policy together | Service owner and incident backup. Disrupted sessions and support load |
| Multi-region | One site may fail. Replication lag bounds recoverability only if measured | Monitor lag and owner identity. Disable former writer, restore separately and reconcile effects before reopening | Staffed rotation, security and independent review. Duplicate work, interruption and exposure |

Define recovery time as tolerable interruption and recovery point as tolerable loss of accepted history. A hypothetical 15-minute backup interval cannot guarantee 15 minutes of loss if copies fail. A hypothetical two-hour interruption affecting 12 staff at $50 per hour costs $1,200 of time before remediation. No service level has been measured. Real devices, separate recovery credentials and independent operators remain necessary for claims beyond local fixtures.

## Security across all paths

Treat content, callers, worker results and restored records as separate trust boundaries. Limit local parsing, review software provenance, authenticate both actor and application, check intended audience and isolate tenants. Protect data in transit and at rest. Restrict keys, logs, backups and sensitive spatial data. On an incident, suspend affected operations, preserve limited evidence, reassess permissions and verify the recovered view before reopening. X13’s earlier disclosure and V03’s history replacement show why internal consistency alone is insufficient. [Controls and residual risks](../../03-datasets/phase08-protection.csv)

## What to own and what it would take

Integrate established engines, databases, identity, networking and backup facilities. Candidate specialized work includes typed intent observation, version-aware return decisions and bounded rule mappings. No proprietary novelty is established. Compare presets and scripts, native saves, host components and managed rooms before maintaining anything custom.

| Planning scope | Illustrative build hours | Base one-time economic cost | Base monthly economic cost |
|---|---:|---:|---:|
| Local comparison | 100–300 | $9,700 | $250 |
| Small hosted service | 600–3,000 | $87,500 | $5,280 |
| Regional operation | 5,000–30,000 | $1,000,000 | $86,800 |

These scope assumptions use different labor rates and include assumed labor value. They exclude substantial product and commercial work. No purchase or hiring is authorized. An early comparison might need an artist, tools engineer and independent review. A live service would also require backend, security, reliability and support coverage. Field claims need calibrated hardware, site permission and specialist evaluation. [Resource assumptions and arithmetic](../engineering-planning/scenarios.md)

## Decisions that remain open

1. Can a repeat problem survive equally capable ordinary remedies? Preserve DV1 and separate buyer evidence. No qualified responses exist.
2. Which operations really need an independent authority, what loss is acceptable and who can arbitrate conflicts? Without answers, keep the local owner.
3. Which users need a shared world or physical association? Require meaningful return, safe operation and accessible alternatives before committing.
4. Can an independent developer install, upgrade, export and leave? X14 supplies synthetic evidence only.
5. Can a maintained service cover incident, moderation, support and exit costs? [Phase 09 questions](phase-09-research-handoff.md) remain unstarted.

The founder still controls selection, study authorization, experimental scope, technical acceptance, investment and release. The [limitations](research-limitations.md) and [program roadmap](../../00-program/master-roadmap.md) govern interpretation. No later phase is triggered by this document.
