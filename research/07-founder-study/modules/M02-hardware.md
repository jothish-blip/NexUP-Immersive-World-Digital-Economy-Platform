# M02 · AR, VR, MR and XR Hardware

## 2. Related research report

[R02 · Hardware, tracking and application access](../../01-research-reports/R02-hardware-ecosystem.md) · [Source verification](../../03-datasets/source-verification-register.csv)

## 3. Prerequisites

Read [M01](M01-spatial-computing-fundamentals.md) first. Recall the difference between a fixed screen reminder and a label on the inlet.

## 4. Learning objectives

- Trace movement from a sensor measurement to an updated display.
- Compare device specifications with the capabilities a developer may actually use.
- Diagnose a target-specific difference without assuming that the cloud caused it.

## 5. Beginner-friendly introduction

Two students retrieve the same lesson revision. One sees a steady note over the red inlet. The other sees it slide across the table. Imagine that the first camera sees a patterned surface and the second sees a glossy blank patch. Equal notes in storage do not imply equal visual evidence at the devices.

A second difference can appear after fifteen minutes. A device that drew the lesson smoothly at first might slow down as it warms. Time since launch belongs in a useful description of the problem.

## 6. Essential terminology

- **Three degrees of freedom (3DoF)** cover turning, looking up or down and tilting sideways. **Six degrees of freedom (6DoF)** add moving sideways, vertically and forward or backward. Leaning around the pump needs translation.
- **Inertial measurement unit (IMU)** combines motion sensors. A gyroscope measures angular velocity. An accelerometer measures specific force, which requires orientation and gravity handling to estimate movement.
- **Depth** estimates distance to visible surfaces. **Occlusion** occurs when one surface hides another.
- **CPU** means central processing unit. **GPU** means graphics processing unit. They handle different kinds of computational work.

## 7. Foundational concepts

Three questions are easily confused. Where is the student looking from? Which physical surfaces are visible? Which object is the intended pump? A pose estimate answers the first. A depth map can help with the second. Neither identifies a particular piece of equipment by itself.

A **surface** may be detected by grouping visual observations that appear to lie on a plane. A tabletop estimate is useful for placing a model. It may extend past the edge or change as the device sees more of the room [A28]. Placement should reflect that uncertainty.

## 8. Technical mechanisms

**Motion and vision.** The device can estimate fast movement using its IMU. Small biases accumulate as measurements are combined over time. Cameras observe distinctive image features across views. Matching the features helps correct motion estimates. Simultaneous localization and mapping (SLAM) estimates a device’s location while building a representation of its surroundings. If the map changes, the estimated coordinates can change too [A28].

**Depth and input.** LiDAR uses light to measure range. A phone may instead estimate depth from movement and combine available sensor data [A12]. A hand tracker can estimate joint positions, while input software can interpret a pinch as selection. Eye tracking may support indirect selection without revealing raw gaze to the lesson [B06 B32]. A controller, keyboard or list selection may be needed when a gesture is inaccessible [D29].

**Output.** Lenses direct display light toward each eye. Different views provide depth cues. Spatial audio can locate a sound near the inlet. Haptics can provide tactile feedback on a compatible controller. A lesson should also confirm success visually or through another accessible channel.

## 9. System architecture

The CPU coordinates lesson logic and submits work. The GPU draws the views. Device memory must hold active models, textures and image buffers. A battery supplies energy. Heat can lead to lower processing limits [A29]. Wireless networking can deliver a shared edit while local tracking keeps updating. A faster connection alone cannot restore lost visual detail or increase available device memory.

Compare the paths below. Video passthrough puts the view of the room through a camera and display. Transparent glasses let the real scene reach the eye optically. In the latter, hiding real light behind a virtual object may require additional optical controls [R02].

## 10. Technology diagrams

```mermaid
flowchart TD
A[Room light] --> B[Passthrough cameras]
B --> C[Combine captured and rendered views]
D[Tracking and graphics] --> C
C --> E[Headset display and lenses]
A --> F[Transparent optical path]
D --> G[Projected overlay]
G --> F
F --> H[Combined view at eye]
E --> I[Reconstructed view at eye]
```

## 11. Real-world examples

A phone may support AR depth without dedicated LiDAR. A headset connected to a PC can have different input or feedback features from the same headset connected to its original console [A07]. A lightweight pair of glasses may still require a separate computing unit [A06]. An AI assistant answering spoken questions may need no registered display.

## 12. Existing technologies and providers

|Device or class|Documented capability|What remains to check|
|---|---|---|
|Vision Pro M5 [T01 A02]|Cameras and LiDAR|Enterprise entitlement and license for main-camera access.|
|Quest 3 and 3S [A03]|Passthrough camera API on supported versions|Permission and runtime version on the school fleet.|
|Galaxy XR [A05]|Depth and eye and hand sensing|Which streams the app can request.|
|PS VR2 [A07]|Eye tracking on PS5 unavailable through the documented PC route|Alternative controls and tactile feedback by host.|
|XREAL AURA [A06]|Transparent display with separate compute|Cable, battery and permitted app workflow.|
|Display eyewear [A04]|Glanceable navigation features|Whether an external app can place arbitrary labels.|

## 13. Practical application workflow

1. Record headset or phone, host, OS, runtime, input mode and app build.
2. Identify each requirement. Reading a note and registering an arrow impose different constraints.
3. Separate installed sensor, exposed interface, granted permission and sustained result.
4. Predict behavior when tracking falls below acceptable quality or the network disconnects. A locally cached permitted lesson can continue only within its access rules.
5. Reserve physical alignment, heat and comfort claims for authorized target testing.

## 14. Technical limitations

Software can reduce visible model detail, request a simpler interaction or report degraded tracking. It cannot add an absent sensor, enlarge a lens, guarantee reliable depth on every surface or override a denied capability. Device makers control thermal policy and access to many measurement streams. An operator may additionally restrict them.

## 15. Research evidence and uncertainty

The [hardware comparison](../../03-datasets/hardware-comparison.csv) records published capabilities and caveats. A01 was corroborated using T01 from the same manufacturer. The source family does not supply independent benchmarks. The two-student scenario is hypothetical. No device testing took place.

## 16. Relationship to NexUP

A proposed NexEngine adapter might surface capability differences. A NexNodes record could associate a sanitized failure with its exact device and runtime. Neither can restore an unavailable sensor. Whether this saves effort beyond existing device tools depends on how often these distinctions change the remedy.

## 17. Practical exercises

**E02 · Paper exercise.** Compare an AR phone with depth from motion and a headset with a depth sensor but no raw camera permission. For each, classify reading a note, estimating a table and inspecting camera pixels as possible, conditional or unavailable. List assumptions.

**Expected outcome** — Distinguish a hardware feature from an application capability. [Exercise collection](../practical-exercises/module-exercises.md).

## 18. Founder reasoning exercises

Extend E02. Which support promise could a software supplier honestly make across both configurations? What evidence would require help from a manufacturer?

## 19. Knowledge assessment

Attempt the five [module assessment prompts for M02](../assessments/module-assessments.md) before using the separate answer guide. Draw the flow from memory and identify one assumption.

## 20. Module summary

Separate sensing, estimation, interpretation and permission. Check the complete host configuration over time before attributing inconsistent behavior to a common service.

## 21. Completion criteria

Explain why orientation alone cannot support leaning and identify one software fallback and one physical constraint. Retain your exercise and assessment responses for review. Record your own progress in the [study tracker](../study-tracker.md).

## 22. References and further reading

- A28 · [Google — Fundamental concepts  |  ARCore  |  Google for Developers](https://developers.google.com/ar/develop/fundamentals)
- A12 · [Google — Depth adds realism  |  ARCore  |  Google for Developers](https://developers.google.com/ar/develop/depth)
- T01 · [Apple — Apple Vision Pro - Technical Specifications](https://www.apple.com/apple-vision-pro/specs/)
- A02 · [Apple — Accessing the main camera | Apple Developer Documentation](https://developer.apple.com/documentation/visionos/accessing-the-main-camera?changes=la___4____8%2Cla___4____8)
- A03 · [Meta — Passthrough Camera API Overview | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/unity/unity-pca-overview/)
- A07 · [Sony Interactive Entertainment — Differences between PS VR2 on PC and on PS5 console](https://www.playstation.com/en-us/support/hardware/ps-vr2-console-pc-difference/)
- A29 · [Meta — CPU and GPU levels | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/unreal/os-cpu-gpu-levels/)

[Glossary](../terminology-glossary.md) · [Study library](../README.md) · [Continue to M03](M03-operating-systems.md)
