# 07.03 · A release has thirteen handoffs

A team first defines success, chooses a host and authors a scene. A useful integration goes where the information needed to diagnose a defect still exists. For a missing property, that point is between export and application binding. For an orphaned object, it is the migration boundary. For a selection rule, it is the event-to-action boundary.

| Stage | Tools | Developer still owns | Potential change |
| --- | --- | --- | --- |
| Plan | Design brief and acceptance sheet | Choose repeat task, audience and failure cost | Identify observable acceptance field |
| Choose technology | Unity, Unreal, Godot or web stack | Select runtime and device profile | Check reader eligibility first |
| Create environment | Blender and host editor | Set units, scale, anchors and naming | Reserve stable object identity |
| Prepare assets | Blender glTF export or USD composition | Select supported export options and intended losses | Compare actual source with declared requirement |
| Configure object | Three.js or Babylon.js loader | Bind node to lesson behavior | Observe named property in both readers |
| Program logic | C#, Blueprints or engine scripts | Define progression and ordering | MC could map one condition |
| Interaction and sound | Unity XR tools or WebXR plus host audio | Choose actions, feedback and accessibility | No MA runtime action |
| Physics and simulation | Engine physics solver | Define fidelity and timing | No MA solver work |
| Save progress | SQLite or managed storage | Define version migration and recovery | MB could restore logical IDs |
| Networking | Managed multiplayer and backend | Choose authority, policy and conflict handling | No MA network, possible later repair |
| Test | Validator, reference viewer, scripts and native logs | Adjudicate failures and repeat | Run MA alongside best local controls |
| Device integration | Godot OpenXR, Unreal OpenXR or browser XR | Check hardware, extensions, comfort and permissions | Keep physical tests separate |
| Ship and maintain | Version control, release tools and cloud hosting | Pin, monitor, diagnose and roll back | Archive minimal report with version pair |

[Complete table](../../03-datasets/developer-workflow-comparison.csv)

[Before and after diagrams](../developer-workflows/workflow-atlas.md) distinguish a browser pipeline, native XR builds, a Godot project and a hosted application. In each case retain the best existing checks. No integration can certify actions on an unobserved device. Compare the full release effort including setup, error investigation, updates and removal.
