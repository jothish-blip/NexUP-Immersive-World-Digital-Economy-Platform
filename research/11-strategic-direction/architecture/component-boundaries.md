# Decision rights and failure ownership

For a local comparison the developer owns the source, permissions, accepted intent and export. A report can flag a difference but cannot authorize a change. For shared use the tenant designates one revision authority. That authority rechecks grants when committing and restoring. It must quarantine equal-revision differences and issue a newer accepted revision after adjudication. Only a named tenant recovery operator may restore or export after current authorization. The application determines audiences, the service enforces minimal views, and the site operator owns physical calibration.

[Full register](../../03-datasets/four-technology-dependency-matrix.csv)

| Component | Owner | Receives | Produces | Failure | Substitute |
| --- | --- | --- | --- | --- | --- |
| Device, OS, XR runtime and graphics | Host provider | Approved content and device events | Native state and rendered view | Unsupported feature or drift | Swap reader or engine with adapter review |
| Expectations and runtime adapters | NexEngine | Asset, stable object path, intent, versions | Typed observations and differences | Misidentified object or unsupported action | Native checks |
| Optional rule execution | NexEngine | Accepted snapshot and authorized actions | Proposed transition with rule version | Late action or divergent solver | Application rules |
| Optional shared authority | NexNodes | Tenant, expected revision, authorized change | Accepted state, rejection or repair | Split state, stale grant or replaced log | Managed service or app-owned store |
| Optional compute and networking | NexNodes | Bounded task and placement constraint | Result with context age | Stale result or outage | Local execution |
| Developer interface | Application plus selected provider | Scoped request or local files | Versioned result and export | Version mismatch or unexpected fields | Script or another provider |
| Third-party application | External developer | Its model and chosen interfaces | App-specific outcome | Overcoupling or policy bypass | Remove integration |
| Shared first-party environment | NexWorld | Consented group actions and rules | Audience-filtered return view | Private leak or lost update | Saved room |
| Private arrangement | NexHousing | Private layout, entitlement and optional reference | Authorized placement or refusal | Confident wrong pose or revoked user | Manual digital layout |
