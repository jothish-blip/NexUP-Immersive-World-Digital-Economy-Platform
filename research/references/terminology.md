# Terminology by source module

Historical reference extracts. Codes identify original sections in the [migration register](../00-program-foundation/repository-migration-register.csv). [Source records](../evidence/README.md) preserve attribution. Examples are illustrative. Recheck technical and market conditions before use.

## M01 spatial computing fundamentals

- **Human–computer interaction (HCI)** concerns how people communicate intentions to computers and interpret feedback.
- **Position** says where something is. **Orientation** says which way it faces. Together they describe a **pose**.
- **Registration** is the alignment of digital content with a chosen reference. **Tracking** updates estimates of where things are as time passes.
- **Immersion** describes how extensively a system surrounds the senses. **Presence** describes a person’s feeling of being there. The second cannot be read from a device specification.
- **Persistence** means some information survives the current session. Always name which information.

## M02 hardware

- **Three degrees of freedom (3DoF)** cover turning, looking up or down and tilting sideways. **Six degrees of freedom (6DoF)** add moving sideways, vertically and forward or backward. Leaning around the pump needs translation.
- **Inertial measurement unit (IMU)** combines motion sensors. A gyroscope measures angular velocity. An accelerometer measures specific force, which requires orientation and gravity handling to estimate movement.
- **Depth** estimates distance to visible surfaces. **Occlusion** occurs when one surface hides another.
- **CPU** means central processing unit. **GPU** means graphics processing unit. They handle different kinds of computational work.

## M03 operating systems

- **Kernel** means the privileged core of the operating system (OS). It manages resources including processor time and memory.
- A **process** is a running instance of a program. Isolation limits its access to other programs’ memory and data.
- A **driver** handles communication with a device component. Hardware abstraction presents common operations above component-specific details.
- A **session** connects an app to an XR runtime. **Focus** affects whether it may interact.
- A **coordinate frame** has an origin and directions for its axes. An **anchor** is a reference used to maintain placement.

## M04 developer infrastructure

|Term|Meaning in the pump lab|
|---|---|
|Application programming interface (API)|A defined way for software to ask for a capability and interpret the result. An example is requesting the latest note revision.|
|Software development kit (SDK)|Libraries, examples and tools for using capabilities on a supported target.|
|Framework|An organizing structure into which a developer adds application behavior, such as handling a selection.|
|Provider|The implementation behind an interface. A provider must exist for the target feature to work.|
|Developer console|An administrative surface for configuration, service access, usage and billing.|
|Authentication|Establishing which identity is making a request.|
|Authorization|Deciding whether that identity may perform this operation on this object now.|
|Backend|The remote application services that enforce shared rules and retain accepted state.|
|Telemetry|Operational observations such as failures, frame timing and version identifiers.|

## M05 engines rendering simulation

|Term|Meaning in this lesson|
|---|---|
|Geometry and mesh|The object’s shape, often represented by vertices joined into triangles.|
|Material and texture|A rule for how a surface appears and sampled data such as a color pattern or surface detail.|
|Transform|A mapping of coordinates that can express translation, rotation and scale.|
|Scene graph|A hierarchy relating the transforms of parts, such as the housing and its children.|
|Camera|A mathematical viewpoint used to construct a view. It need not be a physical image sensor.|
|Simulation tick|One update of modeled behavior or physical state.|
|Rendered frame|A visual result prepared for presentation, potentially containing two views.|
|Shader|A program used in graphics processing to compute results such as surface appearance.|

## M06 cloud edge distributed computing

- A **server** is a program that provides a service, or the machine hosting it. A **client** requests that service.
- A **virtual machine** provides a computer-like environment with its own operating system. A **container** packages a program and dependencies while using the host kernel.
- A **region** groups computing resources in an area. An **edge** site is closer to particular users or network routes. Distance on a map is only one factor.
- **Bandwidth** describes carrying capacity. **Latency** is delay. **Jitter** measures variation in timing.
- A **cache** holds a reusable copy. **Egress** means outbound traffic. **Utilization** describes how much provisioned capacity does useful work.

## M07 databases networking persistence

- **State** is the information needed to describe an object or session now. A **revision** names a particular accepted version.
- A **pose** combines position and orientation. A **transform** converts coordinates between frames. A **spatial anchor** supplies a reference used in placement.
- **Mapping** builds a representation of surroundings. **Localization** estimates the device’s position and orientation in a frame. **Relocalization** finds that relationship again after interruption.
- **Authority** decides which changes count. **Replication** gives other participants copies. **Consistency** describes what versions readers may observe.
- **Authentication** establishes identity. **Authorization** evaluates the allowed operation. Control of a simulated object need not confer ownership or permanent edit rights.

## M08 standards interoperability

- A **standard** specifies shared behavior or representation. An **implementation** supplies working software for a particular environment.
- **Conformance** covers the requirements tested for a specification. **Interoperability** asks whether independent systems complete a task together.
- An **extension** adds a named capability. Being listed in an SDK does not make it available on every runtime.
- An **input binding** connects a logical action to a device signal. An **adapter** translates a shared request to an available interface.
- **Portability** describes what survives a move. State the unit of transfer, destination and acceptable losses.

## M09 developer pain points

- A **symptom** is what someone observed. A **defect** is a particular failure of expected software behavior.
- An **incident** is an event or interruption. **Recurrence** needs evidence of repeated burden beyond duplicated accounts.
- An **architectural limitation** follows from how a system works, such as needing new evidence to locate an object in a changed room.
- **Fragmentation** means equivalent tasks require different integrations across systems. **Residual effort** is the burden remaining after a reasonable remedy.
- A **commercial hypothesis** identifies a possible payer for a specific improvement. Actual demand needs evidence of purchase behavior at relevant terms.

## M10 competitors

- A **substitute** can perform the same job. A **complement** helps another tool perform a different part of the task.
- A **supplier** provides a dependency. An **integrator** combines technologies into a working deployment. A **partner** implies an actual relationship requiring evidence.
- An **ecosystem** includes developers, distribution channels, tools, services, examples and support surrounding a technology.
- **Switching costs** include moving data, retraining people, renegotiating rights and retesting behavior. **Vendor dependency** means another party can change a condition on which the workflow relies.

## M11 markets business models

- **Revenue** is the amount earned for supplying a service over a stated period. A contract signature and a cash receipt can occur at different times.
- **Recurring revenue** comes from continuing access or repeated consumption. Renewal risk remains even under an annual contract.
- **Contribution** here means revenue less the incremental costs assigned to serving one more team. **Gross margin** is revenue less the accounting cost of delivering service, divided by revenue. Shared delivery costs can make these measures differ.
- **Acquisition cost** is the expense of winning a paying account. **Retention** measures which customers or how much recurring revenue remains from the same starting group. Lost accounts are called churn.

## M12 technological differentiation

- A **primitive** is a small reusable operation, such as checking whether a saved revision is still current.
- **Middleware** connects different components while respecting the limits of their interfaces.
- **Prior art** includes earlier disclosures relevant to a claim of invention. **Intellectual property** can include patent, copyright or other rights. A similar published idea warrants investigation. Its presence alone cannot determine legal freedom to operate.
- A **baseline** is the existing method against which performance is judged. **Defensibility** asks how long an advantage can persist as competitors respond.

## M13 engineering feasibility

- **Dependency** means a capability, permission or resource that another task requires. Some dependencies can be substituted, others block the work.
- **Recovery time objective** (RTO) is a target for how long a defined service may be unavailable. **Recovery point objective** (RPO) concerns how much recent data loss is tolerable, expressed as a time window (C22).
- **Loaded labor cost** includes the costs assigned to employing someone in addition to pay. A **person-month** is one person’s effort for a month. It says little about which tasks can run concurrently.
- **Contingency** is a budget allowance for unexpected costs. **Runway** estimates how long available cash can cover net spending under explicit assumptions.

## M14 future spatial computing

- A **scenario** is an internally consistent set of assumptions. An **indicator** is an observation that changes confidence in those assumptions. A **cohort** is a defined group tracked over time.
- **Multimodal interaction** combines signals such as speech and pointing. A **context-aware interface** adjusts its response to relevant circumstances such as the active lesson or user role.
- **Spatial AI** refers here to methods that interpret spatial relationships or act on them. An **agent** may propose or perform a sequence of actions within its authority.
- A **digital twin** in this lesson connects a digital representation to a particular physical system and its changing state. A static 3D drawing can help identify the inlet without providing that connection.
