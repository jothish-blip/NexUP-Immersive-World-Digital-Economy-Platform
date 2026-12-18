# NexWorld · investigations and founder lessons

All NexUP applications here are hypothetical. A host is the application running the experience. State means recorded facts. The authority decides which changes count.

## 08C.01 · Virtual world architecture

A world is a set of places with rules about who can see and change objects. A scene groups objects for loading and drawing. Think of a theatre with many sets but one agreed script.

**Example and mechanism.** A local museum renders one gallery and runs selections on the device. A hosted workshop instead needs membership, session discovery, a room owner and a channel for updates. A network of rooms must also transfer participants and object custody.

**Proposed NexWorld decision.** Separate presentation from accepted room state. Begin with isolated rooms. Let NexEngine interpret interactions and optionally ask NexNodes for accepted changes. A peer host saves service cost but can leave or rewrite results. Reject room isolation if meaningful work must cross rooms atomically.

**Review.** Separate presentation from accepted room state. Compare with Godot scenes and multiplayer. Prior material and documentation · WORLD R05 NC01 · M05.

**Research gap.** Which room boundaries require atomic transfer?

**Check yourself.** What must survive a host departure?

## 08C.02 · Persistence models

Persistence lets earlier activity affect a later visit. A snapshot records a point in time. History records how it arrived there. Think of a garden photograph compared with a watering diary.

**Example and mechanism.** Freeze a sculpture between visits. For a timed exhibition store an end time and calculate visibility on return. Schedule a job only if somebody must be notified while absent. Continuously simulate a population only if intermediate interactions change later outcomes.

**Proposed NexWorld decision.** Choose time semantics per activity. NexNodes could retain a checkpoint and events. NexEngine could reconstruct a permitted result. Lazy evaluation saves idle work but cannot retroactively deliver a punctual alert. Historical viewing must exclude deleted content.

**Review.** Choose time semantics per activity. Compare with SQLite and scheduled jobs. Prior material and documentation · X05 X06 V02 · M07.

**Research gap.** Which events must really occur during absence?

**Check yourself.** When would a deadline fail?

## 08C.03 · Accessible interaction

Interaction translates a physical action into an intent so different devices can perform the same task. Think of a lift with both buttons and spoken floor announcements.

**Example and mechanism.** Select a model using a hand pinch, controller, switch or keyboard. A gaze cursor can follow head direction without eye tracking. Eye focus or a voice command could suggest a target, then require confirmation. Offer teleport, seated navigation and a flat menu alongside spatial panels.

**Proposed NexWorld decision.** Map inputs to intents before rules. Optional gestures are convenient but tracking and speech can fail. Avoid retaining gaze or voice. Keep a visible cancel action, adjustable dwell time and an equivalent path for every required command.

**Review.** Map inputs to intents before rules. Compare with OpenXR and Unity XR Interaction Toolkit. Prior material and documentation · D29 MP01 X04 · M02.

**Research gap.** Can users complete every task without tracking?

**Check yourself.** Why avoid gaze alone for publishing?

## 08C.04 · Shared object authority

Presence describes who appears nearby. Authority decides which requested action changes a shared record. Think of two people booking the last seat.

**Example and mechanism.** Send head movement as disposable updates. Route two simultaneous claims on a specimen to one owner with their expected revision. NexEngine checks the allowed action. NexNodes would accept one, return its receipt and show the updated state to the other participant.

**Proposed NexWorld decision.** Use a single decision point per contested object. An engine can dispatch remote calls without deciding room membership. Local previews improve responsiveness but can mislead. Mark tentative moves and withdraw them on denial. Keep text and voice audience separate from edit rights.

**Review.** Use a single decision point per contested object. Compare with Godot high-level multiplayer. Prior material and documentation · NC01 X10 X12 · M07.

**Research gap.** What happens when the writer fails mid-claim?

**Check yourself.** Why is a newer timestamp insufficient?

## 08C.05 · Adaptive behavior

A script follows explicit conditions. A learned model estimates a useful response from examples and context. Think of a guide choosing a hint from a cue card.

**Example and mechanism.** After two unsuccessful tries a character could show a fixed demonstration. A model might propose a different explanation using only the current permitted step. Check the context revision and permitted hint list again before display.

**Proposed NexWorld decision.** Keep automation advisory and bounded. Scripts are predictable but narrow. A model can vary language yet expose context or give an unsuitable answer. Never let generated instructions award credit or operate equipment. Prefer fixed hints unless reviewed learning outcomes improve.

**Review.** Keep automation advisory and bounded. Compare with Native state machines and optional model services. Prior material and documentation · X07 BEHAVIOR X12 · M06.

**Research gap.** Do hints improve learning over fixed cues?

**Check yourself.** What happens if the learner advances while waiting?

## 08C.06 · Collaboration

Collaboration means completing a joint task. Shared presence alone does not record a decision. Think of a design review around a marked drawing.

**Example and mechanism.** A remote tutor marks a part, a learner rehearses a step and a reviewer accepts a revision. Bind annotations to object and version. Show a change summary and provide captions or text alongside speech. Detach obsolete marks for review.

**Proposed NexWorld decision.** Persist decisions separately from conversation. Spatial context may clarify assembly order. If a shared screen and checklist yield equivalent outcomes with less setup, keep those. Study task accuracy and participation barriers before inferring demand.

**Review.** Persist decisions separately from conversation. Compare with Shared documents and engine networking. Prior material and documentation · INTERACT CV-03 D29 · M09.

**Research gap.** Is a room better than a shared document?

**Check yourself.** Should an old annotation automatically move to a replacement model?

## 08C.07 · World authoring

Authoring assembles reusable assets, rules and metadata into a publishable environment. Think of an exhibition assembled from catalogued pieces.

**Example and mechanism.** Start from a room template. Import a permitted model, declare its interactions, check resources and rights, stage an accessible preview, then approve a numbered release. Preserve an earlier safe release for withdrawal.

**Proposed NexWorld decision.** Reuse creation tools and bound user edits. User submissions need limits and moderation. A simple placement editor may reduce setup but brings versioning and support work. Commission custom tools only after repeated author difficulties. Publishing needs no marketplace.

**Review.** Reuse creation tools and bound user edits. Compare with Blender glTF and native editors. Prior material and documentation · RA18 X01 AUTHOR · M08.

**Research gap.** Does template reuse outweigh maintenance?

**Check yourself.** What should survive an editor change?

## 08C.08 · Identity and personalization

A person signs in through an account. A room membership assigns rights. A profile controls the visible presentation. Think of a library card and a chosen reading nickname.

**Example and mechanism.** A user chooses an avatar and caption size on one device. Store preferences privately and release only the display alias to the group. A new device must prove account control and obtain fresh membership before viewing a room.

**Proposed NexWorld decision.** Separate person, avatar and object identifiers. Pseudonyms reduce public exposure but do not prevent correlation. Support account recovery, unlinking and removal. A copied avatar cannot transfer membership or ownership of another user’s work.

**Review.** Separate person, avatar and object identifiers. Compare with Account directory and local preferences. Prior material and documentation · X12 X13 RIGHTS · M03.

**Research gap.** How should recovery handle linked profiles?

**Check yourself.** Can an object identifier authorize a user?

## 08C.09 · Content stewardship

A content catalogue connects stored files with author, rights, version, audience and removal status. Think of a library catalogue with a withdrawal register.

**Example and mechanism.** Quarantine uploads, review usage permissions and safety, bind a digest to the approved version and issue limited access. On withdrawal disable discovery, invalidate caches and replace references with a neutral placeholder.

**Proposed NexWorld decision.** Make removal effective during recovery. Immutable releases improve reproducibility but prolong exposure. Track derivatives and backup expiry. Reapply removal decisions before restoring access. Downloads outside operator control may persist. A technical grant cannot establish legal title.

**Review.** Make removal effective during recovery. Compare with Versioned blob storage and metadata database. Prior material and documentation · X13 RIGHTS V03 · M07.

**Research gap.** When are withdrawn derivatives truly inaccessible?

**Check yourself.** Why keep a removal marker?

## 08C.10 · Session continuity

A session is one connected visit. Continuity links independent visits without treating an abandoned connection as active. Think of returning to a bookmarked page after a library loan expires.

**Example and mechanism.** On leave expire presence. After a crash query pending operation IDs. On reconnect compare the last accepted revision with the room owner. On device change obtain new credentials. On switching rooms discard the old subscriptions and cached grants.

**Proposed NexWorld decision.** Restore work independently of presence. Local saves permit offline viewing of eligible personal content. Shared rooms need current authorization and repair. Avoid replaying unknown edits until their result is known. Stop when equal revisions have different contents.

**Review.** Restore work independently of presence. Compare with Local checkpoints and server receipts. Prior material and documentation · X05 X10 V02 · M07.

**Research gap.** How long are receipts needed across devices?

**Check yourself.** What can be lost without undoing work?

## 08C.11 · Accessibility and user safety

Accessible interaction gives people multiple ways to perceive, act and leave. Safety also requires ways to interrupt abuse. Think of a venue with step-free access and reachable staff.

**Example and mechanism.** Offer adjustable captions, stationary views, reduced motion, nonverbal replies, immediate exit, mute, block and personal distance controls. Provide private reports with minimal evidence, trained review, appeal and recurrence handling.

**Proposed NexWorld decision.** Treat protection as an operating responsibility. Local controls respond quickly but cannot address repeated abuse across rooms. Restrict social features until age-appropriate defaults, supervision, escalation, retention and accessible reporting receive specialist review. No comfort or compliance inference.

**Review.** Treat protection as an operating responsibility. Compare with W3C XAUR and platform input settings. Prior material and documentation · D29 X02 X04 · M01.

**Research gap.** Who can staff accessible incident review?

**Check yourself.** Why is a report queue insufficient?

## 08C.12 · World operating economics

A persistent experience creates costs during visits and between them. The useful unit could be a completed group lesson. Think of a classroom with rent even when empty.

**Example and mechanism.** Allocate monthly computation, storage, network delivery, content updates, moderation, support and maintenance to completed lessons. A hypothetical $900 divided by 30 sessions is $30 per session. At ten sessions it is $90 if costs stay fixed.

**Proposed NexWorld decision.** Separate idle and participation costs. Sleeping rooms cut compute but add restart delay and do not remove staffing. Compare repeat training, critiques or rehearsals with recordings and ordinary conferencing. Phase 09 must investigate voluntary return and who funds it.

**Review.** Separate idle and participation costs. Compare with Hosted sessions and object stores. Prior material and documentation · CV-06 B09 WORLD · M11.

**Research gap.** Do repeated outcomes justify operating cost?

**Check yourself.** What if no lesson completes?


[Separate answers](../founder-notes/answers.md) · [Evidence guide](../final-reports/research-coverage.md) · [Blueprint](nexworld-blueprint.md)
