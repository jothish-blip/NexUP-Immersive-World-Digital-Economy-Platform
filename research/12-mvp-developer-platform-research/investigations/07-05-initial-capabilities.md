# 07.05 · A capability must earn a place

The following classifications apply to the provisional MA offering. MB and MC have independent minimums in [07.01](07-01-mvp-definition.md). A basic selector identifies a declared node within a file. Durable identity across versions is a separate obligation.

| ID | Capability | Classification | Owner | Boundary |
| --- | --- | --- | --- | --- |
| CP01 | Property verification | Potential MVP capability | NexEngine | Only selected property |
| CP02 | Object identity | Potential MVP capability | NexEngine | Renames can invalidate selectors |
| CP03 | Reusable behavior | Insufficient evidence | NexEngine | No physics equivalence |
| CP04 | Environment state | Future infrastructure capability | NexNodes | Competing writers unresolved |
| CP05 | Environment restoration | Future infrastructure capability | NexNodes | No physical guarantee |
| CP06 | World execution | Long-term research | NexEngine | No external effects |
| CP07 | Scheduled actions | Deferred | NexNodes | Late effects can be irreversible |
| CP08 | Spatial data export | Potential MVP capability | NexEngine | No backup deletion guarantee |
| CP09 | Developer integration | Potential MVP capability | NexEngine | No SDK needed initially |
| CP10 | Cross-environment compatibility | Early expansion capability | NexEngine | No blanket platform claim |
| CP11 | Error explanation | Potential MVP capability | NexEngine | Cannot infer root cause from value alone |
| CP12 | Developer documentation | Potential MVP capability | NexEngine | Adoption unknown |
| CP13 | Synchronization | Deferred | NexNodes | Equal-version split |
| CP14 | Access controls | Future infrastructure capability | NexNodes | Rights are not legal ownership |
| CP15 | Physical reference check | Long-term research | NexNodes | Blocked field evidence |

[Complete table](../../03-datasets/initial-capability-catalogue.csv)

**Proposed dependency order**

    Stable selector → typed comparison → explanation → minimal export
                           |                              |
                           +------- local entry point ----+
                                            |
                              setup and removal guide

The MA bundle contains CP01, CP02, CP08, CP09, CP11 and CP12. This is one operation with supporting controls. MB would require CP04 and CP05 with stable IDs and an app-defined policy. MC would test CP02 and CP03 with explicit native mappings. [Dependency and release matrix](../../03-datasets/capability-dependency-matrix.csv).

Adding another reader creates a version obligation. Adding a network changes who can see the asset. Adding scheduled effects creates a duty to handle missed execution. Keep those costs outside the first comparison.
