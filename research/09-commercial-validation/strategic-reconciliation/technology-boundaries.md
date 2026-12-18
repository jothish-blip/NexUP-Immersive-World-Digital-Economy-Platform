# Four technologies · responsibility boundaries

The [responsibility matrix](../../03-datasets/technology-responsibilities.csv) indexes the authoritative definitions. The table below assigns questions to a potential lead, with no commitment about component ownership or deployment.

| Decision | Proposed lead | Where responsibility changes hands |
|---|---|---|
| Where may a computation run? | [NexNodes](../../05-nexup-assessment/nexnodes-assessment.md) | The application sets data constraints. The service could choose a permitted execution location or decline. |
| What should happen when a person acts? | [NexEngine](../../05-nexup-assessment/nexengine-assessment.md) | A creator expresses the rule. An application grants authority. A host executes within its limits. |
| Which activity and history should participants share? | [NexWorld](../../05-nexup-assessment/nexworld-assessment.md) | The experience defines the activity. Storage can retain revisions without deciding social policy. |
| Which person may see an object in this place? | [NexHousing](../../05-nexup-assessment/nexhousing-assessment.md) | A place reference and an account grant answer different questions. A shared activity should receive only the approved projection. |

**Example conflict.** A facilitator invites a guest into a shared model of a room. The invitation grants participation, not permission to expose a resident’s annotations. A valid scene revision could still point to a moved object. If the guest loses access while disconnected, the next write needs a new decision. Expiry cannot retrospectively erase every copy (P071). An institution might solve this with ordinary roles and a manual reference check. No distinct service is yet required.

[Reconciliation index](README.md) · [Evidence IDs](../../03-datasets/source-verification-register.csv)
