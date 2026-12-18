# The pump lab · seven system views

> **004-R1 · 14 December 2026** — This view illustrates a workload. Recovery, private roles and adapters illustrate only part of the four technologies. A Housing connection shown here is optional. [Current interpretation](../09-commercial-validation/strategic-reconciliation/conceptual-architecture.md).

**Illustrative models** · See the [provider and layer map](unified-spatial-computing-technology-map.md). A solid arrow means a signal, dependency or handoff. It need not mean a direct network connection. Read each branch independently. Some paths are optional. The operating system mediates sensor access and the runtime coordinates display timing.

## 01 · Follow one class session

```mermaid
flowchart TD
H[Hardware and display] --> S[Sensors] --> T[Tracking systems]
O[Operating system] --> T
O --> R[Spatial runtime]
T --> R --> L[Application logic]
K[Developer SDKs] --> L
L <--> P[Physics and simulation]
L --> G[Graphics engine] --> C[Compositor] --> H
H --> E[End-user experience] --> L
L --> N[Networking] --> I[Authentication and identity]
I --> Y[Authorized real-time synchronization]
Y --> D[Spatial database] --> B[Persistence and recovery]
Y --> N
N --> X[Optional edge compute] --> W[Cloud computing]
W --> Y
Q[Testing] --> V[Deployment] --> L
L --> M[Monitoring and observability] --> Q
```

**The immediate loop** begins when a headset observes movement. Tracking estimates a new viewpoint. The runtime makes permitted views and input available to the application. Its lesson rules may advance simulation, and the graphics engine submits images for composition. Physical displays complete the loop. Losing the network need not stop a local head turn.

**The shared loop** begins when the instructor asks to move a note. Networking carries the request. Identity establishes who is acting, and authorization decides whether that person can change that object at that revision. A service accepts or rejects the edit. The database can index nearby notes, while persistence also requires durable storage, versions, backups and a way to recover. Replicas receive accepted changes. A later reader still needs a fresh physical reference.

**The delivery loop** connects tests, deployment and observations. SDKs expose operations to developers across these layers. Operations staff compare errors against a signed release and minimize sensitive records. Cloud workers can run rooms and durable services. A nearby edge node could reduce part of the path, with a cost for idle capacity. No diagram implies a requirement to own servers.

## 02 · Standalone VR application

```mermaid
flowchart TD
D[Headset tracking] --> R[Local runtime] --> E[Engine and lesson] --> F[Two eye views] --> C[Compositor and display]
I[Accessible input] --> E
E <--> S[On-device checkpoint]
```

A student manipulates a virtual model. A signed package already contains assets. Frame delivery and a local checkpoint can work without a network. Removing the headset may suspend the session. Local storage alone cannot restore the checkpoint on a different headset. See R03 and R05.

## 03 · Multiplayer VR classroom

```mermaid
flowchart TD
A[Student intent] --> G[Membership check]
B[Teacher intent] --> G
G --> R[Room authority] --> Q[Accepted revision]
Q --> D[Replica on each client] --> L[Independent local rendering]
V[Voice channel] --> L
```

A replica is a local working copy. The room decides whose edit becomes revision 18. Voice may arrive earlier and does not grant control. A local preview can be corrected. A disconnected student needs an authorized snapshot and any later edits. See R07.

## 04 · Persistent AR equipment annotation

```mermaid
flowchart TD
S[Read authorized note] --> O[Object and site revision]
T[Track current surroundings] --> A[Resolve reference]
O --> C{Identity and position verified}
A --> C
C -->|Yes| P[Place annotation]
C -->|No| H[Hold placement and show list]
```

In a fictional maintenance viewer, reading a note and locating the intended equipment are independent checks. A changed physical model requires human verification before rebinding. Never turn an unavailable landmark into a guessed placement. See B07, C27 and C33.

## 05 · Cloud-backed laboratory

```mermaid
flowchart TD
D[Client] --> I[Authenticate and check role] --> A[Application service]
A --> B[Durable revision store]
A --> R[Room updates] --> D
C[Model store] --> N[Content cache] --> D
A --> M[Restricted operational metrics]
```

Large model files move through a cache. Small durable changes pass through a service that validates identity, rights and revision. A cache hit says nothing about current permission. On outage show pending and confirmed states separately. See T02–T04 and C40.

## 06 · Cross-platform design review

```mermaid
flowchart TD
S[Common object ID and asset revision] --> A[Headset adapter]
S --> B[Mobile AR adapter]
S --> C[Browser adapter]
A --> R[Native session and controllers]
B --> P[Provider tracking and touch]
C --> W[Browser capability check and 2D fallback]
```

Exchange a model with agreed units and test behavior separately. An adapter translates an intent such as select. It cannot manufacture a sensor or transfer a license. Verify orientation with an asymmetric object. See B17, B20, B22 and B29.

## 07 · Possible NexUP relationships · conceptual only

```mermaid
flowchart TD
T[Third-party application] -.-> E[NexEngine integration hypothesis]
W[NexWorld shared activity] -.-> E
H[NexHousing private roles] -.-> E
E -.-> N[NexNodes managed coordination hypothesis]
E -.-> X[Existing engines and runtimes]
N -.-> C[Existing hosting and storage]
T --> X
```

Dotted arrows represent optional relationships. A school could use its own identity service, existing room middleware or a direct engine integration. A private workspace could be saved project settings. No component or supplier is mandatory. This sketch is neither an implemented system nor an approved architecture.

[Architecture exercises](../07-founder-study/practical-exercises/architecture-exercises.md) · [Evidence](../03-datasets/source-verification-register.csv)
