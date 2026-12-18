# M01 · Spatial Computing Fundamentals

## 2. Related research report

[R01 · History and current state of spatial computing](../../01-research-reports/R01-history-current-state.md) · [Source verification](../../03-datasets/source-verification-register.csv)

## 3. Prerequisites

Start here. The examples use an imaginary university laboratory and a small model pump. You need only paper or a text editor.

## 4. Learning objectives

- Explain a spatial interaction by naming what stays fixed and what moves.
- Separate the experience a learner sees from the infrastructure that supports it.
- Read a shipment statistic without turning a device count into an estimate of software demand.

## 5. Beginner-friendly introduction

An instructor places a digital note beside the red inlet on a tabletop model pump. Walk to the other side of the table. A reminder pinned to the screen follows you. A label registered to the inlet must move across your view to appear stationary beside the model. A note attached to the table will stay there even if the instructor picks up the pump.

All three can show the same words. What distinguishes them is the relationship the software promises to preserve. Ask **“fixed relative to what?”** before discussing headsets or servers.

## 6. Essential terminology

- **Human–computer interaction (HCI)** concerns how people communicate intentions to computers and interpret feedback.
- **Position** says where something is. **Orientation** says which way it faces. Together they describe a **pose**.
- **Registration** is the alignment of digital content with a chosen reference. **Tracking** updates estimates of where things are as time passes.
- **Immersion** describes how extensively a system surrounds the senses. **Presence** describes a person’s feeling of being there. The second cannot be read from a device specification.
- **Persistence** means some information survives the current session. Always name which information.

## 7. Foundational concepts

A desktop designer rotates a three-dimensional model with a mouse. The model has width, height and depth, yet the designer’s actual location can be irrelevant. A spatial application can use movement through space as input. Leaning around the pump reveals a hidden connector. A floating window is one possible interface. A system can also use distance, direction and reach to change what happens.

|Mode|Pump lesson|What must line up?|
|---|---|---|
|Augmented reality (AR)|A phone shows the physical model with an added arrow.|The arrow and inlet.|
|Virtual reality (VR)|The entire laboratory is computer generated.|The student’s viewpoint and the virtual scene.|
|Mixed reality (MR)|A virtual cutaway occupies a real tabletop and can disappear behind a real surface.|Virtual placement, estimated physical geometry and viewpoint.|
|Extended reality (XR)|An umbrella term covering these experiences.|Depends on the particular experience.|

The AR and MR labels overlap. Specify behavior when comparing suppliers. The term *metaverse* often implies interconnected, social or persistent worlds. A single offline spatial lesson needs no such world. Conversely a shared virtual world can be accessible on a flat screen.

## 8. Technical mechanisms

Sketchpad demonstrated interactive drawing in 1963 [A13]. Later VR systems coupled virtual viewpoints to physical motion [A14]. Marker-based and mobile AR added the problem of lining up graphics with real surroundings [A21]. These interactions coexist. A keyboard can still be the most accessible way to edit a label.

Follow one selection. A sensor observes movement. Device software estimates a pose. The application uses an input action to select the inlet. It looks up the associated note. Drawing software computes how the inlet should appear from the latest viewpoint. The display presents feedback and the student moves again. Even a local lesson must repeat the parts affected by movement.

## 9. System architecture

The **application** decides that the red inlet is part of today’s exercise. Shared **infrastructure** might authenticate a student, retain a permitted edit and distribute it to another device. Each device still draws its own view. A second class tomorrow adds recovery, and a second physical location may require a new reference.

In the diagram, the dashed branch is optional. Removing it leaves a self-contained demonstration. The arrows represent information dependencies, not a choice of software vendor.

## 10. Technology diagrams

```mermaid
flowchart TD
A[Head and room observations] --> B[Estimate viewpoint]
B --> C[Place and draw label]
D[Lesson rules and note] --> C
C --> E[Student sees and acts]
E --> A
E --> D
D -. Approved edits .-> F[Shared record]
F -. Authorized return .-> D
```

## 11. Real-world examples

**Reported deployment.** Apple described KLM’s engine-shop workflow [A17]. It illustrates a professional setting for spatial visualization. The provider’s account cannot establish a typical customer return.

**Illustrative comparison.** Audio glasses could read a reminder when class starts. A display can present text. A spatial headset or compatible phone might register the note against a physical object. Each step changes the required evidence and device capability.

## 12. Existing technologies and providers

ARCore documents surface estimation [A28]. Apple documents spatial scenes [B06]. Existing tools can supply building blocks while the lab defines the lesson. HoloLens and Glass Enterprise support histories [A15 A16] also show why maintenance and an exit route matter when selecting a platform.

## 13. Practical application workflow

1. Define observable success. A returning student identifies the intended part and reads the correct approved note.
2. Compare a printed label, desktop viewer, virtual pump and registered physical overlay.
3. For each, identify the necessary device, the information that must survive and the person allowed to change it.
4. Specify a fallback. If alignment becomes uncertain, a list of named parts can preserve reading while withholding the arrow.

## 14. Technical limitations

Commercial tracking on supported hardware is practical for bounded tasks. Long sessions can be limited by comfort [A31], cost, content quality, unreliable placement and staff support. A successful demonstration says little about how many people return. A discontinued device proves a particular support window ended. The cause of the business decision may be unknown.

## 15. Research evidence and uncertainty

IDC reported 35.3% annual shipment growth in its broad Q2 2026 grouping [A23]. Scale the reported mix to 1,000 illustrative units. About 703 would be display-less audio glasses, 143 display glasses and 154 headsets. The separate 5.1% growth figure [A22] also includes a category of glasses. It cannot be assigned to those 154 headsets.

AI can be a feature on several devices. Enterprise describes a buyer context. Neither is an additional exclusive shipment category. Activation, repeated task completion, developer adoption and payment each require their own observations.

## 16. Relationship to NexUP

NexWorld could describe a shared lesson. NexHousing could describe private access to the student’s work. A reusable service associated with NexNodes or NexEngine would need to help other developers across more than one lesson. That reuse is a hypothesis. A school may need only a printed label.

## 17. Practical exercises

**E01 · Paper exercise.** Sketch three labels for the same pump. Attach one to the screen, one to the table and one to the inlet. Predict what happens when the student walks around the table and the instructor moves the pump.

**Expected outcome** — Identify the reference that must remain stable for each interaction. [Exercise collection](../practical-exercises/module-exercises.md).

## 18. Founder reasoning exercises

Extend E01. Which measured learning outcome would justify adding physical registration? State when you would prefer the printed alternative.

## 19. Knowledge assessment

Attempt the five [module assessment prompts for M01](../assessments/module-assessments.md) before using the separate answer guide. Draw the flow from memory and identify one assumption.

## 20. Module summary

Specify the reference, interaction, persistence and user before selecting technology. Physical alignment, shared content and commercial demand are independent questions.

## 21. Completion criteria

Without notes, distinguish the four XR terms and explain what changes when tomorrow’s student uses another device. Retain your exercise and assessment responses for review. Record your own progress in the [study tracker](../study-tracker.md).

## 22. References and further reading

- A13 · [Computer History Museum — Evans and Sutherland Computer Corporation | Selling the Computer Revolution | Computer History Museum](https://www.computerhistory.org/brochures/d-f/evans-and-sutherland-computer-corporation/)
- A14 · [Frontiers in Psychology — The Past, Present, and Future of Virtual and Augmented Reality Research: A Network and Cluster Analysis of the Literature](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2018.02086/full)
- A21 · [Frontiers in Human Neuroscience — Moving from Virtual Reality Exposure-Based Therapy to Augmented Reality Exposure-Based Therapy: A Review](https://www.frontiersin.org/journals/human-neuroscience/articles/10.3389/fnhum.2014.00112/full)
- A28 · [Google — Fundamental concepts  |  ARCore  |  Google for Developers](https://developers.google.com/ar/develop/fundamentals)
- A15 · [Google — Glass Enterprise Edition Announcement FAQ - Glass Enterprise Edition Help](https://support.google.com/glass-enterprise/customer/answer/13417888?hl=en)
- A22 · [IDC — IDC - Augmented and Virtual Reality Headsets Market Insights: Q2 2026](https://www.idc.com/promo/arvr/)
- A23 · [IDC — IDC - Smart Glasses Market Share - IDC Q2 2026](https://www.idc.com/resource-center/blog/smart-glasses-growth-cools-to-35-as-meta-doubles-down-on-distribution/)

[Glossary](../terminology-glossary.md) · [Study library](../README.md) · [Continue to M02](M02-hardware.md)
