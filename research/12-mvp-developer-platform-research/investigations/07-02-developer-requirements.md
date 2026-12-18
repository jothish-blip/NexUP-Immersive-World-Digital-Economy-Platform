# 07.02 · Which work might developers need help with?

Start with the outcome the application must deliver. A student may need a first successful import, a studio needs repeatability after updates, and an enterprise needs current authorization after a restore. These are candidate tasks, not interview findings. [R09](../../01-research-reports/R09-developer-pain-points.md), [Q01–Q22](../../08-problem-opportunity-discovery/README.md) and [the 39 recorded groups](../../03-datasets/developer-problem-register.csv) describe symptoms and controls. They do not establish unmet demand in every segment.

| User | Requirement | What remains | Evidence type |
| --- | --- | --- | --- |
| Technical artist | Export model with intended fields | Track required fields by delivery | Reported transfer risk |
| Studio | Manage scene hierarchy | Resolve parent and ID drift | Research interpretation |
| Independent creator | Object behavior | Maintain equivalent conditions | Local subset |
| Simulation engineer | Physics | Validate contacts and tolerances | Negative local evidence |
| Industrial developer | Simulation fidelity | Select timestep and acceptance bounds | Documented constraint |
| VR developer | Interaction | Bind input profiles and focus recovery | Documented need |
| Student | Spatial audio | Mix, attenuation and accessibility | Documented control |
| Training studio | Remember progress | Specify what resumes | Local subset |
| Multiplayer developer | Network delivery | Budget for drop and retries | Local simulation |
| Mixed reality team | Multi-user edits | Resolve equal revision conflicts | Unsolved edge case |
| Enterprise | Authentication | Map subject to tenant and permission | Research interpretation |
| Enterprise | Data storage | Retention, backup and export policy | Documented control |
| AR developer | Recovery | Verify physical reference freshness | Physical unknown |
| VR and MR developers | Device compatibility | Verify actual device actions | Physical unknown |
| Web developer | Frame performance | Fit asset and interaction budgets | Documented control |
| Release engineer | Deployment | Manage versions and rollback | Proposed need |
| Tools developer | Actionable diagnosis | Distinguish file from reader omissions | Unverified demand |

[Complete table](../../03-datasets/developer-requirements-matrix.csv)

**Use existing capabilities by default.** Engines handle rendering, input and sound mechanisms. Databases handle transactions. Identity providers identify a subject. The application still defines accessibility, acceptable simulation error, release compatibility, permissions and retention. MA addresses DR01 and DR17 directly. MB addresses DR02, DR08 and DR12 only if ordinary migration tests prove inadequate. MC could address DR03 and a portion of DR06. A device profile, physical placement or shader defect should never be classified as a missing tag to fit the proposed product.

The table’s evidence class concerns the problem or control. Every NexUP response and benefit remains a hypothesis. Validate repeat incidents, adequate substitutes and actual avoidable effort with [DV1](../../11-strategic-direction/selection/developer-validation.md) only after approval.
