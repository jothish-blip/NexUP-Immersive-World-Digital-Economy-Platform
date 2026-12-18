# NexEngine · From an authored object to a returning world

Use M05 for graphics and simulation, M07 for state and M08 for formats. Follow an imaginary laboratory in which a learner selects a pump, reveals a gauge and returns later. A **host** is the existing application or engine running the lesson. An **adapter** translates a narrow instruction into that host’s own operations. Every NexEngine boundary below is proposed. The evidence codes identify previous observations or documentation, never a functioning integration.

## 08B.01 · 3D graphics and rendering

Rendering turns a description of a scene into an image. Think of a film crew choosing a set, lighting and lens. The pump’s geometry describes its shape. A mesh joins points called vertices into faces, often triangles. A material describes surface response to light and a texture can supply the painted numbers on the gauge. A virtual camera defines the view.

    Mesh → transform into camera view → cover pixels → shade and check depth → frame

A graphics processing unit (GPU) runs many small calculations in parallel. Shader programs can move vertices or calculate surface color. A real-time renderer repeats this process as the viewer moves. At an illustrative 90 frames per second the interval is about 11.1 milliseconds, shared with other work. Shadows and detailed surfaces can cost time even when the mesh stays unchanged.

A web team can compose a viewer with Three.js or use Babylon.js scene facilities. Unity and Unreal integrate rendering with broader editing and application workflows. NexEngine could observe an assigned material or visibility value and leave drawing to the host. Prior headless checks ran without a display. A visible flag can be true while another object blocks the gauge. Require separate visual and timing evidence before claiming a display outcome. R05, C01, X08.

**Remember** · An object property and an image answer different questions.  
**Check** · Why could two matching color values produce different images?

## 08B.02 · Spatial creation systems

Authoring builds a scene that a host can load and edit. A scene hierarchy resembles shelves carrying boxes. Move the shelf and the boxes move with it. A transform records position, rotation and scale relative to a parent. A coordinate frame names the origin, directions and units from which those values are measured.

    Blender object → export file → importer → pump parent → gauge child

An artist can place a reusable pump visually. A program can place twenty instances along a row. The shared model saves work while each instance needs a distinct identity. A gauge 0.2 metres above its parent may appear far away if the importer assumes different units or retains the offset after a change of parent.

Blender’s glTF export can include custom properties under specified settings (RA18). OpenUSD supports assembling larger scenes from referenced content (C06). A proposed NexEngine mapping would keep the source identity, instance identity, parent, units, axes and exporter version. Stop if two objects qualify. Compare ordinary editor templates before adding a separate creation interface. Import round trips involving renamed parents remain open.

**Remember** · Local position depends on a reference frame.  
**Check** · What information distinguishes two identical gauges after export?

## 08B.03 · World execution

A runtime is the machinery that applies application logic while a scene operates. Think of a library loan. A stored due date can tell a returning reader that a book is late. Sending a reminder on time requires a process awake at the deadline.

    Load accepted state → receive event → check rule → transition → save → resume

A pump may be idle, running or stopped. A permitted start changes state. During absence, freeze a demonstration, store a finish time for a countdown, reconstruct totals over known rate intervals, or schedule a worker for an observable intermediate action. Use continuous steps only where the evolving path matters. [Godot separates frame and physics callbacks](https://docs.godotengine.org/en/stable/tutorials/scripting/idle_and_physics_processing.html) (NB01). Neither callback guarantees work after exit.

X06 reached 5,420 units using six scheduled evaluations or five on reconstruction against 3,600 ticks. Pause missed four events. V01 and V02 later corrected tied actions and duplicate handling. The narrow result concerns predictable rate changes. Native execution fits one host. A NexEngine adapter could expose a host transition while a bounded shared rule could describe equivalent transitions across hosts. A second implementation must justify its maintenance.

**Remember** · Returning to the right total does not prove timely delivery.  
**Check** · When would a saved finish time be insufficient?

## 08B.04 · Physics engines

A physics engine approximates motion. Imagine estimating a rolling ball’s path from successive photographs. A rigid body keeps its shape. Gravity and applied forces change velocity, collision shapes identify contact and constraints limit motion, as a hinge limits the pump lever. A numerical integrator estimates the next velocity and position from a time step. More steps can reduce some errors while consuming more computation.

[Unity 6 integrates PhysX](https://docs.unity3d.com/6000.0/Documentation/Manual/PhysicsOverview.html) (NB03). [Godot documents differences between Jolt and Godot Physics](https://docs.godotengine.org/en/stable/tutorials/physics/using_jolt_physics.html) (NB02), including unavailable joint settings. A hinge that imports successfully could respond differently. Require explicit handling of missing parameters.

X09 compared mathematical configurations, not those engines. Twelve of 24 breached illustrative tolerances. For one fixed double-precision flight calculation, position error fell from 0.08333 m at 60 Hz to 0.02083 m at 240 Hz, still above 0.01 m. NexEngine could record solver, time step, units, shape and accepted errors. Retain the host solver pending an independent reference for the specific task.

**Remember** · Increasing frequency does not guarantee acceptable accuracy.  
**Check** · Why retain joint settings alongside object positions?

## 08B.05 · Simulation technologies

A simulation represents how a system changes to answer a question. A train timetable can predict connections without modeling the wheels. A behavior model represents queues of learners. An environmental model might estimate room temperature. Industrial process models can track flow. A digital twin adds a maintained relationship with an identified real system and its observations.

Discrete event models jump between changes such as valve openings. Continuous models describe flow over time, commonly estimated in small steps. Combining them requires deciding whether an opening occurs before or after the interval being integrated. Deterministic replay assumes fixed inputs, algorithm and order. Random variation or concurrent operations can require a distribution of results. Keeping a random seed alone misses ordering and numerical differences.

X09’s restart positions matched even when trajectories were wrong. A photorealistic gauge can show a bad number. NexEngine might record units, model version, inputs and clock, use an analytical calculation or NumPy reference for simple cases and defer specialist modeling to domain solvers. An industrial claim needs independent reference observations, uncertainty bounds and a validity period. A stale sensor should suspend claims of current correspondence. Q21, X09.

**Remember** · Repeatability, visual realism and fidelity require different evidence.  
**Check** · Which observation could disprove a repeatable flow simulation?

## 08B.06 · Object behavior

Behavior describes what an object does in response to an interaction. A vending machine waits for payment before releasing an item. A state machine lists permitted states and transitions. A trigger supplies an event, a condition checks eligibility and an action changes a property. A behavior tree instead organizes choices and sequences, useful when an agent must reconsider several tasks.

    Select gauge → current lesson permits reveal? → show gauge or leave unchanged

A proposed NexEngine rule could name a stable target, event, allowed state, version and desired visibility. A Unity component or web handler can already do this locally (MP01). Cross-host reuse only helps when authors repeatedly make equivalent changes.

X08’s Three.js and Babylon.js headless adapters agreed on a finite set including visibility, translation and color. Repeated interpretation was slower than fixed native handlers in that workload. The supplement matched eight combinations. Parsing costs and repeated identical writes limit timing inference. Reject unknown versions, arbitrary scripts, ambiguous targets and missing events. Collision timing, animation transitions and behavior tree scheduling require separate evidence.

**Remember** · Portable actions need matching meaning on both hosts.  
**Check** · Why prefer setting visible to toggling visibility on a retry?

## 08B.07 · AI-driven environments

An agent observes context, selects a response and may request an action. Think of an assistant drafting a hint for a teacher to approve. A script always shows the same hint. A rule picks one when a learner requests help. A trained model might propose a tailored explanation with uncertain correctness. During authoring it could suggest alternative text or a behavior description for review.

    Permitted context → optional NexNodes computation → proposed hint
        → NexEngine checks version and allowed actions → teacher review → temporary display

Send only the context needed for that purpose. Bind proposals to lesson, audience, revision and expiry. Discard a late answer after the learner switches tasks. Limit effects to reversible display changes, provide dismissal and keep a fixed hint available. An author would review generated behavior against the allowed vocabulary before activation. A model cannot grant rights, alter grades or approve itself.

X07 favored local work for a tiny serial classifier. This leaves larger models and queue delays unresolved. X12 and X13 constrain permission assumptions. Use native rules when equivalent and prefer local processing unless independently assessed quality, latency, privacy and cost justify remote work.

**Remember** · Suggestions need a separate decision owner.  
**Check** · What happens if permission changes while a model is working?

## 08B.08 · Spatial asset management

An asset is reusable content. Its dependency list resembles a packing slip. A pump model can depend on textures, materials, animation clips and descriptive metadata such as a lesson number. A versioned inventory lets a team reconstruct what was released rather than guessing from filenames.

    Asset revision + dependencies → export preset → format validation → reader observations

glTF is useful for delivering runtime content. OpenUSD layers and references help compose authored scenes. Flattening a composed scene for delivery can discard editing relationships. Check required importer features, animation targets and usage rights separately (B22, C06, RA17, RA18, RA14, MP02).

The proposed NexEngine Asset Property Check could compare the numeric step 4 with a file and two readers, identifying an unexpected text value. X01 caught 24 seeded alterations with zero alerts on 24 clean imports across three classes. Real consequential failures and independent comparison are missing. Keep preset correction, a validator and equally informed scripts as controls. Abandon the check if those suffice. Asset checks do not establish demand for behavior authoring or an execution platform.

**Remember** · A valid file can still omit a lesson requirement.  
**Check** · What if the file itself already lacks the step?

## 08B.09 · Engine architecture

An engine organizes repeated work. Think of a theatre with separate lighting, stage management and timing crews. A graphics engine draws, a simulation engine advances a model and a game engine usually coordinates input, scenes and updates. The application runtime delivers events and manages resources. Middleware connects parts without necessarily owning the main loop.

Unity attaches capabilities to objects. Godot arranges nodes with callbacks (MP01, NB01). An entity-component system treats an entity as an identity, components as data and systems as operations over matching entities. A pump and gauge can share position data while only the pump has a flow rate. A plugin extends a host through its supported entry points.

A NexEngine library embedded in the application could compare a value locally. An adapter could translate a named event. A specialized execution layer would also need versions, ordering, error reporting and restart ownership. Avoid that cost unless separate hosts require the same rule. Require unbinding on scene removal so reopening a lesson does not double-register an action. Compare native handlers across upgrades first. S08, X08.

**Remember** · Decide who owns the update loop before adding a component.  
**Check** · What could fail if an adapter survives scene removal?

## 08B.10 · Cross-platform compatibility

Compatibility is the ability to preserve a stated outcome on a specified combination of software and hardware. An electrical travel adapter fits a socket but cannot guarantee a device accepts the voltage. A glTF file may load while an interaction is unavailable.

| Boundary | Candidate common element | Host-specific obligation |
|---|---|---|
| OS and packaging | Versioned records | File permissions, signing, plugin restrictions |
| Rendering | Geometry and chosen material fields | Metal, Vulkan or browser graphics backend, shader support and frame limits |
| Spatial runtime | Named selection | OpenXR runtime and extensions or WebXR browser access, tracking and consent |
| Input | Request to reveal a gauge | Controller binding, hand gesture, keyboard alternative and cancellation |
| Execution | Named state transition | Startup, suspension, event ordering and numerical behavior |

NexEngine could publish a version-specific capability report that labels missing mappings unavailable. A native application should keep a fallback input where appropriate. B15 and B20 describe interfaces. X03 and X04 remain blocked. No editor preview or X08 headless result establishes headset operation. Physical tracking, release builds and permission changes require their own evidence.

**Remember** · Portability claims need an outcome and a target.  
**Check** · What remains unproven after the model loads on a desktop?

## 08B.11 · Developer tools and integrations

An application programming interface (API) describes requests and results. A library provides callable code. A software development kit (SDK) packages interfaces with examples and integration aids. Think of borrowing a measuring tool, reading its scale and receiving the instruction booklet.

A command-line tool could inspect a local copy at release. An editor plugin could highlight one mismatched field before export. A runtime library could expose a transition to debugging tools. A service could maintain common policies but would add asset custody, authentication and outage handling. Compare native validation such as K08 before assuming an independent tool is useful.

    Declare intent → inspect copy → explain observed discrepancy → fix in host → repeat → remove

A proposed NexEngine report would identify versions, source stage and failure category while excluding private content from shared logs. Documentation needs an example input, unsupported case, correction and uninstall path. An interrupted inspection must leave no current success indicator. X14 used synthetic clients only. Require independent maintenance, onboarding and removal evidence before offering an SDK. X01, S13.

**Remember** · A diagnostic must help someone decide what to do next.  
**Check** · When is a local command preferable to a hosted service?

## 08B.12 · World rules and event processing

A rule maps an event and current state to a permitted change. Logical time measures progress inside a world. Like numbered theatre cues, events need identity and an agreed order even when two share a time. Idempotency means repeating the same request has the same intended effect as accepting it once.

[Python’s scheduler](https://docs.python.org/3/library/sched.html) (NB04) illustrates time and priority. Native callbacks handle active scenes. A durable event queue can retain pending work across worker restarts, but admission and effect records still require an owner. Compare a simple saved deadline before operating a queue.

V01 replaced a single overwritten slot with grouped actions ordered by identifier. V02 persisted the operation and argument with identity, state and time cursor across calls. Corrected X06 went from 2/13 to 13/13 challenge cases. Identifier order was a fixture convention. Applying a rate change before a refill may differ from doing it afterward.

    Request → check identity and payload → order within interval → apply pinned rule
        → commit revision + receipt + cursor together → publish permitted result

NexEngine could require an explicit domain order for ties. Reuse the earlier receipt for an identical retry after checking current access. Reject a changed payload under the same ID. Hold an unseen late event behind the cursor for authorized replay or compensation. Never repeat an external effect blindly. Ledger expiry, competing writers and equal-revision disagreement remain unresolved (X10). NexNodes could provide storage if separately justified.

**Remember** · A clock does not decide business priority.  
**Check** · Why can deleting an old receipt make a retry dangerous?

[Separate answers](../founder-notes/answers.md) · [Evidence guide](../final-reports/research-coverage.md) · [Blueprint](nexengine-blueprint.md)
