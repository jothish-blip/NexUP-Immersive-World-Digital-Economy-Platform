# Q13 — Real-time collaboration

## Research objectives

Determine which edits survive concurrent actions, loss of authority and reconnect, and what remains after using an existing collaboration service.

## Research date

13 December 2026

## Search methodology

Public desk review. Compared the reported outcome with documentation and looked for successful alternatives. The searches below are reproducible starting points. No runtime tests or interviews were conducted.

- `site:forums.unrealengine.com multiplayer editor changes lost session persistence multi user collaboration`
- `site:dev.epicgames.com documentation multi-user editing persistence source control synchronization asset locks`
- `site:docs.unity.com cloud save write locks conflicts save data`
- `site:developers.meta.com spatial anchors save local device cloud limits Unity`

## Current technology landscape

An editor session shares authoring operations. A running experience often replicates short-lived interactions. In a colocated session both also depend on the physical meaning of a shared transform.

## Existing infrastructure

Epic provides local persistence and optional submission to source control (RB13). Normcore documents server rollback of ownership changes (B10). Meta demonstrates group alignment and a separate Photon-based scene (RB11). ARKit supports shared mapping data (B28).

## Developer workflow

Join at a known project or scene revision. Authenticate membership and establish the shared origin. Request edit authority, display pending moves, then record the accepted revision. On reconnect, recheck permissions, reload that revision and reconcile unsent changes before placement.

## Documented developer problems

P131 · Two users saw movement during a UE5 session. Persisting changes did not provide the expected notification or project synchronization (RB12). A reply suggested source control. There is no confirmation that a committed change disappeared.

## Existing alternatives

Persist and submit editor files through source control. For runtime work use an authoritative owner for manipulation, optimistic write checks for stored records (RB06) and applicable online transactions (T02). A task with independent annotations can keep both edits.

## Recurring technical requirements

Separate permission to edit from temporary object control. Preserve accepted edit IDs, revisions, author and frame. For a delete racing a move, define whether deletion wins or the move enters review. Silent resurrection can violate user intent.

## Root cause analysis

Editor persistence operates locally. Failure to publish can look like replication failure. Independently, a predicted owner can lose authority or two devices can render a shared revision in different frames. Only the first issue is directly implicated by RB12.

## Potential infrastructure opportunities

A revision history visible to collaborators could explain whether a move was rejected, remained local or was accepted in a stale frame. This only adds value where native tooling leaves that question unresolved.

## Evidence and confidence

One independent editor thread and first-party documentation support the distinction. The newer guide corroborates semantics without proving any particular 2022 bug. Runtime data loss frequency remains unknown.

## Counterevidence

Native source submission handles publication. Existing ownership, transactions and shared-anchor workflows already address portions of the problem.

## Research limitations

The editor case cannot establish a runtime outage or lost work. No customer conflict logs or cross-device comparisons were available.

## Relevant NexUP implications

Connect Q03 revision recovery to Q05 placement checks. Require separate evidence before treating a multiplayer transport issue as a collaboration problem.

## Proposed future experiments

Later compare two simultaneous grabs, a disconnected edit after revocation and a delete racing an offline move. Record server acknowledgements, duplicate effects, lost accepted revisions, stale permissions and peer placement error. Use native ownership and source control as separate baselines.

## Key findings

A visible edit can precede durable publication. No evidence here establishes demand for a replacement collaboration service.

## References

- [RB12 · Multi-User editing not seing persisted changes - Multiplayer & Networking - Epic Developer Community Forums](https://forums.unrealengine.com/t/multi-user-editing-not-seing-persisted-changes/576341)
- [RB13 · Getting Started with Multi-User Editing in Unreal Engine · Unreal Engine 5.9 Documentation · Epic Developer Community](https://dev.epicgames.com/documentation/fr-fr/unreal-engine/getting-started-with-multi-user-editing-in-unreal-engine)
- [B10 · Ownership + Lifetime Flags · Normcore](https://docs.normcore.io/room/ownership-and-lifetime-flags)
- [B28 · Creating a collaborative session · Apple Developer Documentation](https://developer.apple.com/documentation/ARKit/creating-a-collaborative-session)
- [RB06 · Write locks • Cloud Save](https://docs.unity.com/en-us/cloud-save/concepts/write-locks)
- [T02 · Transactions and batched writes](https://firebase.google.com/docs/firestore/manage-data/transactions)
- [RB11 · Shared Spatial Anchors Sample · Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/unity/unity-ssa-sf/)

[Discovery index](../README.md) · [Coverage and queries](../../03-datasets/research-coverage-matrix.csv)
