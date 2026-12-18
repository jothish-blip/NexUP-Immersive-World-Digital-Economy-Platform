# Architecture atlas · twenty proposed views

Each indented flow is a diagram. **Existing** marks an external dependency or ordinary mechanism. **Proposed** marks unimplemented NexUP responsibilities. Arrows indicate information or decision flow. A branch describes a choice, not mandatory adoption.

## 01 · Ecosystem context

    Existing devices → existing OS and host → external apps ─┐
    Proposed NexWorld ──┬─ proposed NexHousing              ├→ optional interfaces
                        └───────────────────────────────────┘          ↓
                                          proposed NexEngine or NexNodes

The two experiences share an option to consume capabilities. Neither owns the other’s membership.

## 02 · Foundation and components

    Existing author tools → glTF or USD → host scene → graphics API → GPU
    Existing input → OS → XR runtime → host event → proposed NexEngine mapping
    Existing identity + store + network → proposed NexNodes authority
    Proposed experience or third-party application ← host view + permitted state

A file format, input runtime and drawing API solve different parts of the problem.

## 03 · NexNodes

    Existing identity → proposed policy check → writer → SQL state and receipt
                                         └→ filtered return ← restore verifier
    Existing compute queue → proposed placement → expiring result → recheck

No queue worker receives automatic write rights.

## 04 · NexEngine

    Existing editor → proposed observation → local report
    Existing host event → proposed mapping → bounded rule → host preview
                                                     └→ optional owner decision

A report has no runtime side effect.

## 05 · NexWorld

    Existing renderer ← proposed room view ← approved release + current grants
    Existing input → proposed interaction → room owner → participant updates
    Report or block → proposed local protection and staffed review

Presence can expire independently of saved work.

## 06 · NexHousing

    Existing local store → proposed permitted arrangement → digital list
    Existing native resolver → fresh evidence? → optional placement
                                      └─ uncertain → keep unbound

A fallback preserves work without claiming physical accuracy.

## 07 · Engine and Nodes

    Existing host → proposed NexEngine intent → proposed NexNodes decision
           ↑                                            ↓
           └──── accepted view or conflict ← existing database receipt

The application can replace either side with its own equivalent.

## 08 · External integration

    Existing build → proposed local check → private report → existing review
    Existing app → optional proposed library → app store or delegated service
    Export → verify with ordinary tools → remove integration

A service is unnecessary for the first route.

## 09 · Application data

    Existing asset → proposed manifest → stable instance → scoped operation
    Existing identity → current grant → transaction → filtered view → expiry

A policy determines disclosure separately from asset selection.

## 10 · Creation

    Existing Blender → export preset → validator → proposed intent comparison
    Approved version → proposed release catalogue → native host preview
    Unsupported observation → hold and return to author

Only a content owner can resolve a deliberate transformation.

## 11 · Execution

    Existing runtime → input → proposed intent → validate rule and cursor
         ↑                                              ↓
         └── draw accepted state ← owner receipt ← allowed effect

A local preview may precede acknowledgement but must remain distinguishable.

## 12 · Persistence

    Existing database → proposed checkpoint + tail + accepted head
         ↓
    Validate version, digest, sequence and current grant → publish or hold

Independent history protection is required against wholesale replacement.

## 13 · Synchronization

    Existing network → two proposed edits at revision 7 → one owner
    Accepted 8 → filtered event → current clients
    Stale base → conflict → fetch 8 → intentional resubmission

Contradictory revision 8 records require adjudication before a newer revision.

## 14 · AI placement

    Existing script adequate? → yes → stay local
         └─ no → proposed context filter → device, edge or cloud model
                  → expiry and grant check → human approval or discard

A model result is advisory.

## 15 · Reference continuity

    Existing sensor → proposed site, permission, map and freshness checks
    Trusted evidence → preview → confirm
    Missing or moved → unbind → reacquire through native resolver

A finite transform alone cannot verify a site.

## 16 · Permissions

    Existing identity → proposed tenant membership → resource and action
    Current policy → permit limited view or deny → minimal audit
    Revocation → end subscriptions → invalidate projections

An object identifier is not a credential.

## 17 · Trust boundaries

    Untrusted content | existing sandbox | proposed typed observation
    External caller   | existing secure transport | proposed policy and limits
    Private records   | proposed output filter | intended audience only

Read each vertical bar as a crossing requiring its own checks.

## 18 · Recovery

    Existing protected backup → proposed isolated restore → compare trusted head
    Reapply deletions and grants → reconcile receipts → controlled reopening
    Missing proof → stay closed or expose only verified safe material

An intact database does not imply a complete application restore.

## 19 · Placement alternatives

    Existing device → proposed local interaction and private state
    Existing edge → optional proposed cache of approved public assets
    Existing cloud → optional proposed shared authority and durable recovery

Moving execution does not automatically move decision rights.

## 20 · Expansion

    Existing native controls → proposed narrow capability → independent reuse?
       ├─ no → retain native approach
       └─ yes → supported toolkit → separate shared need? → service review
    First-party value and physical evidence → separate product decisions

This is a conditional decision diagram. The program has one master roadmap.
