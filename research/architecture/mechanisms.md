# System mechanisms and economic concepts

Historical reference extracts. Codes identify original sections in the [migration register](../00-program-foundation/repository-migration-register.csv). [Source records](../evidence/README.md) preserve attribution. Examples are illustrative. Recheck technical and market conditions before use.

### 08A.01 · Cloud Computing Architecture

Cloud computing rents capacity on demand. Picture renting workshop space with a choice between an empty room and a staffed facility. A physical server supplies processors, working memory and disks. A virtual machine gives a tenant a separate operating system on that hardware. Containers package applications that typically share a host kernel. Infrastructure as a service rents resources such as virtual machines. Platform as a service runs application deployments while the provider handles more of the operating environment.

### 08A.02 · Edge Computing

The edge is computing near the user, such as a school server or nearby provider site. A branch library can lend a popular book faster than a distant archive. Latency measures waiting time. Bandwidth limits how much can cross a link per second. A nearby server with a long queue can lose to an idle distant one.

### 08A.03 · Distributed Systems

Several computers cooperate by passing messages and replicating records. Copies help reads survive failure. Consistency governs which decisions different readers may observe. Availability concerns whether requests receive useful service. Imagine two reception desks issuing a single lab key when their phone line fails. Both cannot promise exclusive possession while granting it independently.

### 08A.04 · Computing Resource Management

A scheduler assigns queued jobs to machines like a dispatcher assigning deliveries to vehicles. The CPU handles general instructions. A GPU performs many similar operations in parallel. Working memory holds active data. Storage persists inputs and results. Scheduling must consider all four. A job can fit the processor budget yet exhaust memory.

### 08A.05 · AI Infrastructure and Processing

A model maps inputs to predictions. Training adjusts its parameters using examples. Inference uses those parameters on a new case. Think of a tutor learning from past lessons, then offering a hint. The hint can be wrong even when it arrives quickly.

### 08A.06 · Spatial Data Storage

A database organizes records. Object storage holds large files by key. A spatial index narrows searches by location, like a library floor map pointing to relevant shelves. A scene graph describes relationships such as a vial attached to a tray. An index answers “what is nearby?” while the graph helps explain “what moves with the tray?”

### 08A.07 · Persistent Environments

Persistence means information survives a session. A snapshot captures a complete arrangement, like a photograph. An event log records moves, like a notebook. A checkpoint labels a known recovery point so the next session can start from that snapshot and apply only later accepted events.

### 08A.08 · Real-Time Networking

A network moves pieces of information called packets. Live interaction values freshness. Background transfer values completeness. Imagine a spoken update about a moving pointer and a signed attendance register. An old pointer can be skipped. Losing a recorded submission changes the outcome.

### 08A.09 · Data Synchronization

Synchronization brings copies toward an agreed state. Think of two students revising the same diagram. If both start from version 5 and place the same object differently, the second edit needs a decision. A client can submit its expected revision. The writer accepts one matching edit atomically, records the request identity and returns a receipt. A repeated identical request can reuse its result after authorization. A reused identity with different content must be refused.

### 08A.10 · System Recovery

Recovery restores a trustworthy working state after a crash, corruption or outage. Like a bank balancing a statement against receipts, the reader needs a starting balance, continuous history and proof of where to stop.

### 08A.12 · Scalability and Reliability

Vertical scaling adds power to a machine. Horizontal scaling adds machines. A load balancer distributes work, like directing classes to separate labs. Adding rooms does little for one crowded experiment that everyone must edit in sequence. Keep a single decision owner per room and route unrelated rooms separately. Cache immutable assets, reserve headroom and isolate noisy tenants.

### 08B.01 · 3D graphics and rendering

Rendering turns a description of a scene into an image. Think of a film crew choosing a set, lighting and lens. The pump’s geometry describes its shape. A mesh joins points called vertices into faces, often triangles. A material describes surface response to light and a texture can supply the painted numbers on the gauge. A virtual camera defines the view.

### 08B.02 · Spatial creation systems

Authoring builds a scene that a host can load and edit. A scene hierarchy resembles shelves carrying boxes. Move the shelf and the boxes move with it. A transform records position, rotation and scale relative to a parent. A coordinate frame names the origin, directions and units from which those values are measured.

### 08B.03 · World execution

A runtime is the machinery that applies application logic while a scene operates. Think of a library loan. A stored due date can tell a returning reader that a book is late. Sending a reminder on time requires a process awake at the deadline.

### 08B.04 · Physics engines

A physics engine approximates motion. Imagine estimating a rolling ball’s path from successive photographs. A rigid body keeps its shape. Gravity and applied forces change velocity, collision shapes identify contact and constraints limit motion, as a hinge limits the pump lever. A numerical integrator estimates the next velocity and position from a time step. More steps can reduce some errors while consuming more computation.

### 08B.05 · Simulation technologies

A simulation represents how a system changes to answer a question. A train timetable can predict connections without modeling the wheels. A behavior model represents queues of learners. An environmental model might estimate room temperature. Industrial process models can track flow. A digital twin adds a maintained relationship with an identified real system and its observations.

### 08B.06 · Object behavior

Behavior describes what an object does in response to an interaction. A vending machine waits for payment before releasing an item. A state machine lists permitted states and transitions. A trigger supplies an event, a condition checks eligibility and an action changes a property. A behavior tree instead organizes choices and sequences, useful when an agent must reconsider several tasks.

### 08B.07 · AI-driven environments

An agent observes context, selects a response and may request an action. Think of an assistant drafting a hint for a teacher to approve. A script always shows the same hint. A rule picks one when a learner requests help. A trained model might propose a tailored explanation with uncertain correctness. During authoring it could suggest alternative text or a behavior description for review.

### 08B.08 · Spatial asset management

An asset is reusable content. Its dependency list resembles a packing slip. A pump model can depend on textures, materials, animation clips and descriptive metadata such as a lesson number. A versioned inventory lets a team reconstruct what was released rather than guessing from filenames.

### 08B.09 · Engine architecture

An engine organizes repeated work. Think of a theatre with separate lighting, stage management and timing crews. A graphics engine draws, a simulation engine advances a model and a game engine usually coordinates input, scenes and updates. The application runtime delivers events and manages resources. Middleware connects parts without necessarily owning the main loop.

### 08B.10 · Cross-platform compatibility

Compatibility is the ability to preserve a stated outcome on a specified combination of software and hardware. An electrical travel adapter fits a socket but cannot guarantee a device accepts the voltage. A glTF file may load while an interaction is unavailable.

### 08B.11 · Developer tools and integrations

An application programming interface (API) describes requests and results. A library provides callable code. A software development kit (SDK) packages interfaces with examples and integration aids. Think of borrowing a measuring tool, reading its scale and receiving the instruction booklet.

### 08B.12 · World rules and event processing

A rule maps an event and current state to a permitted change. Logical time measures progress inside a world. Like numbered theatre cues, events need identity and an agreed order even when two share a time. Idempotency means repeating the same request has the same intended effect as accepting it once.

### 08C.01 · Virtual world architecture

A world is a set of places with rules about who can see and change objects. A scene groups objects for loading and drawing. Think of a theatre with many sets but one agreed script.

### 08C.02 · Persistence models

Persistence lets earlier activity affect a later visit. A snapshot records a point in time. History records how it arrived there. Think of a garden photograph compared with a watering diary.

### 08C.03 · Accessible interaction

Interaction translates a physical action into an intent so different devices can perform the same task. Think of a lift with both buttons and spoken floor announcements.

### 08C.04 · Shared object authority

Presence describes who appears nearby. Authority decides which requested action changes a shared record. Think of two people booking the last seat.

### 08C.05 · Adaptive behavior

A script follows explicit conditions. A learned model estimates a useful response from examples and context. Think of a guide choosing a hint from a cue card.

### 08C.06 · Collaboration

Collaboration means completing a joint task. Shared presence alone does not record a decision. Think of a design review around a marked drawing.

### 08C.07 · World authoring

Authoring assembles reusable assets, rules and metadata into a publishable environment. Think of an exhibition assembled from catalogued pieces.

### 08C.08 · Identity and personalization

A person signs in through an account. A room membership assigns rights. A profile controls the visible presentation. Think of a library card and a chosen reading nickname.

### 08C.09 · Content stewardship

A content catalogue connects stored files with author, rights, version, audience and removal status. Think of a library catalogue with a withdrawal register.

### 08C.10 · Session continuity

A session is one connected visit. Continuity links independent visits without treating an abandoned connection as active. Think of returning to a bookmarked page after a library loan expires.

### 08C.11 · Accessibility and user safety

Accessible interaction gives people multiple ways to perceive, act and leave. Safety also requires ways to interrupt abuse. Think of a venue with step-free access and reachable staff.

### 08C.12 · World operating economics

A persistent experience creates costs during visits and between them. The useful unit could be a completed group lesson. Think of a classroom with rent even when empty.

### 08D.01 · Augmented reality environments

Augmented reality (AR) draws digital information over a view of the surroundings. Imagine tracing a bookcase through transparent film while moving your head. The drawing must change with your viewpoint. A camera and motion sensors help estimate the device’s **pose**, its position and orientation. A renderer projects objects into that view. Estimated depth helps hide a label behind a nearer book, a process called occlusion. Lighting estimates can make objects look less artificial.

### 08D.02 · Spatial mapping

Think of a floor plan drawn from many survey marks. A point cloud gathers measured locations. A mesh connects samples into faces, while a plane summarizes a flat region. A map may retain features for matching the surroundings later. A coordinate frame specifies origin, axis directions and units. Localization estimates where the device sits within that frame.

### 08D.03 · Physical environment recognition

Computer vision interprets images and other sensor observations. A surface detector proposes a plane, a classifier suggests a category and an identity match asks which specific shelf this is. Two identical bookcases illustrate the difference between a label and a serial number. A confidence score is a model output whose practical reliability needs evidence.

### 08D.06 · Personal spatial environments

A digital workspace is a saved arrangement of content and preferences, much like a desk laid out for the next morning. A host scene graph records which objects sit inside others. A local database such as SQLite can hold the layout revision, durable identifiers and preferences. The application must still interpret those records across upgrades (X05).

### 08D.07 · Digital possessions and entitlements

A library catalogue identifies a book. A lending record says who can borrow it and for how long. A digital possession could have a stable identifier, a content version and a place on a shelf. An entitlement describes permitted use under provider rules. A technical grant allows a particular action.

### 08D.09 · Spatial anchors

An anchor is a tracked reference used to position nearby content. Imagine attaching a bookmark to a shelf and describing a note as a short distance to its right. A coordinate transformation converts that offset between frames, including rotation. Record units and direction. A local anchor helps within a tracked session. Returning or sharing needs a way to recover a compatible frame.

### 08D.12 · Physical-digital continuity

A saved route may still be mathematically correct after a road closes. A saved placement can likewise survive after its shelf moves. Separate the durable note, the replaceable physical reference and the most recent observation.

### 08E.01 · System context

Architecture assigns work and determines what can fail independently. A runtime connects a running application with device capabilities. Think of a building with private rooms and optional shared utilities.

### 08E.02 · Communication contracts

A request asks for work. A response reports acceptance or failure. An event describes an accepted change so other components can react. Think of a numbered order and a collection receipt.

### 08E.03 · Information architecture

A schema names fields and meanings. Stable identity lets a reference survive a rename. A revision distinguishes successive accepted changes. Think of a catalogue number and an edition.

### 08E.04 · Developer integrations

An interface tells a caller what to supply, what comes back and how errors are represented. A kit adds tools and examples. Think of a socket with a documented rating.

### 08E.05 · Trust and privacy

A trust boundary is a crossing where data or claims require fresh checks. Classification determines how carefully a record must be handled. Think of a reception desk between public and staff rooms.

### 08E.06 · Identity and access

Authentication establishes who is acting. Authorization decides whether that actor may perform this action now. Think of a staff badge plus a current shift assignment.

### 08E.07 · Capacity and scaling

Capacity means completing useful work within a time and resource budget. A queue holds pending work when arrivals outpace workers. Think of a checkout line growing faster than service.

### 08E.08 · Dependency ownership

Ownership here means responsibility for design and maintenance. External licences determine separately what may be redistributed. Think of a workshop using rented machinery and its own drawings.

### 08E.09 · Build versus integrate

An integration connects existing systems. A specialized component owns a missing behavior whose value merits maintenance. Think of buying a scale and designing a specific inspection procedure.

### 08E.10 · Engineering responsibilities

Engineering requires people who design a change, review its effects and recover failures. A runbook describes who does what during an incident. Think of a theatre crew with a stage manager and understudy.

### 08E.11 · Resource accounting

A one-time cost establishes a capability. Recurring costs keep it usable. Economic cost includes the value of unpaid time. Think of buying a projector versus staffing each showing.

### 08E.12 · Conditional expansion

Expansion adds obligations when multiple users depend on a stable promise. Different capabilities can grow independently. Think of adding a shared workshop only when teams need it.

### 09.01 · Company structure

An organization assigns decisions and accountability. A technology company develops reusable methods, a product group owns a user outcome, an infrastructure operator keeps a dependency running and a platform supports other builders. Research should be free to reject a proposed feature.

### 09.02 · Product and service portfolio

A portfolio groups offers by the job each completes. A product can be delivered as a copy. A service adds recurring work for its operator.

### 09.03 · Business models

A business model explains who pays for what and why payment might repeat. A licence permits defined uses. A subscription buys time-limited access. A meter counts consumption.

### 09.04 · Developer ecosystem

Developer experience covers finding, learning, integrating, upgrading and removing a capability. An API describes calls. An SDK packages code and learning aids.

### 09.05 · Enterprise ecosystem

Procurement evaluates whether an organization can acquire and manage a dependency. A service agreement would define availability, support and remedies.

### 09.06 · Free and paid services

A free allowance limits what is supplied without charge. A paid tier needs a distinct ongoing benefit. Neither establishes conversion.

### 09.07 · Infrastructure pricing

A billing unit makes usage countable. A GB-month is one gigabyte stored for a month. Concurrent means active at the same time.

### 09.08 · Open-source strategy

Open source grants specified reuse rights. Source visibility alone is weaker. Open core pairs an open foundation with paid additions.

### 09.09 · Intellectual property and licensing

Intellectual property covers distinct rights in work, branding, inventions and confidential knowledge. A licence sets the permitted use. A contributor must have authority to grant rights.

### 09.10 · Technology partnerships

A supplier sells an input. An integration connects systems. A partnership needs agreed mutual responsibilities. A strategic agreement can add longer commitments.

### 09.11 · Competitive positioning

A direct competitor addresses the same decision. A substitute solves it differently. Adjacent suppliers can also become competitors.

### 09.12 · Operational requirements

Operations are the recurring duties that keep a promise usable. A recovery point describes tolerable loss and recovery time describes tolerable interruption.

### 09.13 · Financial sustainability

Contribution is what remains after variable costs to cover standing obligations. Break-even is where the modeled result reaches zero.

### 09.14 · Organizational growth

Organizational growth changes who owns delivery, escalation and review. A rotation shares responsibility for incidents.

### 09.15 · Global ecosystem

Regional delivery means meeting the needs of a particular place. Residency concerns where records are kept. Processing and support access can occur elsewhere.

### 09.16 · Long-term innovation

Innovation changes what is possible or materially improves an existing outcome. Routine integration connects established tools. Fundamental research investigates unresolved mechanisms.

### 09.17 · Business and technology risks

Risk combines possible harm with uncertainty. A warning indicator prompts review. A mitigation reduces exposure but does not prove safety.

### 09.18 · Long-term company strategy

Strategy allocates limited resources among competing possibilities. A planning horizon is a point for reconsideration, without a promised release.
