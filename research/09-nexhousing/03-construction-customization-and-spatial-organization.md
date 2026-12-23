# 03 · Property Construction, Five-Layer Customization, and Persistent Spatial Organization

**Phase 09 · 23 December 2026 · Technical Decomposition of Property State, Authoring & Expandable Geography.** Establishes the mandatory **five-layer separation model** enabling NexHousing and NexEngine (`INT08 / XSYS02`) to upgrade shells, customize rooms, enforce lease expiry, and roll back faults without erasing tenant work, and evaluates **Continuous vs Instanced vs Hybrid World Spatial Organization (`O22`, `VC22`)**. **Leaves engine selection, network protocol internals, and graphics targets open for Phases 10–12 and 15.**

[Cross-System Interface Contracts](data/cross_system_and_validation.csv) · [Phase 08 Report 04 Asset Pipeline](../08-nexengine/04-asset-pipeline-interoperability-and-ai-creation.md) · [Phase 07 World Architecture](../07-nexworld/01-nexworld-foundational-vision-and-functional-architecture.md)

---

## 1. Mandatory Five-Layer Property State Separation (`NXH-IF03`)

Historical virtual worlds routinely couple building templates, tenant furniture, private business databases, and runtime state inside a single opaque scene blob (`Second Life` prims, `Horizon Workrooms`, `Sandbox .vxm`). Consequently, upgrading a mall shell breaks customized storefronts (`DSP13`), ending a subscription erases user furnishings (`DSP09`), and operator bans destroy innocent merchant catalogs (`DSP10`). NexHousing breaks that coupling via five strict structural layers:

```mermaid
flowchart TB
  L1["Layer 1: Creator Master Template (NexEngine · Immutable release_id)<br/>Architectural geometry, valid attach_slots, collider bounds, L1 copyright stays Creator-owned"]
  L2["Layer 2: Property Operator Configuration (NexHousing · Master Lease Shell)<br/>Mall zoning map, unit footprints, signage frames, public commons rules & capacity caps"]
  L3["Layer 3: Tenant Customization & Layout Delta (NexHousing · Tenant Slot JSON)<br/>Interior colors, display stands positioned in L1 slots, custom room ACLs & staff roster"]
  L4["Layer 4: User Content & Tenant Business Records (Independent Object Store)<br/>Own .glb/.usd SKUs, user furniture lockers, SKU feeds, order logs & LMS grades (100% Exportable)"]
  L5["Layer 5: Ephemeral Runtime & Hibernated Checkpoint (NexWorld / NexNodes)<br/>Live avatars, temporary carts, cached lighting & dirty-object deltas flushed cleanly on sleep"]
  L1 -->|"Non-breaking versioned diff opt-in (DSP13)"| L2
  L2 -->|"Hard spatial containment blocks overlap (J07)"| L3
  L3 -->|"References UUID pointers only (never destroys raw files)"| L4
  L3 & L4 -->|"Loaded into active room instance on demand"| L5
  L5 -->|"Disconnect / 0 occupants -> Flush deltas & hibernate ($0 idle compute)"| L3
```

### Safe Upgrade, Version Coexistence & Zero-Destruction Rollback (`O14`, `O107`, `O110`, `DSP13`)
1. **Immutable Release Pinning:** A tenant shop or campus lab binds to an explicit `release_id` (`v1.0`). When an architect creator publishes `v2.0`, existing tenants are **never force-migrated live**.
2. **Pre-Apply Slot Diff & Staging Preview:** Tenants inspect `v2.0` against their `Layer 3` furniture placement anchors; orphaned slots trigger explicit repositioning prompts prior to switching (`EXP_H11`).
3. **One-Click Tenant Rollback (`DSP05/13`):** Tampered employee edits (`DSP05`) or broken template upgrades revert atomically to the prior signed `Layer 3` revision while merchant orders and user `Layer 4` lockers remain untouched.

---

## 2. Construction Capabilities Split: NexHousing vs NexEngine vs NexNodes (`Phase 08` Boundary)

| Capability | Authoritative Owner | Scope & Responsibility Split |
|---|---|---|
| Drag-and-drop architecture, parametric modularity, PBR materials, AI mesh assist, `.glb/.usd` packaging | **NexEngine (`Phase 08`)** | Builds validated reusable room templates declaring explicit `attach_slots`, bounding boxes, and LOD tiers |
| Unit subdivision inside multi-floor malls, tenancy dates, occupancy caps, sublease inheritance, Layer 3 placement | **NexHousing (`Phase 09`)** | Validates tenant customizations sit legally inside bounded spatial envelopes (`J07`), binds contracts & grace periods (`DSP01–17`) |
| Identity/KYB verification, atomic booking/transfer CAS locks, encrypted secret proxies, cold state durability | **NexNodes (`Phase 10`)** | Enforces non-overlapping ownership state (`EXP_H07`), revokes staff voice tokens atomically (`INT10`), and retains audit receipts (`O119`) |
| Seamless traversal portals, spatial audio occlusion, device fallback rendering, voluntary quiet disconnect | **NexWorld (`Phase 07`)** | Loads active authorized spaces on entry (`INT03`) and drops gracefully to `2D` accessible product/course cards on resource strain (`PL01–10`) |

---

## 3. Spatial Organization & Hybrid World Expansion Without Artificial Scarcity (`Section 8`, `VC22`)

Reconciling the founder's vision of connected cities/districts (`R06`) with Phase 07 performance limits (`W02/W04 ~80` users/shard) and Phase 04's rejection of empty forced-walk malls (`O21`, `EXP-09`):

| Architecture Pattern | How It Organizes Space | Strengths | Weaknesses / Anti-Patterns | NexHousing Synthesis |
|---|---|---|---|---|
| **Pure Continuous Open Map** (`Second Life`, `Decentraland`) | Fixed finite global XY grid (`90,601` parcels) where every neighbor borders spatially | True persistent neighborhood proximity (`walking shop-to-shop`) | Breeds **artificial scarcity** (`-89%/-95%` bubbles), visual neighbor clutter, ghost towns when neighbors quit, and infinite-scroll travel delays (`O21`) | **Reject rigid scarce global plots (`R08`, `PH-X01`)** |
| **Pure Isolated Room Instances** (`VRChat`, `Spatial`, `Roblox`) | Unlinked room IDs accessed only via search/URI; `0` permanent surrounding geography | Zero scarcity, clean isolation, instant cold hibernation (`HS01`), infinite concurrent copies | Weak shared civic discovery (`no contiguous city boulevard`); hard to browse neighboring specialty shops ambiently | **Required core for private homes, corporate twins, & burst concerts (`TN04/06/09`)** |
| **Hybrid Elastic Districts + Direct Portal URLs (`Recommended Architecture`)** | **Curated Public/Commercial Districts** (`streets/malls/campuses`) link **Expandable Instanced Interiors** dynamically behind clean facades, ALSO reachable via **instant deep-link URLs (`J01/J11`)** | Preserves contiguous neighborhood flavor (`civic discovery`) + eliminates artificial land scarcity (`VC22`) + allows empty interiors to hibernate at `$0` GPU cost (`HS03`) + avoids forced walking for high-intent shoppers | Higher portal-transition & addressing UX complexity (`must pass EXP-09 & EXP_H05`); requires disciplined curation so public malls don't host 80% dead doors | **Adopt Hybrid Curated Districts + Instanced Hibernated Interiors (`VC22`, `O22`)** |

**Addressing & Property Search Mechanics (`J07`, `NXH-IF05`):** Every space carries *(1)* an immutable technical `space_id`, *(2)* a verified clean human-readable path (`nexworld://district/mall/unit` + companion HTTPS web fallback URL), *(3)* a verified business/institution trust badge (`J06`), and *(4)* live open/closed/capacity metadata in a searchable text & spatial directory so users **never hike across barren polygons to discover a shuttered storefront (`O21`, `EXP-09`)**.
