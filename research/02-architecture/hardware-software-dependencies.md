# What can the application actually use?

[Hardware report](../01-research-reports/R02-hardware-ecosystem.md) · [Matrix](../03-datasets/hardware-comparison.csv) · [Evidence](../03-datasets/source-verification-register.csv)

A conceptual dependency graph for comparing devices. Paths vary by runtime. Dashed paths are optional. An arrow denotes data flow or a condition to check.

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

| Dependency loss | Observable failure | Proposed response | Check |
|---|---|---|---|
| Camera API unavailable despite passthrough | No frames | Use mediated input or stop the affected workflow | Enterprise entitlement vs Android permission [A02 A03] |
| Tracking frame replaced | Marker jumps on resume | Freeze spatial edits, reacquire known reference and verify residual | Move device between two surveyed marks and repeat |
| No hardware range sensor | Depth quality varies during movement | Query software depth and allow coarse placement | Motion depth [A12] |
| Gaze or feedback lost on host switch | Focus or confirmation fails | Provide button, caption and visible confirmation | Compare PS5 with PC [A07] |
| Network saturation | Remote image stalls | Show stale status and retain local exit controls | CloudXR client/server split [A11] |
| Battery change or app suspend | Interrupted action | Persist last confirmed event and suppress duplicate submission | Hot-swap claims require app test [A08] |

A conformance record should include model, host, runtime build, session mode, permission state, tested capability, outcome, recovery time and test date. Leave camera frames, eye trajectories and room meshes out of ordinary diagnostics. If an unavailable input is essential for correct placement, stop and explain why.


[Unified map and provider examples](unified-spatial-computing-technology-map.md)
