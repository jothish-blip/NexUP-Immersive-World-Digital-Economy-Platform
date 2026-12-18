# A 3D object can look right and still behave incorrectly

**The idea in one sentence.** Let a creator specify something a 3D object must carry into two applications and check what arrives.

## Imagine a virtual lesson

A student selects a blue handle to complete step four. The 3D model contains the handle and a small piece of information telling the lesson which step it belongs to. Think of the information as a label attached to the object. The model might look perfect even if the label goes missing. The student can see the handle but selecting it might do nothing.

This example explains what we want to ask about. We have no evidence that this particular failure happened in a customer’s lesson.

## What changes for the developer?

| Today, if checks are separate | Proposed workflow |
|---|---|
| The artist tells two engineers which label matters. | The artist writes one requirement for the handle. |
| Each engineer checks the imported object with their own tools. | A local check reads the same object through both applications’ loading tools. |
| The team compares notes, then edits checks when the lesson changes. | A report points to where the requirement first stopped matching. The team edits one requirement and repeats. |

A good studio may already use a shared script that does all of this. Ask them to explain what they do today. If it is reliable and cheap, there may be nothing for NexUP to sell.

## What happens behind the scenes?

    Artist requires the blue handle to carry step number 4
                                |
                      Check the exported file
                       /                    \
               Reader A sees 4         Reader B sees no label
                       \                    /
                    Local report flags Reader B

A reader is the part of an application that opens a 3D file. We would provisionally use two existing readers, Three.js and Babylon.js. A standard checker asks whether the file follows its format. Our proposed question is whether a specific requirement survived. If the file itself lacks the label, a report should say so. If it cannot tell which handle to inspect, it should say it cannot decide.

A matching label is useful evidence about the data. It does not prove that clicking the handle works, that the lesson teaches effectively or that a headset displays it correctly.

## Why this belongs in NexUP

NexEngine is where developers could describe and check intended behavior. NexNodes could eventually help multiple applications remember accepted changes, if developers separately need that service. NexWorld could use interactive objects in shared experiences. NexHousing could use them in personal arrangements. No one would have to join either experience to use the check. The four ambitions survive even if this idea fails.

## What we can afford to learn

Our Mac has already opened synthetic examples with both readers. The next unknown is whether teams repeatedly spend time fixing missing labels that ordinary tools cannot handle. The first proposed action after permission is an online conversation. A later test would need independent people, authorized examples and a tools engineer. A maintained service across many versions would require engineering, security and support capacity. No spending or development is approved.

**A reason to stop:** teams already solve this with an export setting or one shared script. **A reason to investigate:** unrelated teams describe repeated costly failures, show what remains after fixes and have the same requirement in two applications.

Try explaining the problem, the current solution and the reason to stop without looking at the page. Then use the [short lesson](focused-learning.md) and [decision form](founder-approval.md).
