# NexNodes · Distributed computation, intelligence and coordination

## Phase 05 · R1 validation

X05 rejects edited event tails and missing revisions. The checked log took 3.356 ms to restore versus 1.118 ms in the fresh parent at 1,024 objects. Both ordinary stores remain viable controls. X10 can require a higher authoritative revision to resolve conflicting peers. X14 retained two client models on both providers, with no independent developer trial. Do not infer multiwriter durability or independent node control.

[Evidence and remaining limits](../10-experimental-research/validation-r1/independent-validation-report.md)

## 14 December 2026 · Phase 05

| Capability | Test | Classification | Evidence |
| --- | --- | --- | --- |
| Persistence and recovery | X05 | Existing technology appears sufficient | Eight ordinary recovery paths passed |
| Synchronization | X10 | Integration is technically feasible within tested conditions | Repair converged at two scales |
| Intelligence placement | X07 | Existing technology appears sufficient | Local classifier faster at concurrency one |
| Independent infrastructure | X14 | Integration is technically feasible within tested conditions | Two process clients swapped stores |
| Independent node operators | X07 X10 | Insufficient evidence | Only managed control tested |

[Experiment reports](../10-experimental-research/experiment-status.md). Local results leave demand and production feasibility open.

## Earlier assessment

**Authoritative strategic definition · NEXUP-RD-004-R1**  
Proposed scope only. Read [F01](../09-commercial-validation/strategic-reconciliation/original-website-vision.md) for the captured intent. The responsibilities below are research interpretations.

| Dimension | Assessment |
| --- | --- |
| Homepage description | A decentralized intelligence network for computation, AI reasoning and worldwide synchronization (§5.3). |
| Founder intent | Provide reusable infrastructure for teams beyond NexUP. |
| Long-term purpose | Keep shared activity responsive and durable across locations and interruptions. |
| Users | Backend engineers, spatial developers, researchers and operators. |
| Potential customers | Studios, enterprise integrators or platform teams with repeated operational work. |
| Core responsibilities | Coordinate authorized state, network sessions, work placement, recovery and potentially distributed reasoning. |
| Outside scope | Rendering, authored world rules, model policy, physical title and compulsory hardware ownership. |
| Other NexUP relationships | Engine may describe workload intent. World and Housing could consume services. None must exist for a third party to use state coordination. |
| External dependencies | Hosts, networks, identity, storage and compute providers. Local-only applications can bypass the service. |
| Coverage | R06 R07 R13 · Q02 Q03 Q12 Q17 Q20 Q22 · CV-06 CV-11. |
| Technical feasibility | Regional hosting and replication have precedents RB16 RC02. No end-to-end latency or distributed reasoning result. |
| Commercial feasibility | O4 on hold and O5 rejected at founding scale. K16 prices capacity only. |
| Initial research question | Investigate a portable record of state revision, recovery scope and handoff on an existing provider. |
| Longer research horizon | Placement of inference, consistency across failure domains and bounded disconnected operation. |
| Alternatives | Nakama D33, Photon B08, local stores or regional hosting C39. |
| Limits | Provider scopes, data rights, utilization and peer incentives are unresolved. |
| Restrictions | No deployment, hardware, availability promise or provider choice. |
| Founder decision | Specify whether decentralization means geography, operator independence or shared authority. Identify the first workload needing it. |

## Interpretations to distinguish

| Interpretation | Evidence and decision boundary |
| --- | --- |
| Distributed cloud | Existing regional hosts could carry sessions without providing uniform global latency C39. |
| Edge orchestration | Compare placement only for a measured path bottleneck. A local response remains necessary when connectivity fails RC18. |
| Distributed AI | Inference could be split by freshness, privacy or cost. RE21 supplies no advantage for remote partitioning. |
| Real-time synchronization | Coordinate ownership and correction of updates RC02. Pose freshness differs from durable writes. |
| Spatial state | Preserve logical object ID, revision, grant and reference separately B07 RB06. |
| Decentralized operation | Peer delivery C28 does not allocate governance, trust or dispute authority. Compare independent operators with a managed service. |
| Physical infrastructure | Owning facilities is optional. K16 and CV-11 support rejecting a fleet commitment at founding scale. |

[Integrated view](../09-commercial-validation/strategic-reconciliation/conceptual-architecture.md) · [Source register](../03-datasets/source-verification-register.csv)

## Earlier assessment · preserved as a narrow example only


**Assessment · 13 December 2026** — Defer distributed execution. Investigate a narrow recovery record only if customers need continuity.

## Job and buyer hypothesis

A site operator may need to demonstrate which logical object, revision and location were last verified. This is a smaller job than owning networking, compute and storage. Offline operation can use a signed local export with an explicit expiry.

## Evidence and substitutes

D13 D14 D33 and C24 cover transport and storage. C33 illustrates supplier retirement. B29 limits assumptions about persistence scope. C08 constrains streaming.

## Technical boundary

Compare customer-hosted evidence with a regional managed option. Require tenant-scoped access, explicit revocation, restore drills, expiry and portable manifests. Do not promise that exporting an ID exports the map.

## Commercial test and reason to stop

Test an interrupted return, revoked user and provider change. A customer must value the resulting evidence above native backups. If a spreadsheet and native export suffice, avoid an operational dependency.

**Confidence** — Medium for scope restraint given available alternatives. Low for independent revenue because no buyer has been evaluated directly.

- B29 · [The OpenXR™ 1.1.65 Specification (with all ratified extensions)](https://registry.khronos.org/OpenXR/specs/1.1-khr/pdf/xrspec.pdf#page=913)
- C08 · [Network Setup — NVIDIA CloudXR SDK](https://docs.nvidia.com/cloudxr-sdk/release/6/requirement/network_setup.html)
- C24 · [ST_3DDWithin](https://www.postgis.net/docs/manual-3.3/ST_3DDWithin.html)
- C33 · [Azure Spatial Anchors - Microsoft Lifecycle | Microsoft Learn](https://learn.microsoft.com/en-us/lifecycle/products/azure-spatial-anchors)
- D13 · [Photon Fusion Pricing – Free 100 CCU & Plans | Photon Engine](https://www.photonengine.com/fusion/pricing)
- D14 · [UGS Pricing](https://unity.com/products/gaming-services/pricing)
- D33 · [Nakama: The leading open source game backend for studios and publishers - Heroic Labs](https://heroiclabs.com/nakama/)

[Program index](../README.md) · [Source register](../03-datasets/source-verification-register.csv)

## Phase 01 review

P01 is resolved. The sharper question is whether the operator can independently restore authorized state and verify a physical reference after losing a supplier. See C33 and B29. No recurring recovery spend was established.
