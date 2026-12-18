# Fourteen application contexts

These are plausible reference workflows assembled from public components. A row does not claim a customer uses this exact stack or suffered the cited failure. The last column links the analogy to an observed case or documented limit.

| Application | Illustrative stack | Dependency | Integration work | Operating risk | Reusable requirement and basis |
| --- | --- | --- | --- | --- | --- |
| Standalone VR | Godot, OpenXR | Vendor runtime and local save | Focus and firmware qualification | Lost controllers after resume | Lifecycle assertion · P011 |
| Multiplayer VR | Unity, Photon Fusion | Room authority and voice | Transfer object ownership | Remote correction jumps | Ownership history · P121 |
| AR navigation | ARCore Geospatial | Localization and maps | Recheck position after backgrounding | Terrain pose change | Reference validation · P041 |
| AR equipment maintenance | ARKit world map | Device observations and service records | Bind equipment ID to verified location | Scene changes impede relocalization | Fallback confirmation · P051 |
| Spatial collaboration | Unreal Multi-User | Epic session and version control | Persist then submit | Local state diverges from repository | Commit receipt · P131 |
| Educational applications | Quest fleet and ArborXR | Device enrollment and content versions | Confirm builds before classes | Dashboard can lag | Independent build check · P162 RC12 |
| Enterprise training | Managed Apple Vision Pro | Identity, guest reset and course store | Separate progress from device cache | Token reset and content handling differ | Session handoff · RE04 P071 |
| Industrial simulation | Isaac Lab and NVIDIA GPU | Solver, renderer and model versions | Pin seed and compare observations | Vision divergence | Reproducibility record · P211 |
| Architecture and design | Blender, Unreal, glTF | Exporter and material bindings | Check metadata and baked materials | Extras may disappear | Round-trip checks · P081 RA13 |
| Digital twins | AWS IoT TwinMaker, PostGIS as separate options | Sensor identities and spatial queries | Associate revisions with metric frames | Slow query under wrong index | Query plan review · D34 P021 |
| Persistent personal environments | Unity Authentication and Cloud Save | Durable account and revision history | Recover linked state | Unlinked guest and old saves | Continuity evidence · P061 P031 |
| Shared spatial environments | Meta sharing, Cloud Anchors alternatives | Authorized groups and lookup | Resolve and verify each client | Group missing in packaged build | Distinguish scope and tracking · P02 |
| Spatial productivity | OpenXR host and engine actions | Device profiles and saved layouts | Translate actions across controllers | Analogue value reduced to click | Profile checks · P091 |
| Spatial AI | LiteRT or ARCore semantics | Models, labels and device support | Calibrate by view and environment | Score changes or unsupported indoor use | Abstention tests · P201 RE14 |

Asset expectations travel most easily across design, training and entertainment when teams share file formats. A pose check for equipment cannot inherit a game’s tolerances. Shared session cleanup transfers broadly but may be supplied by managed devices. Clinical, industrial and consumer adoption cannot be inferred from one education purchase.

[Discovery index](../README.md) · [Verification register](../../03-datasets/source-verification-register.csv)
