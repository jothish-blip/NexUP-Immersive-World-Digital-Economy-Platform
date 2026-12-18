# Conceptual architecture · continuity across independent hosts

## What the founder supplied

```mermaid
flowchart TD
 P[Physical reality] --> N[NexNodes · distributed AI and compute]
 N --> E[NexEngine · simulation and world logic]
 E --> W[NexWorld · persistent spatial experiences]
 H[NexHousing · living layer, attachment unspecified]
```

F01 §5.2 establishes the sequence and the integrated-system ambition. The separate box preserves uncertainty. The diagram specifies no mandatory network hop, protocol or process.

## One possible extension · functional relationships

```mermaid
flowchart BT
 subgraph Physical_and_device_environment
 P[Physical spaces and sensors] --> D[AR VR MR and mobile devices]
 D --> R[Existing operating systems and runtimes]
 end
 R --> E[NexEngine · creation and execution]
 N[NexNodes · compute, reasoning, sync and state] --> E
 E --> I[Developer interfaces · APIs SDKs integrations and documentation]
 N --> I
 I --> A[Independent applications · developers creators startups enterprises]
 I --> W[NexWorld · first-party shared experience]
 I -.-> H[NexHousing · first-party living experience]
 R -.-> H
 H -.-> W
 R --> A
```

Arrows indicate possible provision of a capability. Dotted connections highlight unsettled Housing relationships. The host path, interface surface, developers and independent clients extend the homepage. Only four boxes represent NexUP technologies. The interface surface is a way to use capabilities. A direct runtime path lets a developer keep an existing engine and adopt just a state service. A host still controls sensing and rendering (B17, RA02, RE08).

## Walkthrough · an authored change after a device switch

1. An external creator maps a named action to an existing host. The application owns its content, supported targets and success condition. Engine could interpret a rule locally.
2. A supported input produces immediate feedback. A shared change may need a separate authority decision. Nodes could coordinate accepted versions with the developer’s backend. Avoid a remote round trip in every frame (C08, P121).
3. A returning participant requests the last accepted revision. Check identity, rights, rule compatibility and physical alignment separately. A missing service, stale grant and wrong frame call for different responses (P01, P071, P041).
4. World might resume a group activity. Housing could independently recover a personal arrangement in a changed room, presenting an explicit confirmation if the physical reference is uncertain. Neither needs the other for this example.
5. An AI suggestion based on stale scene evidence remains a suggestion. The application must define what may change on a user’s behalf and what needs confirmation (P201). Record only the minimum information needed for diagnosis (P181).

## Alternatives to compare

| Arrangement | Potential benefit | Cost or failure mode | Evidence needed |
|---|---|---|---|
| Local-first application with ordinary save and optional sync | Immediate feedback, fewer exports | Conflicting copies and limited collaboration | Compare offline recovery and acknowledged edits against native tools |
| Existing engine with selected hosted services | Incremental adoption, no dedicated fleet | Service outages, map portability and usage bills | Repeated independent integrations with bounded recovery costs |
| Shared execution and persistence across clients | Consistent semantics for multi-user worlds | Coupling, migration and continuous support | Same behavior contract required by unrelated applications |
| Multiple autonomous operators or peer coordination | Potential local control and resilience | Trust, consistency, conflict resolution and operational burden | Demonstrated requirement a single authorized operator cannot meet |

These alternatives can overlap. F01 does not choose among them. D01, RB14 and C33 show distinct provider outcomes. A common user experience can coexist with different hosts and providers.

[Reconciliation index](README.md) · [Evidence IDs](../../03-datasets/source-verification-register.csv)
