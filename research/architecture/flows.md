# Technical flows

Historical engineering sketches for comparison. Arrows indicate dependencies to test. No deployment or selected design is implied. See [mechanisms](mechanisms.md).

## Developer workflows

```mermaid
flowchart LR
  A[Select device and permissions] --> B[Package and profile]
  B --> C{Workload}
  C --> D[Local input and save]
  C --> E[Class roster and room authority]
  C --> F[Physical alignment and object revision]
  C --> G[Design layers and review proxy]
  C --> H[Managed device and offline lesson]
  D --> I[Physical acceptance and staged release]
  E --> I
  F --> I
  G --> I
  H --> I
  I --> J[Measure and roll back if needed]
```

## Hardware software dependencies

```mermaid
flowchart TD
  C[Tracking cameras] --> F[Calibrated local fusion]
  I[IMU] --> F
  D[Depth or LiDAR] -.-> M[Geometry estimate]
  C --> M
  F --> R[Runtime pose and tracking state]
  M -.-> R
  E[Eye or hand sensors] -.-> U[OS input events]
  H[Host and connection mode] --> P[Runtime capabilities]
  P --> G{Policy and permission}
  C -.-> G
  G -->|allowed| V[Optional image processing]
  G -->|unavailable| X[Manual placement or disable]
  U --> A[Application]
  V --> A
  X --> A
  R --> A
  A --> L[Local scene and composition]
  R --> L
  L --> O[Display and optics]
  A -.-> S[Shared semantic events]
  S -.-> A
```

## Infrastructure architecture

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

## Interoperability map

```mermaid
flowchart LR
  A[Source scene] --> B[USD composition]
  B --> C[Validated glTF subset]
  C --> D[Target scene]
  E[Source user] --> F[Explicit account binding]
  F --> G[Target policy]
  H[Source placement] --> I[Frame and revision]
  I --> J[Target localization]
  J --> D
  G --> D
  K[Input intent] --> L[Target action binding]
  L --> D
```

## Spatial computing stack

```mermaid
flowchart TD
  H[Cameras and inertial sensors] --> T[System tracking and sensor permissions]
  I[Controllers or accessible input] --> X[Runtime actions and view timing]
  T --> X
  X --> A[Application intent and interaction]
  T --> L[Local frame and anchor resolution]
  L <--> P[Optional hosted localization]
  L --> S[Scene transforms and revision]
  A --> F[Simulation and animation]
  F --> S
  B[Authoring and asset validation] --> S
  S --> G[Stereo renderer and GPU]
  X --> G
  G --> C[System compositor and display]
  S --> U[Audio and haptic cues]
  A <--> N[Optional session authority]
  N --> S
  N --> D[Durable object state]
```

## Spatial system dependencies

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

```mermaid
flowchart TD
D[Headset tracking] --> R[Local runtime] --> E[Engine and lesson] --> F[Two eye views] --> C[Compositor and display]
I[Accessible input] --> E
E <--> S[On-device checkpoint]
```

```mermaid
flowchart TD
A[Student intent] --> G[Membership check]
B[Teacher intent] --> G
G --> R[Room authority] --> Q[Accepted revision]
Q --> D[Replica on each client] --> L[Independent local rendering]
V[Voice channel] --> L
```

```mermaid
flowchart TD
S[Read authorized note] --> O[Object and site revision]
T[Track current surroundings] --> A[Resolve reference]
O --> C{Identity and position verified}
A --> C
C -->|Yes| P[Place annotation]
C -->|No| H[Hold placement and show list]
```

```mermaid
flowchart TD
D[Client] --> I[Authenticate and check role] --> A[Application service]
A --> B[Durable revision store]
A --> R[Room updates] --> D
C[Model store] --> N[Content cache] --> D
A --> M[Restricted operational metrics]
```

```mermaid
flowchart TD
S[Common object ID and asset revision] --> A[Headset adapter]
S --> B[Mobile AR adapter]
S --> C[Browser adapter]
A --> R[Native session and controllers]
B --> P[Provider tracking and touch]
C --> W[Browser capability check and 2D fallback]
```

## Unified spatial computing technology map

```mermaid
flowchart TB
  subgraph Device
    H[1 Sensors and display] --> O[2 Device OS]
    O --> T[3 Tracking and environment]
    T --> R[4 Runtime and presentation]
    O --> R
    R --> E[5 Engine and simulation]
    E -->|Submit layers| R
    R -->|Composed view| H
    S[6 SDKs and APIs] --> L[7 Lesson logic]
    S --> E
    E <--> L
    L --> U[14 Learner experience]
    H --> U
    U -->|Action| L
  end
  subgraph Shared services
    N[8 Networking] --> D[9 Spatial database]
    N --> P[10 Persistence and recovery]
    P <--> D
    C[12 Cloud and edge] -.-> P
    C -.-> N
  end
  L -.-> N
  N -.-> L
  I[11 Identity and security] -.-> L
  I -.-> P
  I -.-> D
  X[13 Deployment and operations] -.-> L
  X -.-> C
  X -.-> I
```

## 10 · Creation

    Existing Blender → export preset → validator → proposed intent comparison
    Approved version → proposed release catalogue → native host preview
    Unsupported observation → hold and return to author

## 11 · Execution

    Existing runtime → input → proposed intent → validate rule and cursor
         ↑                                              ↓
         └── draw accepted state ← owner receipt ← allowed effect

## 12 · Persistence

    Existing database → proposed checkpoint + tail + accepted head
         ↓
    Validate version, digest, sequence and current grant → publish or hold

## 13 · Synchronization

    Existing network → two proposed edits at revision 7 → one owner
    Accepted 8 → filtered event → current clients
    Stale base → conflict → fetch 8 → intentional resubmission

## 16 · Permissions

    Existing identity → proposed tenant membership → resource and action
    Current policy → permit limited view or deny → minimal audit
    Revocation → end subscriptions → invalidate projections

## 17 · Trust boundaries

    Untrusted content | existing sandbox | proposed typed observation
    External caller   | existing secure transport | proposed policy and limits
    Private records   | proposed output filter | intended audience only

## 18 · Recovery

    Existing protected backup → proposed isolated restore → compare trusted head
    Reapply deletions and grants → reconcile receipts → controlled reopening
    Missing proof → stay closed or expose only verified safe material
