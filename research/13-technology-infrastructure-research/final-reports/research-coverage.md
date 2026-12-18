# Research coverage and evidence guide

**14 December 2026.** The [60-row catalogue](../../03-datasets/phase08-catalogue.csv) combines coverage, examples, responsibility, prior work, consolidation, remaining research, evidence identifiers and learning links. A–D correspond to the four technologies. E is the shared architecture review. Each section in the linked lessons uses its matching row. Read examples and diagrams as proposals. The source register documents existing technology. Only earlier experimental records report measured NexUP research observations.

| Group | Study | Synthesis |
|---|---|---|
| NexNodes | [12 investigations and lessons](../08A-nexnodes/investigations-and-lessons.md) | [Blueprint](../08A-nexnodes/nexnodes-blueprint.md) |
| NexEngine | [12 investigations and lessons](../08B-nexengine/investigations-and-lessons.md) | [Blueprint](../08B-nexengine/nexengine-blueprint.md) |
| NexWorld | [12 investigations and lessons](../08C-nexworld/investigations-and-lessons.md) | [Blueprint](../08C-nexworld/nexworld-blueprint.md) |
| NexHousing | [12 investigations and lessons](../08D-nexhousing/investigations-and-lessons.md) | [Blueprint](../08D-nexhousing/nexhousing-blueprint.md) |
| Unified infrastructure | [12 investigations and lessons](../08E-unified-infrastructure/investigations-and-lessons.md) | [Blueprint](../08E-unified-infrastructure/unified-infrastructure-blueprint.md) |

## Traceability

- R01–R14 establish hardware, graphics, networking, industry and engineering context. Consult the [cumulative index](../../README.md) and [learning library](../../07-founder-study/README.md).
- Q01–Q22 document [problems](../../08-problem-opportunity-discovery/README.md). CV-01–CV-12 describe [commercial desk evidence](../../09-commercial-validation/README.md). Neither supplies qualified demand for these proposals.
- X01–X14 and V01–V05 are interpreted in [limitations](research-limitations.md). The independently corrected records take precedence over original interpretations.
- F01 and terms such as WORLD, RIGHTS and DUAL map through [vision traceability](../../03-datasets/strategic-requirement-traceability.csv). S01–S18 map to [strategic choices](../../03-datasets/strategic-decision-register.csv). Read the [conditional selection](../../11-strategic-direction/selection/foundational-technology-selection.md) before treating any option as a recommendation.
- Phase 07 supplies [technical source boundaries](../../12-mvp-developer-platform-research/architecture/technology-evidence.md), [prior system views](../../12-mvp-developer-platform-research/architecture/system-views.md) and [six handoff questions](../../12-mvp-developer-platform-research/final-reports/phase-08-research-handoff.md). Its unstarted status describes that earlier date.

## Focused checks

All new sources were reviewed on 14 December 2026. [Full register](../../03-datasets/source-verification-register.csv) includes access and publication dates where available, verification status and limits. Mutable documentation may change. Earlier entries keep their original dates. Also rechecked [D29, W3C XAUR §4.19](https://www.w3.org/TR/xaur/) (25 August 2021 Working Group Note, customizable captions) and [C28, RFC 8831](https://www.rfc-editor.org/rfc/rfc8831.html) (January 2021, ordered and unordered channels). A Unity multiplayer documentation route was unavailable. NC01 provides an independent example of host authority. None of these reviews establish a working integration.

| Source | Version | Documented capability | Limit |
|---|---|---|---|
| [NA01 · AWS Availability Zones](https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-availability-zones.html) | Live global infrastructure guide | A region groups multiple availability zones. | No application availability or local inventory inferred. |
| [NA02 · Resource Management for Pods and Containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/) | Live documentation showing v1.37 navigation | Describes resource requests for scheduling and container limits. | No cluster or isolation tested. |
| [NA04 · State Synchronization](https://docs.colyseus.io/state) | v0.18 | Server modifies room state and clients request changes. | No evidence for durability after a room ends. |
| [NA05 · Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final) | SP 800-207 final | Network location alone does not confer trust. | Conceptual guidance. No assessment of an implementation. |
| [NB01 · Idle and Physics Processing](https://docs.godotengine.org/en/stable/tutorials/scripting/idle_and_physics_processing.html) | Stable documentation | Frame processing and fixed physics intervals are separate, with 60 physics steps per second by default. | Mutable branch. No measured frame timing. |
| [NB02 · Using Jolt Physics](https://docs.godotengine.org/en/stable/tutorials/physics/using_jolt_physics.html) | Stable documentation, integration since 4.4 | Jolt is an alternative to Godot Physics with differences in supported joint properties. | Does not rank accuracy or certify an imported scene. |
| [NB03 · Built-in 3D physics](https://docs.unity3d.com/6000.0/Documentation/Manual/PhysicsOverview.html) | Unity 6.0 | Unity integrates Nvidia PhysX for object-oriented 3D projects. | Documentation only. No comparison runs. |
| [NB04 · sched — Event scheduler](https://docs.python.org/3/library/sched.html) | 3.15.3 | A general scheduler accepts a time source and delay function and allows timed actions with priority. | Current documentation differs from earlier local Python pin. No durable replay inference. |
| [NC01 · High-level multiplayer](https://docs.godotengine.org/en/stable/tutorials/networking/high_level_multiplayer.html) | Stable branch | Authority remote calls default to server authority and can follow node assignment | Does not define product rights or recovery |
| [NE02 · Best Current Practice for OAuth 2.0 Security](https://www.rfc-editor.org/rfc/rfc9700.html) | RFC 9700 | Audience restriction and checking at resource servers recommended | No product authentication design verified |
| [NE03 · Continuous Archiving and Point-in-Time Recovery](https://www.postgresql.org/docs/current/continuous-archiving.html) | 19 §25.3 | Base backup and archived write ahead log enable replay | External blobs policies and configuration require separate recovery |
| [ND01 · RoomPlan](https://developer.apple.com/documentation/roomplan) | RoomPlan framework online guide | Room capture uses camera and LiDAR and can produce parametric room data and USD assets. | Reviewed via official Markdown. Does not establish capture fidelity or desktop capture support. |
| [ND02 · Digital twins and the twin graph](https://learn.microsoft.com/en-us/azure/digital-twins/concepts-twins-graph) | Guide updated 2025-01-27. Source time references API 2022-05-31 | Model instances connect through relationships. Processing and optional source timestamps have different meanings. | Provider semantics only. No synchronization guarantee. |
| [ND03 · Interaction Model Concepts](https://developers.home.google.com/matter/primer/interaction-model) | Matter primer updated 2022-07-13 | The interaction model distinguishes reads from writes and invocations. | Historical primer only. No device support or authority inferred. |
| [ND04 · Digital Identity Guidelines Authentication and Authenticator Management](https://pages.nist.gov/800-63-4/sp800-63b.html) | SP 800-63B-4 section 4.2 | Account recovery has dedicated procedures when normal authentication is unavailable. | Identity guidance only. No room authorization or legal determination. |
