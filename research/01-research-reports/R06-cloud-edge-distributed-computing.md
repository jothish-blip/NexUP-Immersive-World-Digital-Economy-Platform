# R06 — Cloud, edge and distributed computing infrastructure

**Research date** · 13 December 2026 · [Program index](../README.md)

## Research objectives

Identify the workloads that need proximity, GPU acceleration or persistent authority and assess whether operating physical capacity would improve a small provider's economics.

## Executive summary

**TECHNICAL INFERENCE · Medium.** Use a rental estimate as the initial comparison. Treat content caching, simulation hosting and remote rendering as separate businesses. Measure whether any task benefits enough from closer placement to cover lower utilization and additional operations. Game hosting already offers meaningful placement and capacity tools [C12, C15, C39].

## Scope and methodology

Compared public service limits, architecture guides, lifecycle records and price components. Worked examples are hypothetical in US dollars. No infrastructure was provisioned or measured.

## Foundational concepts

A cloud region is a pool of remote resources. Edge placement moves work toward a user or network boundary. A cache can answer a repeated download. A live room needs an owner that decides which changes are accepted. Streaming pixels adds a third problem, generating and delivering a new image for the viewer's changing perspective [C40, C15, C08].

## Current technology landscape

|Workload|Preferred starting location, inferred|Critical measure|
|---|---|---|
|Head tracking, input feedback, display correction|Device|Missed frames and motion response|
|Asset download, immutable tiles|Object origin plus CDN [C40]|Cold startup, cache hit rate, bytes per release|
|Login, invitations, asynchronous processing|Managed APIs and short jobs [C21]|Tail latency, retries, access policy|
|Interactive session|Regional stateful process or room coordinator [C14, C16]|Tick overruns, fan-out, reconnect success|
|Durable object state|Replicated store and tested backups [C22, C34]|Acknowledged edits lost and recovery time|
|Remote visualization|Local workstation or measured nearby GPU path [C08, C17]|Pose-to-received-frame delay, jitter, quality and cost per viewer|
|Offline baking, training or simulation|Batch compute near data [C04, C19]|Cost and energy per useful completed job|

## Detailed technical analysis

### Reconstructing the cost model

**Analytical sensitivity.** Compute cost equals delivered user-hours divided by seats per host and occupancy, times hourly host rate. Egress in decimal GB equals delivered hours × mean Mbps × 3,600 ÷ 8,000. The 50 Mbps stream below is a hypothetical average. The higher available bandwidth in CloudXR guidance [C08] is a link qualification target. With 10,000 viewer-hours and 75% occupancy, the same $1.50 single-seat GPU costs $20,000 and transfer remains $18,000. At 25% occupancy the pair costs $78,000. This arithmetic assumes capacity scales continuously and omits reservations, minimums, licensing, personnel and redundancy.

A one-time lesson asset and continuously personalized views have different storage and compute needs. For example, 100 hypothetical 250 MB immutable revisions require 25 GB before replicas. Caching popular revisions can reduce origin traffic [C40]. It cannot serve an unseen personalized frame. Regional room authority instead scales with peak concurrent rooms, tick work, durable write rates and fan-out. Compare measured end-user delay and total monthly costs of managed hosting, rented compute and local execution before evaluating any ownership premium.

### Where milliseconds go

**ASSUMPTION.** A local renderer running at 90 Hz has an 11.11 ms frame interval. For a remote edit, 15 ms uplink + 25 ms mean wait at an evenly sampled 20 Hz server tick + 4 ms work + 15 ms return + 10 ms buffering = 69 ms before presentation. Uniform arrivals and no retries are assumed. A 5 ms saving per direction cuts 10 ms. Raising tick rate to 40 Hz saves 12.5 ms mean wait while doubling tick frequency. Measure CPU headroom before trading one delay for another. Never add marginal p95s and call that the observed p95.

A streamed view also incurs GPU queueing, rendering, encoding, transport, decoding and scanout. **VERIFIED FACT · High.** NVIDIA CloudXR 6 recommends 200 Mbps available downstream, 1 ms jitter and 20–30 ms pose to frame received [C08]. This excludes any remaining path to display and does not specify average billed traffic. Compare wired local, local wireless, regional and carrier-edge paths at busy hours. Closer compute cannot repair a congested final wireless hop.

### Capacity and recovery

A virtual machine can host multiple isolated processes or containers. Containers package software. An orchestrator allocates capacity and replaces failed processes. Neither mechanism restores live state by itself. Place a new group using measured latency across participants, data residency, spare capacity and GPU requirements. Keep it assigned while active. Drain during upgrades. For peak arrivals of two rooms per second and 45 seconds to readiness, an illustrative starting buffer is 90 rooms before variability, following the PlayFab sizing logic [C15].

One authority per room simplifies ordering. Dense crowds create a single hot room. Split only when interactions are local enough to offset border traffic. Transfer authority using a monotonically increasing generation checked on writes. A stale owner must lose write access even if it reconnects. For regional failure, choose between temporary read-only service and failing over to a sufficiently current replica. Test restoring encrypted backups into an isolated environment [C22]. Recovery point describes allowable lost work. Recovery time describes allowable interruption. Record both separately for purchases, edits and disposable poses.

## Existing technologies and solutions

|Provider path|Documented capability|Decision boundary|
|---|---|---|
|AWS GameLift Servers and CloudFront [C12, C40]|Fleet estimates account for instance use and transfer. CDN fills misses from origin.|Model distribution separately from room compute.|
|Google Cloud GKE with Agones [C14]|Open-source dedicated game hosting on Kubernetes|Useful with fleet expertise. Include controller operations and upgrades.|
|Azure PlayFab [C15, C41]|Standby allocation for multiplayer. Azure Remote Rendering retired in 2025.|Do not plan new work around the retired service.|
|Cloudflare Durable Objects [C16]|WebSocket messages have invocation CPU budgets.|Consider lightweight coordination. Stress a single busy object.|
|Akamai GPU Linodes [C17] and NVIDIA CloudXR [C08]|Hardware plans versus streaming software|Validate encoder, driver, license and region compatibility together.|
|AWS Wavelength with KDDI in Osaka or BT in Manchester [C13]|Carrier and location-specific zones|Confirm actual route and customer coverage.|
|Edgegap [C39]|Placement can use player network or geographic information.|Benchmark as an incumbent and minimize disclosed location data.|

## Architecture and technology diagrams

```mermaid
flowchart LR
  D[Device] --> C[CDN] --> O[Asset origin]
  D --> A[Admission and placement] --> R[Regional room]
  D <--> R
  R --> S[Durable revisions] --> B[Backup]
  D <--> G[Optional GPU host]
  G <--> R
```

See [failure and trust boundaries](../02-architecture/infrastructure-architecture.md).

## Industry and developer evidence

**CORROBORATED FINDING · High.** Hosting products expose standby or placement policies [C15, C39]. A basic geographic router would face direct substitutes. A vendor's recommended connection is evidence of engineering constraints, with no independent proof of actual session quality [C08].

## Comparative analysis

### Cost per delivered user-hour

Model variable cost as allocated host rate divided by effective occupied seats plus 0.45 × mean outbound Mbps × dollars per decimal GB plus metered storage, requests and telemetry. One Mbps for 3600 seconds produces 0.45 GB. Add fixed operations, idle minimum fleets and support separately when excluded from utilization. Avoid charging idle time twice.

**ASSUMPTION · illustrative scenarios** with 10,000 delivered user-hours, transfer at $0.08/GB, no discounts or allowances. Rates below are synthetic. For scale, Google's displayed T4 component is $0.35/hour, excluding host and other costs [C19]. This is no proof of XR suitability.

|Case|Host and occupancy|Traffic assumption|Monthly compute + transfer|
|---|---|---|---|
|Shared state|$0.40/hour, 20 seats at 50% occupancy|0.2 Mbps|$400 + $72 = $472|
|Sparse proximity fleet|Same host, 10% occupancy|0.2 Mbps|$2,000 + $72 = $2,072|
|Viewer-specific rendering|$1.50/hour, one seat at 50% occupancy|50 Mbps|$30,000 + $18,000 = $48,000|

At 100 Mbps the last case becomes $66,000. A $500 fixed monthly service would add $0.05 per hour at this volume. Excluded costs include relays, storage, inter-zone transfer, licenses, tax, staffing and support. Reprice by geography and measure actual bitrate, concurrency and traffic direction. Track wall energy including idle hosts divided by successful hours. Network and client energy require separate measurement.

## Existing limitations

Provisioned GPUs can sit idle in small markets. Serverless request limits constrain long-running ownership, for example Lambda Web Functions' 900-second maximum per request [C21]. A cache cannot reconcile competing edits. Replicating a scene globally multiplies transfer and governance work.

## Unresolved technical problems

Can room migration preserve ordering without visible interaction pauses? Which users benefit after accounting for queueing and last-mile variability? What fraction of work is reusable across viewers? No field traces establish the answers.

## Commercial implications

Renting limits capital exposure. Consider ownership only when measured annual rental savings exceed depreciation, facilities, connectivity, spares, staffing, compliance and financing even under a demand downturn. Compare identical coverage and failover capacity.

## Relevance to NexUP

NexNodes could evaluate whether session traces can explain latency, cost and restore failures across existing providers. Preserve a single-provider option. Cross-cloud orchestration adds integration support and data movement.

## Potential opportunities

**RESEARCH HYPOTHESIS · Low.** A session cost and reliability report could expose whether an operator should change replication rate, host packing or placement. Value depends on actionable savings beyond cloud dashboards.

## Counterarguments and contradictory evidence

Generic observability and managed server products may suffice. Local-only training may need no hosting. Dedicated on-site workstations may beat cloud GPUs in stable installations. Retirement notices [C41] demonstrate dependency risk without proving replacement demand.

## Technical and commercial risks

Use tenant-scoped access, encrypted links and backups, signed images, limited service identities, quotas and per-room admission checks. Avoid raw pose logs [C35]. Monitor join failures, queue depth, missed ticks, restore time, stale writes, network loss and cost by cohort. Provide reduced fidelity and asynchronous alternatives for low bandwidth.

## Research limitations

No regional quotes, capacity reservations, network traces, energy measurements or procurement checks. Microsoft lifecycle tables can use dates at the month boundary [C41]. The retirement year is sufficient here.

## Key findings

Separate the latency budget from the hosting bill. Pixel streaming and shared-state updates can have radically different economics under the assumptions shown.

## Recommendations for further investigation

Request anonymized aggregate baseline metrics only with authorization. Compare managed regional placement against a closer site at equal fidelity. Count successful user-hours, tail latency, recovery failures and fully loaded cost. Stop if improvements disappear under peak load or customers cannot value them.

## Confidence assessment

High for named documented features. Medium for rent-first reasoning given uncertain demand. Low for scenario transferability and standalone monetization.

## References

[Unified technology map](../02-architecture/unified-spatial-computing-technology-map.md) · [Verification register](../03-datasets/source-verification-register.csv)

[Source register and limitations](../03-datasets/source-verification-register.csv)

- C04 · [Physics Backends | Isaac Lab](https://docs.nvidia.com/isaaclab/concepts/physics-backends)
- C08 · [Network Setup — NVIDIA CloudXR SDK](https://docs.nvidia.com/cloudxr-sdk/release/6/requirement/network_setup.html)
- C12 · [Generate Amazon GameLift Servers pricing estimates - Amazon GameLift Servers](https://docs.aws.amazon.com/gameliftservers/latest/developerguide/gamelift-calculator.html)
- C13 · [Available Wavelength Zones - AWS Wavelength](https://docs.aws.amazon.com/wavelength/latest/developerguide/available-wavelength-zones.html)
- C14 · [Isolate the Agones controller in your GKE cluster  |  Google Kubernetes Engine (GKE)  |  Google Cloud Documentation](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/isolate-agones-controller-gke)
- C15 · [Scaling Standby - PlayFab | Microsoft Learn](https://learn.microsoft.com/en-us/xbox/playfab/multiplayer/servers/scaling-standby)
- C16 · [Limits · Cloudflare Durable Objects docs](https://developers.cloudflare.com/durable-objects/platform/limits/)
- C17 · [GPU Linodes](https://techdocs.akamai.com/cloud-computing/docs/gpu-compute-instances)
- C19 · [GPU pricing | Google Cloud](https://cloud.google.com/products/compute/gpus-pricing?hl=en)
- C21 · [Configuring Lambda Web Functions - AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-configuration.html)
- C22 · [REL13-BP02 Use defined recovery strategies to meet the recovery objectives - AWS Well-Architected Framework (2023-04-10)](https://docs.aws.amazon.com/wellarchitected/2023-04-10/framework/rel_planning_for_recovery_disaster_recovery.html)
- C34 · [TrueTime and external consistency  |  Spanner  |  Google Cloud Documentation](https://docs.cloud.google.com/spanner/docs/true-time-external-consistency?hl=en)
- C35 · [Unique Identification of 50,000+ Virtual Reality Users from Head & Hand Motion Data](https://www.usenix.org/conference/usenixsecurity23/presentation/nair-identification)
- C39 · [Deployments | Edgegap Docs](https://docs.edgegap.com/learn/orchestration/deployments)
- C40 · [How CloudFront delivers content - Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/HowCloudFrontWorks.html)
- C41 · [Azure Remote Rendering - Microsoft Lifecycle | Microsoft Learn](https://learn.microsoft.com/en-us/lifecycle/products/azure-remote-rendering)

---

**Continue** · [R07 · databases networking persistence](../01-research-reports/R07-databases-networking-persistence.md) · [All reports](../README.md)
