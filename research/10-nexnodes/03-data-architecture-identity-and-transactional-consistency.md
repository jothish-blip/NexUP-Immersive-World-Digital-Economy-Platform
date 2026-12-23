# 03 · Data Architecture, Identity, Multi-Tenancy, Creator Runtime, and Transaction Records

**Phase 10 · 23 December 2026 · Polyglot Persistence (`Section 7`), 11-Role Identity Enforcement (`Section 11`), Sandboxed Publishing (`Section 12`) & Double-Entry Ledger Core (`Section 13`).** Defines exact storage engines for all `12` required data categories, maps NexHousing's `11` roles (`AC01–11`) and `5`-layer rights onto distributed identity caches, secures creator uploads/scripts without proprietary vendor traps, and isolates transactional economic records without prematurely turning NexUP into a regulated money-transmitter.

[Service Ownership CSV](data/service_boundaries_and_ownership.csv) · [18 Tech Options CSV](data/technology_comparison.csv) · [Phase 09 RBAC Matrix](../09-nexhousing/data/access_control_matrix.csv)

---

## 1. Twelve-Category Storage Architecture & Authoritative Ownership (`Section 7`)

Rather than copying NoSQL hype everywhere or forcing terabytes of GLB meshes into ACID tables, NexNodes routes each data type to its fit-for-purpose storage paradigm:

| Data Class (`Section 7`) | Recommended Storage Mechanism | Authoritative Owner | Consistency / Retention / Cost Justification |
|---|---|---|---|
| **User Identity, Auth & Preferences** | Primary ACID Relational DB (`PostgreSQL / CockroachDB` class) | `NexNodes` (`SVC01/03`) | Strong read-your-writes consistency; separates private PII (`email/phone/KYC`) cleanly from public social/work aliases (`SA02`) |
| **Financial & Operational Ledgers** | Immutable Double-Entry ACID Ledger + `idempotency_key` (`PostgreSQL/Spanner`) | `NexNodes` (`SVC13`) | `0%` tolerance for phantom credits or double payouts (`O17, O112`); strict 7–10yr tax audit compliance (`O86`) |
| **Property Leases & 5-Layer ACLs** | ACID Relational + `fencing_token` Locks + Layer 3 Delta JSON | `NexHousing` contract / `NexNodes` lock (`SVC09`) | Strict atomicity prevents double bookings (`DCF02`); separates lease clock from `Layer 4` assets (`O05`) |
| **World-State Checkpoints (`Sleep`)** | Zero-Egress Object Store (`R2/OCI/S3`) + Compact SQLite/JSON Delta Log | `NexWorld` runtime / `NexNodes` durability (`SVC06`) | Storing inactive room snapshots at `$0.015/GB-mo` (`Dec 2026 R2 NN11`) costs fractions of a cent vs always-on RAM (`HS02`) |
| **Real-Time Active Session State** | Volatile Worker RAM + `Valkey` (`BSD-3` OSS `NN25`) Directory Cache | `NexNodes` (`SVC07/08`) | Zero durable disk writes during 20 Hz motion (`Discord/Fortnite` lesson); flushed to object checkpoint only on edit/sleep |
| **3D Assets, Textures & Audio** | Content-Addressed Immutable Object Store + Edge CDN (`SVC11`) | `NexEngine` author / `Layer 4` user asset IP | Immutable `SHA-256` keys enable long-TTL `>=85%` CDN cache hits (`EXP_B16`), slicing AWS/GCP origin egress penalties |
| **Creator Source & App Releases** | Private Versioned Object Vault + Relational Release Manifest (`SVC12`) | `NexEngine` (`INT08/09`) | Separates raw confidential CAD source files (`IFC/STEP`) from lighter client LOD bundles; instant pointer rollback (`INT01`) |
| **Social Graph & Global Blocklist** | Indexed Relational Edges + Replicated `Valkey` Block Cache (`SVC05`) | `NexNodes` (`INT06`) | Asynchronous read scaling for friend lists, paired with synchronous invalidation on safety blocks (`SA09`) |
| **Search & Discovery Indexes** | Dedicated Search Engine (`Eventual CDC` from Catalog/Directory `SVC15`) | `NexWorld` UX / `NexNodes` index | Isolates fuzzy spatial search queries completely from ACID booking/ledger clusters (`degrades cleanly to URLs`) |
| **Telemetry & Security Logs** | Columnar TS/Analytics (`Prometheus + ClickHouse` class `NN17/26` `SVC17`) | `NexNodes` Ops | Columnar `10x+` compression captures room active-minutes & crash stack traces without bloating OLTP DBs |
| **Disaster Backups & Exit Archives** | Cross-Region Encrypted Immutable Snapshots + Offline Revocation WAL | `NexNodes` SRE (`SVC06/18`) | Stored cleanly on low-cost cold buckets; mandatory revocation replay guard pre-unlock (`DCF14` `J35` `O87`) |

---

## 2. Shared Identity, Compartmentalized Personas & Fail-Closed Offboarding (`Section 11`)

NexNodes preserves **one root verified identity** (`allowing seamless platform continuity`) while issuing **cryptographically scoped sub-personas (`social`, `work`, `institution`)** so shoppers, coworkers, and teachers never leak private identities accidentally (`SA02`, `O06`, `O23`):
- **Cross-System Authorization Chain (`AC01–AC11`):** Every sensitive room request (`join`, `edit Layer 3`, `download private student roster`) evaluates a short-lived signed capability token checked against `revocation_epoch`.
- **Fail-Closed Partition Behavior (`INT10`, `O119`):** If a regional edge node loses connectivity to the central control-plane DB for longer than a brief grace window (`e.g. >30–60s`), existing public visitors keep read-only viewing safely, **while privileged mutations (`property transfers`, `admin edits`, `private corporate/LMS room admissions`) fail cleanly (`HTTP 503 Retry`)** rather than honoring stale cached credentials from a terminated employee (`AC04/08`, `EXP_B10`).

---

## 3. Creator Execution & Double-Entry Economic Foundations (`Sections 12 & 13`)

```mermaid
sequenceDiagram
  autonumber
  actor U as Tenant / Shopper / Employer
  participant API as NexNodes Monolith Core (SVC09/13/16)
  participant LED as Double-Entry ACID Ledger (SVC13)
  participant PA as External Acquirer / Gateway (Phase 13)
  participant SH as Isolated Room / Export Store (SVC06/07)

  U->>API: Purchase / Lease Request + Idempotency-Key K1
  API->>LED: Lock Account / Lease Row (fencing_token T)
  API->>LED: Write PENDING_RECONCILE Entry (zero duplicate K1 allowed)
  alt Merchant-Direct Rail (Phase 06 S04/S05/S13 Evaluated)
    API-->>U: Handoff Encrypted Attribution Token -> External PA (Phase 13)
    U->>PA: Buyer Settles Funds Directly w/ Merchant ($0 NexUP Escrow!)
    PA-->>API: Signed Webhook (Idempotency Check -> Match K1)
  end
  LED->>LED: Append Immutable Balanced Debit/Credit Entry
  API->>SH: Update Space Grant Epoch / Unlock Entitlement
  Note over SH,API: Unpaid Expiry Locks Storefront Door ONLY -> Layer 4 Personal Exports Stay Downloadable (O05/J32)
```

1. **Sandboxed App Execution & Secret Proxying (`Section 12`, `SVC10/16`):** Creator business logic runs inside memory/CPU-step-capped Wasm/container workers (`Verse`/`Wasmtime` pattern `Phase 08`), zeroing OS access and proxying all merchant ERP/LMS API calls via server-side `SVC16` vaults (`zero credentials shipped in `.glb` files!`). Voluntary creator catalog withdrawals freeze future sales while keeping valid active tenant versions pinned cleanly (`DSP11`), whereas `DMCA`/malware strikes swap out offending files globally (`DSP06`).
2. **Economic Hygiene Without Premature Banking Custody (`Section 13`):** Every NexUP transaction ledger records **Platform Fee Revenue**, **Merchant Attribution (`$0` NexUP escrow under Phase 06 evaluated Merchant-Direct model)**, **Creator Royalty Liabilities**, and **Tax/Dispute Reserves (`Phase 13` `§194-O`)** across immutable balanced debit/credit accounts. Payment acquiring licenses, escrow settlement triggers, and India `TDS/TCS` filings remain rigorously assigned to **Phase 13**.
