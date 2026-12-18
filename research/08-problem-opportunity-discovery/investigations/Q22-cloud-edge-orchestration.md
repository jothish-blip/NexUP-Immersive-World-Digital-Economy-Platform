# Q22 — Cloud and edge orchestration

## Research objectives

Assess whether third-party capacity and network tests leave a valuable scheduling decision for NexUP.

## Research date

13 December 2026

## Search methodology

Compared two deployment reports against framework metric definitions, queue documentation and prior infrastructure economics. Distinguished receipt latency from display latency. Exact queries appear in the discovery coverage register.

## Current technology landscape

A multiplayer room server can exchange state while rendering stays local. Remote rendering also needs a compatible GPU, timely encoding, sustained downstream capacity and a responsive client. A nearby zone can still lose to a distant one on an impaired access path.

## Existing infrastructure

AWS GameLift queues can constrain the worst player instead of optimizing only the average [RC19]. Edgegap provides session placement [C39]. Wavelength access depends on carrier and geography [C13]. None of those citations guarantees an available rendering slot.

## Developer workflow

Filter regions by permitted data location and compatible capacity. Compare measured path quality, queue wait and cold start. Allocate a session, check first usable frame, monitor quality and release idle capacity. Reconnecting elsewhere requires recoverable state and new path measurements.

## Documented developer problems

**P221 · Remote stream stalls during path degradation** (B D). iOS disconnect impeded restart and Quest startup froze temporarily. VPN change helped Quest case. Different endpoints and recovery. [RC16 RC17 RC18]

The Quest author reported about 10 Mbps sent despite a VPN reading above 100 Mbps [RC17]. Those are different measurements. The iOS report describes failed recovery after disconnect [RC16]. Region choice alone need not cure either.

## Existing alternatives

Start with native scoring of latency, jitter, bandwidth and client performance [RC18]. Compare local rendering, a fixed regional VM and a provider queue. C08 lists 200 Mbps downstream and 20–30 ms pose-to-frame receipt as recommendations. Display and reprojection add further delay.

## Recurring technical requirements

Track successful session minutes per allocated GPU hour, warm capacity, startup tail, failed admissions and egress. Illustratively, 50 Mbps sustained for one hour transfers 22.5 decimal GB. A listed USD 0.35/hour T4 component [C19] at half utilization costs USD 0.70 per occupied hour assuming one slot. Host, encoder eligibility, network, licenses and operations remain unpriced.

## Root cause analysis

Average latency can conceal the worst participant. Bandwidth headroom can coexist with bursts of loss. An application lifecycle failure can persist after the path recovers. Separating these cases avoids buying compute for a client fault.

## Potential infrastructure opportunities

Only investigate a provider-independent admission decision if existing session tests and queues produce materially different outcomes across viable regions. Account for migration exposure given the Azure Remote Rendering lifecycle [C41].

## Evidence and confidence

Two distinct historical deployment reports support interruption symptoms. They do not identify a shared defect. Medium confidence in historical symptoms, high in scoped provider controls, low in savings.

## Counterevidence

Switching VPN improved the Quest case [RC17]. A follow-up iOS disconnect test avoided deadlock [RC16]. Native session scoring [RC18] and latency policies [RC19] already address parts of placement.

## Research limitations

No region-specific capacity reservation, concurrent encoder density, paid utilization or independently measured path trace.

## Relevant NexUP implications

Retain the founding-scale exclusion of owned GPU infrastructure. No evidence of sustained occupancy or procurement economics changes that decision.

## Proposed future experiment

Proposed only. Compare fixed placement, provider policy and measured-path selection across two rented regions under equivalent load. Report p95 first usable frame, interruptions, recovery time and total cost per successful minute including idle time. Stop if native policy matches the added decision rule.

## Key findings

Measure successful delivery before optimizing resource price. Additional orchestration remains speculative.

## References

- RC16 [When the "Network Dropped this frame" message appears in the log, the app is frozen (iOS CloudXR client) - CloudXR (VR and AR Streaming) - NVIDIA Developer Forums](https://forums.developer.nvidia.com/t/when-the-network-dropped-this-frame-message-appears-in-the-log-the-app-is-frozen-ios-cloudxr-client/312240)
- RC17 [Assistance Needed with NVIDIA CloudXR Performance Issues Over VPN - CloudXR (VR and AR Streaming) - NVIDIA Developer Forums](https://forums.developer.nvidia.com/t/assistance-needed-with-nvidia-cloudxr-performance-issues-over-vpn/314198)
- RC18 [Network Test and Session Quality — NVIDIA CloudXR SDK](https://docs.nvidia.com/cloudxr-sdk/latest/usr_guide/cloudxr_framework/network_quality.html)
- RC19 [Create a player latency policy - Amazon GameLift Servers](https://docs.aws.amazon.com/gameliftservers/latest/developerguide/queues-design-latency.html)
- C08 [Network Setup — NVIDIA CloudXR SDK](https://docs.nvidia.com/cloudxr-sdk/release/6/requirement/network_setup.html)
- C13 [Available Wavelength Zones - AWS Wavelength](https://docs.aws.amazon.com/wavelength/latest/developerguide/available-wavelength-zones.html)
- C19 [GPU pricing | Google Cloud](https://cloud.google.com/products/compute/gpus-pricing?hl=en)
- C39 [Deployments | Edgegap Docs](https://docs.edgegap.com/learn/orchestration/deployments)
- C41 [Azure Remote Rendering - Microsoft Lifecycle | Microsoft Learn](https://learn.microsoft.com/en-us/lifecycle/products/azure-remote-rendering)

[Discovery index](../README.md) · [Coverage and queries](../../03-datasets/research-coverage-matrix.csv)
