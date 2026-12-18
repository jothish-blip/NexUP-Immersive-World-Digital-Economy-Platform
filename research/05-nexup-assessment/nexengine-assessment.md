# NexEngine · Creation, simulation and world execution

## Phase 05 · R1 validation

X06 now retains simultaneous actions and accepted identifiers across restarts. The order convention passed 24 permutations per execution model, but its behavior for a late unseen action is refusal. A real author must specify whether to replay or compensate. X09 still rejected solver interchangeability. X01 still needs human adjudication.

[Evidence and remaining limits](../10-experimental-research/validation-r1/independent-validation-report.md)

## 14 December 2026 · Phase 05

| Capability | Test | Classification | Evidence |
| --- | --- | --- | --- |
| World logic | X06 | Integration is technically feasible within tested conditions | Return arithmetic matched ticks |
| Behavior and runtime adapters | X08 | Integration is technically feasible within tested conditions | Two hosts share three actions |
| Simulation consistency | X09 | Additional engineering research necessary | Twelve tolerance breaches |
| Asset verification | X01 | Additional engineering research necessary | Three mutation families detectable |
| Developer diagnostics | X04 | Physical validation necessary | No device comparison |

[Experiment reports](../10-experimental-research/experiment-status.md). Local results leave demand and production feasibility open.

## Earlier assessment

**Authoritative strategic definition · NEXUP-RD-004-R1**  
Proposed scope only. Read [F01](../09-commercial-validation/strategic-reconciliation/original-website-vision.md) for the captured intent. The responsibilities below are research interpretations.

| Dimension | Assessment |
| --- | --- |
| Homepage description | The layer where creators build and run physics, AI behavior and world logic (§5.4). |
| Founder intent | Offer reusable creation and execution capabilities to independent builders and possible internal clients. |
| Long-term purpose | Make intended world behavior explicit, authorable and observable across supported hosts. |
| Users | Developers, technical artists, simulation authors and students. |
| Potential customers | Studios, tools teams and enterprise simulation providers. |
| Core responsibilities | Define behavior, coordinate simulation, bind inputs and actions, express AI constraints and expose developer interfaces. |
| Outside scope | Owning every renderer, OS, training model or application content. Testing is one supporting responsibility. |
| Other NexUP relationships | May delegate durable revisions and inference work to Nodes. May expose behavior to World and Housing. Can run with an existing backend. |
| External dependencies | Host runtime, engine hooks, physics libraries, asset readers and device capabilities. |
| Coverage | R03 R05 R08 R12 · Q01 Q08–Q11 Q15 Q20 Q21 · CV-04 CV-08. |
| Technical feasibility | Hooks exist K08 RA08. RC13 and RC14 support workload-specific repeatability checks only. |
| Commercial feasibility | O1 and O6 support discovery. Their budgets cannot establish willingness to adopt a runtime. |
| Initial research question | Investigate a mapping between one authored rule, a host event and its expected outcome. |
| Longer research horizon | Versioned world behavior, simulation orchestration, AI action authority and portable execution conventions. |
| Alternatives | Unity and Unreal integrations, Godot scripts, existing simulation systems C04 C09. |
| Limits | Physics equivalence, agent behavior and upgrade effort are unmeasured. |
| Restrictions | No engine build, stack selection, shader replacement or experiment. |
| Founder decision | Define how much authoring and execution control is necessary beyond integrations. |

## Interpretations to distinguish

| Interpretation | Evidence and decision boundary |
| --- | --- |
| Engine integrations | Use host capabilities as a baseline. Action mapping can still lose range RA04. |
| Spatial middleware | A shared contract might normalize events. Preserve unsupported host features instead of inventing equivalence. |
| Developer runtime | Only if applications need consistent lifecycle semantics beyond host callbacks RA02. |
| Simulation orchestration | Coordinate steps, inputs and recorded tolerances. Different rendering or compute paths may diverge RC13. |
| World logic | Separate who evaluates an action from who stores its result. Specify behavior during absence and rule changes. |
| AI behavior | A model suggests an action. World policy decides whether it is allowed. A confidence score alone is inadequate RE24. |
| Verification infrastructure | O1 and O6 compare intended and observed outcomes. Both may remain utilities. |
| Full graphics engine | Defer unless a necessary workload fails supported host extensions and the improvement funds compatibility upkeep. |

[Integrated view](../09-commercial-validation/strategic-reconciliation/conceptual-architecture.md) · [Source register](../03-datasets/source-verification-register.csv)

## Earlier assessment · preserved as a narrow example only


**Assessment · 13 December 2026** — Evaluate a narrow adapter or test specification. Defer a renderer, simulation engine and operating system.

## Job and buyer hypothesis

A release lead needs a correct next action when the same build behaves differently. A useful artifact could compare app-visible events without inserting another frame-critical dependency.

## Evidence and substitutes

D39 covers cross-platform automation. D40 provides system traces. D41 records AR sessions. B17 and B33 define runtime boundaries. C01 and C03 provide existing engines.

## Technical boundary

Compare recorded initialization, permission, tracking, frame and recovery phases against an expected result. Use missing or ambiguous as valid outcomes. Verify licensing before distributing any plugin or sample.

## Commercial test and reason to stop

Evaluate on unseen incidents and record false diagnoses. Stop if teams diagnose as quickly with native timelines or if every new engine requires a full rewrite.

**Confidence** — Medium for scope restraint given available alternatives. Low for independent revenue because no buyer has been evaluated directly.

- B17 · [OpenXR-Docs/specification/sources/chapters/session.adoc at main · KhronosGroup/OpenXR-Docs · GitHub](https://github.com/KhronosGroup/OpenXR-Docs/blob/main/specification/sources/chapters/session.adoc)
- B33 · [Build with supported OpenXR extensions](https://developer.android.com/develop/xr/openxr/extensions)
- C01 · [XR Performance Features in Unreal Engine](https://dev.epicgames.com/documentation/en-us/unreal-engine/xr-performance-features-in-unreal-engine)
- C03 · [Setting up XR — Godot Engine (stable) documentation in English](https://docs.godotengine.org/en/stable/tutorials/xr/setting_up_xr.html)
- D39 · [Pricing](https://www2.gamedriver.io/en-us/pricing)
- D40 · [How to Take Perfetto Traces with Meta Quest Developer Hub | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/unity/ts-perfettoguide/)
- D41 · [Recording and Replaying AR Session Data | Apple Developer Documentation](https://developer.apple.com/documentation/arkit/recording-and-replaying-ar-session-data)

[Program index](../README.md) · [Source register](../03-datasets/source-verification-register.csv)

## Phase 01 review

P11 was resolved by configuration (D31). P12 remains an open report (D32). Treat release testing as a candidate workflow with existing substitutes, including GameDriver D39. No replacement engine or service choice follows.
