# Foundational concepts

Historical reference extracts. Codes identify original sections in the [migration register](../00-program-foundation/repository-migration-register.csv). [Source records](../evidence/README.md) preserve attribution. Examples are illustrative. Recheck technical and market conditions before use.

## R01 history current state

Spatial computing uses position, orientation or relationships in three dimensions to inform interaction. VR substitutes a simulated setting. AR adds information to an observed setting. MR often implies understanding or interacting with the surroundings. XR groups these approaches. For business analysis, separate audio assistants, head-up information, room-registered graphics and immersive simulation. Only some need shared world state.

## R02 hardware ecosystem

Think of a headset as a moving camera, a computer estimating where that camera is, and a display drawing from the estimated viewpoint. Six degrees of freedom means three translations and three rotations. A pose is that combined estimate at a particular time in a particular frame. A measurement without frame and time has limited use to another device.

## R03 operating systems architecture

A desktop window occupies pixels. A spatial window can also have a pose, meaning a position and orientation relative to another coordinate frame. A volume contains 3D content. A scene graph relates objects through parent and child transforms, so moving the parent can move the group. An anchor is a tracked reference for placement, distinct from the object a user owns [B06, B07, B23].

## R04 developer infrastructure

An API defines a callable contract. An SDK supplies tools and libraries to use one or more contracts. A runtime manages the active experience. A backend keeps records or coordinates participants beyond one process. Consider a teacher moving a model. The controller supplies intent, the room decides who can move it and a database decides what tomorrow’s class sees.

## R05 engines rendering simulation

An engine repeatedly decides what changed, what should move and what each eye should see. A scene graph stores objects relative to parents. If a valve is attached to a pipe, it moves with the pipe. A runtime coordinates the headset's timing and views. A renderer turns the scene into pixels. A simulation predicts behavior. A visually correct valve can still turn the wrong way on a second device if axes differ [C06, C50].

## R06 cloud edge distributed computing

A cloud region is a pool of remote resources. Edge placement moves work toward a user or network boundary. A cache can answer a repeated download. A live room needs an owner that decides which changes are accepted. Streaming pixels adds a third problem, generating and delivering a new image for the viewer's changing perspective [C40, C15, C08].

## R07 databases networking persistence

Think of a saved note, its revision history and a landmark. The note may survive in storage after the desk moves. Two users can retrieve identical content and still disagree about the desk's location. A virtual room can use a shared authored origin. A physical room requires a fresh relationship between each device's tracking coordinates and the landmark [C27, C44].

## R08 standards interoperability

A standard is an agreement on a boundary. A file can travel while its scripts, accounts or physical location stay behind. A runtime translates application requests into device behavior. An extension supplies an additional capability that the target must expose.

## R09 developer pain points

An editor preview approximates the headset. A regression means behavior worsened relative to a known baseline. A failed lookup can reflect permissions, an expired record or a room that no longer matches. The symptom alone cannot distinguish them.

## R10 competitor ecosystem

A control point is a layer whose owner can withhold access or change behavior. A substitute solves the buyer’s job, even if it uses a different technology.

## R11 market business models

TAM is annual spend if every relevant buyer paid. SAM filters this to supported sites, languages, compliance and distribution. SOM limits it further to the number realistically sold and retained. Contribution is the money remaining after delivery costs.

## R13 technical feasibility resources

A prototype answers a question. A service takes responsibility for availability, upgrades, recovery, abuse handling and deletion even when the original engineer is absent.

## R14 long term industry evolution

A spatial agent combines evidence about a physical setting with a user's intent. A digital twin links a representation to a particular real asset through updates. A robot can consume a related model but requires independent validation of its control assumptions. A shared object identifier can outlive any one interface to that object.
