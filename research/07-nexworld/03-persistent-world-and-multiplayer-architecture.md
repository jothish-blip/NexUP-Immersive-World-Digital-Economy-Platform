# 03 · Persistent World and Multiplayer Architecture

**Phase 07 · 23 December 2026 · Conceptual Architecture Analysis.** Decouples **world-state persistence**, **authoritative simulation**, **multiplayer synchronization**, and **visual/audio rendering** so NexWorld can support continuous shared presence without always-on server GPU bankruptcy. Evaluates spatial sharding, hibernation, late join, offline diffs, and cross-device recovery cleanly without locking in any specific runtime or transport technology (`Phases 10–15`).

[Architecture Planes CSV](data/architecture_planes.csv) · [Mechanisms Reference](../architecture/mechanisms.md) · [Interaction Flows Reference](../architecture/flows.md) · [Phase 06 Scenario S05 vs S13 vs S06](../06-business-model-financial-research/04-financial-scenario-modelling-and-sensitivity.md)

---

## 1. Separation of the Four Architectural Planes (`PL01–PL04`)

Phase 06 proved quantitatively that equating *"persistent immersive world"* (`Approach D`) with *"always-on server-side cloud GPU streaming"* (`S06`: `-$6.54M/mo` FCF) is a fatal architectural fallacy. When world design isolates its four orthogonal engineering planes — matching core spatial computing principles ([flows.md](../architecture/flows.md)) — **`Approach D` operates smoothly on client rendering + dynamic hibernation (`S13`: `+$331.8k/mo` FCF)**:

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
    Client["Local Device Render (95%+)\nLow-RAM Phone / PC / Optional High-ACV Stream"]
  end
  Check -->|Wake Restore <2s| Room
  Room -->|Accepted Checkpoint + Tail| Check
  Room <-->|Authoritative Intent Validation| AOI
  AOI -->|Delta Updates Only| Client
```

1. **Plane 1 — World-State Persistence (`PL01`):** Persistence belongs to storage, not active CPU/GPU loops. Every space (`EN01–EN17`), user inventory (`08D.07`), and spatial annotation stores periodic compact checkpoints plus append-only accepted revision deltas (`08C.02`). Whether a private room stays idle for two hours or two years, idle persistence incurs tiny storage rates (benchmarked around `$0.0185/GB-month` `T07/T08`), never continuous server compute.
2. **Plane 2 — Authoritative Simulation (`PL02`):** A deterministic or physics/booking rule worker loads only when at least one occupant enters (`PL06` Dormant Room Hibernation) or a scheduled clock trigger runs (e.g., an event start or tender expiry). It validates conflicting intents (two users grabbing a custom chair or booking a slot `08C.04`), emits an authoritative event, and **hibernates back to `0` active compute** seconds after the last occupant disconnects.
3. **Plane 3 — Active Multiplayer Synchronization (`PL03`):** Even when hundreds of people enter an exhibition plaza or concert (`J24`), every client does *not* receive every global object tick. **Area-of-Interest (AOI)** spatial partitioning (`PL05`) + **bounded room/instance caps** (analogous to Roblox's `MaxPlayers` dynamic container model `W02` and VRChat's `~80`-player instance ceiling `W04`) limit fan-out traffic cleanly — avoiding EVE Online's global Time Dilation (`0.1x` slowdown `W03`) during ordinary commerce or classroom sessions.
4. **Plane 4 — Client-First Visual & Audio Rendering (`PL04`):** Clients decode compact scene descriptors locally on their own GPU/browser/mobile runtime at their hardware tier (desktop high-LOD vs `4GB` Android lite vs `2D` canvas fallback), receiving only lightweight transform/visibility deltas (`<kilobytes/sec`) rather than continuous `1080p` video streams — isolating optional cloud pixel-streaming strictly to funded high-ACV B2B use (`Phases 11 & 12` set concrete budgets).

---

## 2. World-State Lifecycle: Hibernation, Late Join, Reconnection & Conflicts (`PL05–PL10`)

To deliver seamless continuity without always-on server waste, NexWorld requires an explicit state lifecycle governing dormant rooms, mobile `4G` disconnects, late-join arrivals, and offline collaborator changes (`O21`, `O83`, `J31`):

```mermaid
stateDiagram-v2
  [*] --> DormantCold: Initial publish / Room idle timer expires
  DormantCold --> LoadingWake: First deep-link URL or plaza portal arrival (PL06)
  LoadingWake --> ActiveSession: Load checkpoint + tail rev N; allocate AOI shard
  ActiveSession --> ActiveSession: Intent -> CAS Check -> Broadcast Accepted Rev N+1
  ActiveSession --> OverflowShard: Occupants > Soft Cap (e.g. J24 Concert -> Twin Room)
  ActiveSession --> ConflictHold: Stale base rev / Lost packet -> Fetch delta tail & retry (PL08)
  ActiveSession --> DormantCold: Last user exits cleanly -> Flush final snapshot & release RAM
  ActiveSession --> ArchivedReadOnly: Lease expired (NexHousing) -> Preserve export bundle (J31)
```

| Operational Scenario (`PL05–PL10`) | Concrete Mechanism (Technology-Agnostic) | Failure Mode Without Separation | Empirical Benchmark / Phase 01 Link |
|---|---|---|---|
| **Empty storefront / club overnight (`PL06`)** | Zero active RAM/GPU process; persistent layout + pricing tags remain queryable via lightweight HTTP catalog & wake cleanly `<2s` on first click (`Approach C` or `S13`) | Fixed `24/7` region servers burn `$700–$900/GPU-month` (`T09`, `SW-OCC-10`: `-$302k/mo` FCF loss) hosting zero visitors | Second Life `$199/mo` fixed region burden (`E10`); Phase 06 `S06` vs `S13` |
| **Sudden concert / civic crowd spike (`PL05`)** | Spin synchronized sibling overflow rooms (`J24`) driven by common broadcaster stream + isolated local crowd clusters (`~50–100` voice peers max per room) | Uncapped mega-room saturates single-node CPU (`EVE TiDi` `W03`) or causes mass avatar shader lag/crash on mid-range devices (`W04`) | Roblox `MaxPlayers` (`W02`), VRChat `80`-user cap (`W04`), `J24` overflow requirement |
| **Mid-review tunnel disconnect on 4G (`PL07`, `J12`)** | Client caches local unsent annotations; on reconnect, server replies strictly with `(latest_checkpoint + delta events since client_rev)` without resetting user location/draft | Full world reboot forces multi-MB re-download + drops unsaved markup + returns avatar to distant public lobby | `flows.md` Sections `12–13` atomic revision recovery |
| **Two co-designers edit same desk (`PL08`)** | Authoritative room compares `expected_revision` (`CAS` check `v7==v7`); second writer gets deterministic soft conflict notice (`Updated by Peer v8 -> Apply or Diff`) | Last-write-wins silently overwrites partner work; pessimistic global locks freeze unresponsive phones cleanly | `08C.04` shared object authority (`flows.md 13`) |
| **Return after 30 days absent (`PL09`, `O83`, `J31`)** | Login triggers asynchronous **"While You Were Away"** diff summary (`2 layout revisions`, `1 expired guest pass`, `0 compulsory streak losses`) + instant jump | Landing cold inside altered geometry or expired commercial rooms disorients users cleanly (`J31` abandonment) | `O83` / `O21` continuity tests; `SA06` anti-coercion rule |
| **Seamless Deep-Link vs Plaza Travel (`PL10`)** | Every destination (`EN01–EN17`) exposes a canonical deep URI alongside spatial district adjacency so slow phones open the target object directly | Multi-minute mandatory loading screens + plaza walking cause `>50%` consumer bounce (`BM04`/`P04-UQ01`) | `FPT-03` (`EXP-09` direct link vs walking hypothesis) |

> **Stack Independence Boundary:** Candidate transport, scene-graph serialization, storage caching, and rendering technologies (`Phases 10, 11, 12, 15`) are explicitly left unselected here; Phase 07 establishes the **logical separation invariants** any candidate stack must satisfy.
