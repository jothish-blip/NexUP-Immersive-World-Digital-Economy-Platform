# Three ways to allocate control

| Form | Authority and trust | Benefit | Failure and cost | Decision trigger |
|---|---|---|---|---|
| Embedded host adapters | Application owns truth and storage | Offline comparison with simple exit | Adapter drift, no shared repair | Preferred for S18 while two readers expose the required values |
| Managed state and execution | Tenant delegates one writer, grant checks and operational recovery | Consistent policy and scheduled shared effects | Network, migration, incident response and custody costs | Compare only with two demonstrated shared workloads and an accountable operator |
| Independent operators | Multiple administrative domains agree on ordering and exit | Could meet a genuine control constraint | Conflicting revisions, identity federation and recovery disputes | Defer until a named requirement defeats the managed option |

X10 repaired a managed trace. R1 found split values at revision 5 until revision 6 arrived. A stale authority cannot be treated as a trusted repair service. X14 exercised provider replacement in a single-write fixture. Test lost acknowledgments, revocation during disconnection, competing policies and auditable migration before changing architecture. [Evidence](../../10-experimental-research/validation-r1/root-cause-report.md)
