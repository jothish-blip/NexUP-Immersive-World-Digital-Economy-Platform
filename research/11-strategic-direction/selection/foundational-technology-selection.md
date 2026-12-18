# Which capability earns a developer interview?

**Recommendation for founder review.** Validate whether a required object property survives an asset handoff to two supported readers. Keep engineering on hold. Of the infrastructure options, retain one return-time calculation as the fallback question if independent teams document that problem. Neither direction has earned a product commitment.

## 1. Screen the mechanisms before comparing products

The [13-capability matrix](../../03-datasets/technology-alternatives-and-existing-solutions.csv) separates the user, existing workaround, residual risk, independence, resources and strategic role of each mechanism. It expands the earlier [foundational comparison](../../03-datasets/foundational-capability-comparison.csv). Its gap labels are judgments about the evidence. A difficult implementation does not establish an unmet market.

* Ordinary storage, scheduling, identifiers and history already have credible controls (C01, C04, C07, C09). Writing a wrapper would add a dependency.
* Restoration, portable actions, synchronization, permissions and recovery require decisions by the application owner (C02, C05, C06, C08, C12). Repeated engineering is plausible. The file contains no measured cross-team duplication cost.
* Physical continuity needs field truth (C10). A generic interface needs a useful operation behind it (C11). Neither supplies a first independent desktop test.
* The two remaining questions each have a specific operation and a plausible substitute (C03, C13). A new shared service is unnecessary to test either.

The alternatives are historical research baselines from [Q03](../../08-problem-opportunity-discovery/investigations/Q03-state-persistence.md), [the competitor table](../../03-datasets/competitor-comparison.csv) and [the source register](../../03-datasets/source-verification-register.csv). Current product coverage, prices and whether old defects remain have not been independently checked. Confirm supported settings with each team before counting an incident.

## 2. Give the infrastructure hypothesis its strongest small form

Suppose a training exercise has a ten-minute cooldown. A learner leaves after two minutes and returns six minutes later. Under a rule that counts absence, two minutes remain. A saved paused exercise would show eight. A simple implementation stores a deadline and compares it with trusted return time. That implementation is the first control. If the rule only affects what the returning learner sees, a continuously running server is unnecessary.

The stronger case involves a rule change during absence, an already-credited action delivered twice and a delayed correction. Compare a local, pure calculation receiving a prior state, rule version, accepted actions and return time with an ordinary database transaction, durable event receipts, an application scheduler where deadlines matter and native engine logic. Give both identical history, permissions, time source and responsibility for side effects. The calculation would return a proposed state or a reason to withhold it. The application still owns authorization, storage and external effects. Exclude multiplayer, physical positioning and AI.

[X06](../../10-experimental-research/experiments/X06-continuous-world-logic/README.md) reached 5,420 with six scheduled evaluations versus 3,600 ticks. That comparison did not beat an ordinary deadline calculation. [R1](../../10-experimental-research/validation-r1/root-cause-report.md) corrected lost simultaneous events and repeated credits. Unseen late actions still need a policy. X05 restored all eight paths with ordinary mechanisms. Equal-revision peers could still disagree in X10. X08 supports only a finite action set. X13 shares one process and X14 shares an author. P031 concerns an older save, P121 concerns authority transfer and P131 concerns publication. None establishes repeated demand for this cooldown calculation.

## 3. Two finalists, one test of value

| Decision dimension | C13 · required property check | C03 · return-time rule |
|---|---|---|
| Problem evidence | Q08 reports property loss across different handoffs. No confirmed incident on this exact target pair | Local failures V01–V02 demonstrate implementation risk. No matching field cohort |
| Strong alternative | Supported exporter settings plus direct scripts with identical requirements | Saved deadline or versioned application logic and transactional receipts |
| Possible difference | One requirement edit instead of maintaining two separate checks | Reusable handling of ordering and duplicate receipts |
| Strategic fit | A narrow entry to NexEngine authoring feedback | Stronger bridge between NexEngine rules and NexNodes persistence |
| Feasibility | Two readers already exercised. Reviewer and case access unresolved | Deterministic local calculation possible. Reliable time and changes of rules need explicit ownership |
| Resources | Existing Mac, artist, tools engineer, independent reviewers and integrators | Existing Mac for a model, systems and application engineers for a credible recovery comparison |
| Independent use | Removable local check without hosted state | Only if a common rule can be isolated without replacing the app’s save model |
| Measurable reason to exist | At least 20% less ten-delivery labor than equally informed scripts, no loss of accuracy | Proposed screen only. At least 20% less implementation and maintenance time across two independent applications than the simpler correct control, with zero wrong balances or repeated effects |
| Commercial uncertainty | Rework, frequency and purchasing authority unknown | Whether a reusable component can replace bespoke policy is unknown |
| Expansion | A second recurring property mapping could warrant reusable host adapters | A second application with identical return semantics could warrant a rule library before shared infrastructure |

No new scores were assigned. The [original sensitivity analysis](../planning/strategic-alternative-comparison.md) gave broad A and B 59 and 52 under base weights, but 65 and 72 under infrastructure weights. Those numbers do not score these narrower finalists. A had the stronger recorded problem pattern. B had stronger local mechanism evidence. The deciding factor for an interview is whether a team can describe a consequential handoff and a measurable substitute without first agreeing to a platform design.

## 4. Decision and reversal

The lead is tentative. [P081](../../03-datasets/developer-problem-register.csv) concerns Godot export and Blender import. P101 describes a shader constraint and P111 describes texture animation. None proves missing object tags in Three.js or Babylon.js. X01 altered inputs deliberately. Ask about real workflows before asking about either reader. A standard export option, a two-line assertion or an importer correction may exhaust the value.

Choose C13 for problem discovery only. If teams have important losses in different hosts, revise scope and require new approval. If ordinary checks suffice, reject C13. Reopen C03 only on evidence of repeated, costly return-rule errors in at least two independent applications after deadline and transaction controls. Otherwise defer. Do not substitute an infrastructure project for a failed interview cohort.
