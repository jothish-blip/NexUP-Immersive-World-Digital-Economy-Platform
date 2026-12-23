# 03 · Persistent World and Multiplayer Architecture

**Phase 07 · 23 December 2026 (Corrected Review Edition) · Conceptual Architecture Analysis.** Decouples **world-state persistence**, **authoritative simulation**, **multiplayer synchronization**, and **visual/audio rendering** so NexWorld can support continuous shared presence without assuming continuous `24/7` server-side GPU streaming. Treats activation latencies, bandwidth envelopes, instance capacities, and device memory ceilings strictly as **provisional design targets requiring validation (`EXP_N01–08` / Phases `10–15`)**.

[Architecture Planes CSV](data/architecture_planes.csv) · [Mechanisms Reference](../architecture/mechanisms.md) · [Interaction Flows Reference](../architecture/flows.md) · [Phase 06 Hypothetical Scenarios](../06-business-model-financial-research/04-financial-scenario-modelling-and-sensitivity.md)

---

## 1. Separation of the Four Architectural Planes (`PL01–PL04`)

Hypothetical scenario modeling in Phase 06 (`S05` vs `S13` vs `S06`, strictly `D0` model assumptions under benchmark tariffs) illustrates why equating *"persistent immersive world"* (`Approach D`) with *"always-on server-side cloud GPU streaming"* (`S06`) conflates separate engineering concerns. Neither persistent-world performance nor profitability has been empirically validated yet; rather, isolating these four orthogonal planes ([flows.md](../architecture/flows.md)) frames testable requirements before any runtime stack is chosen:

```mermaid
flowchart LR
  subgraph Plane1 ["Plane 1 · Durable World State (PL01)"]
    Check["Compact Snapshots +\nDelta Event Log (Cold Storage)"]
  end
  subgraph Plane2 ["Plane 2 · On-Demand Simulation (PL02)"]
    Room["Authoritative Worker\n(Wakes on Occupant >=1 / Hibernates at 0)"]
  end
  subgraph Plane3 ["Plane 3 · Multiplayer Sync (PL03)"]
    AOI["AOI Interest Filter +\nRevision CAS (v7 -> v8) + Voice Mesh"]
  end
  subgraph Plane4 ["Plane 4 · Client-First Rendering (PL04)"]
    Client["Local Device Render (Default)\nLow-RAM Phone / PC / Optional High-ACV Stream"]
  end
  Check -->|Wake Restore - Target Latency Tested| Room
  Room -->|Accepted Checkpoint + Tail| Check
  Room <-->|Authoritative Intent Validation| AOI
  AOI -->|Delta Updates Only| Client
```

1. **Plane 1 — World-State Persistence (`PL01`):** Persistence belongs to storage layers, not continuous live physics ticks. Each environment (`EN01–EN17`), user inventory (`08D.07`), and annotation persists via compact checkpoints and append-only revision logs (`08C.02`), decoupling inactive room persistence from idle GPU computation.
2. **Plane 2 — Authoritative Simulation (`PL02`):** A simulation/rule worker activates on demand when active occupancy rises above zero (`PL06` Dormant Room Hibernation) or a scheduled event triggers, adjudicates competing edits (`08C.04`), and returns to cold sleep promptly after the final occupant exits or disconnects.
3. **Plane 3 — Active Multiplayer Synchronization (`PL03`):** Large crowds (`J24`) cannot broadcast every global transform to every device. **Area-of-Interest (AOI)** partitioning (`PL05`) paired with **bounded room/overflow instances** (following comparator engineering architectures like Roblox `MaxPlayers` containers `W02` and VRChat bounded instances `W04`) constrains state fan-out — avoiding global single-node slowdown patterns such as EVE Online Time Dilation (`TiDi` `W03`) during interactive commerce. Exact peer caps remain **provisional design targets**.
4. **Plane 4 — Client-First Visual & Audio Rendering (`PL04`):** Devices render locally using adaptive fidelity matching their local capabilities (`Tier A` high-LOD vs `Tier B` lightweight mobile browser vs `Tier C` `2D` accessible fallback), reserving costly server GPU video encoding strictly for optional paid workflows (`Phases 11 & 12` evaluate real hardware metrics).

---

## 2. World-State Lifecycle: Hibernation, Late Join, Reconnection & Conflicts (`PL05–PL10`)

```mermaid
stateDiagram-v2
  [*] --> DormantCold: Initial publish / Room idle timer expires
  DormantCold --> LoadingWake: First deep-link URL or plaza portal arrival (PL06)
  LoadingWake --> ActiveSession: Load checkpoint + tail rev N; allocate AOI shard
  ActiveSession --> ActiveSession: Intent -> CAS Check -> Broadcast Accepted Rev N+1
  ActiveSession --> OverflowShard: Occupants > Provisional Soft Cap (e.g. J24 -> Twin Room)
  ActiveSession --> ConflictHold: Stale base rev / Lost packet -> Fetch delta tail & retry (PL08)
  ActiveSession --> DormantCold: Last user disconnects -> Flush final snapshot & release RAM
  ActiveSession --> ArchivedReadOnly: Lease expired or withdrawn -> Preserve legal export / fallback (J31)
```

| Operational Scenario (`PL05–PL10`) | Conceptual Mechanism (Stack-Agnostic) | Failure Mode Without Separation | Provisional Target & Comparator Notes |
|---|---|---|---|
| **Idle spaces overnight (`PL06`)** | Dormant spaces release live RAM/worker compute (`0` idle render cost) while remaining searchable; fast cold wake on click (`Approach C` or `S13`) | `24/7` idle regions (`Second Life $199/mo` comparator `E10`) bill compute even at near-zero occupancy | Cold-wake speed (e.g. provisional `~2s` UX hypothesis) & bandwidth must be tested in `EXP_N01/03` |
| **Crowd spikes & concerts (`PL05`)** | Spin synchronized sibling overflow rooms (`J24`) driven by shared broadcast media while bounding local spatial voice density | Uncapped mega-room saturates node CPU (`EVE TiDi` `W03`) or stalls mid-tier devices (`W04`) | Peer caps (`~50–100` voice comparator in `W02/W04`) remain provisional targets pending Phase 10/12 load tests |
| **Mobile `4G` tunnel drop (`PL07`, `J12`)** | Client caches unsent draft edits locally and reconciles cleanly using `(checkpoint + delta events since last_rev)` upon reconnect | Full reload wastes bandwidth + wipes local markup + forces respawn in remote public plaza | Exact packet-loss recovery time (`~<3s` hypothesis) unvalidated until `EXP_N03` (`PROPOSED / NOT EXECUTED`) |
| **Concurrent multi-editor conflict (`PL08`)** | Authoritative room validates `expected_revision` (`CAS v7==v7`) before applying transform changes, surfacing soft conflict prompts cleanly | Last-write-wins silently erases coworker work; blocking global locks hang weak clients | `08C.04` atomic revision conflict rules (`flows.md 13`) |
| **Long absence (`PL09`, `O83`, `J31`)** | Login surfaces non-coercive **"While You Were Away"** changelog summaries (`0` penalty timers) and accessible revert/export paths | Landing unoriented inside changed rooms or expired leases causes immediate abandonment (`J31`) | Comprehension lift hypothesized (`EXP_N05` unexecuted) |
| **Direct URL vs Plaza Entry (`PL10`)** | Canonical URLs jump straight to object/room state (`N=1` speed) while keeping optional adjacent district portals | Mandatory download/walk walls alienate task-oriented buyers (`Phase 04 P04-UQ01`) | Relative funnel conversion requires live measurement via `EXP_N01` (`EXP-09`) |
