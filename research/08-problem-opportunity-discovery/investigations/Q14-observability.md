# Q14 — Spatial application observability

## Research objectives

Determine what evidence is missing when an application remains alive but its spatial content appears unstable.

## Research date

13 December 2026

## Search methodology

Compared tool documentation with external reports of misleading measurements. Checked version boundaries and motion privacy research. Exact queries appear in the discovery coverage register.

## Current technology landscape

A crash can yield a stack trace. A user who sees an apparently frozen object may instead encounter stale presentation, tracking loss, delayed replication or a stalled remote renderer. Each requires a different signal.

## Existing infrastructure

OVR Metrics exposes stale frames, rate, heat and app counters. Some GPU statistics need shell enablement [RC05]. Perfetto provides a local timeline [D40]. Unity Diagnostics addresses reported failures across a migration boundary [D21]. CloudXR supplies network indicators [RC18].

## Developer workflow

Start with build, runtime and a short-lived incident identifier. Align local monotonic intervals with service spans using explicit uncertainty. Compare tracking validity transitions, frame intervals, network age and crash events. Mark unavailable counters separately from measured zero.

## Documented developer problems

**P141 · Quest counter disagreement** (A). Two tools display incompatible-looking performance levels. Record units and availability before interpreting. No expected range established. [RC03 RC05]

**P142 · GPU durations disappear after spike** (A B). GPU events displayed zero duration after long frame. Reporter proposed calibration adjustment. No headset or post-change retest. [RC04]

The Quest report compares 7 and 8 to -1 [RC03]. The expected mapping is unverified. In the other report a long GPU frame preceded zero-length events and the proposed correction traded event placement against duration accuracy [RC04].

## Existing alternatives

Use native captures for controlled reproduction and application logs for remote triage. Propagate trace context between services [RC06]. Monitor rates per active session and segment by release before attributing a spike to hardware.

## Recurring technical requirements

Retain units, tool version, sampling interval, clock source, availability and dropped-event counts. Record tracking validity and recovery duration where exposed. Avoid raw trajectories, camera views, room identifiers and voice by default. Test outbound collection, since downstream discard can occur after transmission [D24].

## Root cause analysis

Tool configuration can hide counters. Timestamp calibration can distort durations. Neither implies that the rendering workload itself changed. Cross-device ordering remains ambiguous when clock uncertainty exceeds the interval under investigation.

## Potential infrastructure opportunities

Evaluate a minimal incident summary linking existing captures to a build and a coarse tracking state change. Motion reidentification and attribute inference research [A30, D35] supports minimizing inputs even when names are absent.

## Evidence and confidence

Two distinct reports concern counter interpretation and timeline reconstruction. Only one explicitly concerns Quest. High confidence in available instruments, low in a shared unmet need.

## Counterevidence

Meta already supports custom metrics and capture [RC05, D40]. The Unreal response describes redesigned GPU tracing for 5.6 [RC04]. Generic propagation already joins service logs [RC06].

## Research limitations

No common incident corpus, tracking-loss ground truth, fleet traces or independent diagnosis-time estimates.

## Relevant NexUP implications

Consider this as part of Q15 regression triage and Q16 deployment health. Separate capture overhead from the underlying symptom.

## Proposed future experiment

Proposed only. Blind engineers to injected render stalls, tracking unavailability and server delay. Compare native tools alone against added summaries. Measure correct attribution, median triage time, trace overhead and sensitive fields leaving the device. Reject if accuracy or privacy worsens or no time is saved.

## Key findings

The unresolved question is how often engineers cannot connect existing signals to a spatial incident.

## References

- RC03 [Can't get info on CPU/GPU Levels (Bug?) | Meta Community Forums - 1376848](https://communityforums.atmeta.com/discussions/Questions_Discussions/cant-get-info-on-cpugpu-levels-bug/1376848)
- RC04 [Insights trace has GPU frames of zero length after a spike - Platform & Builds - Epic Developer Community Forums](https://forums.unrealengine.com/t/insights-trace-has-gpu-frames-of-zero-length-after-a-spike/2546492)
- RC05 [Monitor Performance with OVR Metrics Tool | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/unity/ts-ovrmetricstool/)
- RC06 [Context propagation | OpenTelemetry](https://opentelemetry.io/docs/concepts/context-propagation/)
- D40 [How to Take Perfetto Traces with Meta Quest Developer Hub | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/unity/ts-perfettoguide/)
- D21 [Migrate to Diagnostics in the Unity Dashboard • Cloud Diagnostics](https://docs.unity.com/en-us/cloud-diagnostics/migration)
- D24 [Session Details - Cognitive3D - Documentation](https://docs.cognitive3d.com/dashboard/session-details/)
- A30 [Unique Identification of 50,000+ Virtual Reality Users from Head & Hand Motion Data](https://www.usenix.org/conference/usenixsecurity23/presentation/nair-identification)
- D35 [Inferring Private Personal Attributes of Virtual Reality Users from Head and Hand Motion Data](https://arxiv.org/abs/2305.19198)
- RC18 [Network Test and Session Quality — NVIDIA CloudXR SDK](https://docs.nvidia.com/cloudxr-sdk/latest/usr_guide/cloudxr_framework/network_quality.html)

[Discovery index](../README.md) · [Coverage and queries](../../03-datasets/research-coverage-matrix.csv)
