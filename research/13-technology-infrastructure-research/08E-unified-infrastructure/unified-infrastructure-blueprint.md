# Unified NexUP Technology & Infrastructure Blueprint

**Design review.** This is the integration specification for the [master blueprint](../final-reports/nexup-master-technology-infrastructure-blueprint.md). The fifth study group describes connections among four technologies. It adds no product.

## Boundaries that a team can replace

    Existing device / OS / runtime / graphics and input
                              ↕
    External application OR NexWorld OR NexHousing
      ├─ file or host interface → optional NexEngine observation or rule
      └─ authority interface → application owner OR delegated NexNodes
                                 ├─ identity and policy references
                                 ├─ revision, receipt and asset manifest
                                 ├─ filtered notifications and repair
                                 └─ optional placement, storage and backup providers

**Shared mechanisms** could include version checking, common request identity, storage adapters and access enforcement. **Application decisions** include lesson correctness, membership, content rights, moderation, acceptable physical evidence and the meaning of time away. A common mechanism must not turn the decisions of one product into permissions in another. See the [dependency matrix](../../03-datasets/phase08-dependencies.csv).

## Developer integration architecture

| Route | Caller supplies | Proposed response | Failure and exit |
|---|---|---|---|
| Local build check | Permitted copy, selector, required type and reader pins | One scoped observation report | Unsupported reader, ambiguous identity or incomplete run stays unknown. Remove command and keep original |
| Embedded component | Native selection, mapped object, rule and host version | Desired visibility plus observed host result | Unknown action stays native. Restore handler and remove adapter |
| Local return library | Accepted generation, schema, caller policy and parent map | Checked state or a refusal reason | Preserve earlier generation and export a readable manifest |
| Managed interface | Scoped credential, request ID, expected revision and intended change | Limited receipt, conflict or denial | Query uncertain outcomes, reconcile and migrate before retiring access |

A future integration guide would declare compatible exporter, reader, host and schema versions, supported errors, an example of refusal, upgrade and uninstall steps and which limits apply offline. Start with command or library documentation. A language SDK would be justified only by repeated integration burden. The existing [seven interface models](../../03-datasets/proposed-api-and-sdk-interface-register.csv) remain alternatives. X14 demonstrates synthetic client integration only.

## A transaction traced across the boundary

Suppose organization O grants learner L permission to move tray T in laboratory R. The accepted revision is 41. Distinguish identity of the human, calling application and service worker. A user may act only within all applicable scopes.

1. The host maps a selection to the intended object generation. An adapter may propose a target transform. Local display labels this as a preview.
2. The designated owner checks issuer, intended service, tenant membership, role, object, current policy, schema, payload and base revision. Unknown grants deny. Do not treat a preview as permission.
3. A repeated request with matching scoped ID and payload retrieves its permitted outcome. Reusing an ID for different content is an error. A new request commits only if the base and policy are still current. Serialize conflicting changes and bind the resulting revision, receipt, state and pending publication together.
4. Publish only filtered changes. A visible update can be delayed or duplicated. A client with a gap requests a permitted snapshot. An expired receipt triggers reconciliation rather than blind retry.
5. A crash after external delivery but before acknowledgement needs downstream deduplication or human reconciliation. A local transaction cannot guarantee an external effect happened exactly once. Do not create a second owner during an outage.

**Illustrative record, not executable.** Room O/R, revision 42, object T generation 3, parent bench-2, position in metres relative to bench frame 6, rule move-v2, operation L/app/83, base 41, policy revision 9, outcome accepted. The recipient may receive only a public object alias and position. The private identity chain and internal policy record stay behind the authority. [Nine record families](../../03-datasets/phase08-authority.csv)

## Evolution, exit and deletion

Allow an optional descriptive field only where its absence cannot change meaning. Require a new incompatible version for a unit, coordinate or grant change. Pause writes, export a consistent generation, transform parents before children, compare intended results and retain a rollback copy under the same controls. Reject unresolved references. Switch one owner at a time. Pin old clients to safe read-only projections or require upgrade. A rollback after new accepted writes must preserve those writes or remain on hold.

For provider exit, inventory dependencies, export permitted records and source files, declare missing behavior, validate restoration independently, rebind identities and keys, then revoke the old connection. For deletion, stop disclosure first. Track derivatives, caches, indexes and backups. A separately protected withdrawal record must take effect before old data can become visible. Document retained data, expiry and outstanding third-party copies. Applicable retention obligations require separate jurisdictional review.

## Threat and failure review

[Zero trust guidance](https://csrc.nist.gov/pubs/sp/800/207/final) supports checking each boundary independently of location. [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) supports audience restriction. Neither certifies a design. Distinguish public metadata, internal operational records, restricted tenant work and especially sensitive maps, voice, gaze and credentials. Collect only necessary fields. Keep secrets out of logs. Isolate tenants at request, storage, cache, job and response layers. Encrypt stored and transmitted data, control key access independently and plan recovery with rotated credentials.

Review dependencies and their provenance, limit install privileges and stage rollback before updates. A worker gets minimal inputs and cannot authorize its own output. On suspected disclosure, stop affected flows, preserve restricted evidence, identify the exposed audience, revoke affected access, involve appropriate incident owners, repair, verify and monitor before reopening. Logs should identify a decision and version without recreating a person’s movements. [Threat register](../../03-datasets/phase08-protection.csv)

A database recovery route such as [PostgreSQL base backup and log replay](https://www.postgresql.org/docs/current/continuous-archiving.html) still needs coordinated asset, configuration, policy and key recovery. Restore into isolation. Compare an independently protected accepted head. Check object relationships, withdrawals and pending external effects. Refresh rights and verify the least privileged view before serving traffic. Preserve unexplained gaps as loss. [Failure register](../../03-datasets/phase08-recovery.csv)

## When to scale

Separate rooms before splitting a single room. Bound queue size, isolate tenants, drop expired presence before sacrificing accepted state and slow admission during recovery. A shared object remains a coordination bottleneck. If a site fails, disable the former writer before granting another site authority. If exclusion cannot be established, pause affected writes. Geographic replication is justified only with evidence that one region misses an agreed objective after ordinary alternatives. See [capacity and staffing](../engineering-planning/scenarios.md), [ownership](../../03-datasets/phase08-ownership.csv) and [conditional expansion](../../03-datasets/phase08-expansion.csv).
