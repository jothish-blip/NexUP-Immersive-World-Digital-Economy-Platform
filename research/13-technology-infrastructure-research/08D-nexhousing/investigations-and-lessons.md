# NexHousing · from a digital room to a physical reference

Read M01 and M02 first. Use M05 for rendering, M07 for state and M08 for interoperability. Each question has an answer in the separate key. The running example is a hypothetical reading room. Nothing here establishes a working NexHousing system.

## 08D.01 · Augmented reality environments

Augmented reality (AR) draws digital information over a view of the surroundings. Imagine tracing a bookcase through transparent film while moving your head. The drawing must change with your viewpoint. A camera and motion sensors help estimate the device’s **pose**, its position and orientation. A renderer projects objects into that view. Estimated depth helps hide a label behind a nearer book, a process called occlusion. Lighting estimates can make objects look less artificial.

NexHousing could let someone tap a virtual reading list over a shelf. ARCore describes [tracking](https://developers.google.com/ar/develop/fundamentals) and [depth](https://developers.google.com/ar/develop/depth) (A28, A12). An estimated surface may move as tracking improves. If alignment or visibility is uncertain, suspend placement and offer an ordinary list. Compare task completion with a screen-only view before accepting sensor costs.

**Remember** that appearance and alignment are separate. **Check** — Why could a convincing shadow accompany a misplaced list?

## 08D.02 · Spatial mapping

Think of a floor plan drawn from many survey marks. A point cloud gathers measured locations. A mesh connects samples into faces, while a plane summarizes a flat region. A map may retain features for matching the surroundings later. A coordinate frame specifies origin, axis directions and units. Localization estimates where the device sits within that frame.

[Apple RoomPlan](https://developer.apple.com/documentation/roomplan) uses camera and LiDAR depth sensing to produce editable room descriptions and USD scene assets (ND01). NexHousing might store a wall’s dimensions and a layout revision instead of retaining an entire scan. Less detail reduces exposure but may remove features needed for later localization. Keep a private map separately if justified. A rescan should create a candidate revision. Compare geometry against independent measurements before relying on dimensions. X03 provides no such measurements.

**Remember** that locating the camera differs from drawing a map. **Check** — Why could a clean exported model fail to support a return visit?

## 08D.03 · Physical environment recognition

Computer vision interprets images and other sensor observations. A surface detector proposes a plane, a classifier suggests a category and an identity match asks which specific shelf this is. Two identical bookcases illustrate the difference between a label and a serial number. A confidence score is a model output whose practical reliability needs evidence.

[ARKit mesh classification](https://developer.apple.com/documentation/arkit/armeshgeometry/classification) can be unknown (RE15). [ARCore Scene Semantics](https://developers.google.com/ar/develop/scene-semantics) targets outdoor scenes (RE14). Neither establishes general indoor identity. NexHousing could suggest a shelf and ask the user to confirm. Dim lighting, blocked views or a moved shelf can invalidate a previous match. Prefer manual placement if candidate selection takes longer or misidentifies similar shelves.

**Remember** to retain an unknown state. **Check** — What could remain ambiguous after correct shelf classification?

## 08D.04 · Digital twins

A photograph records one moment. An instrument panel changes as new readings arrive. For this proposal an operational twin links identified rooms or devices to updated observations. A static 3D model can still support layout planning. [Azure Digital Twins](https://learn.microsoft.com/en-us/azure/digital-twins/concepts-twins-graph) connects model instances through relationships and distinguishes processing time from optional source time (ND02).

A building might contain a reading room with a light sensor. Keep sensor identity, observation time, receipt time, units and the responsible source together. A simulation of daylight is a prediction in a separate field. NexHousing could show when a reading was observed. Delayed data can make an apparently current panel misleading. Choose a simple stored scene unless a recurring decision requires live information and a responsible maintainer.

**Remember** that receiving data does not refresh its observation time. **Check** — Which field should an old reading update when replayed?

## 08D.05 · Physical-digital interaction

A museum audio guide responds to a visitor choosing an exhibit. A spatial application can similarly translate a tap or gesture into a request. An engine projects the selection into the scene, identifies a target and passes the event to a rule. [Unity’s interaction components](https://docs.unity3d.com/Packages/com.unity.xr.interaction.toolkit@3.0/manual/index.html) illustrate a native alternative (MP01).

    Proposed tap → current reference and target → permission check → open digital note
                         lost or changed → cancel and offer list

NexHousing could show an authorized shelf note through NexEngine. Include object ID, frame revision and action. If the shelf moves between preview and confirmation, abandon the request. A digital selection conveys no mandate to operate physical equipment. Use a conventional picker when spatial mistakes would expose the wrong note. X11 and X12 cover separate synthetic checks only.

**Remember** to recheck the selected target. **Check** — Why might a valid tap need cancellation?

## 08D.06 · Personal spatial environments

A digital workspace is a saved arrangement of content and preferences, much like a desk laid out for the next morning. A host scene graph records which objects sit inside others. A local database such as SQLite can hold the layout revision, durable identifiers and preferences. The application must still interpret those records across upgrades (X05).

NexHousing could restore private notes to a virtual desk on a laptop. An organization could instead supply shared shelves and restrict editing while leaving personal arrangement preferences separate. Reconstruct only authorized content. Preserve a recoverable earlier layout if migration fails, then recheck current grants. No scan, physical address or NexWorld membership is necessary. Conventional workspaces remain preferable if spatial arrangement adds effort without improving return tasks (S10).

**Remember** that personal continuity can be entirely digital. **Check** — What could survive removal of a shared document?

## 08D.07 · Digital possessions and entitlements

A library catalogue identifies a book. A lending record says who can borrow it and for how long. A digital possession could have a stable identifier, a content version and a place on a shelf. An entitlement describes permitted use under provider rules. A technical grant allows a particular action.

NexHousing could store grants in an ordinary transactional database. A transfer would check policy, recipient eligibility and the expected revision, close the old grant and issue the new grant together or do neither. Reject or review conflicting transfers. Export might include layout coordinates and a reference while excluding restricted content. Expiry or revocation cannot recall every independent copy. X12 only evaluated synthetic decisions. No token system is assumed. Contract interpretation, title and disputes remain outside the technical record (S10).

**Remember** that file possession and permission can diverge. **Check** — Can a room export include every borrowed asset?

## 08D.08 · Environmental intelligence

Context means information relevant to the current task. A familiar example is a reading lamp with a remembered setting. A digital equivalent might offer larger text when a user opens a long document. A simple preference and NexEngine rule could do this without cameras. Optional NexNodes computation might later rank suggested arrangements if a rule performs poorly.

Before using observations, declare the purpose, collect only permitted signals, assess age and ask before disruptive changes. Never infer consent from room membership. A stale occupancy estimate might expose a private recommendation. Suppress it when uncertain. [Google’s shared AR data guide](https://developers.google.com/ar/data-privacy) illustrates that visual processing may involve external systems (RE12). X07’s local comparisons do not establish benefit for this task. Prefer explicit presets unless assistance improves outcomes enough to justify additional exposure and delay.

**Remember** to offer undo and a sensing-free route. **Check** — What context does a saved font preference require?

## 08D.09 · Spatial anchors

An anchor is a tracked reference used to position nearby content. Imagine attaching a bookmark to a shelf and describing a note as a short distance to its right. A coordinate transformation converts that offset between frames, including rotation. Record units and direction. A local anchor helps within a tracked session. Returning or sharing needs a way to recover a compatible frame.

| Existing approach | How another view could align | Dependency and limitation |
|---|---|---|
| [ARKit world map](https://developer.apple.com/documentation/arkit/saving-and-loading-world-data) (RA09) | Restore saved mapping information and attempt localization | Sensitive map storage and sufficient matching features |
| [ARKit collaboration](https://developer.apple.com/documentation/ARKit/creating-a-collaborative-session) (B28) | Exchange collaboration information across peers | Visual overlap and suitable session configuration |
| [ARCore Cloud Anchors](https://developers.google.com/ar/develop/cloud-anchors) (C44, rechecked 14 December 2026) | Host a reference, distribute its ID and resolve it in the environment | Network and provider processing on compatible devices |

NexHousing should keep the note independently recoverable. If localization fails, show it unplaced or ask for a new binding. X03 remains blocked. X11 cannot rank these approaches. Reject a shared provider if data rights or recovery requirements cannot be met.

**Remember** that an anchor ID alone establishes neither location nor access. **Check** — What happens if a provider disappears?

## 08D.10 · Access and ownership rights

Showing an identity card and holding a valid room pass are different checks. Authentication establishes who is asking. Authorization evaluates the current organization, room, object, requested operation and time. [NIST account recovery guidance](https://pages.nist.gov/800-63-4/sp800-63b.html) addresses regaining account access (ND04). NexHousing would separately determine current room privileges.

Imagine a former visiting researcher recovering a lost login after an invitation expires. Recheck membership before returning thumbnails, notes or anchors. Keep private content out of shared searches. Transfers require an authorized issuer. Revoke sessions and invalidate cached views where possible. If authorization cannot be refreshed, withhold restricted content and direct disputes to review. X12 improved from 5/10 to 10/10 corrected local checks. Simultaneous policy writes, offline copies and real identity proof remain open.

**Remember** that recovery must respect later revocations. **Check** — Can a backup restore an expired invitation?

## 08D.11 · Smart environment integration

Reading a thermostat and changing its setting carry different responsibilities. A sensor reports a value. A building gateway may translate protocols and restrict permitted readers. [Matter’s interaction model](https://developers.home.google.com/matter/primer/interaction-model) distinguishes reading, writing and invoking actions (ND03).

A future NexHousing display might receive an approved light reading through a read-only connection. It would need source identity, room association, timestamp, unit, permission and a visible unavailable state. A stale feed must never trigger a compensating device command. Keep ordinary controls and building operations independent. Exclude equipment control, safety-critical guidance and autonomous action. Even a read could reveal occupancy patterns. Prefer the existing building dashboard if the spatial view adds no independent value. Device access and site authority are unresolved.

**Remember** that a communications path conveys no automatic right to act. **Check** — How should the display respond to a broken feed?

## 08D.12 · Physical-digital continuity

A saved route may still be mathematically correct after a road closes. A saved placement can likewise survive after its shelf moves. Separate the durable note, the replaceable physical reference and the most recent observation.

    Proposed return → current grant → frame and number checks → fresh physical match
                       denied → hide    invalid → unbind        mismatch → ask again

V04 corrected acceptance of invalid confidence by requiring a finite typed value in range. V05 corrected invalid offsets and results with shape, reference and finite-number checks. X11 rose from 7/35 to 35/35 synthetic checks. A believable old coordinate still satisfies arithmetic. On device replacement or map revision, discard unverified assumptions about scale and orientation. Require a new match and allow manual replacement or a digital fallback. X03 remains blocked without independent physical truth. No distance tolerance or confidence threshold has been validated.

**Remember** that current reality requires independent evidence. **Check** — What can pass every numerical test yet place a note incorrectly?

[Separate answers](../founder-notes/answers.md) · [Evidence guide](../final-reports/research-coverage.md) · [Blueprint](nexhousing-blueprint.md)
