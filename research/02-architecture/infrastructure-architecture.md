# Session placement, authority and recovery

> **004-R1 · 14 December 2026** — This view illustrates a workload. Recovery, private roles and adapters illustrate only part of the four technologies. A Housing connection shown here is optional. [Current interpretation](../09-commercial-validation/strategic-reconciliation/conceptual-architecture.md).

[Program index](../README.md) · [R06 costs and latency](../01-research-reports/R06-cloud-edge-distributed-computing.md) · [R07 state contracts](../01-research-reports/R07-databases-networking-persistence.md)

**TECHNICAL INFERENCE · Medium.** This is a comparison model. It does not prescribe a provider or deployment. Separate slowly changing content from live messages and the subset of messages that must survive failure.

```mermaid
flowchart LR
  subgraph Client
    D[Local presentation]
    Q[Pending commands]
    D --> Q
  end
  subgraph Control
    A[Authentication and policy] --> P[Placement and readiness]
  end
  subgraph Region
    R[Room authority] --> F[Interest filtering]
    R --> S[Committed state]
    S --> B[Recovery copy]
    S --> J[Snapshot and delta read]
  end
  D --> A
  P --> R
  Q --> R
  F --> D
  J --> D
  D --> C[Asset cache] --> O[Origin]
  D <--> V[Optional nearby GPU]
  V <--> R
  R --> M[Minimized metrics]
```

All reads and writes require applicable authorization, including snapshot reads and filtered delivery. Place GPU work near users only when the complete path improves. A CDN caches versioned assets independently [C08, C40]. Standby capacity reduces allocation waits at an occupancy cost [C15].

```mermaid
sequenceDiagram
  participant D as Device
  participant A as Admission
  participant R as Replacement room
  participant S as Durable store
  D->>A: Reauthenticate and present last revision
  A->>R: Authorize room and issue new generation
  R->>S: Fence old writer and load revision
  S-->>R: Snapshot and later committed changes
  R-->>D: Authorized baseline and new generation
  D->>D: Recheck localization and pending edits
  D->>R: Retry eligible operations with original IDs
  R-->>D: Confirm or reject after current checks
```

|Failure exercise|Acceptance evidence|
|---|---|
|Zone loss during a committed edit|Measure lost accepted changes and elapsed restoration time separately [C22].|
|Old room returns|Show a stale generation cannot write after the handoff.|
|Disconnected user loses rights|Deny replay and snapshot retrieval. Measure remaining cache exposure [C25].|
|Anchor expires|Keep the object record, flag unresolved placement and request an approved new binding [C26, C44].|
|Regional restore after deletion|Reapply deletion decisions before reopening reads. Check derived caches and telemetry against retention policy [C35, C37].|

[Source register](../03-datasets/source-verification-register.csv)


[Unified map and provider examples](unified-spatial-computing-technology-map.md)
