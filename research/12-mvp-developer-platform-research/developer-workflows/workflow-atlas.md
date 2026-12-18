# Representative workflows and proposed changes

Each left-hand path is a representative ordinary workflow. Every right-hand path is a design idea. Nothing here depicts shipped NexUP software.

### Web content delivery · MA

    Today       Blender → glTF → format check → paired scripts → manual acceptance
    Proposed    Blender → glTF → same controls + one shared requirement
                               → source and two target results → human sign-off

Three.js is a library, Babylon.js an engine and WebXR a browser device interface. The same file can be inspected in a headless process without exercising a browser or headset. Reconfirm a failure in the actual supported application before assigning a cause. Compare against scripts already reading a common file.

### Native interaction · MC

    Today       Designer → Unity interaction components or Unreal event logic
                         → host-specific action → device test
    Proposed    Designer → one declared transition → native adapter per host
                         → same device tests and local fallback

The designer retains input mapping, accessibility and action consequences. OpenXR helps hosts reach runtimes. Different action profiles or unavailable extensions still need direct testing. The measured two-host example was in JavaScript, not Unity or Unreal.

### Godot scene and recovery · MB

    Today       Import scene → assign stable IDs → native save → migrate → reopen
    Proposed    Import scene → application store → check revision and parent IDs
                            → rebind valid objects or withhold uncertain restore

The developer owns the migration policy, renderer setup and release. Compare with an ordinary migration fixture on the same schema. A database cannot infer that a renamed node is the same logical object.

### Optional hosted path · later research

    Today       Application → provider login and transactions → authorized client view
    Proposed    Application → selected revision contract → existing backend
                            → explicit receipt, conflict or permitted export

Managed storage is a strong substitute. A later contract must improve reconciliation at equal durability and trust. The app owns access requests and recovery decisions.

### Proposed interface sketches · no functioning commands

    LOCAL CHECK                  CASE 014             [Read only]
    Requirement                  handle.step     number 4
    Source                       observed       number 4
    Reader A                     matches
    Reader B                     field unavailable
    Decision                     HOLD · inspect mapping in B
    Options                      Review settings   Export summary   Remove files

    EXIT REVIEW
    Original asset               unchanged
    Dependency                   remove from working copy
    Summary                      keep only approved identifiers
    Next action                  rerun original pipeline without integration

The example value is fictional. A real diagnostic should minimize printed data. Show a safe reason rather than announcing a defect when inspection itself failed. [Evidence boundaries](../architecture/technology-evidence.md).
