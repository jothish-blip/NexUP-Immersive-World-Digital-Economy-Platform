# 07.09 · Architecture follows where the work happens

Architecture A runs at delivery time. B runs within an application. C would make an operator responsible for a shared service. Candidate MC means an interaction toolkit, not architecture C.

| Form | Recommended fit | Communication | Recovery | Exposure |
| --- | --- | --- | --- | --- |
| Local toolkit | MA and MC author preview | Files and local command | Fail closed, restore inputs and rerun | No external reads, isolated process |
| Local spatial infrastructure | MB or embedded MC | In-process library boundary | Rollback, validate migration, no blind replay | Current policy before reveal, test bad data |
| Managed service | No entry candidate | HTTPS, optional events or live stream | Reject stale writes, replay receipts, reauthorize on reconnect | Tenant isolation and incident response |

[Complete table](../../03-datasets/architecture-alternatives-matrix.csv)

Choose AR1 for MA. Keep the asset with its owner and publish only a checked report. For MB evaluate AR2, separating restoration from commitment. For MC begin with AR1 for preview and a host-bound component of AR2 only for live actions. AR3 earns consideration only if unrelated applications require a shared authority and support its operating cost.

[Proposed diagrams](../architecture/system-views.md) distinguish the caller, trusted decision owner and failure path. X13 combined concerns inside one process. Its eventual allowlist fix does not establish separate tenant isolation. Treat permission checks and state publication as separate responsibilities even in a diagram.
