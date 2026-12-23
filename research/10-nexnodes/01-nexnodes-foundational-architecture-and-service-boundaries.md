# 01 · NexNodes Foundational Architecture and Service Boundaries

**Phase 10 · 23 December 2026 · Internal Distributed Backend Architecture (`SR04`, `R09`, `F09`, `F10`).** Defines **NexNodes** strictly as NexUP's internal operational backbone — never an external cloud/spatial computing infrastructure product — serving **NexWorld** (`Phase 07`), **NexEngine** (`Phase 08`), and **NexHousing** (`Phase 09`), partitions **18 core backend capabilities (`SVC01–SVC18`)**, and compares modular monolith vs service-oriented vs microservice topologies without premature distributed sprawl. **Zero cloud vendor, database engine, MVP scope, or stack is locked.**

[Service Boundaries & Ownership CSV](data/service_boundaries_and_ownership.csv) · [Phase 01 Internal Systems](../01-founder-vision-platform-definition/15-datasets/internal-system-responsibility-matrix.csv) · [Phase 09 Verification Report](../09-nexhousing/07-consolidated-findings-and-completion-report.md)

---

## 1. Foundational Definition & Non-Negotiable Boundary (`SR04`)

Under NexUP's authoritative vision, **NexNodes** provides the internal identity, authorization, persistence, state synchronization, application runtime sandboxing, content-delivery orchestration, transaction ledgering, monitoring, and fault recovery required so **NexWorld**, **NexEngine**, and **NexHousing** operate cohesively as one ecosystem. Two architectural rules remain locked across Phases 01–10:

1. **Internal Platform Infrastructure — Never External Cloud SaaS:** NexNodes exists exclusively to power NexUP's immersive consumer, business, creator, and institutional ecosystem; NexUP does not pivot into selling raw virtual-machine hosting or B2B spatial middleware against AWS, Cloudflare, LiveKit, or Unreal.
2. **Domain Authority Separation (`NexNodes` Executes & Stores; Sibling Systems Govern Domain UX):**
   - `NexWorld` (`SR01`) owns client presentation, interaction loops, spatial audio cues, and graceful `2D` fallback rendering; it **never** commits leases or raw asset pipelines directly.
   - `NexEngine` (`SR02`) owns creation workflows, templates, and `.glb/.usd` export schemas; it delegates immutable artifact hashing, sandbox execution caps, and version registries to `NexNodes`.
   - `NexHousing` (`SR03`) owns the 5-layer rights contract (`Creator L1 -> Operator L2 -> Tenant L3 -> Independent Data L4`) and 14 occupancy models (`TN01–TN14`); `NexNodes` enforces transactional fencing locks (`DCF01`), synchronous offboarding (`INT10`), and billing meters (`SVC17`).

---

## 2. Architecture Topology: Why NexNodes Rejects Premature 18-Microservice Sprawl

| Architecture Topology | Core Service Grouping | Strengths for NexUP | Disqualifying Failure Modes | Phase 10 Structural Verdict |
|---|---|---|---|---|
| **Unbounded Naive Microservices (`18` Separate Services Day 1)** | Separate networked microservice + separate DB per domain (`SVC01–18`) | Independent per-team deploys once org exceeds `>50–100` engineers | Distributed join nightmares across Identity + Permissions + Leases (`BR` failure), network serialization latency, DevOps tax (`>$185k+/mo` overhead), and premature operational collapse below `100k DAU` | **REJECTED below scale** (`over-engineering trap`) |
| **Pure Single-Process Monolith** | Everything (auth, SQL, 20 Hz physics ticks, SFU voice, asset builds) inside one app binary | Minimal DevOps overhead (`SWL-100..1K` early MVP speed) | Asset decompression bombs (`DCF13`), untrusted Wasm scripts (`DCF10`), or 1,000-user room spikes OOM-kill login, orders, and checkout DBs globally! | **UNSAFE for untrusted execution & media** |
| **Modular Monolith Control Plane + Extracted Stateful/Async Planes (`Recommended Hybrid`)** | **1 ACID Control-Plane Modular Monolith** (`SVC01–05, 09, 12–14, 18`) + **Extracted Stateless/Stateful Execution Planes**: `Room Shards (SVC07/08)`, `Voice SFU (TR03)`, `App Sandbox (SVC10)`, `Asset Ingestion Queue (SVC11)` & `Search/Telemetry (SVC15/17)` | Keeps ACID joins & double-entry consistency trivial inside one core database (`zero cross-service 2PC`) while completely isolating runaway creator scripts, asset scans, and room tick pools from crushing logins & orders! | Demands disciplined internal module boundaries so teams do not leak private tables across modules | **ADOPTED ARCHITECTURAL PARADIGM** (Clean evolution `100` to `100M` scale) |

```mermaid
flowchart TB
  C["Clients (Browser WebGL / Mobile / Desktop / XR)<br/>TR01 WebSocket | TR02/03 WebRTC Data & SFU Voice | TR04 WebTransport QUIC"]
  CDN["Edge CDN + Zero-Egress Object Store (SVC11)<br/>Immutable SHA-256 Assets, R2 Snapshots & Safe L4 Exports"]

  subgraph NODES["NexNodes Internal Backbone (Modular Core + Isolated Execution Planes)"]
    GW["Edge Auth Gateway + Secret Egress Proxy (SVC01, SVC16)<br/>Persona JWT Verification, WAF/DDoS, External ERP/LMS/PA Proxy"]
    CORE["Core Control-Plane Modular Monolith (Strict ACID DB · SVC01-05, 09, 12-14, 18)<br/>Identity/Orgs, Blocklist, Property Fencing Locks, Release Registry, Double-Entry Ledger, Audit"]
    POOLS["Horizontally Sharded Multiplayer Room Worker Pools (SVC06-08)<br/>Authoritative 20Hz Ticks, Hibernated Cold Wake, Spatial Interest Grid"]
    SFU["Regional WebRTC Voice/Broadcast SFU Cluster (TR03/08)"]
    WORKERS["Isolated Unprivileged Worker Sandboxes (SVC10-11)<br/>Upload Virus/LOD Pipeline & Step-Metered Creator Script Containers"]
    ASYNC["Search Index & Telemetry Streams (SVC15, SVC17 · Eventual)<br/>Room Directory Search + Prometheus/ClickHouse Metering"]
  end

  C <-->|"Assets / Safe Exports"| CDN
  C <-->|"HTTPS RPC / WSS"| GW
  C <-->|"Real-time Poses"| POOLS
  C <-->|"Spatial Opus Voice"| SFU
  GW --> CORE
  GW -->|"Directory Queries"| ASYNC
  CORE -->|"Epoch Revokes / Lock Leases"| POOLS
  CORE -->|"Audio Channel Kill (<5s target)"| SFU
  POOLS <-->|"Snapshot Checkpoints"| CDN
  CORE -->|"Publish Queue / Webhook Outbox"| WORKERS
  CORE -.->|"CDC Stream (1-5s Lag)"| ASYNC
```

---

## 3. Complete 18-Capability Service Boundary & Ownership Summary (`SVC01–SVC18`)

Inspecting all **18 capabilities required by Section 3** ([service_boundaries_and_ownership.csv](data/service_boundaries_and_ownership.csv)):
- **Strict Serializable Core (`SVC01, 02, 04, 09, 13, 18`):** Authentication, RBAC/subleasing (`AC01–11`), enterprise tenant SSO (`O119`), property lease/calendar locks (`O42, O84`), double-entry economic records (`O17, J29`), and dual-audit governance flags live inside the Modular Monolith's single ACID source of truth (`MVCC + unique constraints + idempotency keys`).
- **Isolated Fault-Contained Real-Time Pools (`SVC06, 07, 08, 10`):** Active room ticks (`20 Hz`), avatar deltas, and sandboxed creator logic execute inside stateless/ephemeral shard pools decoupled from the ACID transaction engine so a `kill -9` crash or hostile `while(true)` loop never touches orders, balances, or neighboring spaces (`DCF10`).
- **Asynchronous / Eventual Peripheral Planes (`SVC11, 14, 15, 16, 17`):** Heavy 3D ingestion (`ZIP-bomb` isolated containers `DCF13`), email/renewal alerts, `1–5s` eventual catalog discovery search, third-party ERP/LMS proxies with `3s` circuit breakers, and observability telemetry run off message queues and CDC pipelines without blocking user interaction frames.
