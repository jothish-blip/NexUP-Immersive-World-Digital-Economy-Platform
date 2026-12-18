# Q12 — Multiplayer networking

## Research objectives

Determine which network failures remain after game replication handles transport and authority.

## Research date

13 December 2026

## Search methodology

Compared a two-user failure report to current VR sample code. Checked generic transport standards and existing engine fixes separately from application reports. Exact queries appear in the discovery coverage register.

## Current technology landscape

A headset needs immediate local feedback while remote clients see delayed samples. A client-server world can validate claims centrally. A peer mesh needs an agreed owner and a replacement when that peer leaves. A relay reduces direct connectivity work while leaving ownership rules to the chosen model.

## Existing infrastructure

Nakama supports authoritative and relayed sessions [D33]. Fusion limits visibility by area [C32]. Normcore can reverse ownership changes [B10]. WebRTC offers selectable reliability [C28] and QUIC datagrams support expendable updates [C30].

## Developer workflow

Sample head and hands against a shared origin revision. Sequence poses separately from durable grab or release decisions. Predict local grip, interpolate buffered remote poses, then reconcile a rejected claim. After reconnect, restore the current ownership revision before consuming old motion.

## Documented developer problems

**P121 · Former owner sees object jump** (A B). Jump and correction visible after authority transfer. Reset transform component in original case. Different product generations. [RC01 RC02 B10]

On 1 December 2022 the departing owner saw the error while the recipient did not. The reporter reset PhotonTransformView by 9 December [RC01]. This distinguishes asymmetric presentation from evidence of persistent state corruption.

## Existing alternatives

Use the Fusion sample for shared authority and physics interpolation [RC02]. Compare host authority for contested interactions. Scale-test room membership with headless clients [D27] and separately check perceived grip on devices.

## Recurring technical requirements

Illustrative budget with seven 32-bit values per pose, three poses and 30 updates/s gives 2,520 bytes/s per sender. A relay sending all 20 users to 19 others emits 957,600 bytes/s before headers, audio or retries. Five recipients each reduce that to 252,000. Neither estimate measures a provider limit.

## Root cause analysis

Loss creates gaps, jitter varies sample age and extra interpolation delay trades responsiveness for continuity. A change of owner can leave samples from two timelines in one buffer. A wrong shared origin can instead produce a persistent offset despite perfect delivery.

## Potential infrastructure opportunities

Test whether recording transfer order, origin revision and correction magnitude distinguishes these causes faster than existing logs. A new transport has little support.

## Evidence and confidence

One historical handoff report. D10 records separate interpolation fixes. High confidence in published mechanics, low in incremental demand.

## Counterevidence

The original developer recovered. Fusion already predicts local visual movement while awaiting authority. Earlier Unity fixes in D10 weaken a general claim of unresolved jitter.

## Research limitations

No device traces, commercial service comparison or denominator for transfer failures. The forum case does not establish XR-specific incidence.

## Relevant NexUP implications

Keep transport external. Link Q13 conflict handling and Q04 spatial recovery to the handoff investigation without conflating either with packet delivery.

## Proposed future experiment

Proposed only. Compare two clients exchanging an object under clean conditions, variable delay and isolated packet loss. Include a deliberate origin shift. Record p95 grip error, time to converge and duplicate claims. Drop the diagnostic idea if the stock sample and traces identify each cause as quickly.

## Key findings

Tracked hands make errors conspicuous. The strongest evidence concerns familiar network ownership trade-offs.

## References

- RC01 [Gameobject is jittering when its ownership is transferred to another user! | Photon Engine](https://forum.photonengine.com/discussion/21388/gameobject-is-jittering-when-its-ownership-is-transferred-to-another-user)
- RC02 [Photon Fusion 2 | VR Shared Sample - Multiplayer VR in Unity](https://doc.photonengine.com/fusion/v2/technical-samples/fusion-vr-shared)
- C32 [Photon Fusion 2 | Area of Interest - Sync What Players Need](https://doc.photonengine.com/fusion/v2/video-tutorials/area-of-interest)
- B10 [Ownership + Lifetime Flags | Normcore](https://docs.normcore.io/room/ownership-and-lifetime-flags)
- D33 [Nakama: The leading open source game backend for studios and publishers - Heroic Labs](https://heroiclabs.com/nakama/)
- C28 [RFC 8831: WebRTC Data Channels](https://www.rfc-editor.org/rfc/rfc8831.html)
- C30 [RFC 9221: An Unreliable Datagram Extension to QUIC](https://www.rfc-editor.org/rfc/rfc9221.html)
- D10 [Releases · Unity-Technologies/com.unity.netcode.gameobjects · GitHub](https://github.com/Unity-Technologies/com.unity.netcode.gameobjects/releases?after=v12.1.2)
- D27 [Launching Ghostbusters: Rise of the Ghost Lord – How nDreams scale tested with AWS Fargate | AWS for Games Blog](https://aws.amazon.com/blogs/gametech/launching-ghostbusters-rise-of-the-ghost-lord-how-ndreams-scale-tested-with-aws-fargate/)

[Discovery index](../README.md) · [Coverage and queries](../../03-datasets/research-coverage-matrix.csv)
