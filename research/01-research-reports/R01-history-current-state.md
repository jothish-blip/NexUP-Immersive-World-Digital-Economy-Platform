# R01 — History and current state of spatial computing

**Research date** 13 December 2026 · [Program](../README.md) · [Source register](../03-datasets/source-verification-register.csv)

## Research objectives

Determine whether an infrastructure business can rely on broad adoption, identify repeatable uses and isolate historical lessons that survive changes in device design.

## Executive summary

**CORROBORATED FINDING · High for direction in observed periods.** Commercial hardware now supports useful spatial interactions across multiple formats. Shipment trends diverge sharply by category [A05 A06 A19 A22 A23]. **TECHNICAL INFERENCE · Medium.** Treat this as several specialized markets with some shared engineering needs. A credible platform thesis requires evidence of repeated independent deployments.

## Scope and methodology

Compare historical reviews with lifecycle notices, shipment estimates, published studies, a business case and segment accounts. Historical priority claims are avoided. Results use public extracts where full trackers are proprietary. The quarter of measurement takes precedence over the publication month.

## Foundational concepts

Spatial computing uses position, orientation or relationships in three dimensions to inform interaction. VR substitutes a simulated setting. AR adds information to an observed setting. MR often implies understanding or interacting with the surroundings. XR groups these approaches. For business analysis, separate audio assistants, head-up information, room-registered graphics and immersive simulation. Only some need shared world state.

## Current technology landscape

| Period | Evidence and change | Infrastructure consequence, inferred |
|---|---|---|
| 1963–late 1980s | Sketchpad made drawing interactive. Sutherland's later research helped seed VR, followed by commercial tools in the late 1980s [A13 A14] | Move from symbolic instructions to manipulating geometric objects and changing viewpoints |
| 1990–2000 | A review traces AR terminology to Boeing, marker software to 1999 and outdoor AR experiments to 2000 [A21] | Registration, the alignment between image and world, becomes a reusable software concern |
| 2008 onward | Phone camera and location overlays appear in the historical record. Current ARCore handles tracking and plane detection [A21 A28] | Phones offer a lower incremental adoption cost where compatible devices already exist |
| 2023–24 | Google ended Glass Enterprise sales March 15 and support September 15, 2023. First-generation HoloLens security and technical support ended after 10 December 2024 [A15 A16] | Data export and a path to a replacement client can matter more than rendering features |
| 2024–25 | Apple described KLM's engine workflow. Apple M5 and Samsung Galaxy XR document multiple camera and depth pipelines [A17 A01 A05] | Enterprise trials coexist with premium device costs |
| 2026 | Meta expanded display eyewear features. XREAL introduced wired transparent Android XR glasses with a separate computer [A04 A06] | Even eyewear splits between quick prompts and application workspaces |

## Detailed technical analysis

### Reading the two Q2 2026 denominators

The [IDC article of 16 September](https://www.idc.com/resource-center/blog/smart-glasses-growth-cools-to-35-as-meta-doubles-down-on-distribution/) combines data from wearable and headset trackers [A23]. The [headset tracker page updated 30 October](https://www.idc.com/promo/arvr/) also includes glasses [A22]. Both are worldwide shipments in Q2. Their labels describe overlapping populations. Keep the original baskets intact.

|IDC observation|Year-over-year change in units|Composition of that basket in Q2|
|---|---:|---|
|Headsets and glasses A23|+35.3%|70.3% display-less audio glasses, 14.3% display glasses, 15.4% headsets|
|AR/VR tracker A22|+5.1%|46.0% extended reality glasses, 49.3% mixed reality, 2.8% VR, 1.9% AR|

Within A22 the XR glasses segment rose 79.8% and AR rose 14.1%, while MR fell 22.3% and VR fell 37.6%. The A22 population cannot be equated with the A23 headset slice. Display glasses range from simple information displays to tracked AR. A23 gives no usable fraction supporting world-registered applications. AI is a capability spanning display-less and display products [A04 A06]. Enterprise describes a buyer and operating context [A17]. Adding either as a separate device bucket would risk double counting.

**Inference.** In a hypothetical 1,000-unit sample matching A23 proportions, 703 units have no display. The remaining 297 are an upper bound on units with a display in this example, not an estimate of users, installed apps or viable headsets. A display-less device can still use audio and computer vision services.

|Decision question|Missing observation|
|---|---|
|How many users returned?|Unique active accounts by device cohort and repeat interval, adjusted for shared hardware|
|Did the app help?|Completed tasks, repeat sessions, errors and abandonment versus existing methods|
|Did developers adopt a service?|Distinct production projects and retained integrations after SDK updates|
|Was money committed?|Renewed contracts or invoice lines specific to the service, excluding device purchases|

The 2023 Glass exit and December 2024 end of first-generation HoloLens support [A15 A16] illustrate a procurement risk even when devices still boot. Distinguishing a demand failure from a shift in vendor priorities would require comparable renewal, margin and support data. The chronology does not identify that cause.

An interactive drawing can use a stable screen coordinate. An overlay attached to a real pump must remain aligned while the viewer moves. A shared overlay must also survive two independent tracking estimates, changes to the room and later visits. ARCore explicitly updates estimated poses as evidence improves [A28]. Thus improvement in the local tracking layer does not settle whether a second worker found the correct pump. Count verified task completions after relocalization, including failures, rather than successful API calls.

Historical contraction has several possible mechanisms. A device may function after support ends [A15], yet an organization can lose its patching or replacement route. A comfortable stationary demonstration may conceal discomfort during artificial movement [A31]. A useful single application can have weak economics once training, hygiene, replacement and integration are included. These mechanisms are hypotheses about adoption. Sunset notices alone cannot establish the cause of a product's withdrawal.

## Existing technologies and solutions

| Capability | Assessment for production | Boundary |
|---|---|---|
| Local phone placement | Established on compatible targets [A12 A28] | Texture and movement affect results |
| Head and hand interaction | Commercially available [A05] | Application permissions and sustained performance need separate checks |
| Bounded professional visualization | Demonstrated [A17] | Replication, frequency and savings uncertain |
| Shared room persistence | Conditional [A28] | Verify map changes, identity and recovery per site |
| Compact holographic optics | Research [A24 A25] | Laboratory results do not show yield or service life |

## Architecture and technology diagrams

```mermaid
flowchart LR
  D[Units shipped] --> C[Compatible active devices]
  C --> P[Approved application]
  P --> T[Repeated successful task]
  T --> B[Budget for recurring service]
  B --> N[Addressable infrastructure spend]
```

Each arrow is a filter. Shipment studies observe the left side. The conversion fractions remain unknown.

## Industry and developer evidence

**REPORTED OBSERVATION.** IDC reported Q2 2026 annual growth of 35.3% across a broad XR grouping and 5.1% for the narrower AR/VR category [A23 A22]. Counterpoint's Q3 2026 public report put global VR units down 5% year on year and AR devices up 72% [A19]. Different product baskets, quarters and vendors preclude subtracting rates to infer absolute market size. Neither tracker measures consumer retention.

**VERIFIED FACT about reporting.** Meta's unaudited Q3 2026 Reality Labs figures show $443 million revenue and $4.129 billion operating loss, compared with $470 million and $4.432 billion loss a year earlier [A18]. Loss narrowed while quarterly revenue fell. This shows sustained expenditure across a mixed segment. It cannot identify headset unit profitability, total industry investment or third-party software demand.

## Comparative analysis

A consumer buys entertainment or convenience and can stop using a device after the initial purchase. A professional deployment has a comparable incumbent task, a procurement owner and measurable downtime. KLM illustrates an application [A17], while Google's AURA announcement distinguishes over 150 XR-specific apps from a much larger general app catalog [A06]. Neither supplies paid active-user cohorts. A mobile workflow with an optional headset deserves testing alongside a headset-only one.

## Existing limitations

Hardware cost, discomfort, assisted onboarding, accessibility, room conditions, data permissions, geographic availability and vendor support can each break the adoption chain. The review spanning 55 articles and 3,016 participants associates discomfort with content and movement [A31]. Its sample predates current optics.

## Unresolved technical problems

Longitudinal alignment, observable tracking confidence and portability of access policy after a device replacement remain test questions. A phone-based text view must preserve the task when a user cannot wear a headset.

## Commercial implications

Calculate value per completed job as avoided labor and rework less device amortization, support, downtime and service costs. Do this by deployment cohort. A headset growth forecast supplies none of these terms.

## Relevance to NexUP

NexWorld could expose a repeatable review task. NexHousing needs independent evidence of return visits and paid persistence. A default account space supplied by the operating system could remove much of its value.

## Potential opportunities

**RESEARCH HYPOTHESIS.** Teams replacing a device fleet may value portable task history and reproducible compatibility tests. Establish whether transitions recur often enough to support subscription revenue.

## Counterarguments and contradictory evidence

A common Android XR family spanning Samsung and XREAL [A05 A06] could reduce developer friction and accelerate adoption. The same consolidation could eliminate an independent adapter business. Cross-platform opportunity depends on costly residual differences.

## Technical and commercial risks

SDK retirement, support gaps and identifying motion traces [A30] raise migration and privacy costs. Underutilized remote rendering adds fixed expense even when users churn.

## Research limitations

No interviews, independent KLM savings audit, representative installed-base data, shipment microdata or causal study of individual cancellations. This is a selective history, with limited visibility into domestic Chinese and other regional ecosystems.

## Key findings

A platform shift remains plausible. Production-ready parts and a durable infrastructure market are separate propositions. Evidence is strongest for component availability, weaker for repeated use and weakest for an independent vendor's capture of spending.

## Recommendations for further investigation

Collect usage by task and device over successive cohorts, renewal dates, support tickets and migration cost. Include deployments that ended. Compare with existing desktop or phone workflows and record why people revert.

## Confidence assessment

High for published service milestones and disclosed figures. Medium for the specialized-market interpretation because tracker categories differ. Insufficient evidence for broad adoption timing or a recurring budget.

## References

[Unified technology map](../02-architecture/unified-spatial-computing-technology-map.md) · [Verification register](../03-datasets/source-verification-register.csv)

- A01 · [Apple Vision Pro (M5) - Tech Specs – Apple Support (AU)](https://support.apple.com/en-au/125436)
- A04 · [New Features for Meta Ray-Ban Display](https://about.fb.com/news/2026/09/new-features-for-meta-ray-ban-display-navigation-hologram/?noamp=mobile)
- A05 · [Introducing Galaxy XR: Opening New Worlds](https://news.samsung.com/us/introducing-galaxy-xr-opening-new-worlds/)
- A06 · [XREAL AURA launches as first Android XR glasses](https://blog.google/products-and-platforms/platforms/android/xreal-aura/)
- A12 · [Depth adds realism  |  ARCore  |  Google for Developers](https://developers.google.com/ar/develop/depth)
- A13 · [Evans and Sutherland Computer Corporation | Selling the Computer Revolution | Computer History Museum](https://www.computerhistory.org/brochures/d-f/evans-and-sutherland-computer-corporation/)
- A14 · [The Past, Present, and Future of Virtual and Augmented Reality Research: A Network and Cluster Analysis of the Literature](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2018.02086/full)
- A15 · [Glass Enterprise Edition Announcement FAQ - Glass Enterprise Edition Help](https://support.google.com/glass-enterprise/customer/answer/13417888?hl=en)
- A16 · [HoloLens 2 release notes | Microsoft Learn](https://learn.microsoft.com/en-us/hololens/hololens-release-notes)
- A17 · [Apple Vision Pro brings a new era of spatial computing to business - Apple](https://www.apple.com/newsroom/2024/04/apple-vision-pro-brings-a-new-era-of-spatial-computing-to-business/)
- A18 · [Meta - Meta Reports Third Quarter 2026 Results](https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Third-Quarter-2026-Results/default.aspx)
- A19 · [Global AR/VR Market Insights and Development Trends, Q3 2026](https://counterpointresearch.com/en/reports/global-ar-vr-market-insights-and-development-trends-q3-2026)
- A21 · [Moving from Virtual Reality Exposure-Based Therapy to Augmented Reality Exposure-Based Therapy: A Review](https://www.frontiersin.org/journals/human-neuroscience/articles/10.3389/fnhum.2014.00112/full)
- A22 · [IDC - Augmented and Virtual Reality Headsets Market Insights: Q2 2026](https://www.idc.com/promo/arvr/)
- A23 · [IDC - Smart Glasses Market Share - IDC Q2 2026](https://www.idc.com/resource-center/blog/smart-glasses-growth-cools-to-35-as-meta-doubles-down-on-distribution/)
- A24 · [Full-colour 3D holographic augmented-reality displays with metasurface waveguides](https://www.nature.com/articles/s41586-024-07386-0)
- A25 · [Metasurface waveguides for all-day augmented reality glasses](https://www.nature.com/articles/s41586-026-11277-x)
- A28 · [Fundamental concepts  |  ARCore  |  Google for Developers](https://developers.google.com/ar/develop/fundamentals)
- A30 · [Unique Identification of 50,000+ Virtual Reality Users from Head & Hand Motion Data](https://www.usenix.org/conference/usenixsecurity23/presentation/nair-identification)
- A31 · [Factors Associated With Virtual Reality Sickness in Head-Mounted Displays: A Systematic Review and Meta-Analysis.](https://pubmed.ncbi.nlm.nih.gov/32300295/)

---

**Continue** · [R02 · hardware ecosystem](../01-research-reports/R02-hardware-ecosystem.md) · [All reports](../README.md)
