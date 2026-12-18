# Q03 — Spatial state persistence

## Research objectives

Can an older environment be reconstructed under a newer schema while preserving user progress, valid permissions and physical placement?

## Research date

13 December 2026

## Search methodology

Public desk review. Compared the reported outcome with documentation and looked for successful alternatives. The searches below are reproducible starting points. No runtime tests or interviews were conducted.

- `site:github.com unity persistent scene objects fail save restore Unity upgrade save game version`
- `site:forums.unrealengine.com SaveGame class properties changed save file version loading serialization`
- `site:docs.unity.com cloud save write locks conflicts save data`
- `site:forums.unrealengine.com "save game" variable "after" "old save" loading save break Unreal 4 save files versioning before:2024-01-01`

## Current technology landscape

Ordinary saves describe durable application data. A spatial restore also needs a usable reference frame for object relationships. A complete save can load in a room that no longer matches its stored map (RB08).

## Existing infrastructure

Event logs can reconstruct state, with snapshots reducing replay and old event formats creating maintenance work (C37). Unity write locks detect stale writes (RB06). Firestore can retry transactions and fails transactions offline (T02).

## Developer workflow

Load an immutable copy, identify the writer version, convert fields, resolve stable object and parent IDs, then replay changes after the snapshot revision. Recheck current authorization and map validity before revealing content. Record the last acknowledged revision separately from pending local edits.

## Documented developer problems

P031 · A February 2024 forum reply reports that packaged Windows saves worked again after the old file was discarded. A failed cast was the author’s theory (RB05). Another team anticipated actor compatibility problems in July 2023 (RB04). That question supplies design context only.

## Existing alternatives

Keep versioned snapshots for small scenes. Use an event history where audit or replay warrants upkeep. A developer described maintaining older formats through reader changes (RB17). Conflict detection leaves the merge decision to the application.

## Recurring technical requirements

Preserve identifiers, units, deletions and parent order. Define whether exact means identical bytes or equivalent observable state. Specify recovery point, permitted data loss and behavior when an asset or frame has vanished.

## Root cause analysis

The packaged failure is consistent with incompatible serialized types. It establishes no spatial defect. A distinct spatial risk arises if the current anchor resolves against a changed frame and the saved local transform is applied without revalidation.

## Potential infrastructure opportunities

An independent restore audit could separate missing bytes, failed conversion, rejected writes and unavailable localization. Compare its incremental findings with standard migration fixtures.

## Evidence and confidence

One observed workaround from indexed reply 16, one independent compatibility question and an older positive reader account. Moderate confidence in the generic burden. Low confidence in a recurring spatial-specific gap.

## Counterevidence

Custom loading logic can preserve older progress. Managed services already expose concurrency controls. Reset restores operation at the cost of prior state.

## Research limitations

No retained save files, release matrices, restoration guarantees or measured spatial restore losses were available.

## Relevant NexUP implications

Use logical state equivalence as the Q03 outcome. Pass uncertain physical placement to Q04. Keep recovery of revoked access out of replay.

## Proposed future experiments

Later restore copies across a field rename, unit change, deleted parent and interrupted write. Compare IDs, parent links, permissions and last committed revision against a known manifest. Measure physical placement separately against an independent reference. Stop if an ordinary versioned reader covers all failures.

## Key findings

Prior content can become unreadable even when files exist. Evidence for a separate spatial persistence service remains weak.

## References

- [RB04 · How to handle different asset versions when deserializing actors? - Programming & Scripting - Epic Developer Community Forums](https://forums.unrealengine.com/t/how-to-handle-different-asset-versions-when-deserializing-actors/1221272)
- [RB05 · Save and loading doesnt work in packaged build - Platform & Builds - Epic Developer Community Forums](https://forums.unrealengine.com/t/save-and-loading-doesnt-work-in-packaged-build/614014/16)
- [RB17 · Savegames & New Versions - Blueprint - Epic Developer Community Forums](https://forums.unrealengine.com/t/savegames-new-versions/77473)
- [RB06 · Write locks • Cloud Save](https://docs.unity.com/en-us/cloud-save/concepts/write-locks)
- [C37 · Event Sourcing Pattern - Azure Architecture Center · Microsoft Learn](https://learn.microsoft.com/azure/architecture/patterns/event-sourcing?WT.mc_id=DT-MVP-10953)
- [T02 · Transactions and batched writes](https://firebase.google.com/docs/firestore/manage-data/transactions)
- [RB08 · Managing Session Life Cycle and Tracking Quality · Apple Developer Documentation](https://developer.apple.com/documentation/ARKit/managing-session-life-cycle-and-tracking-quality)

[Discovery index](../README.md) · [Coverage and queries](../../03-datasets/research-coverage-matrix.csv)
