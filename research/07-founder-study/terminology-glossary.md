# Spatial computing glossary

Use the linked module for mechanisms, evidence and exceptions. Each final column names a misconception to avoid.

## [M01 · Spatial Computing Fundamentals](modules/M01-spatial-computing-fundamentals.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Spatial computing | Space affects what an action means | Interaction depends on position or spatial relationships | Point at the model inlet | Registration, pose | Any 3D image qualifies |
| Augmented reality (AR) | Digital information accompanies the real scene | Virtual content overlays an observed world | A label on the pump | MR, registration | Always needs a headset |
| Virtual reality (VR) | The visible environment is simulated | Rendered views respond to a tracked viewpoint | Enter a virtual lab | Presence, pose | Requires online worlds |
| Mixed reality (MR) | Virtual objects respond to surroundings | A common usage involves sensing physical geometry for interaction | A real bench hides a virtual tool | AR, occlusion | Every vendor uses the same boundary |
| Extended reality (XR) | An umbrella for immersive modes | Groups AR, VR and related interfaces for discussion | A mixed fleet | AR, VR | A single device class |
| Presence | Feeling located in a scene | Perceptual outcome influenced by consistent cues | A student steps around a simulated bench | Latency, VR | Pixel count guarantees it |
| Registration | Lining up real and digital content | Relating content to a physical reference | Note points to inlet | Anchor, transform | Storage alone provides it |

## [M02 · AR, VR, MR and XR Hardware](modules/M02-hardware.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Pose | Where something is and which way it faces | Translation and orientation in a named frame | Head relative to bench | Transform, 6DoF | Universal coordinates |
| Degrees of freedom (DoF) | Ways movement can vary | 3DoF orientation, 6DoF adds translation on three axes | Lean to look behind a model | Pose, tracking | Rotation implies position |
| Inertial measurement unit (IMU) | Motion sensor package | Combines angular rate and specific force measurements | Estimate a rapid head turn | Tracking, drift | Measures absolute room location |
| Light detection and ranging (LiDAR) | Measure range with light | Active optical ranging supports depth estimates | Estimate distance to bench | Depth, occlusion | Identifies every object |
| Simultaneous localization and mapping (SLAM) | Learn a space while locating yourself | Joint estimation of map and pose from observations | Walk around a teaching model | Tracking, relocalization | Produces a permanent world map |
| Tracking | Follow movement over time | Update a pose from sensor observations | Keep inlet visible during motion | IMU, pose | Never loses confidence |
| Drift | Alignment error that accumulates | Estimated trajectory diverges from reference | Label slowly moves off target | SLAM, tracking | Always a network fault |
| Occlusion | A nearer surface hides a farther one | Depth or geometry determines visibility | Table hides lower pipe | Depth, rendering | Proves semantic understanding |
| Haptics | Feedback through touch | Actuator conveys a timed interaction cue | Controller buzz on selection | Input, simulation | Recreates real force accurately |
| Central processing unit (CPU) | Processor for general tasks | Executes logic, scheduling and simulation work | Advance lesson rules | GPU, frame | Always the cause of low FPS |
| Graphics processing unit (GPU) | Parallel processor | Executes graphics and compute workloads | Shade model surfaces | CPU, rendering | Fixes slow network updates |

## [M03 · Spatial Operating Systems](modules/M03-operating-systems.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Operating system (OS) | Device resource manager | Controls processes, memory, drivers and permissions | Suspend lesson on focus change | Kernel, runtime | The game engine |
| Kernel | Privileged core of an OS | Mediates access to resources and schedules execution | Allocate CPU time | OS, driver | A cloud service |
| Driver | Software connecting OS and hardware | Exposes device controls to the system | Submit graphics work | Kernel, GPU | Guarantees app permission |
| Runtime | Software supporting execution | An XR runtime manages sessions, views and timing | Obtain the next display pose | OpenXR, compositor | Always a graphics engine |
| Compositor | Combines image layers | Prepares submitted views and system layers for display | Show OS menu over lesson | Runtime, frame | Owns lesson physics |
| Entitlement | Platform-granted capability | Authorizes privileged functionality for eligible software | Enterprise camera access | Permission, OS | User consent automatically grants it |
| Middleware | Software connecting other components | Adapts interfaces or implements reusable services | Normalize selection events | SDK, runtime | Can bypass OS limits |

## [M04 · Developer Infrastructure, APIs and SDKs](modules/M04-developer-infrastructure.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Application programming interface (API) | Contract for asking software to do work | Specifies operations, inputs, results and failures | Resolve an anchor | SDK, backend | Always involves HTTP |
| Software development kit (SDK) | Tools for using a platform | Libraries, examples and tools for integration | Add a tracking provider | API, runtime | Provides every required service |
| Backend | Behind-the-scenes application services | Runs trusted state or business operations | Decide who can edit | Authority, database | Mandatory for offline use |
| Authentication | Establish identity | Validate a credential or session | Instructor signs in | Authorization, token | Automatically permits editing |
| Authorization | Decide what is allowed | Evaluate action against identity, resource and policy | Reject student edit | Authentication, tenant | Checked only at login |
| Token | Proof presented with a request | Credential with scope, audience and lifetime | Short-lived lab session | Authentication, authorization | Safe to copy into a log |
| Tenant | An isolated customer context | Boundary for data, policy and operations | Two schools sharing one service | Authorization, identity | A room name ensures isolation |
| Observability | Understand behavior from recorded signals | Correlate traces, metrics and logs to infer state | Compare permission and load phases | Testing, latency | Collecting every sensor stream |

## [M05 · Engines, Rendering and Simulation](modules/M05-engines-rendering-simulation.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Mesh | Shape built from small pieces | Vertices and faces encode a surface | Pump casing triangles | Material, scene graph | Includes interaction rules |
| Material | Description of surface appearance | Shading parameters govern response to light | Painted metal | Texture, rendering | Always an image |
| Texture | Data sampled across a surface | Image or field mapped to geometry | Warning label | Mesh, material | Extra geometry |
| Scene graph | Hierarchy of objects | Parent transforms influence child placement | Inlet rotates with pump | Transform, mesh | A database of user rights |
| Rendering | Produce a view | Convert scene data into output images | Draw a view per eye | GPU, camera | Solves physical dynamics |
| Foveated rendering | Concentrate detail in selected regions | Vary shading effort across the view | Lower peripheral work | GPU, gaze | Always needs gaze access |
| Frames per second (FPS) | Image production rate | Frames produced per unit time | 90 frames in a second | Hz, latency | An average reveals every stutter |
| Hertz (Hz) | Cycles per second | Frequency such as display refresh | 90 Hz gives 11.1 ms intervals | FPS, frame | Equals total response time |
| Digital twin | A representation tied to a real counterpart | Model linked to observations or asset state for a purpose | Record actual pump configuration | Simulation, data | Any attractive 3D replica |
| Physics solver | Computes motion under rules | Approximates constraints, contacts and integration over steps | Simulate a lever | Collision, timestep | Visual realism validates the model |

## [M06 · Cloud, Edge and Distributed Computing](modules/M06-cloud-edge-distributed-computing.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Virtual machine (VM) | A rented or local virtual computer | Virtualized hardware supports a guest OS | Run a room server | Container, IaaS | Billed only while players interact |
| Container | A packaged application environment | Isolates processes using shared OS facilities | Deploy a session worker | VM, orchestration | Provides high availability alone |
| Orchestration | Coordinate running workloads | Schedule, monitor and replace service instances | Allocate a classroom server | Scaling, container | Creates capacity without cost |
| Content delivery network (CDN) | Distributed asset caches | Replicates cacheable content near users | Deliver model revision 4 | Edge, egress | Arbitrates concurrent edits |
| Edge computing | Compute closer to use | Place workloads near clients or network access points | Regional render host | Cloud, latency | Always faster overall |
| Round-trip time (RTT) | Time to send and hear back | Elapsed request and response interval | Ping the classroom host | Jitter, latency | Same as motion-to-display delay |
| Jitter | Irregular timing | Variation in delivery intervals or delay | Uneven pose arrivals | RTT, interpolation | Only low bandwidth causes it |
| Bandwidth | Transfer capacity | Bits per unit time available to a flow | Carry a video stream | Latency, egress | More bandwidth removes distance |
| 95th percentile (p95) | A slow-end measurement | Value at or below which 95% of samples fall | Slow session startup | Latency, distribution | The worst case |
| Egress | Outbound data | Transfer leaving a service or billing boundary | Stream images to students | Bandwidth, CDN | All bytes cost the same |
| Recovery point objective (RPO) | Acceptable loss window | Target maximum age of restored state | Last minute of edits at risk | Backup, RTO | Time to restart |
| Recovery time objective (RTO) | Target time to restore service | Bound on acceptable interruption for a function | Room available within ten minutes | RPO, failover | Guarantees no data loss |

## [M07 · Spatial Databases, Networking and Persistence](modules/M07-databases-networking-persistence.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Coordinate frame | Origin and measuring axes | Reference with orientation, units and conventions | Bench-local metres | Pose, transform | Matching numbers imply same place |
| Transform | Convert between frames | Ordered mapping of points or poses | Bench coordinates to headset | Scene graph, pose | Order never matters |
| Spatial anchor | Tracked placement reference | Provider-managed relation to environmental evidence | Note relative to inlet | Relocalization, pose | A lifetime guarantee |
| Relocalization | Find a known place again | Estimate a current frame relative to prior references | Return to class tomorrow | Anchor, SLAM | Identical to reading a row |
| Visual positioning system (VPS) | Match a view to a location | Estimate pose against mapped visual features | Identify a known venue | Localization, mapping | Works equally everywhere |
| Spatial index | Shortcut for nearby searches | Narrows candidates before exact geometry checks | Find notes within a metre | Database, frame | Corrects drift |
| Authority | Decides accepted changes | Trusted owner of a state transition | Teacher controls the session | Replication, authorization | The fastest client wins |
| Replication | Keep working copies | Propagate accepted state to other participants | Students receive revision 18 | Consistency, authority | All replicas update instantly |
| Idempotence | Safe repeat effect | Reapplying the same operation preserves its resulting state | Retry an acknowledged save | Recovery, revision | Guarantees delivery |
| Interest management | Send relevant updates | Filter recipients by relevance or location | Only nearby tools update | Replication, bandwidth | Replaces authorization |
| Conflict-free replicated data type (CRDT) | Data with defined merge rules | Converges under its specified delivery and merge assumptions | Merge independent additions | Consistency, authority | Resolves exclusive ownership automatically |

## [M08 · Standards and Interoperability](modules/M08-standards-interoperability.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| OpenXR | Native XR interface standard | Common session, input and view operations | Bind select on supported devices | Runtime, extension | One binary runs everywhere |
| WebXR | Browser XR interface | Browser-mediated sessions and reference spaces | Open a web viewer | OpenXR, runtime | All browsers expose every feature |
| Universal Scene Description (USD) | Scene composition system | OpenUSD combines layers and references | Assemble a design review | glTF, scene graph | Transfers every behavior |
| GL Transmission Format (glTF) | 3D asset delivery format | Packages scene, geometry and supported materials | Export a portable model | USD, mesh | Transfers user permissions |
| Vulkan | Graphics interface | Explicit device and command control for graphics | Submit GPU work | WebGPU, OpenXR | Manages a multiuser room |
| WebGPU | Graphics and compute interface | Exposes GPU resources through a controlled API | Render in a compatible browser | WebXR, Vulkan | Replaces tracking |

## [M09 · Developer Pain Points](modules/M09-developer-pain-points.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Regression | Former behavior worsens | Comparable conditions show change against baseline | Controller works before an update | Test, configuration | Every bug is a regression |
| Incident | A bounded failure event | Related reports may share one cause and recovery window | June ARCore event | Recurrence, evidence | Every comment is an independent event |
| Telemetry | Signals about use or operation | Recorded measurements may expose behavior | Phase duration without raw motion | Privacy, observability | Removing names ensures anonymity |

## [M10 · Competitors and Existing Technologies](modules/M10-competitors.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Vendor dependency | Reliance on a supplier | Switching requires substitute access, data and integration | Rebind provider references | Portability, lifecycle | Open standards eliminate all dependence |

## [M11 · Markets and Business Models](modules/M11-markets-business-models.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Concurrent users (CCU) | Users present together | Count at a time, aggregated per billing convention | One class of 100 | Peak, average | Same as monthly accounts |
| Infrastructure as a service (IaaS) | Rent computing resources | Provider supplies compute, storage or networking | Hire a VM | PaaS, VM | Provider operates lesson logic |
| Platform as a service (PaaS) | Use a managed building block | Provider runs an application platform or service | Managed app backend | IaaS, API | No integration cost |
| Software as a service (SaaS) | Use a hosted application | Supplier operates end-user software | Fleet dashboard | PaaS, subscription | Always billed per user |
| Total addressable market (TAM) | Entire eligible opportunity | Qualified buying units times plausible annual spending | All qualifying labs | SAM, SOM | Total headset shipments |
| Serviceable available market (SAM) | Reachable portion | Filter by region, fit and supported requirements | Supported institutions | TAM, SOM | Already won business |
| Serviceable obtainable market (SOM) | Plausibly won portion | Bound by capacity, conversion and retention | Accounts a team could serve | SAM, retention | Guaranteed revenue |
| Contribution | Money left after incremental delivery | Revenue less assigned variable costs | Fee less compute and support | Margin, break-even | Net profit |

## [M12 · Technological Innovation and Differentiation](modules/M12-technological-differentiation.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Infrastructure primitive | Reusable basic operation | Stable contract consumed by multiple applications | Check an edit revision | API, dependency | Necessarily novel |
| Defensibility | Ability to sustain an advantage | Replication cost or hard-to-reproduce capability | Rights-cleared test corpus | Prior art, switching cost | A feature list is sufficient |

## [M13 · Engineering Feasibility and Resources](modules/M13-engineering-feasibility.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Proof of concept (PoC) | Demonstrate one possibility | Narrow evidence for a technical claim | One successful lab return | Prototype, MVP | Production readiness |
| Minimum viable product (MVP) | Smallest useful offer to learn from | Bounded usable product testing a customer assumption | One supported review task | PoC, validation | Excuses unsafe handling |

## [M14 · Future of Spatial Computing](modules/M14-future-spatial-computing.md)

| Term | In plain language | Technical meaning | Example | Related ideas | Misconception |
| --- | --- | --- | --- | --- | --- |
| Spatial AI | Inference about relationships in space | Models estimate geometry, meaning or action from context | Suggest which inlet is meant | Tracking, uncertainty | Confidence establishes truth |
| Volumetric communication | Share three-dimensional presence | Capture and reconstruct a subject for changing viewpoints | Remote lab instructor | Rendering, bandwidth | Ordinary flat video |
