# Prior art and competing implementations

Preliminary public search on 13 December 2026. Search terms and scope are recorded in the [method](../research-methodology.md). Patent publication numbers identify disclosures only. No claims analysis, legal status opinion, patentability conclusion or freedom-to-operate review.

| Area | Earlier work | What already exists | Residual novelty ceiling |
| --- | --- | --- | --- |
| O1 | B33, RA21, RA19, D39, D07 and Snap US20250181488A1 (RE18) | OpenXR, conformance checks, simulated input, commercial testing, developer survey and scripted OS tests | Integration of version and expected action records. No general testing novelty |
| O6 | B22, RA17, RA14, RE13 and CN114169031B (RE16) | glTF checks, playback, extensible USD validation and adjacent CAD consistency comparison | Incremental comparison of required semantics across targets. A plugin could suffice |
| O2 | D22, RB07, RB08, RB11 and US20230326147A1 (RE17) | Map sharing, empirical drift work, recovery guidance and anchor helper data | Separate physical verification from successful lookup. Operational integration only |
| O3 | USENIX OVRseen RE23, A30, D35, D24 and US20180107839A1 (RE19) | Traffic-policy comparison, motion inference and VR display privacy | Export review is narrower than earlier traffic research. Display protection is adjacent |
| O4 | C42, D33, B10, RB13, RE04 | Conflict resolution, backend, ownership, collaboration workflow and WWDC25 managed guest sessions | Different integration problems. No evidence of new distributed semantics |
| O5 | RC18, RC19, C08, C13, C41 | Session scoring, latency placement, regional access and an earlier service retirement | No new scheduling method shown |

The 2022 drift study and Quest 2 audit serve as historical research controls. Model results in RE21 do not transfer to production readiness. Patent screening focused on O1, O2, O3 and O6. No architectural or foundational breakthrough was established.

[Discovery index](../README.md) · [Verification register](../../03-datasets/source-verification-register.csv)
