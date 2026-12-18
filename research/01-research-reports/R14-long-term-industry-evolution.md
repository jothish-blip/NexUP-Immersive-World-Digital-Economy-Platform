# R14 — Long-term evolution and research options

**Research date** 13 December 2026 · [Program](../README.md) · [Source register](../03-datasets/source-verification-register.csv)

## Research objectives

Identify investments that remain useful if spatial interfaces spread slowly, unevenly or very quickly. Define observations that would change the recommendation.

## Executive summary

**TECHNICAL INFERENCE · Medium.** Make portable records, privacy and failure recovery the first research questions. Defer bets on a ubiquitous map, owned edge network or particular optical design. Increased adoption may strengthen platform vendors faster than independent suppliers.

## Scope and methodology

Construct three scenarios from observed device diversity, public research and shipment trends. Beyond the baseline, all paths are **SPECULATIVE FORECAST · Low**. Time bands are planning windows measured from December 2026. They convey neither probabilities nor promised release dates.

## Foundational concepts

A spatial agent combines evidence about a physical setting with a user's intent. A digital twin links a representation to a particular real asset through updates. A robot can consume a related model but requires independent validation of its control assumptions. A shared object identifier can outlive any one interface to that object.

## Current technology landscape

The baseline includes an Android XR headset and transparent tethered glasses [A05 A06], navigation eyewear [A04], server-assisted graphics [A11] and robotics simulation [A27]. AR shipments grew while VR contracted in Counterpoint's Q3 2026 sample [A19]. Some capabilities may become common features of other products while dedicated headset adoption stays narrow.

## Detailed technical analysis

### Conditional roadmap

| Window | Slow and specialized | Moderate and mixed | Rapid and mainstream |
|---|---|---|---|
| Current, December 2026 | All scenarios start from uneven category demand [A19] | Commercial platforms coexist [A01 A05 A06] | Optical research remains distinct from retail readiness [A24 A25] |
| 1–3 years, 2027–29 | Managed training and inspection fleets refresh selectively | Phone companions and wearable prompts supplement desktop work | Affordable glasses drive repeated assistant use. Verify whether third parties can participate |
| 3–5 years, 2029–31 | Site-specific integration dominates | Teams exchange annotations across two families | Identity, consent and shared references become OS-level services |
| 5–10 years, 2031–36 | High-value simulation sustains specialist suppliers | Persistent workspaces connect physical assets to simulation | App-to-app delegation becomes common if trust frameworks hold |
| Beyond ten years, after 2036 | Wearables remain one professional instrument | Interfaces shift among wearables, rooms and projected views | Ambient interaction could reduce device boundaries while concentrating control |

A sequence can reverse. An assistant may gain daily usage while display APIs stay closed. A strong enterprise renewal cohort can coexist with weak consumer sales. Track these independently.

## Existing technologies and solutions

### Emerging technology register

| Signal or prior art | What must change | Early test and possible obsolescence |
|---|---|---|
| Compact holographic displays and metasurfaces [A24 A25] | Improve efficiency, pupil tolerance, angular coverage and manufacturing consistency together | Compare outdoor readability across users. Device-specific workarounds may expire |
| Multimodal assistants and head-up prompts [A04 A06] | Reliable reference resolution under ambiguity, consent and interruption | Measure wrong-object and correction rates. Gesture-only logic may age poorly |
| Real-time 3D calls [A20] | Lower capture, compression, view synthesis and display costs | Compare meeting outcomes with ordinary video at equal bandwidth. Dedicated booths may stay specialized |
| Digital twins and robot simulation [A27] | Trace asset versions, coordinate calibration, sensor time and simulation mismatch | Compare observed and simulated states on recorded data. A visualization alone may be commoditized |
| Distributed inference and graphics [A11 A26] | Predictable end-to-end delay and useful offline operation | Measure degraded links and energy per outcome. Dedicated edge capacity risks low utilization |
| Persistent MR and open systems [A28 A02 A03] | Durable shared references plus revocable access across providers | Export and restore a task after changing runtime. Thin API wrappers may disappear |

## Architecture and technology diagrams

```mermaid
flowchart TD
  T[Task and consent] --> L[Local perception]
  L --> Q{Reliable reference}
  Q -->|No| U[Ask user or defer]
  Q -->|Yes| V[Versioned observation]
  V --> S[Authorized shared record]
  S --> D[Twin or simulation]
  S --> R[Remote collaborator]
  D --> H[Review proposed change]
  R --> H
  H --> T
```

This illustrates a research question about where authority should sit. A simulated change needs independent review before it affects a real process.

## Industry and developer evidence

Starline demonstrated multi-view capture, compression, tracking, spatial audio and lenticular display in a controlled system. Its authors reported benefits on selected measures versus 2D meetings [A20]. Scaling that result to many mobile participants involves additional viewpoints, privacy boundaries and network paths. A synchronized avatar may be sufficient for pointing at a model, while fine facial cues may matter in negotiation. Compare both with standard video.

## Comparative analysis

| Scenario | Technical and market assumptions | Infrastructure needs and opportunity | Risk | Indicators and implication |
|---|---|---|---|---|
| Slow | Weight and runtime remain restrictive. Buyers fund only measured task savings | Local records, managed identity, offline recovery, export | Custom work consumes margin | Renewals concentrated by site, low voluntary use. Investigate narrow migration services |
| Moderate | Improving devices coexist with phones. Organizations operate mixed fleets | Capability tests, shared task state, conflict handling | Engines absorb common cases | Repeated cross-device tickets, multiple rollouts per buyer. Evaluate reusable diagnostics |
| Rapid | Comfortable devices and frequent use coincide with developer access | High-volume state distribution, delegated consent, abuse controls | OS vendors bundle the whole stack | Sustained third-party revenue, daily use and published portability rights. Evaluate cross-provider governance before capacity |

## Existing limitations

Better networks cannot recover an unseen surface, reverse capture of a bystander's image or resolve a stale permission decision by themselves. ITU includes immersive communication in its IMT-2030 framework [A26]. The framework supplies no particular site with a latency guarantee.

## Unresolved technical problems

How should a system distinguish a moved object from an incorrectly restored map? Can an agent communicate uncertainty without exhausting the user? How do collaborators revoke derivatives after a source map is deleted? These questions persist under all three trajectories.

## Commercial implications

The economic test is paid reuse across independent deployments. A rapid scenario may bring more devices but lower per-device revenue as platform features become free. A slow scenario may produce high contract values but too few identical jobs to sustain a shared service.

## Relevance to NexUP

NexNodes would need repeated cross-site load before any owned capacity. NexEngine should investigate which semantics survive a host change. NexWorld could test collaboration against video. NexHousing depends on evidence that users repeatedly recover or transfer private state outside OS accounts.

## Potential opportunities

| Research direction | Slow | Moderate | Rapid | Lowest-cost discriminating evidence |
|---|---|---|---|---|
| Export and recovery | Fleet replacement | Mixed deployments | Account migration | Existing failed restores and paid engineering hours |
| Permission-aware diagnostics | Compliance reviews | Regression tests | Cross-provider accountability | Reproducible failure invisible to existing tools |
| Volumetric hosting | Sparse | Selected tasks | Potential scale | Controlled task advantage after full transport cost |
| Owned edge footprint | Weak | Geography dependent | Utilization dependent | Sustained demand beyond rented capacity economics |

These are scenario applications, not additional scored recommendations.

## Counterarguments and contradictory evidence

Vendor integration could solve reference sharing inside dominant ecosystems. Alternatively, fragmentation could become so severe that an intermediary lacks permitted access. Both extremes weaken a portability thesis [A02 A03]. Increased sales of navigation glasses alone would not resolve this.

## Technical and commercial risks

Track reidentification risk even after deleting names [A30], accessibility exclusion, cross-border data handling, stale model decisions, energy and cloud lock-in. Favor short-lived derived signals, scoped authorization, accessible alternatives and export drills. Reject mandatory always-on capture for simple prompts.

## Research limitations

No validated demand forecast, manufacturing yield data, future SDK commitments or evidence of mass willingness to share rooms. Beyond five years, the roadmap primarily tests exposure to change.

## Key findings

A durable interface may be a portable description of the work completed, together with who authorized it and how it was verified. Screens, optics and transport could change independently.

## Recommendations for further investigation

If authorized later, review quarterly cohorts by form factor, third-party application revenue, permitted APIs, repeat deployment rates, migration hours and energy per task. Reopen the infrastructure thesis only when repeated losses and a budget owner coincide. Abandon it for a segment where native export restores the workflow at negligible effort.

## Confidence assessment

High for demonstrated components, medium for the proposed decision indicators and low for all timing. Evidence of technical progress is insufficient to assign probabilities to commercial paths.

## References

- A01 · [Apple Vision Pro (M5) - Tech Specs – Apple Support (AU)](https://support.apple.com/en-au/125436)
- A02 · [Accessing the main camera | Apple Developer Documentation](https://developer.apple.com/documentation/visionos/accessing-the-main-camera?changes=la___4____8%2Cla___4____8)
- A03 · [Passthrough Camera API Overview | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/unity/unity-pca-overview/)
- A04 · [New Features for Meta Ray-Ban Display](https://about.fb.com/news/2026/09/new-features-for-meta-ray-ban-display-navigation-hologram/?noamp=mobile)
- A05 · [Introducing Galaxy XR: Opening New Worlds](https://news.samsung.com/us/introducing-galaxy-xr-opening-new-worlds/)
- A06 · [XREAL AURA launches as first Android XR glasses](https://blog.google/products-and-platforms/platforms/android/xreal-aura/)
- A11 · [Getting CloudXR — NVIDIA CloudXR SDK](https://docs.nvidia.com/cloudxr-sdk/latest/getting_cloudxr.html)
- A19 · [Global AR/VR Market Insights and Development Trends, Q3 2026](https://counterpointresearch.com/en/reports/global-ar-vr-market-insights-and-development-trends-q3-2026)
- A20 · [Project Starline: A high-fidelity telepresence system](https://research.google/pubs/project-starline-a-high-fidelity-telepresence-system/)
- A24 · [Full-colour 3D holographic augmented-reality displays with metasurface waveguides](https://www.nature.com/articles/s41586-024-07386-0)
- A25 · [Metasurface waveguides for all-day augmented reality glasses](https://www.nature.com/articles/s41586-026-11277-x)
- A26 · [IMT towards 2030 and beyond (IMT-2030)](https://www.itu.int/en/ITU-R/study-groups/rsg5/rwp5d/imt-2030/pages/default.aspx)
- A27 · [Isaac Sim - Robotics Simulation and Synthetic Data Generation | NVIDIA Developer](https://developer.nvidia.com/isaac/sim/)
- A28 · [Fundamental concepts  |  ARCore  |  Google for Developers](https://developers.google.com/ar/develop/fundamentals)
- A30 · [Unique Identification of 50,000+ Virtual Reality Users from Head & Hand Motion Data](https://www.usenix.org/conference/usenixsecurity23/presentation/nair-identification)

---

**Continue** · [Consolidated report](../06-final-reports/consolidated-research-report.md) · [All reports](../README.md)
