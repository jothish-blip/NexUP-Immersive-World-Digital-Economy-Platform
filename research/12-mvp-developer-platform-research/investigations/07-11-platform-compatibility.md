# 07.11 · What compatibility could mean

Compatibility has at least four independent layers. Can the program read the file? Does the host expose the expected value? Does the application respond correctly? Does the actual device meet user needs? The first two can sometimes be inspected without a headset. They cannot settle the last two.

| Surface | Evidence class | Constraint | Required validation |
| --- | --- | --- | --- |
| M5 Mac desktop | Supported by existing experimental evidence | No installed NexUP product | Repeat under approved versions before claims |
| Web browser | Potentially feasible integration | Sandbox and browser differences | Separate browser matrix |
| Windows and Linux desktops | Requires independent testing | Case rules and binary dependencies | Independent installation and exit |
| Android and iOS | Requires hardware | Mobile packaging and host lifecycle | Physical release builds |
| AR devices | Requires hardware | Tracking loss and environment changes | Calibrated sites |
| VR headset | Requires hardware | Runtime and focus differences | Two approved profiles |
| Mixed reality | Unknown | Extension and permission availability | Device review before scope |
| Unity | Requires implementation | Shader and player build differences | Target-specific round trip |
| Unreal | Requires implementation | Export baking and runtime choice | Compare cooked output |
| Godot | Requires implementation | Import settings vary | Controlled import with export options |
| Three.js and Babylon.js | Supported by existing experimental evidence | No visual parity evidence | Real representative assets required |
| WebXR | Technically constrained | Availability, secure context and consent | Browser and device tests |
| OpenXR | Technically constrained | Extension and runtime differences | Per-runtime capability review |

[Complete table](../../03-datasets/platform-compatibility-matrix.csv)

“Supported by existing experimental evidence” refers strictly to an earlier local fixture. It is not a support list. A WebXR browser may expose a session without implementing a particular interaction. OpenXR does not automatically convert a vendor’s saved map. An engine editor may differ from a packaged application. A headless observation cannot certify pixels, frame pacing, comfort, permission prompts or hardware operation.

Before any compatibility claim, record OS, reader, plugin, exporter options, content rights, input profile and build target. Validate the same controlled source on the actual target, including failure and exit. X03 and X04 remain blocked. No new compatibility trials occurred.
