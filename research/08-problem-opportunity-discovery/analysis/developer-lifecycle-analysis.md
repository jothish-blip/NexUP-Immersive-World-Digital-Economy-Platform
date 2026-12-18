# Where engineering work accumulates

Each row identifies the work behind a decision. Effort is described by tasks. Person-hours and population recurrence are unknown. The right column gives a testable need or an adequate control, with register IDs.

| Stage | Responsibility | Tools and infrastructure | Integration effort | Failure exposure | First response | Residual question or control |
| --- | --- | --- | --- | --- | --- | --- |
| Product planning | Define what failure prevents completion | Survey and release history | Separate lost work from cosmetic differences | Selecting an infrequent problem | Ask for failed tasks and recovery records | Cost per recurrence unknown · P07 D07 |
| Hardware selection | Match sensor, profile and host | OpenXR profiles and OEM specifications | Qualify a representative device list | Unsupported actions block use | Check required action ranges | Profile checklist · P091 RA04 |
| Engine selection | Trace required scene features | Unity glTFast, Godot | Compare imported channels with player shaders | Render changes after export | Author to common subset | Observable behavior check · P101 RA12 |
| SDK integration | Order initialization and resume | Godot vendor plugins | Pin firmware and record first failed call | Session startup crash | Qualify minimum extensions | Version comparison · P12 D32 |
| Asset creation | Preserve animation and identifiers | Blender, glTF validator | Record expected values at specific frames | Silent track loss | Reference playback and baking | Semantic checks · P111 RA15 |
| Application development | Define focus and recovery behavior | Godot signals | Separate tracking from frame progress | Lost input after focus change | Reacquire valid state | Cause unresolved · P011 RA01 |
| Backend integration | Store coordinates with frame metadata | PostGIS | Review distance semantics and plan | Full scan under load | Select compatible n-D index | Configuration sufficient · P021 RB01 |
| Authentication | Bind guest progress before handoff | Unity Auth and OIDC | Handle returning credentials and collisions | Reinstall loses guest route | Link durable account | Standard linking first · P061 RE01 |
| Spatial interaction | Translate actions and validate pose | OpenXR and ARKit | Test analogue range and relocalization | Input missing or placement shifts | Calibrate, guide scan and retry | Separate pose and action tests · P091 P051 |
| Networking | Assign state authority | Photon and Normcore | Align ownership transitions with updates | Old owner sees jump | Explicit handoff rules | Check residual after remedy · P121 RC01 |
| Persistence | Preserve revisions and entitlements | Cloud Save, local saves | Version schema and retain migration reader | Prior save fails | Restore copy before conversion | Destructive reset inadequate · P031 RB05 |
| Testing | Separate replay from assertions | Simulator and CTS | Maintain expected actions and device runs | Playback passes silently | Assert task completion | Measurable release delta · P151 RA19 |
| Security and privacy review | Limit collection and authorization | SDK controls and policies | Compare grants, actual export and declaration | Cached content or undeclared data | Avoid sensitive copies | Review coverage unknown · P071 P181 |
| Deployment | Deliver and confirm build | ArborXR channels | Compare installed version with dashboard | Stale fleet view | Independent receipt and rollback | Vendor correction exists · P162 RC10 |
| Monitoring | Correlate events across clocks | Perfetto and OpenTelemetry | Align sample windows and scope | Conflicting counters | Keep raw units and time base | Ambiguity remains · P141 RC03 |
| Scaling | Admit realistic session load | Fargate, GameLift | Model arrivals and degraded paths | Cold start or dropped stream | Headless load and native scoring | No fleet case · P14 P221 |
| Maintenance | Qualify firmware changes | Link and movement SDK | Repeat affected interaction after update | Body tracking changes | Compare supported combinations | Version attribution · P06 D06 |
| Migration | Inventory readers and reports | Unity Diagnostics, ARCore | Dual-read and reconcile history | Split records or unsupported clients | Stage upgrade and preserve references | Migration evidence · P15 P171 |
| Service retirement | Plan export, rights and rebind | Provider notices and owned records | Verify restored behavior before cutoff | Opaque identifiers become useless | Renew or place again with approval | Provider-specific exit · P13 C33 |

A single saved room crosses account linking, schema conversion, role checks and localization on return. A successful database read settles only one of those steps. Version history can serve support, migration and release comparison. A physical reference belongs to the localization task alone. Start with records that a team already produces before asking for new telemetry.

[Discovery index](../README.md) · [Verification register](../../03-datasets/source-verification-register.csv)
