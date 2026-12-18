# From a single object to a developer platform

Read the first four topics as an application journey, the next five as the machinery behind it and the last three as investment decisions. These are optional research notes. Phase 02B remains paused. No proficiency is inferred. Try the questions before opening the [separate key](answer-key.md).

    Proposed handoff      Author → File → Reader → Application behavior
    Proposed return       Save → Check rights → Restore → Show permitted view

[Interface vocabulary](../investigations/07-06-apis-and-sdks.md) · [Proposed diagrams](../architecture/system-views.md) · [Reading tracker](../../03-datasets/founder-learning-progress-requirements.csv)

## 1. What makes a developer platform?

A platform is a set of tools and promises other people can rely on when building their own applications. It lets unrelated teams reuse work through stable interfaces, examples and support.

**Example.** A Unity team installs an interaction package rather than wiring every selection from scratch.

NexUP could start with one optional local operation. Shared interfaces save setup only when upgrades and exit remain predictable.

**Remember.** One tool can be useful before there is a platform.

**Check yourself.** What would distinguish a platform from a useful script?

[M04](../../07-founder-study/modules/M04-developer-infrastructure.md) · [M10](../../07-founder-study/modules/M10-competitors.md) · B31 S13

## 2. What makes an application spatial?

It uses position, orientation or the arrangement of objects as part of a task. An application maps input to a location and decides what can happen there.

**Example.** A student points at the blue valve in a virtual lab. An XR runtime supplies pose information.

NexUP might inspect which object the app means. A correct label cannot prove the pointer lands on it.

**Remember.** Position, identity and permission answer different questions.

**Check yourself.** Could the right label still select the wrong valve?

[M01](../../07-founder-study/modules/M01-spatial-computing-fundamentals.md) · [M02](../../07-founder-study/modules/M02-hardware.md) · R02 Q05

## 3. How is a scene delivered?

People create objects, export them, import them and connect them to application logic. A common file format moves selected data between different tools.

**Example.** Blender can include a custom property in a glTF file. A Three.js loader reads that file.

A shared comparison might catch missing values earlier. A deliberate conversion is not automatically a defect.

**Remember.** Check the first stage where expected and observed values differ.

**Check yourself.** The source file already lacks the field. What should be inspected first?

[M08](../../07-founder-study/modules/M08-standards-interoperability.md) · [M09](../../07-founder-study/modules/M09-developer-pain-points.md) · RA18 RA14

## 4. What does an engine do?

It organizes a scene and updates input, behavior and display over time. The host connects an input event to an object and refreshes its displayed state.

**Example.** Godot or Unity can let a lesson highlight an item when chosen.

NexEngine could propose one portable response. Host timing, lighting and physics still differ.

**Remember.** An engine supplies mechanisms. The developer defines what a task means.

**Check yourself.** Does a visibility match prove equal lighting or physics?

[M05](../../07-founder-study/modules/M05-engines-rendering-simulation.md) · X08 X09

## 5. What is infrastructure?

Shared or local machinery stores information and performs work an application needs. A local process can read a database. A service can answer a request from several applications.

**Example.** A desktop lesson reads one SQLite revision. A hosted classroom could ask an identity provider who is signed in.

NexNodes could coordinate accepted updates. A hosted choice adds outages, operations and data custody.

**Remember.** Hosting is a separate decision from saving.

**Check yourself.** Does saving one local scene require a cloud account?

[M06](../../07-founder-study/modules/M06-cloud-edge-distributed-computing.md) · [M07](../../07-founder-study/modules/M07-databases-networking-persistence.md) · X05 Q06

## 6. How do developers ask for help from software?

An API specifies a request and response. An SDK bundles code and tools to use it. A routine can run inside the application or a separate command can read a file.

**Example.** A JavaScript project calls a loader directly. A release engineer can instead use an existing command-line validator.

A NexUP command might fit several build systems. An SDK needs updates for every supported language.

**Remember.** The interface is the promise. A package is one delivery method.

**Check yourself.** Does an API have to send data over the internet?

[M04](../../07-founder-study/modules/M04-developer-infrastructure.md) · L054 S13

## 7. What is world behavior?

Rules decide how a world changes after events or time passes. A timer can calculate elapsed time on return. A visible deadline might need a scheduled task.

**Example.** The old Python exercise computed the same final balance with six scheduled evaluations and 3,600 ticks.

NexEngine could evaluate selected rules. A correct ending does not guarantee timely intermediate effects.

**Remember.** Specify when the change has to be observable.

**Check yourself.** Can a reminder due while nobody is present wait until login?

[M05](../../07-founder-study/modules/M05-engines-rendering-simulation.md) · [M06](../../07-founder-study/modules/M06-cloud-edge-distributed-computing.md) · X06 V01

## 8. How does an environment remember?

State is the information needed to reconstruct the intended arrangement. Save stable IDs, relationships and a revision, then validate them before restoring.

**Example.** A SQLite save remembers the desk and lamp. The new app must still know which desk owns that lamp.

NexNodes could validate a restore. A file digest alone cannot stop a writer replacing both data and digest.

**Remember.** Saving bytes and restoring meaning are different checks.

**Check yourself.** What should happen if a saved parent is missing?

[M07](../../07-founder-study/modules/M07-databases-networking-persistence.md) · X05 V03

## 9. How do applications communicate?

Programs exchange requests, replies or notifications. A server may accept a change once and tell other clients which revision to use.

**Example.** In the recorded repair example two clients disagreed at revision 5 and converged at revision 6.

NexNodes could support repair. A message can be lost or repeated. Recheck rights before accepting changes.

**Remember.** Delivery does not guarantee agreement.

**Check yourself.** Can a duplicate message safely grant the same reward twice?

[M03](../../07-founder-study/modules/M03-operating-systems.md) · [M07](../../07-founder-study/modules/M07-databases-networking-persistence.md) · X10 V02

## 10. What counts as an MVP?

The smallest usable offering solves a real task from start to finish for an intended user. The user must be able to set it up, understand errors and leave with their work.

**Example.** A studio could use a local report repeatedly on deliveries if it beats its existing scripts.

NexUP still needs evidence of recurring value and willingness to adopt. A machine test alone cannot show either.

**Remember.** A proof asks whether it can work. An MVP must be usable repeatedly.

**Check yourself.** Does passing every regression prove that a studio will adopt the tool?

[M11](../../07-founder-study/modules/M11-markets-business-models.md) · [M13](../../07-founder-study/modules/M13-engineering-feasibility.md) · CV-05 X14

## 11. How does a platform grow?

A second capability is justified when users repeatedly need it and the existing solution is insufficient. Keep a compatible boundary and compare the added benefit with ongoing support.

**Example.** OpenUSD layers help compose complex scenes. Adding a reader to a simple checker would still need separate mapping evidence.

NexUP could add adapters or a rule toolkit. Distributed computing has separate reliability and trust costs.

**Remember.** Expansion is optional at every stage.

**Check yourself.** When should a second host integration be postponed?

[M12](../../07-founder-study/modules/M12-technological-differentiation.md) · [M14](../../07-founder-study/modules/M14-future-spatial-computing.md) · C06 S17

## 12. How could NexUP reduce work?

A developer could express the same acceptance requirement once instead of maintaining multiple checks. Compare both methods with identical expected values and include setup, edits and diagnosis.

**Example.** Imagine scripts take 100 minutes across ten releases and the alternative takes 85. That is a hypothetical 15 percent saving.

A local NexEngine check could avoid duplicated edits. The example misses the proposed 20 percent threshold even before checking accuracy.

**Remember.** Measure the whole job, including failures.

**Check yourself.** Would saving 25 percent excuse a critical silent miss?

[M09](../../07-founder-study/modules/M09-developer-pain-points.md) · [M12](../../07-founder-study/modules/M12-technological-differentiation.md) · X01 S18
