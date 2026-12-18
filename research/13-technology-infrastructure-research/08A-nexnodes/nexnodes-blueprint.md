# NexNodes Technology & Infrastructure Blueprint

**Proposed design for review.** NexNodes could help application developers decide where work runs, which changes are accepted and what survives an interruption. A team should be able to restore one application without joining a NexWorld session or uploading a NexHousing map. A file-only NexEngine check needs none of these services.

## The developer promise worth investigating

An application developer could ask, “Can I restore the last accepted laboratory arrangement for this student, explain which moves counted and transfer it to another provider?” Ordinary storage handles bytes and transactions. The potentially reusable work concerns parent relationships, spatial reference versions, permission changes, late actions, mismatched clients and explaining why a return was refused. S07 gives this direction conditional standing. X14 supplies no independent adoption evidence.

## Complete conceptual path

    Existing host application, optional NexEngine adapter
         │  read view, submit change, request job, export
    ─────┼──── local library or protected network boundary ─────
         ↓
    Proposed NexNodes request checks ← existing identity and key services
         │  tenant, user, environment, permission, limits, expiry
         ├→ read permitted revision → minimize fields → return view
         ├→ change request → one logical writer ← current rules and grants
         │                        ↓
         │             atomic revision, receipt and history cursor
         │                        ↓
         │             filtered updates → reconnect and repair
         └→ optional scheduler → device, edge or cloud worker
                                    ↓
                         expiring suggestion → check again before change

    Existing stores under the decision path
    SQLite or managed database ↔ manifest → versioned asset objects
        ↓
    Separate backups and trusted checkpoint → isolated restore → review

    Across all paths → minimal metrics, access review, export and deletion

Optional paths can be omitted. A local owner can use a file and the operating system's access controls. Network service boundaries require separate identity verification and operations. This diagram offers no implemented interface.

## Division of work

| Potential developer request | Proposed NexNodes obligation | Caller or existing system obligation |
|---|---|---|
| Restore a room | Validate generation, object identities, parent links and current visibility | Host interprets assets, units and display. A device verifies physical localization separately |
| Submit a change | Check scope, expected revision, operation identity and current writer before acceptance | NexEngine or native application supplies behavior intent and permitted domain rules |
| Resume updates | Return authorized differences or a fresh view after a gap | Client discards expired presence and identifies unsent drafts |
| Request a hint | Select an allowed worker, enforce expiry and separate suggestion from action | Model provider generates an output. A person or permitted rule chooses whether to act |
| Export or exit | Supply supported versions, asset references, acknowledged limits and deletion status | Owner verifies destination rights, unsupported dependencies and successful recovery |

Consider a tray moving at revision 9. If the acknowledgement is lost, the client cannot know whether its request committed. A stable request identity allows a subsequent check. Match the authorized scope and payload, consult the durable receipt and disclose only what is still permitted. Do not execute a second move. If a receipt has expired, fetch authoritative state and require reconciliation. If another user has since moved the tray, show the newer state without changing the historical outcome. This requires a transaction spanning the accepted revision and receipt. X06's retained history alone cannot establish that guarantee on a network.

## Alternatives and reversal conditions

| Choice | Simplest credible baseline | Evidence that changes the choice |
|---|---|---|
| Single application | Local SQLite or native saves, one writer | Independent users must act together or continuity spans devices and ordinary saves fail |
| Managed collaboration | Established room framework with a managed record store | Under equal durability, ordinary recovery repeatedly loses permitted relationships or costs more to maintain |
| Nearby compute | Device processing plus ordinary asset cache | An approved workload misses a user deadline locally, and measured total delay, privacy and cost favor a nearby worker over regional execution |
| Multiple regions | Single primary with separate recoverable backups | A documented outage budget requires regional recovery and rehearsed handover proves exclusive control |
| Independent operators | Single accountable provider with export rights | Separate institutions reject common control and can govern conflicting grants, disputes, liability and exit |
| Specialized hardware | Rent occasional capacity | Sustained evidence covers acquisition, idle time, replacements, energy, staffing and operational risk |

**Integrate first.** Database engines, delivery networks, encrypted transports, infrastructure schedulers, identity systems, backups and observability have ordinary substitutes. NexUP might own a portable environment record, host adapters, narrowly defined conflict outcomes and diagnostics of rejected restores. If a developer can achieve the same quality and effort with native tools, drop that layer.

## Obligations before reliance

Define the allowed data-loss interval and time to resume separately. Match accepted-write claims to actual storage behavior, monitor stale views, delayed jobs and unresolved repairs, and expose read-only operation during uncertainty. Assign named owners for incident response, migrations and keys. Restore from an independent copy without reviving revoked access. Reconcile deleted records before making a recovered environment visible. Reconfirm local physical references separately. A functioning database cannot certify that a room is unchanged.

Keep the negative X07 result for tiny serial requests. Preserve X05's single-writer assumption, X06's unresolved late events, X10's equal-revision split and X13's limited identity evidence. Future research could examine bounded receipt retention, conflict adjudication under operator changes, economic placement of independent jobs and portable deletion records. Each requires a baseline, independent evidence and authorization before technical execution. There is no current basis for owned data centers, a dedicated accelerator fleet or a production reliability promise.

[Investigations](investigations-and-lessons.md) · [Architecture atlas](../architecture/atlas.md)
