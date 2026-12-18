# Proposed contracts and lifecycle

Only the first two contracts belong to the initial comparison. Names describe responsibilities and carry no API commitment.

| Contract | Required content | Invariant and refusal |
|---|---|---|
| Expectation | Schema version, opaque case ID, source digest, path, property, unit, sample time, allowed transform and tolerance | Authored before observation. Duplicate identities, unsupported types or nonfinite values fail closed |
| Observation | Expectation digest, reader and version, actual value, outcome, reason, timing and report hash | One result per requested sample. Unknown and inaccessible are never pass. No raw asset, personal field or local path |
| Future transition | Tenant and environment IDs, object ID, prior revision, rule version, operation ID and payload | Validate issuer and grant at commit. Repeat identical effects once locally. Hold changed payloads for adjudication |
| Future snapshot | Schema, accepted revision, grant revision, event range, integrity record and audience | Restore only with current permissions. Never publish a whole private checkpoint |
| Future reference | Site, map revision, frame, finite transform, confidence and capture authority | Refuse invalid or stale references. Require separate physical measurement |
| Future exit | Authorized owner, revision range, portable values and deletion status | Reconcile independently. Do not promise backup erasure from a local deletion |

For a late action, withhold the effect and ask whether a historical replay remains safe. Where an external effect already occurred, require an authorized compensating decision. A checksum is useful against accidental corruption. Intentional replacement requires an independent trust anchor. [R1 limits](../../10-experimental-research/validation-r1/root-cause-report.md).
