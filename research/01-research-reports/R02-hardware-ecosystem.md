# R02 — Hardware, tracking and application access

**Research date** 13 December 2026 · [Program](../README.md) · [Source register](../03-datasets/source-verification-register.csv)

## Research objectives

Identify the portable unit of behavior across phones, immersive headsets and glasses. Separate vendor claims from capabilities an application can rely on.

## Executive summary

**CORROBORATED FINDING · High.** Hardware presence, host support and application authorization are separate conditions [A01 A02 A03 A07]. NexUP can aim for portable task records and outcomes. It would still need device-specific validation for sensing, input and presentation.

## Scope and methodology

Compare official specifications, launch notices, support terms and developer documentation. [Device matrix](../03-datasets/hardware-comparison.csv) distinguishes silicon and infrastructure from end devices. Quoted prices are dated US launch references. Blank prices indicate no dependable comparable quote. Documentation alone does not establish retail availability on the research date.

## Foundational concepts

Think of a headset as a moving camera, a computer estimating where that camera is, and a display drawing from the estimated viewpoint. Six degrees of freedom means three translations and three rotations. A pose is that combined estimate at a particular time in a particular frame. A measurement without frame and time has limited use to another device.

## Current technology landscape

| Device class | Examples and published status | Engineering consequence |
|---|---|---|
| Video mixed reality | Apple Vision Pro M5 has M5 and R1 processors, micro-OLED displays and LiDAR [A01]. Samsung's Galaxy XR pairs Android XR with Snapdragon XR2+ Gen 2 and a depth sensor [A05] | Composition can combine camera images with virtual surfaces. Raw camera access requires separate review |
| Standalone and PC | Meta documents camera API support for Quest 3, 3S and Meta VR Glasses [A03]. HTC lists Focus Vision with LCD, eye tracking, depth, Wi-Fi and DisplayPort [A08] | Test host and transport alongside device |
| Console VR | Sony PS VR2 supports different functionality when used with PC [A07] | A portability test must include feedback and input |
| Transparent displays | XREAL AURA opened orders October 28, 2026 in the US, Canada and Korea. Google stated US launch pricing from $1,099 through year-end [A06] | The glasses use a cable and compute puck. A light frame can shift weight away from the face without removing the battery requirement |
| AI eyewear | Meta announced expanded head-up navigation and ordering for Ray-Ban Display [A04] | A glanceable prompt does not establish arbitrary 3D placement. Treat audio-only endpoints as a separate task mode |
| Mobile | ARCore can combine motion depth with available hardware measurements [A12] | A phone may support occlusion without LiDAR |
| Legacy fleets | Magic Leap 2 terms permit reseller delivery through December 31, 2026 with later sale or delivery support limitations absent separate agreement [A09]. Microsoft states HoloLens 2 general security servicing through December 2027 with a separate UK statement [A16] | Check actual contract and exit options before relying on a fleet |

## Detailed technical analysis

### Compatibility check for the same lesson

**Documented boundaries, 13 December 2026.** No model was handled or benchmarked. The [US Apple listing](https://www.apple.com/apple-vision-pro/specs/) [T01] confirms the M5 specification in the same vendor’s regional record [A01]. It is not an independent performance measurement. The visionOS 26 sample uses an entitlement and enterprise license for main-camera access [A02]. By contrast, Meta documents Camera2 on Quest 3 and 3S from Horizon OS v74 with permission, and adds a square capture option at v83 [A03]. Code assuming a fixed rectangular feed could misinterpret pixel coordinates after a resolution change. Check the negotiated image dimensions before projecting a point. A learner who cannot grant camera access might still inspect a pre-authored model, while an image-dependent alignment task must remain unavailable.

**Availability is a separate question.** Samsung’s US Galaxy XR announcement dates to 21 October 2025 [A05]. Google’s 28 October 2026 AURA announcement specifies adult ordering and scheduled US retail shipments [A06]. Neither verifies present stock. Magic Leap’s published terms specify a 31 March 2026 direct-sales cutoff subject to agreement, with authorized reseller deliveries through 31 December 2026 and support restrictions on later sales or deliveries [A09]. Microsoft reports production ceased in December 2024. Its HoloLens 2 November 2024 release note cites monthly security servicing through December 2027, while the UK PSTI section gives a minimum security period through 28 February 2028 for units purchased by 28 February 2025 [A16]. Apply the relevant jurisdiction, OS build and purchase record before promising service.

**TECHNICAL INFERENCE · engineering model grounded in A01 A05 A12 A28 A29.**

1. Calibrate camera geometry and timing. Integrate angular rate and acceleration from the inertial measurement unit for quick motion estimates. Bias accumulates, so match visual details across frames to constrain drift. Repeated textures, blank walls and sudden motion can weaken those constraints.
2. Estimate scene surfaces. Time-of-flight measures a light return to infer distance. Motion-based methods infer depth from viewpoint changes. A depth map tells the renderer which surface may hide an object. A stable application identifier must survive changes in that estimate.
3. Transform a saved object from its reference anchor into the current tracking frame, then into each eye's viewpoint. For a small angular error θ in radians, lateral displacement is approximately distance × θ. One degree at two metres gives about 35 mm. That may be tolerable for a floating label and unacceptable for a precise overlay. The example is geometry, not a headset accuracy measurement.
4. Update hands, gaze, voice or controller actions through runtime events. Gaze may inform selective high-resolution rendering. Treat focus and deliberate activation separately. Spatial audio uses head-relative direction to position sounds. Pair cues with captions and visible confirmation because sound and haptics may be unavailable.
5. Supply the view for composition. At 90 Hz each interval is about 11.1 ms. Tracking, simulation, rendering, composition and scanout can overlap. Apple's quoted 12 ms photon-to-photon figure [A01] concerns a different measurement from a full input-to-response path. Neither number is a network allowance.
6. Test after thermal stabilization. Meta documents lower clock ceilings under throttling [A29]. A short test may hide missed frames after sustained use. Record frame-time tails, battery draw, charging state, ambient conditions and perceived comfort.

## Existing technologies and solutions

Qualcomm advertises support for at least twelve concurrent cameras in XR2+ Gen 2 [A10]. A headset maker chooses which sensors to fit and expose. NVIDIA CloudXR offers server runtime and client paths including Apple devices [A11]. Remote rendering can move GPU work off the device but adds encoding, transmission and decoding. A wired connection trades roaming freedom for a different delay and reliability profile.

## Architecture and technology diagrams

```mermaid
flowchart LR
  IMU[Inertial] --> F[Pose fusion]
  CAM[Cameras] --> F
  CAM --> G[Surfaces]
  DEP[Optional depth] --> G
  F --> RT[Runtime]
  G --> RT
  RT --> APP[Authorized app view]
  APP --> CMP[Composition]
  F --> CMP
  CMP --> OPT[Optics]
```

See [dependencies and failure tests](../02-architecture/hardware-software-dependencies.md).

## Industry and developer evidence

Apple describes enterprise main-camera access [A02]. Meta documents an Android camera permission path, including narrower headset-camera permission [A03]. Sony lists missing HDR, gaze, headset feedback, advanced controller haptics and adaptive triggers on PC while retaining basic vibration [A07]. These are concrete counterexamples to feature detection by model name alone.

## Comparative analysis

| Workload | Portability estimate | Fallback and decision test |
|---|---|---|
| View a task record | High | Text or desktop view with keyboard and accessible labels |
| Point at an object | Medium | Ray, hand or list selection. Test equivalent completion |
| Restore physical placement | Conditional | Verify against known reference after resume. Require confirmation on uncertainty |
| Process camera pixels | Low | Request least privilege. Disable if enterprise or consent gates fail |
| Depend on exact tactile effects | Low | Provide another sensory channel and test recognition |

## Existing limitations

Video systems must capture and redraw the scene. Transparent optics pass real light, making dark virtual occlusion difficult without additional attenuation. Optical efficiency, eyebox (where the pupil can receive the image) and angular coverage trade off [A25]. Software cannot add a missing sensor, change lens aperture or recover occluded detail with certainty.

## Unresolved technical problems

Holographic research co-designs waveguides and image generation [A24]. A later metasurface article is indexed [A25]. The specific field and eyebox figures are withheld pending a full-text check. This does not establish high-volume yield, comfort or battery life. Avoid comparing fields of view across products without matching horizontal, vertical or diagonal definitions.

## Commercial implications

Samsung announced US launch pricing of $1,799.99 and up to two hours of general use [A05]. HTC lists up to two hours with swappable battery and region-dependent Wi-Fi 6E [A08]. For a full shift, budget charging, spares, prescription fit, cleaning, support and device management. Test local connectivity at the actual site.

## Relevance to NexUP

Preserve task semantics, role, revision and reference provenance above the device layer. Keep tracking and last-moment feedback local. Avoid centralizing raw motion traces. A study demonstrated identification across sessions in a specific 55,541-person dataset [A30].

## Potential opportunities

**RESEARCH HYPOTHESIS.** A shared capability and failure-test suite may interest integrators supporting multiple fleets. Possible partners include equipment loan labs, headset developer programs, engine providers and enterprise resellers. Seek access to change notices and reproducible fixtures if later authorized. No relationship is implied.

## Counterarguments and contradictory evidence

Single-device deployments can standardize on native tooling. Cross-device abstraction may remove useful features and impose maintenance costs greater than a second native path. A chip family shared by devices can reduce some porting effort [A05 A10].

## Technical and commercial risks

Model and OS combinations multiply support cost. Streaming can shift cost to GPU hours and bandwidth. Report watt-hours and bytes per successful task across phone, headset and streamed modes before claiming environmental savings.

## Research limitations

No physical lab, prescription-fit tests, firmware verification, distributor inventory check or independent benchmark. Magic Leap 2 documents world, depth and video cameras [D44]. Current inventory and Meta VR Glasses delivery status remain unverified. No unlisted feature should be read as absent.

## Key findings

Compute can be distributed. Optical and ergonomic constraints remain physical. The practical portability boundary is the outcome a user can complete under changing capabilities.

## Recommendations for further investigation

Test one phone, one standalone headset and a different runtime. Repeat a placement after sleep, network loss, permission refusal and a room change. Compare operator correction time with native implementations. Include seated, one-handed and nonvisual alternatives where the task allows.

## Confidence assessment

High for listed differences because support documents explicitly describe them. Medium for the proposed abstraction because no device trials were run. Low for independent demand until a buyer shares maintenance costs.

## References

- T01 · [Apple Vision Pro - Technical Specifications](https://www.apple.com/apple-vision-pro/specs/)

[Unified technology map](../02-architecture/unified-spatial-computing-technology-map.md) · [Verification register](../03-datasets/source-verification-register.csv)

- A01 · [Apple Vision Pro (M5) - Tech Specs – Apple Support (AU)](https://support.apple.com/en-au/125436)
- A02 · [Accessing the main camera | Apple Developer Documentation](https://developer.apple.com/documentation/visionos/accessing-the-main-camera?changes=la___4____8%2Cla___4____8)
- A03 · [Passthrough Camera API Overview | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/unity/unity-pca-overview/)
- A04 · [New Features for Meta Ray-Ban Display](https://about.fb.com/news/2026/09/new-features-for-meta-ray-ban-display-navigation-hologram/?noamp=mobile)
- A05 · [Introducing Galaxy XR: Opening New Worlds](https://news.samsung.com/us/introducing-galaxy-xr-opening-new-worlds/)
- A06 · [XREAL AURA launches as first Android XR glasses](https://blog.google/products-and-platforms/platforms/android/xreal-aura/)
- A07 · [Differences between PS VR2 on PC and on PS5 console](https://www.playstation.com/en-us/support/hardware/ps-vr2-console-pc-difference/)
- A08 · [VIVE Focus Vision - Specs for the Standalone PC VR Headset | VIVE United States](https://www.vive.com/us/product/vive-focus-vision/specs/)
- A09 · [Terms of Sale](https://www.magicleap.com/legal/terms-of-sale)
- A10 · [Qualcomm Accelerates New Wave of Mixed Reality Experiences with Snapdragon XR2+ Gen 2 | Qualcomm](https://www.qualcomm.com/news/releases/2024/01/qualcomm-accelerates-new-wave-of-mixed-reality-experiences-with-)
- A11 · [Getting CloudXR — NVIDIA CloudXR SDK](https://docs.nvidia.com/cloudxr-sdk/latest/getting_cloudxr.html)
- A12 · [Depth adds realism  |  ARCore  |  Google for Developers](https://developers.google.com/ar/develop/depth)
- A16 · [HoloLens 2 release notes | Microsoft Learn](https://learn.microsoft.com/en-us/hololens/hololens-release-notes)
- A24 · [Full-colour 3D holographic augmented-reality displays with metasurface waveguides](https://www.nature.com/articles/s41586-024-07386-0)
- A25 · [Metasurface waveguides for all-day augmented reality glasses](https://www.nature.com/articles/s41586-026-11277-x)
- A28 · [Fundamental concepts  |  ARCore  |  Google for Developers](https://developers.google.com/ar/develop/fundamentals)
- A29 · [CPU and GPU levels | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/unreal/os-cpu-gpu-levels/)
- A30 · [Unique Identification of 50,000+ Virtual Reality Users from Head & Hand Motion Data](https://www.usenix.org/conference/usenixsecurity23/presentation/nair-identification)

- D44 · [Magic Leap 2 sensors](https://developer-docs.magicleap.cloud/docs/12-Dec-2024/device/hardware/sensors/)

---

**Continue** · [R03 · operating systems architecture](../01-research-reports/R03-operating-systems-architecture.md) · [All reports](../README.md)
