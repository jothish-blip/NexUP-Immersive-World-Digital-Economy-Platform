# M14 · Future of Spatial Computing

## 2. Related research report

[R14 · Long-term evolution and research options](../../01-research-reports/R14-long-term-industry-evolution.md)

## 3. Prerequisites

Review [M01](M01-spatial-computing-fundamentals.md) on device categories, [M08](M08-standards-interoperability.md) on portability and [M13](M13-engineering-feasibility.md) on the obligations behind a service.

## 4. Learning objectives

Distinguish a documented capability from a prediction of adoption. Construct three plausible futures for the same laboratory lesson. Identify an observation that weakens each account and a technical capability that remains useful across them.

## 5. Beginner-friendly introduction

Imagine three universities ten years from now. One teaching team still holds a tablet near the pump. Another hands out lightweight glasses with a display. A third uses voice guidance with an occasional diagram. Each group can learn the same lesson, but the number of camera frames, synchronized objects and remote sessions may differ sharply. The task can outlast its interface.

## 6. Essential terminology

- A **scenario** is an internally consistent set of assumptions. An **indicator** is an observation that changes confidence in those assumptions. A **cohort** is a defined group tracked over time.
- **Multimodal interaction** combines signals such as speech and pointing. A **context-aware interface** adjusts its response to relevant circumstances such as the active lesson or user role.
- **Spatial AI** refers here to methods that interpret spatial relationships or act on them. An **agent** may propose or perform a sequence of actions within its authority.
- A **digital twin** in this lesson connects a digital representation to a particular physical system and its changing state. A static 3D drawing can help identify the inlet without providing that connection.

## 7. Foundational concepts

### Ask what exactly has been demonstrated

|Maturity|Claim that fits the evidence|Unsupported leap|
|---|---|---|
|Established in a bounded setting|Compatible phones can estimate pose and identify planes (A28)|Every room can be matched reliably months later|
|Emerging|Commercial display eyewear offers selected forms of visual assistance (A04, A06)|All glasses support immersive third-party applications|
|Research stage|Published optical work explores holographic displays and metasurface waveguides (A24, A25)|Manufacturing, comfort and outdoor brightness are economically solved|
|Speculative|One assistant might carry context across every operating system|Suppliers will grant equivalent data and delegation rights|

Maturity applies to the specific claim. A sensor can be commercial, a feature using it experimental and the business case for a related service speculative.

## 8. Technical mechanisms

### When the user says “that inlet”

Consider a hypothetical spatial assistant. The instructor points to a pump while asking a question. The device estimates a pointing direction and measures when it occurred. The app looks up objects near that direction in the correct coordinate frame. The assistant combines speech, visible objects and the lesson revision to propose a match. If two inlets remain plausible, it asks for clarification. A response that sounds certain provides no independent evidence of geometric accuracy.

A private preference might stay on the device. Shared lesson state might be checked against a regional service. A computationally expensive comparison could be processed near the site if permission, delay and cost permit it. This division of work is one possible form of distributed intelligence. If the link fails, preserving the local worksheet may be more useful than presenting a stale shared instruction.

The application must still check whether the instructor can edit the lesson. An assistant allowed to describe an object does not automatically have permission to move it. Proposed edits should preserve attribution and support human review.

## 9. System architecture

A future operating system might manage object references across apps and limit access to raw sensors. That could make a shared lesson easier to deliver and reduce demand for third-party middleware simultaneously. An open ecosystem would also need usable export formats, revocable access, documented capabilities and a way to verify placement on the target. Agreement on a file format alone cannot supply these rights (B22, B29, B05).

## 10. Technology diagrams

```mermaid
flowchart TD
S[Speech and pointing] --> L[Local context]
R[Current lesson revision] --> L
L --> C{Reference clear}
C -->|No| Q[Ask for clarification]
C -->|Yes| P[Check role and proposed action]
P --> H[Human review]
H --> U[Authorized revision if accepted]
U --> R
```

A clear reference answers which object is involved. The next two stages determine who may alter it and whether the change is appropriate. This illustrative diagram leaves the processing location open.

## 11. Real-world examples

Project Starline research (A20) combines multiple views, capture and display technology for remote presence. A volumetric call aims to convey three-dimensional appearance as viewpoint changes. It can add work for capture, alignment, compression, transport and reconstruction. Compare a remote instructor pointing to a fixed inlet using a shared model with a full volumetric call. The extra visual information is valuable only if it improves the task enough to justify its cost and accessibility burden.

## 12. Existing technologies and providers

NVIDIA Isaac Sim (A27) illustrates the use of simulation and synthetic data in robotics. A virtual pump can vary appearance and viewpoint systematically. Applying an inference from that model to the actual lab requires checking calibration, timing, unit conventions and differences from the real object. A polished simulation can hide a missing sensor or obsolete model revision.

ITU’s IMT-2030 framework (A26) includes immersive communication. A standards ambition alone supplies no latency guarantee. Headset processing, access networks, queueing, server work and display time still contribute to the experienced delay. CloudXR guidance (C08) describes a particular workload. Its network conditions should not be assigned automatically to a synchronized text annotation.

## 13. Practical application workflow

### Keep the teaching task constant while changing the world around it

All scenarios below are conditional. No probability or launch date is assigned.

|Scenario and assumption|Effect on the lab and infrastructure|Indicator and competing explanation|
|---|---|---|
|Slow adoption. Cost, heat, wearability or training burden restrict use.|Managed rooms and tablets dominate. Offline access, repair, export and local identity matter. Fixed regional GPU capacity is risky.|Specialized schools renew while broad active use stagnates. Renewals might cover hardware service alone.|
|Moderate adoption. Different device families coexist.|Learners move between phones, headsets and desktops. Cross-device checks, shared revisions and recovery matter.|Repeated transfers and paid maintenance across terms. One engine may already absorb the differences.|
|Rapid adoption. Comfortable devices and sustained use become common.|Frequent shared work raises synchronization, privacy, delegated identity and support requirements.|Growth in repeat third-party use and spending. Bundled OS services might capture most of the value.|

R14 examines one to three years, three to five, five to ten and beyond ten years. Nearer questions include repeat use after initial novelty. Later questions include whether device changes preserve authorization and context. Uncertainty grows when a scenario requires simultaneous progress in optics, networking, platform policies and purchasing behavior.

## 14. Technical limitations

Lightweight AR glasses face competing demands for brightness, useful viewing area, battery capacity and heat management. Better networking does not change lens efficiency. Persistent mixed reality also depends on reference stability after a room changes. A fast but incorrect match can be worse than an explicit request for confirmation. Assistive access, bystander privacy and the ability to decline capture are part of usability across scenarios.

## 15. Research evidence and uncertainty

IDC’s broad Q2 2026 group included 70.3% display-less audio glasses (A23). Counterpoint’s Q3 2026 public summary showed different directions for VR and AR units (A19). Different periods and baskets limit comparisons. Ask for repeat task completion among comparable users, accessible developer functions and spending on independently supplied services. A shipment count supplies none of those directly.

A24 and A25 are partially verified in R1. Their use here is limited to the existence and direction of optical research. Read the [evidence audit](../../04-evidence/evidence-verification-report.md) before relying on any detailed performance assertion.

## 16. Relationship to NexUP

Versioned export, accessible fallback, revocable access, cost measurement and diagnosis of failed returns can be relevant across all three futures. They may be implemented by a customer, operating system or existing provider. NexNodes could be a question about coordination, NexEngine about integrations, NexWorld about shared tasks and NexHousing about private continuity. None of these possibilities commits NexUP to an implementation. A new infrastructure company would still need evidence of a distinct job and a payer.

## 17. Practical exercises

**[E14 · Paper exercise](../practical-exercises/module-exercises.md)** — A fictional university consortium doubles its eyewear inventory. Most new units offer audio only. A small mixed-reality lab renews an annual maintenance agreement, while the device vendor introduces an included cross-device service. Construct slow, moderate and rapid adoption interpretations on paper. For each, give one supporting observation, one missing measurement and one rival explanation. Identify one capability useful in every interpretation.

**Expected outcome** — Reason about competing explanations without inferring developer demand from inventory or treating one scenario as inevitable.

## 18. Founder reasoning exercises

Use your E14 work. Which capability in E14 could become less valuable to an independent supplier as device adoption rises? Name one durable user need and two competing ways to satisfy it.

## 19. Knowledge assessment

Complete the five [M14 questions](../assessments/module-assessments.md) independently. Use the diagram here for the architecture item. Record unresolved assumptions in the [tracker](../study-tracker.md).

## 20. Module summary

Separate the persistence of a human task from the popularity of a device. A useful scenario identifies a causal chain, a conflicting explanation and a way to recognize a change. The most important uncertainty may be who controls the interface.

## 21. Completion criteria

Explain one opportunity and one reason for caution in each scenario. Distinguish actual adoption from a technical demonstration. Identify a shared capability without assuming NexUP must sell it. Leave unanswered questions for review.

## 22. References and further reading

[Verification register](../../03-datasets/source-verification-register.csv) · Evidence status at the R1 review on 13 December 2026. Check claim scope and limitations before applying any example.

- A04 · [Meta — New Features for Meta Ray-Ban Display](https://about.fb.com/news/2026/09/new-features-for-meta-ray-ban-display-navigation-hologram/?noamp=mobile) · Directly verified
- A06 · [Google — XREAL AURA launches as first Android XR glasses](https://blog.google/products-and-platforms/platforms/android/xreal-aura/) · Directly verified
- A19 · [Counterpoint Research — Global AR/VR Market Insights and Development Trends, Q3 2026](https://counterpointresearch.com/en/reports/global-ar-vr-market-insights-and-development-trends-q3-2026) · Directly verified
- A20 · [Lawrence et al. — Project Starline: A high-fidelity telepresence system](https://research.google/pubs/project-starline-a-high-fidelity-telepresence-system/) · Historical but valid
- A23 · [IDC — IDC - Smart Glasses Market Share - IDC Q2 2026](https://www.idc.com/resource-center/blog/smart-glasses-growth-cools-to-35-as-meta-doubles-down-on-distribution/) · Directly verified
- A24 · [Gopakumar et al. — Full-colour 3D holographic augmented-reality displays with metasurface waveguides](https://www.nature.com/articles/s41586-024-07386-0) · Partially verified
- A25 · [Nature — Metasurface waveguides for all-day augmented reality glasses](https://www.nature.com/articles/s41586-026-11277-x) · Partially verified
- A26 · [ITU-R — IMT towards 2030 and beyond (IMT-2030)](https://www.itu.int/en/ITU-R/study-groups/rsg5/rwp5d/imt-2030/pages/default.aspx) · Directly verified
- A27 · [NVIDIA — Isaac Sim - Robotics Simulation and Synthetic Data Generation | NVIDIA Developer](https://developer.nvidia.com/isaac/sim/) · Directly verified
- A28 · [Google — Fundamental concepts  |  ARCore  |  Google for Developers](https://developers.google.com/ar/develop/fundamentals) · Directly verified
- B05 · [Apple — Building spatial experiences for business apps with enterprise APIs for visionOS | Apple Developer Documentation](https://developer.apple.com/documentation/visionos/building-spatial-experiences-for-business-apps-with-enterprise-apis?changes=latest_major) · Directly verified
- B22 · [Khronos — Khronos glTF Registry - The Khronos Group Inc](https://registry.khronos.org/glTF/) · Directly verified
- B29 · [Khronos — The OpenXR 1.1.65 Specification (with all ratified extensions)](https://registry.khronos.org/OpenXR/specs/1.1-khr/pdf/xrspec.pdf#page=913) · Directly verified
- C08 · [NVIDIA — Network Setup — NVIDIA CloudXR SDK](https://docs.nvidia.com/cloudxr-sdk/release/6/requirement/network_setup.html) · Directly verified

[Study library](../README.md) · [Glossary](../terminology-glossary.md)
