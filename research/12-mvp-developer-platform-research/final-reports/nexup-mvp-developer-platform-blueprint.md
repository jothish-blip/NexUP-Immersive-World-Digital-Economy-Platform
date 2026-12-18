# NexUP MVP & Developer Platform Blueprint

**Founder decision brief · NEXUP-RD-007 · 14 December 2026**  
A proposal for review. Nothing described here has been built or approved as a product.

## Start with a delivery

Imagine a training studio sending the same virtual machine to two web applications. A blue handle looks right in both. The second app cannot find it at lesson step four. Someone has to work out whether the artist omitted the step, the exporter dropped it, a reader changed the number into text or the lesson code ignored a correct value.

**The first question worth investigating is whether a local check could shorten that search.** A technical artist could declare what must survive. A tools engineer could see where the observations first disagree. A reviewer could repeat the check after an edit. The studio would still own the lesson, application and acceptance decision. If a saved export preset or a small shared script resolves the problem economically, close this proposal.

## The company beyond that one check

NexUP is a proposed spatial computing technology and infrastructure company. Its purpose is to help developers and organizations create, operate and maintain applications in which objects, places and interactions matter. A scene is the description of those objects and their relationships. An engine turns that description into an experience. Saving a file, running a scene and returning to the right place are distinct problems.

    External developers                 First-party experiences
    Any compatible application          NexWorld          NexHousing
                │                       shared worlds     personal or physical spaces
                └──────── choose individual capabilities ───────┘
                                │                     │
                         NexEngine                NexNodes
                    creation and behavior     computation and state
                    simulation and runtime    intelligence and networks

These are the four technologies. NexEngine could contain the initial developer tool. NexNodes could later manage shared state, synchronization or compute placement where a local application falls short. NexWorld might let a group continue an activity between visits. NexHousing might restore permitted arrangements in a home or workplace. Both experiences need their own user research. Neither is required to use the infrastructure. A successful file check would provide no evidence for operating a world.

## Three possible beginnings

| Candidate | Smallest credible promise | Why it might lose |
|---|---|---|
| MA · check one required property | Show a studio where one agreed value differs between a file and two readers | A preset, validator and existing scripts may already suffice |
| MB · restore one local scene | Help an application developer restore the last accepted arrangement with stable object identities and a checked revision | Native saves and a database may solve it. Mistakes can corrupt user work |
| MC · author one reusable interaction | Help a designer bind one selection to one visibility change across two hosts | Native components may be cheaper to maintain and handle more cases |

MA has a bounded input, a visible answer and a straightforward way to leave. MB needs decisions about ownership and upgrades before its result can be trusted. MC needs matching event meanings across hosts. These differences favor asking about MA first, even though MB is closer to the long-term infrastructure ambition. No adoption ranking has been measured.

## A first version someone could actually evaluate

1. The artist exports a permitted copy from Blender using glTF, a format for transferring 3D content. The team checks exporter settings, format validity and the normal viewer first.
2. The artist and engineer agree on one unique object path and one required property. For this example the handle’s step must be the number 4. The team records any intentional conversion before inspecting results.
3. The engineer selects two supported reader versions. A reader turns the file into objects the application can inspect. A local command would take the copy, the requirement and the reader choices. No account or hosted asset library is needed.
4. The team reviews a small report, fixes the responsible stage in its existing tools, checks again and tests the actual lesson. It can keep the report, remove the command and continue with its existing files.

    Proposed local architecture · AR1
    Read-only asset + expected value + version choices
                          ↓
             Check bounds and identify one object
                          ↓
          File observation ─┬─ Three.js observation
                            └─ Babylon.js observation
                          ↓
           Compare each with the declared requirement
                          ↓
           Minimal local report + completion status
                          ↓
           Human review → correct upstream → repeat

| Illustrative observation | Meaning | Next action |
|---|---|---|
| File missing the field | Requirement already unmet at export | Check authoring and export before blaming a reader |
| File and A hold number 4, B exposes text “4” | Type differs at B’s observation boundary | Inspect B’s mapping and adapter. A library fault is unproven |
| Two matching handles or unavailable reader | Cannot establish the answer | Resolve identity or version. Never count as a pass |
| Predeclared conversion observed | Expected change | Show the mapping explicitly for review |
| All three hold number 4 | This single condition agrees | Check the application’s lesson logic if the handle still fails |

These are fictional examples. A correct field says nothing about visual fidelity, physics, accessibility or device performance.

## What NexUP would own

An application programming interface (API) defines how another program asks for a result. A software development kit (SDK) packages those calls with helpers, examples and version support. MA could begin with a local command and a documented report that a release process can read. An embedded library makes sense only if callers repeatedly need an answer inside a running application. A network API would impose access control, availability and data custody costs without a demonstrated shared task.

| Reuse from existing projects | Potential NexUP responsibility |
|---|---|
| Blender, glTF, ordinary validator and viewer | Specify one requirement, a unique selector and explicit treatment of intended changes |
| Node.js and the Three.js and Babylon.js loaders | Keep two small adapters, version records and consistent observations |
| Local files and the studio’s release process | Limit input size and execution, prevent external retrieval, minimize paths and content in reports, publish only complete results and document removal |

A failed or interrupted run must never leave yesterday’s success looking current. Bind the result to the input and configuration, distinguish differences from execution failures and keep the original untouched. Exclude automatic repair, a new renderer, general scene conversion, live synchronization, hosted storage, AI agents, device mapping and first-party applications. [Technology evidence and versions](../architecture/technology-evidence.md) · [Interface research](../investigations/07-06-apis-and-sdks.md)

## What developers could create

A training studio could check lesson tags before publishing. A catalogue team could check a part code before wiring it to a purchase interface. In both cases developers build the application with existing technology. A museum exhibit that changes visibility after selection would instead need MC or native components. A workspace that remembers a layout would need MB or ordinary saves. A shared classroom would also need identity, authority and recovery. A physical overlay would need verified spatial alignment. Those last two applications exceed all three minimum offers.

## What warrants a larger commitment

[Prior X01 checks](../../10-experimental-research/experiments/X01-asset-verification/README.md) caught 24 of 24 altered imports across three classes with zero alerts on 24 clean imports. This broader calibration is separate from the proposed one-property check. Deliberately changing examples can demonstrate sensitivity. It cannot establish the frequency of real losses. P081 concerns different tools. Equally informed scripts may match the check. X05’s normal local returns leave migration risk. X06’s extra simulation work and X08’s interpreter cost argue for comparing simple deadlines and native handlers first. The corrected independent findings remain binding. [Evidence trail](../architecture/technology-evidence.md)

For an eventual bounded MA comparison, a tools engineer and technical artist contributing 20 hours each per week would need about 4½ weeks at the illustrative midpoint of 180 person-hours. At an assumed $50 per hour plus $700 incidental allowance that represents $9,700 of economic cost. The range is 100–300 hours. Existing desktop equipment could inform planning, but permitted real cases and independent reviewers are missing. Production support, device testing and service operations are outside the estimate. [All scenarios](../investigations/07-12-development-feasibility.md)

Expand only when repeated work justifies the next commitment. A second recurring check might justify a toolkit. Independent adoption and reliable upgrades could justify a platform. Shared authority that ordinary services cannot supply economically could justify NexNodes research. First-party products can stop or proceed independently. [Expansion decisions](../investigations/07-10-feature-expansion.md)

## Decisions reserved for the founder

- Confirm understanding of the tradeoffs and record whether to retain, narrow, replace or defer the question. [Phase 06 decision form](../../11-strategic-direction/selection/founder-approval.md)
- Decide separately whether to authorize genuine developer research. Zero qualified teams have responded. Review the evidence against the original study rules and accept or reject its conclusion. Demand, buyer authority, willingness to pay and support costs remain unknown.
- Require real examples, rights, an equally capable comparison and a revised budget before considering any proof. Approve experiments, implementation, spending, deployment and commercialization separately. No gate advances automatically.

[Decision thresholds](recommended-mvp-direction.md) · [Uncertainties](research-limitations.md) · [Proposed next research](phase-08-research-handoff.md) · [Full index](../README.md)
