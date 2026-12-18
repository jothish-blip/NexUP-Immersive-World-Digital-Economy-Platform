# From a sensor observation to a shared object

[Program index](../README.md) · [Hardware dependencies](hardware-software-dependencies.md) · [Infrastructure](infrastructure-architecture.md)

**TECHNICAL INFERENCE · Medium.** Functional dependencies vary by runtime. Arrows represent information flowing between responsibilities. A private, offline VR application can omit both external branches.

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

|Dependency|Typical diagnostic question|Evidence|
|---|---|---|
|Tracking to display|Are views predicted for the correct time and is rendering requested?|C50, C03|
|Content to scene|Did the importer preserve hierarchy, units and supported attributes?|C06, C48|
|Simulation to frame|Are fixed-step catch-up and collision tests exhausting the CPU budget?|C09, C47|
|GPU to display|Which eye pass, texture copy or lighting feature changes the frame tail?|C01, C38|
|Anchor to object|Does the current site match the reference, and how far is the object from the anchor?|C27, C44|
|Session to record|Is the authoritative revision recoverable and access still permitted?|C25, C37|

A useful test is to disconnect the network during a grab. Local view updates should continue where local rendering is available. An uncertain edit should remain visibly pending. A successful reconnection must verify the committed revision and current reference frame independently.

[Rendering analysis](../01-research-reports/R05-engines-rendering-simulation.md) · [Source register](../03-datasets/source-verification-register.csv)


[Unified map and provider examples](unified-spatial-computing-technology-map.md)
