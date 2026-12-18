# What survives transfer?

[R08](../01-research-reports/R08-standards-interoperability.md) · [Source register](../03-datasets/source-verification-register.csv) · 13 December 2026

**TECHNICAL INFERENCE · Medium.** Each arrow is a separate acceptance test.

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

| Boundary | Preserve | Test before claiming compatibility |
|---|---|---|
| Asset [B22, B23] | Stable source ID, version, license and asset digest | Test scale, handedness, texture, animation and unsupported extensions |
| Interaction [B17, B32] | Intent such as select or undo | Test gaze-mediated input, controller and accessible alternative |
| Location [B07, B29] | Reference provenance, units, transform direction, timestamp, confidence | Resolve independently and measure alignment against a known point |
| Identity | Explicit account mapping and authorization evidence | Reject revoked access after import and on offline resume |
| Environment | Content, dependency list, schema, behavior versions | Compare state after deterministic input and rollback |
| Deployment [B16, B33] | Target capability requirements | Verify runtime extension, permissions, packaging and physical launch |

A geometry-only import can pass its own test while failing the environment test. An export receipt should identify omissions, unsupported behaviors and unresolved locations. Never imply that a mapping service license transfers with a scene.


[Unified map and provider examples](unified-spatial-computing-technology-map.md)
