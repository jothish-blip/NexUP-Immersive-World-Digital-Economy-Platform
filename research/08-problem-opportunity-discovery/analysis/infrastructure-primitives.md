# Which checks could travel between applications?

A primitive here means one reusable responsibility with a measurable result. These are alternatives for comparison, with no API or architecture selected.

| Relationship | Minimal responsibility | Potential consumers and reuse | Measure and limit |
| --- | --- | --- | --- |
| Testing and observability | Pair expected outcome with version, event phase and result | O1 QA, support and release automation · P151 P141 | Correct first diagnosis per minute. Native traces may suffice |
| Asset portability | Compare required fields and animation samples before and after transfer | O6 import and build gates · P081 P111 | Additional losses detected. Rights and artistic intent stay external |
| Runtime interoperability | Compare action range and focus state across profiles | O1 training and games · P091 | Missed transitions. Hardware coverage still required |
| Persistence and identity | Connect revisions with durable object owner and account scope | Save restoration and handoff · P031 P061 | Correct restores. Linking may suffice |
| Permissions and privacy | Record policy revision, expiry and evidence of cleanup | Shared training and collaboration · P071 P191 | Stale authorizations and residual copies. Cannot revoke historical observation |
| Localization and recovery | Compare binding with physical reference separately from lookup | O2 site return and migration · P041 P051 | Wrong placements caught. Site-specific tolerances |
| Networking and collaboration | Trace authority change to durable checkpoint | O4 multiplayer and editing · P121 P131 | Divergent committed edits. App conflict policy remains essential |
| Privacy and diagnostics | Compare exported fields with release declarations | O3 review and O1 support · P181 | Prohibited fields missed and diagnosis retained. No unseen-flow coverage |
| Simulation and distributed compute | Record versions, initial conditions, path and first divergent observation | Simulation research and streaming · P211 P221 | Repeatability within tolerance. Network health cannot prove solver equivalence |

**Joint versus separate checks.** O1 and O6 both need a build identity, a target and an expected result. Compare shared reporting with two ordinary test runners before combining them. A common reporting format may help even when there is no case for a shared service. A site visit, a security approval and a GPU admission decision have different authorities and budgets. Keep them separate until repeated work is observed across teams.

[Discovery index](../README.md) · [Verification register](../../03-datasets/source-verification-register.csv)
