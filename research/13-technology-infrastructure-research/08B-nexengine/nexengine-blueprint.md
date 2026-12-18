# NexEngine Technology & Execution Blueprint

**Proposed scope · 14 December 2026.** NexEngine could help people declare what an object means, inspect its imported state and, separately, describe a small number of actions. The studio would keep its editor, application, renderer and solver. The central engineering question is which outcomes remain meaningful across applications at a lower total maintenance cost than native code.

## Three independent application paths

    Existing artist tools and host application
      ├─ exported copy + requirement → proposed local observation → private report
      ├─ input → proposed adapter → allowed transition → existing host component
      └─ approved state → proposed rule evaluator → change proposal
                                                     ↓
                              application or delegated NexNodes authority
                                                     ↓
                                  accepted revision → host view

The first path ends with a report. The second may be entirely local. The third needs a declared owner for durable changes, which could be the application's existing database. No first-party experience, shared login or NexNodes service is required for an independent developer to inspect an asset. No path is implemented as a NexUP product.

## Creation and presentation

Start with an artist placing a gauge beneath a pump in Blender or a host editor. Record source revision, dependencies, permitted use, exporter choices and intended conversions. Resolve exactly one instance under a known parent. For the proposed local property check, read one typed value from the exported copy and each named reader. Treat absence, ambiguity, unsupported mappings and failed observation separately. Correction belongs in the existing source workflow.

At runtime the host constructs the scene, resolves camera and lighting, binds input and controls frame pacing. A proposed adapter could read back the selected property after loading. Image quality, animation, sound, comfort and accessibility still require application review. A solver profile would name engine version, units, time step, constraints and task tolerances. Keep simulation host-specific when these cannot be mapped. X09 rejects broad interchangeability.

## Proposed minimum semantics for a reusable action

| Subject | Proposed contract | If uncertain |
|---|---|---|
| Object | Environment plus immutable instance ID, parent and generation | Reject stale or ambiguous references |
| Coordinates | Explicit source frame, units, axes, handedness and parent-relative transform. An optional interchange profile could use metres, right-handed axes and Y up | Reject undocumented conversion, shear or missing reference |
| Numbers | Finite typed values, exact identifiers and declared task-specific numeric errors | Reject invalid numbers and conversions outside tolerance |
| Event | Unique scoped ID, target, expected revision, typed payload, rule version and permitted initiator | Deny unknown actions or incompatible versions |
| Time | Declared integer logical ticks and tick duration, accepted cursor and explicit priority for ties | Hold late or ambiguous work for a recorded decision |
| Result | Explicit desired property, observed host result and scoped receipt for durable actions | Preserve failure and reload an accepted revision |

A first reusable interaction could reveal an existing gauge on authorized selection. If the host lacks that event, expose the limitation. A model may propose a reversible hint from minimized context. Require a permitted action, current revision, expiry check and human approval before display. Optional NexNodes processing would return a proposal only. Do not replay a new model inference as though it were the historical decision.

## Running and returning

An active scene can use its native loop. A saved scene may simply reopen. For elapsed change choose a stored deadline, arithmetic reconstruction over ordered segments or a scheduled worker according to the consequences of missing an intermediate event. Continuous simulation needs evidence that intermediate state materially changes the outcome.

For durable actions, a single authority would check current rights and expected revision, bind a scoped ID to the payload and rule, then record the state, cursor and receipt atomically. On recovery validate the checkpoint and remaining ordered changes, reconcile outstanding effects and project only currently permitted data. Never infer a trustworthy history from a checksum controlled by the same writer. Suspend equal-version contradictions until an accountable authority resolves them. Concurrent writers, late compensation and receipt retention require further design. X05, X06, X10, V01–V03.

## What might justify ownership?

| Proposed responsibility | Credible alternative | Reason to stop or change course |
|---|---|---|
| Typed requirement and redacted report | Export presets, validator, two equally informed scripts | Ordinary fixes close the gap or fail to leave a material labor advantage |
| Small behavior vocabulary and host mappings | Native components on each host | Divergent outcomes, extra maintenance or excessive runtime cost |
| Reconstructible rule history | Native save and one deadline | No meaningful intermediate effects or unmanageable replay complexity |
| Engine plugin and SDK documentation | Local command and published data format | Independent developers can already complete and remove the workflow unaided |
| Optional remote computation | Local scripts and existing services | No quality or cost benefit after queueing, access review and failures |

S08 favors observation first. X01 lacks real holdouts, X08 is finite, X07 supplies no general remote advantage and X14 does not establish adoption. Investigate whether independent authors maintain the same rules, who funds adapters across upgrades, which effects must occur during absence and what tolerance an application owner will defend. Preserve the existing founder and validation gates before any engineering.

[Investigations](investigations-and-lessons.md) · [Architecture atlas](../architecture/atlas.md)
