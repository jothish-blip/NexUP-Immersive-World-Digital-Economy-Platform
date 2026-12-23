# 04 · Access Control, Property Lifecycle, and Cross-System Architecture

**Phase 09 · 23 December 2026 · 10-Stage Property Lifecycle, 11-Role Permissions Matrix & Cross-System Integration (`INT03, INT04, INT08, INT10, XSYS02`).** Details the complete state machine from property discovery to archival/export, defines exact RBAC/ABAC capability bounds across **11 stakeholder classes (`AC01–AC11`)**, ensures privacy-preserving visitor management and atomic employee/student offboarding (`O56`, `O108`, `O119`), and records Phase 10 (`NexNodes`) backend & Phase 13 (`Payment`) handoffs without trespassing into their scope.

[11-Role Rights Matrix CSV](data/access_control_matrix.csv) · [Cross-System & Validation CSV](data/cross_system_and_validation.csv) · [Phase 07 Interfaces](../07-nexworld/data/cross_system_interfaces.csv)

---

## 1. Ten-Stage Property Lifecycle State Machine (`NH-LC01..NH-LC10`)

Under Phase 01 (`R08`, `J04–J07, J32`), every space follows a deterministic, non-destructive lifecycle ensuring neither lease expiration nor creator deprecation unexpectedly destroys user property:

```mermaid
stateDiagram-v2
  [*] --> Discovery: Browse Directory / Direct URL / Template Catalog
  Discovery --> Acquisition_Allocation: Sign Tenancy Terms & Verify KYB/Identity (TN01-TN14)
  Acquisition_Allocation --> Creation_Assembly: Instantiate L1 Creator Shell inside L2 Bounds
  Creation_Assembly --> Customization: Place L3 Slots, Furnishings (L4) & Set ACLs (<30m target)
  Customization --> Active_Occupancy: Public/Private Open · Wake On Visitor Demand
  Active_Occupancy --> Hibernated_Dormant: Zero Visitors -> Flush Dirty Delta ($0 idle compute)
  Hibernated_Dormant --> Active_Occupancy: First Authorized Visitor Wakes State (provisional O02 target)
  Active_Occupancy --> Modification_Upgrade: Staff Tweak / Non-Breaking L1 Template Opt-In
  Modification_Upgrade --> Active_Occupancy: Version Check Pass / 1-Click Rollback Ready
  Active_Occupancy --> Renewal_or_Transfer: Billing Auto-Notice / Controlled KYC Novation (J32)
  Renewal_or_Transfer --> Active_Occupancy: Dues Cleared -> New Occupant Tokens Reissued
  Active_Occupancy --> Grace_Archive: Term Expiry / Unpaid Rent / Operator Sunset
  Hibernated_Dormant --> Grace_Archive: Extended Inactivity / Tenant Cancel Notice
  Grace_Archive --> Self_Service_Export: Seal Door · Retain L4 Export Window (30-90d min)
  Self_Service_Export --> Archival_or_Deletion: User Export Verified / Minimum Tax Hold Separable
  Archival_or_Deletion --> [*]
```

---

## 2. Eleven-Role Permissions & Governance Summary (`access_control_matrix.csv`)

1. **Strict Separation of Commercial Tenant Data from Operator Control (`AC01`, `AC02`):** A mall operator (`AC01`) controls common corridors and booth allocations, yet holds **zero access to tenant POS logs, private back-office rooms, or tenant `Layer 4` stock (`O59`)**. Even if an operator violates platform policy (`DSP10`), innocent sub-tenants keep clean access to their stores and export files during migration.
2. **Synchronous Offboarding & Time-Boxed Contractors (`AC04`, `AC05`, `AC08`, `INT10`):** When an employer revokes an employee badge (`O119`) or a university term ends (`AC08/09`), NexNodes emits an atomic revocation invalidating spatial entrance, edit scopes, and active WebRTC voice streams (`O108`, with latency treated as a **provisional target** pending `EXP_H08` benchmark validation). Temporary interior/event contractors (`AC05`) operate under expiring project staging tokens preventing stale backdoor edits (`O87`).
3. **Creator Boundary Enforcement (`AC10`):** Selling a virtual architectural template grants **zero uninvited entry into a buyer's live private home or store**.
4. **Privacy-Preserving Guest Presence & Minor Safeguards (`AC06`, `AC08`, `O55`, `O56`, `O118`):** Non-forwardable invite links block uninvited link-sharing (`J03`, `O55`); guests exit cleanly unseen (`O26`, `O29`); hosts see live presence inside their room without global user tracking logs (`O06`); and student classrooms enforce default non-recording locks unless explicit institutional consent passes (`O118`).
5. **Two-Person Audit on Emergency Moderation (`AC11`):** Moderators (`AC11`) have zero ambient spying rights into private apartments; emergency DMCA/safety inspections trigger dual-party tamper-proof audit logs and preserve user appeals (`O25`, `O113`).

---

## 3. Cross-System Integration Blueprint (`NXH-IF01..NXH-IF06` · Phases `07/08` Extended)

Extending Phase 07 `INT03/04/08/10` and Phase 08 `XSYS02` cleanly while keeping distributed persistence engineering in **Phase 10 (`NexNodes`)** and merchant payment rails/taxes in **Phase 13**:

| Extended Interface | Systems Coupled | Exchanged Contracts & State | Failure Containment & Deferred Boundary |
|---|---|---|---|
| **`NXH-IF01` (`INT03`)** | `NexWorld ↔ NexHousing ↔ NexNodes` | `check_entry(room_id, actor_token, invite_id)` verifying lease active, occupancy cap, & private guest ACL (`O56`, provisional `O108` timing target) | Fail-closed on ambiguous permissions (`J31` clear summary card); zero tracking across non-room exits |
| **`NXH-IF02` (`INT04`)** | `NexHousing ↔ NexWorld ↔ NexNodes` | Dormant snapshot hydration on arrival, provisional `0`-visitor idle flush (`HS01`), & event crowd overflow shard triggers (`J24`) | Unrecovered write halts conflicting lease mutation cleanly (`J35`); actual wake latency & idle savings remain unvalidated until `Phase 10/15` (`EXP_H10`) |
| **`NXH-IF03` (`INT08/XSYS02`)** | `NexHousing ↔ NexEngine` | Binds immutable `release_id`, declared Layer 1 template attach-points, & voluntary creator deprecation freeze (`INT08`) | Voluntary removal protects paid active tenant snapshot where contracted; DMCA takedowns swap offending item ONLY (`DSP06`) |
| **`NXH-IF04` (`INT10`)** | `NexHousing ↔ NexNodes ↔ External PA` | Metered `active_space_minutes`, atomic enterprise staff badge offboarding (`O119`), & PA invoice hooks | Settlement escrow rules, chargeback liability & India `§194-O` tax workflows strictly deferred to Phase 13 (`PA integration`) |
| **`NXH-IF05` (`J07`)** | `NexHousing Internal Isolation` | Coordinate/namespace bounding boxes for mall units + cascaded sublease ceiling validation (`sub_end <= master_end`) | Rejects overlapping booth footprints (`O59`); isolates operator suspension cleanly from tenant shops (`DSP10`) |
| **`NXH-IF06` (`O05/J32/33`)** | `NexHousing ↔ NexEngine ↔ NexNodes` | Cryptographic open archival export package (`glTF/USD + JSON + CSV`) decoupled from active rental billing (`HS12`) | Respects minimum statutory tax/dispute legal holds (`O86`) without withholding user assets arbitrarily (`Bragg`, `NH09`) |
