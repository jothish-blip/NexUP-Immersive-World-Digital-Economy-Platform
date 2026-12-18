# M13 · Engineering Feasibility and Resources

## 2. Related research report

[R13 · Technical Feasibility, Resources and Team Requirements](../../01-research-reports/R13-technical-feasibility-resources.md)

## 3. Prerequisites

Review [M07](M07-databases-networking-persistence.md) on restoration, [M11](M11-markets-business-models.md) on support economics and [M12](M12-technological-differentiation.md) on evaluating technical claims.

## 4. Learning objectives

Distinguish seven kinds of work by the evidence and obligations they create. Identify engineering dependencies a small team could rent or integrate. Explain how a delay, security requirement or added region changes the cost of a service.

## 5. Beginner-friendly introduction

A student restores the pump annotation from a backup on a laptop. The instructor asks whether a hundred remote classrooms can now depend on the service every morning. To answer, list the conditions that made the demonstration work. Someone supplied the right account, knew which backup to choose, recognized the pump and could physically check it. Every one of those conditions becomes an operating question.

## 6. Essential terminology

- **Dependency** means a capability, permission or resource that another task requires. Some dependencies can be substituted, others block the work.
- **Recovery time objective** (RTO) is a target for how long a defined service may be unavailable. **Recovery point objective** (RPO) concerns how much recent data loss is tolerable, expressed as a time window (C22).
- **Loaded labor cost** includes the costs assigned to employing someone in addition to pay. A **person-month** is one person’s effort for a month. It says little about which tasks can run concurrently.
- **Contingency** is a budget allowance for unexpected costs. **Runway** estimates how long available cash can cover net spending under explicit assumptions.

## 7. Foundational concepts

### Seven different claims

These categories explain levels of evidence and obligation. They do not prescribe a sequence of NexUP projects.

|Work|Lab illustration|What could reasonably be claimed|
|---|---|---|
|Founder learning exercise|Explain an interrupted save on paper|The explanation can be assessed|
|Technical experiment|Under approved conditions, compare two recovery methods with matching inputs|A narrow effect under stated controls|
|Proof of concept|Demonstrate one authorized device reopening one known lesson|The connection can work under favorable conditions|
|Research prototype|Vary room, firmware and network conditions and preserve observations|A measured range of behavior within the sample|
|Minimum viable product (MVP)|Provide the smallest usable workflow for a defined customer group|Actual use can reveal value, support burden and abandonment|
|Production infrastructure service|Offer a maintained contract with recovery, security and customer support|Customers can judge performance against documented commitments|
|Large-scale platform|Support regional operation, external integrations and migrations across many tenants|Operational quality must hold across customer and infrastructure changes|

A small release may still require substantial privacy and reliability work if real people rely on it. The MVP label does not weaken those responsibilities.

## 8. Technical mechanisms

### Follow the longest dependency

Consider an illustrative sequential recovery. Finding a usable snapshot takes two minutes, restoring it takes eight, checking permission takes five and confirming the physical reference takes 45. The record is available in ten minutes. The authorized, physically verified task takes 60 minutes. A 15-minute commitment for access to the record could be met, while a 15-minute commitment for lesson recovery fails. Define the service boundary before quoting an RTO.

If snapshots occur every hour and there is no later event log, failure just before the next snapshot could lose almost an hour of edits. A five-minute RPO would require a different persistence assumption. Improving restore speed alone cannot supply missing changes.

## 9. System architecture

Research engineering isolates uncertain causes and designs comparisons. Software engineering turns an agreed behavior into maintainable interfaces and tests. Systems engineering checks how these parts compose when a dependency fails. For the lab, distinguish the team operating the database, the team maintaining the client and the person able to inspect a changed room. A managed provider may restore storage while the customer must still verify placement.

## 10. Technology diagrams

```mermaid
flowchart TD
I[Interrupted lesson] --> S[Restore accepted revision]
I --> P[Check current authorization]
I --> L[Verify location on target device]
S --> G[Check all conditions]
P --> G
L --> G
G --> D{All conditions satisfied}
D -->|Yes| Y[Resume spatial lesson]
D -->|No| N[Explain limitation and offer safe fallback]
```

These arrows show prerequisites. Some checks may run in parallel. If location verification needs an anchor identifier stored in the recovered record, that step must wait for the record. Staffing alone cannot remove the dependency.

## 11. Real-world examples

Godot documents OpenXR integration (C03), Nakama offers an authoritative multiplayer option (D33), and PostGIS performs distance checks on comparable geometries (C24). A team can integrate all three and still lack a reliable physical verification procedure. The PostGIS licensing discussion (D36) separates ordinary database use from broader distribution questions. Operating an open-source dependency also consumes engineering time.

## 12. Existing technologies and providers

|Responsibility|Example expertise and failure to watch|
|---|---|
|Graphics and performance engineering|Separate CPU, GPU and display delays. A profiler can alter timing.|
|Computer vision|Measure registration against an independent physical reference. A convincing overlay can be misplaced.|
|Networking and distributed systems|Handle disconnection, stale writers, duplicate messages and clock differences.|
|Database and cloud engineering|Test restoration, capacity, replication and the cost of idle resources.|
|Cybersecurity and operations|Recheck authorization, maintain updates, record incidents and revoke obsolete credentials.|
|Developer experience and quality assurance|Explain setup, build reproducible examples, test denied access and preserve known-good configurations.|
|Product management|Define acceptable outcomes with operators and distinguish infrequent setup from recurring support.|

These are responsibilities. One person may cover several in a narrow comparison. Independent review becomes especially important where the author could overlook a serious error.

## 13. Practical application workflow

### Compare five fictional organizations

Assume existing engines, access to documented APIs and approved representative operating environments. These examples describe capacity under favorable assumptions, not promised delivery times.

1. **Solo founder.** Existing computer and published examples suffice for diagramming the lesson. Independent field validation, continuous support and broad compatibility claims exceed this evidence.
2. **Small founding team.** Three people with XR, systems and customer knowledge might compare two configurations. They still need hardware access, a known physical reference, signing rights and specialist review.
3. **Funded startup.** Seven people with approved site access might support a multi-site research prototype. Testing more targets can absorb the entire extra budget.
4. **Growing infrastructure company.** A team with dedicated operations, quality assurance and support could bound service hours in selected regions. Travel, incident cover and independent reviews compete with feature work.
5. **Mature organization.** Regional teams may maintain compatibility labs, vendor escalation, migration tooling, replicated services and language support. Even an established operator needs local permissions, capacity and a sustainable customer base.

## 14. Technical limitations

**Illustrative budget from R13, USD.** Three people at $6,000 per person-month for three months cost $54,000. Add $5,000 equipment and $6,000 services and travel. Adding 20% contingency to $65,000 yields $78,000. One additional month at the same staffing adds $18,000 labor, or $21,600 after the same contingency with other inputs fixed. An unplanned $2,000 monthly hosting obligation would change both totals. These are planning assumptions, not vendor quotes or a hiring request.

Equipment includes suitable build machines, compatible devices and physical references. An unsupported sensor entitlement cannot be purchased by simply adding another month of engineering. A funding estimate must also allow for procurement waits and customer support after a demonstration.

## 15. Research evidence and uncertainty

Documented provider features establish integration possibilities. No R1 experiment establishes an achievable recovery target, team throughput or a regional operating budget. The [risk register](../../03-datasets/risk-register.csv) names potential controls and owners. Its likelihood judgments remain assumptions. A security design or backup policy on paper needs separate operational evidence.

## 16. Relationship to NexUP

A proposed NexEngine adapter could rely on established rendering and runtime integration. A NexNodes service would take on a different obligation if remote classrooms depended on it for every authorized edit. NexWorld and NexHousing would need explicit responsibility for conflicting changes and access after a user departs. A novel tracking method or proprietary distributed database would add specialist research and maintenance obligations without evidence they are necessary.

## 17. Practical exercises

**[E13 · Paper exercise](../practical-exercises/module-exercises.md)** — A fictional restoration begins at 09:00. State recovery takes 12 minutes. Authorization takes six minutes starting at 09:00. A location check takes 20 minutes and requires the restored record. The room can reopen only after all checks pass. Last usable state is from 08:40. A contract targets full task restoration within 25 minutes and at most 10 minutes of data loss. Draw the dependencies, compare both targets, assign review responsibilities and describe a permitted fallback.

**Expected outcome** — Separate elapsed recovery from recoverable history, and assign ownership to each dependency.

## 18. Founder reasoning exercises

Use your E13 work. If a buyer asks for continuous recovery across regions, which assumption in E13 would you question first? Explain whether a narrowly worded service boundary would still solve the buyer’s problem.

## 19. Knowledge assessment

Complete the five [M13 questions](../assessments/module-assessments.md) independently. Use the diagram here for the architecture item. Record unresolved assumptions in the [tracker](../study-tracker.md).

## 20. Module summary

A successful demonstration answers a bounded technical question. A service promise covers named outcomes, people, dependencies, data loss, support and cost. Estimate the most consequential missing dependency before relying on a staffing total.

## 21. Completion criteria

Explain all seven work types in your own words. Show a recovery timeline, name the responsible roles and distinguish a cost assumption from an observed price. Identify one task that more funding alone cannot solve.

## 22. References and further reading

[Verification register](../../03-datasets/source-verification-register.csv) · Evidence status at the R1 review on 13 December 2026. Check claim scope and limitations before applying any example.

- C03 · [Godot — Setting up XR — Godot Engine (stable) documentation in English](https://docs.godotengine.org/en/stable/tutorials/xr/setting_up_xr.html) · Directly verified
- C22 · [AWS — REL13-BP02 Use defined recovery strategies to meet the recovery objectives - AWS Well-Architected Framework (2023-04-10)](https://docs.aws.amazon.com/wellarchitected/2023-04-10/framework/rel_planning_for_recovery_disaster_recovery.html) · Directly verified
- C24 · [PostGIS — ST_3DDWithin](https://www.postgis.net/docs/manual-3.3/ST_3DDWithin.html) · Directly verified
- D33 · [Heroic Labs — Nakama: The leading open source game backend for studios and publishers - Heroic Labs](https://heroiclabs.com/nakama/) · Directly verified
- D36 · [PostGIS project — Will the GPL license used by PostGIS force me to release my source code? | PostGIS](https://postgis.net/documentation/faq/gpl-license/) · Directly verified

[Study library](../README.md) · [Glossary](../terminology-glossary.md) · [Next · M14](M14-future-spatial-computing.md)
