# Three hypothetical teams · contrasting decisions

These are invented planning examples. No team was recruited. Each case includes a reasonable decision to keep the existing workflow.

## A · Independent developer building an interactive exhibit

A creator models a gallery in Blender, exports glTF and uses Three.js in a browser. Selecting a display should reveal a description. They already keep a small list of exhibit IDs, inspect the viewer and run an assertion that each ID has text. Their responsibility extends to keyboard navigation, loading time, understandable feedback and actual browser behavior.

**Proposed change.** If a second Babylon.js viewer becomes a genuine requirement, the creator could declare one identifier and compare its presence in the file and both loaded objects. A missing source field points back to export. A matching field with a broken selection sends the creator to input handling instead. The report cannot diagnose every interaction.

**Decision.** With one reader, the ordinary assertion probably wins. With two, compare the time to change and diagnose each requirement, including setup and removal. Ask an independent developer to interpret errors without help. Reject a second dependency if a shared script already works or the observed difference comes from an export setting. [Q08 and X01](../investigations/07-01-mvp-definition.md).

## B · Studio maintaining several training applications

An artist exports a control panel. One lesson runs in a desktop viewer, another in a web application. Engineers maintain separate event bindings and acceptance scripts. A technical lead reviews the target builds. The studio still owns instructional accuracy, version support, interaction design and delivery.

**Proposed change.** First compare the required step tag at handoff. Retain the ordinary validator and allow deliberate transformations. If the value survives but a button remains inactive, stop treating the issue as transfer loss. Investigate MC separately only if both teams repeatedly change the same authorized visibility rule. In a Unity or Unreal project, a native component may be much simpler than a second authoring system.

**Decision.** Separate file omissions, loader limitations, wrong mappings and application failures. Track change requests, rework after ordinary fixes, author minutes, diagnosis accuracy and support burden over equivalent changes. A useful property check does not establish demand for a runtime. Require an independent second host owner and a native control before proposing MC. [X08 and X09](../../03-datasets/r1-workload-reassessment.csv).

## C · Enterprise maintaining a private review workspace

An internal team stores room arrangements and permissions on its existing backend. On upgrade it migrates saved objects, resolves parent IDs, checks grants and publishes a limited view. Staff changes can invalidate prior access even when a saved revision is intact. Operations already handle identity, backups and audit requests.

**Proposed change.** Compare the existing migration and recovery tools with a local restore policy. Load a copy, verify object identities and current access, withhold missing parents and return a proposed arrangement for approval. If two clients hold conflicting values at the same revision, route the conflict to the designated owner. Never silently substitute arrival order.

**Decision.** First compare all retained states, publication failures, revoked access, allowed exports and baseline maintenance effort. Require independent tenant isolation, an outage plan and ongoing support costs before considering a hosted service. If physical alignment becomes necessary, the digital comparison stops at a placement request. No physical guarantee is available without X03. [R1 counterexamples](../../10-experimental-research/validation-r1/root-cause-report.md).
