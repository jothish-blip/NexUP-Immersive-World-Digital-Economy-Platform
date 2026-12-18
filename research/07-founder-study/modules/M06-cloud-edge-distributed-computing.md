# M06 · Cloud, Edge and Distributed Computing

[Previous module](M05-engines-rendering-simulation.md) · [Study library](../README.md) · [Next module](M07-databases-networking-persistence.md)

## 2. Related research report

[R06 · Cloud, Edge and Distributed Computing](../../01-research-reports/R06-cloud-edge-distributed-computing.md)

## 3. Prerequisites

Revisit the local frame interval in M05 and the difference between an application and its backend in M04. You will need multiplication, division and a distinction between bits and bytes.

## 4. Learning objectives

Place a workload by its deadline and data needs. Compare web and spatial infrastructure. Explain what a rented host includes, calculate the cost of idle capacity and identify what a restoration test should show.

## 5. Beginner-friendly introduction

A student turns toward the pump. A classmate edits an annotation. The instructor publishes a new model for next week. Which actions can wait? Updating the view must feel immediate. The edit needs a trustworthy shared decision. The new model could arrive overnight. The word “cloud” hides these differences.

Imagine disconnecting the lab’s network. A headset with a local model can still show it if the usage policy allows offline use. It cannot promise that an unseen classmate has accepted a change. This distinction helps identify what belongs on each side of the connection.

## 6. Essential terminology

- A **server** is a program that provides a service, or the machine hosting it. A **client** requests that service.
- A **virtual machine** provides a computer-like environment with its own operating system. A **container** packages a program and dependencies while using the host kernel.
- A **region** groups computing resources in an area. An **edge** site is closer to particular users or network routes. Distance on a map is only one factor.
- **Bandwidth** describes carrying capacity. **Latency** is delay. **Jitter** measures variation in timing.
- A **cache** holds a reusable copy. **Egress** means outbound traffic. **Utilization** describes how much provisioned capacity does useful work.

## 7. Foundational concepts

### Web foundations and spatial additions

|Job|Common web application|Additional lab question|
|---|---|---|
|Sign in|Authenticate and authorize|Who may reopen a private room after a device switch?|
|Deliver content|Cache versioned assets|Can large models arrive before class and fit in memory?|
|Change a document|Validate and persist the edit|Which landmark, coordinate frame and scene revision did the author see?|
|Present live changes|Push updates to connected clients|Can old movements expire without losing confirmed edits?|
|Observe performance|Track errors and delay|Are missed frames local or did the shared service stall?|

Distributed systems split work across computers. The connection can fail while both machines keep running. Each participant therefore needs a rule for what it can still decide. A solo VR lesson may omit external hosting entirely. A shared class needs an agreement mechanism even if the instructor’s machine hosts it.

## 8. Technical mechanisms

In **infrastructure as a service**, a developer rents resources and manages much of the software stack. **Platform as a service** provides a managed environment for deploying logic. **Serverless** execution delegates provisioning and often meters calls or execution time. Underlying servers remain, with limits such as request durations [C21]. A short invitation check and a continuously running simulation have different lifetimes.

A load balancer directs requests to available instances. An orchestrator starts and replaces workloads. For a live room, keep track of which process can accept edits. Sending two simultaneous edits to unrelated empty replacements would break the lesson’s history. If that process fails, a replacement needs state and exclusive write authority. M07 examines how to recover it.

**High availability** asks how often users can complete the job. **Fault tolerance** asks which failures the system can endure while continuing correctly. Replicating an accidental deletion to several servers demonstrates why distributed storage also needs independent recovery copies and tested restoration [C22].

## 9. System architecture

**Illustrative design.** Keep tracking, immediate input cues and normal drawing local. Retrieve model files through a content delivery network (CDN). A regional room validates edits and publishes accepted changes to authorized participants. Each update sent to several recipients creates several deliveries, called fan-out. A heavily attended single classroom may remain a bottleneck even if there are many idle servers.

Protect the room with short-lived access, encrypted transport, scoped storage permissions and limits on request rates. Monitor session joins, frame misses, rejected edits and recovery time by release. Use aggregated measurements where possible. Motion capture can reveal identity [A30].

## 10. Technology diagrams

```mermaid
flowchart TD
H[Headset] --> L[Local input and drawing]
H --> C[Cached lesson]
C --> O[Origin on cache miss]
H --> R[Authorized regional room]
R --> S[Durable revisions]
R --> B[Classmate]
H -. Optional pose stream .-> G[Nearby GPU]
G --> V[Encoded personal frames]
V --> H
```

## 11. Real-world examples

CloudFront documents origin and cache delivery [C40]. PlayFab describes standby servers [C15]. Imagine provisioned rooms taking 45 seconds to become ready while two new classes start every second. Ninety starts could arrive in that interval. A 90-room buffer covers that simple steady-rate example before variability, failures and existing free capacity. It is a teaching assumption.

## 12. Existing technologies and providers

AWS GameLift estimates separate compute and data transfer [C12]. Google documents game-server orchestration with Agones on Kubernetes [C14]. Wavelength zones depend on region and carrier [C13]. NVIDIA CloudXR provides a streaming path [C08]. A rented GPU, an encoder and a qualified network each perform different work.

## 13. Practical application workflow

1. Decide which actions need immediate feedback and which need remote confirmation.
2. Estimate peak groups and measure the path for the least well-connected classmate.
3. Compare local rendering with sending each user a compressed personal view. A CDN can reuse a model file. It cannot predict the exact future viewpoint.
4. Calculate billed capacity, transfer and support separately. Track cost per successful lesson alongside availability.
5. Trace an outage on paper. Identify the last accepted change, the observable degraded mode and the evidence needed before resuming.

## 14. Technical limitations

**Worked hypothetical.** A 40 Mbps average stream for one hour transfers 40 × 3,600 ÷ 8,000 = 18 decimal GB, excluding overhead. At an assumed $2 per host-hour, a single-seat GPU available for eight hours costs $16 even if used for two. That is $8 per delivered hour before traffic, storage and operations. At four delivered hours it falls to $4. Local rendering could have different visual quality and energy costs.

Round-trip network delay excludes rendering, encoding, decoding and display work. Bringing a server closer cannot fix a congested headset link. Averages can conceal frequent pauses. Report the 95th percentile of the complete observed path, and count failed sessions separately.

## 15. Research evidence and uncertainty

**Verified guidance.** CloudXR 6 recommends 200 Mbps available downstream and 20–30 ms from pose to frame receipt [C08]. Those numbers describe a specific vendor envelope. They do not predict average billed traffic or the time until pixels are seen. The lab has no measured network traces or capacity contract.

## 16. Relationship to NexUP

**Research hypothesis.** NexNodes could coordinate placement and recovery using rented hosts. Owning physical facilities would add financing, geographic utilization and operational responsibilities. Whether a managed layer does enough beyond existing services to justify a separate fee remains unknown.

## 17. Practical exercises

Complete **E06** in [module exercises](../practical-exercises/module-exercises.md) on paper. Separate idle capacity from actual traffic and state one limitation of the comparison.

## 18. Founder reasoning exercises

Would a cheaper remote lesson still serve a school with an unreliable link? Name the failure that would change your view.

## 19. Knowledge assessment

Use the five prompts under **M06** in [module assessments](../assessments/module-assessments.md). Explain your assumptions before consulting any solution.

## 20. Module summary

Choose placement by deadline, authority and recovery requirement. Compare cost per delivered outcome at realistic occupancy. A classroom can share its edits without streaming every view.

## 21. Completion criteria

Explain one offline fallback, one room recovery dependency and the difference between billed and delivered hours. Complete E06, attempt the five questions and record any gaps.

## 22. References and further reading

[Source verification register](../../03-datasets/source-verification-register.csv) · Citations refer to the 13 December 2026 research snapshot. Check status and scope before generalizing.

- A30 · [Nair et al. — Unique Identification of 50,000+ Virtual Reality Users from Head & Hand Motion Data](https://www.usenix.org/conference/usenixsecurity23/presentation/nair-identification)
- C08 · [NVIDIA — Network Setup — NVIDIA CloudXR SDK](https://docs.nvidia.com/cloudxr-sdk/release/6/requirement/network_setup.html)
- C12 · [AWS — Generate Amazon GameLift Servers pricing estimates - Amazon GameLift Servers](https://docs.aws.amazon.com/gameliftservers/latest/developerguide/gamelift-calculator.html)
- C13 · [AWS — Available Wavelength Zones - AWS Wavelength](https://docs.aws.amazon.com/wavelength/latest/developerguide/available-wavelength-zones.html)
- C14 · [Google — Isolate the Agones controller in your GKE cluster  |  Google Kubernetes Engine (GKE)  |  Google Cloud Documentation](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/isolate-agones-controller-gke)
- C15 · [Microsoft — Scaling Standby - PlayFab | Microsoft Learn](https://learn.microsoft.com/en-us/xbox/playfab/multiplayer/servers/scaling-standby)
- C21 · [AWS — Configuring Lambda Web Functions - AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-configuration.html)
- C22 · [AWS — REL13-BP02 Use defined recovery strategies to meet the recovery objectives - AWS Well-Architected Framework (2023-04-10)](https://docs.aws.amazon.com/wellarchitected/2023-04-10/framework/rel_planning_for_recovery_disaster_recovery.html)
- C40 · [AWS — How CloudFront delivers content - Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/HowCloudFrontWorks.html)

[Previous module](M05-engines-rendering-simulation.md) · [Study library](../README.md) · [Next module](M07-databases-networking-persistence.md)
