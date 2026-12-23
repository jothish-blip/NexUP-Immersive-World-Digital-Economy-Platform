# 04 · Infrastructure Technology Comparison, Massive-Scale Modeling, and Global Availability

**Phase 10 · 23 December 2026 · Cloud/Infra Evaluation (`18` Candidates `INF01–18`), 7-Tier Scale Envelopes (`100` to `100M` Users) & Global Regional Strategy (`Section 15`).** Evaluates hyperscalers (`AWS/GCP/Azure`), low-egress/efficiency providers (`OCI/Hetzner/DigitalOcean`), edge runtimes (`Cloudflare R2/DO/Realtime`), WebRTC SFUs (`LiveKit/CF`), SQL/KV engines (`Postgres/CockroachDB/Supabase/Valkey/ClickHouse/ScyllaDB`), and multiplayer orchestration (`Kubernetes/Agones/Nakama/Colyseus/Valve GNS`) — checking real Dec 2026 billing units and **qualifying future `2027-01-01` price shifts** without selecting a final provider or tech stack.

[18 Infrastructure Candidates CSV](data/technology_comparison.csv) · [7-Scale Workload Envelopes CSV](data/scale_workloads.csv) · [Sources `NN01–NN30`](data/sources.csv)

---

## 1. Authoritative Cloud & Open-Source Technology Audit (`technology_comparison.csv`)

Verifying live billing structures on **23 December 2026 (`NN01–NN30`)** exposes three decisive infrastructure realities:
1. **Effective-Date Discipline (`Cloudflare R2` `NN11` vs `AWS S3` `NN02`):** Today (`2026-12-23`), Cloudflare R2 Standard charges **`$0.015/GB-month` with `$0` egress** — while an **announced rate adjustment to `$0.0185/GB-month` takes effect on `2027-01-01`** for new pay-as-you-go sign-ups. Presenting `$0.0185/GB-mo` without dating it conflates future tariffs with current rates, whereas ignoring `$0` egress misses the far larger cost trap: `AWS S3/CloudFront` internet egress (`$0.085/GB` US -> `$0.109/GB` India `TF05`) costs `>5–7x` more per delivered GB than object storage itself! Wrapping storage cleanly behind standard **S3-compatible APIs** prevents Cloudflare DO vendor lock-in while capturing `$0` egress or **Oracle Cloud (`OCI` `NN08`: `10 TB/mo` free egress then `$0.0085/GB`)**.
2. **Geographic PoP Reality Check (`India vs EU/US` `Section 15`):** While `Hetzner Cloud` (`NN10`) delivers unmatched raw Linux VM CPU/bandwidth economics across Germany/Finland/US/Singapore, **Hetzner currently operates ZERO native data centers inside India** — introducing `55–90ms+` extra round-trip hop from Mumbai/Delhi to Singapore! Conversely, **AWS (`Mumbai/Hyderabad`), GCP (`Mumbai/Delhi`), OCI (`Mumbai/Hyderabad`), DigitalOcean (`Bangalore`), and Cloudflare Edge PoPs** serve local Indian users under `<35ms` regional RTT — proving why multi-region hybrid routing outperforms blind single-provider loyalty.
3. **Open-Source Building Blocks Eliminating Lock-In & Licensing Hazards:**
   - **Orchestration:** `Kubernetes + Agones` (`Apache-2.0` `NN18/19`) manages warm-versus-allocated stateful rooms without cloud-proprietary GameLift API lock (`only adopt above ~10k DAU` to avoid premature SRE bloat!).
   - **Voice & Sync:** `LiveKit` (`Apache-2.0` self-hosted on low-egress OCI/Hetzner OR Cloud `$0/$50/$500` validation `NN14`), `Colyseus`/`Nakama` (`MIT/Apache-2.0`), `Valkey` (`BSD-3` Redis successor `NN25`), and `Valve GameNetworkingSockets` (`BSD-3` native UDP `NN22`).
   - **Databases & Observability:** `PostgreSQL` (`MVCC/WAL` core `NN24`), `CockroachDB` (`$0.092/vCPU-hr` Standard multi-region SQL `NN15`), `ClickHouse` (`Apache-2.0` logs `NN17`), and `Prometheus/OpenTelemetry` (`NN26`).

---

## 2. Massive-Scale Workload Analysis (`100` to `100,000,000` Users · `scale_workloads.csv`)

> **Epistemic Clarification:** The `7` scales below (`SWL-100..SWL-100M`) are **synthetic engineering stress envelopes**, NOT forecast adoption milestones (`D0`). They test whether infrastructure grows linearly with **active sessions** or collapses with **registered users**.

| Scale ID & Tier | Reg. Users (`India/LMIC%`) | DAU -> Peak CCU | Reg. Properties (`Peak Occ%` -> Active Rooms) | Shared vCPU-hrs/mo (`Memory GB-h`) | Cold Object Store GB (`DB GB` / `QPS Peak`) | CDN Asset + Sync GB/mo (`Voice SFU Mins/mo`) | Daily BG Jobs |
|---|---|---|---|---|---|---|---|
| `SWL-100` (`Early Lab`) | `100` (`35%`) | `35` -> `9` | `40` (`5.0%` -> `2` active) | `720` (`2,880`) | `5.7` (`1.0` / `18` QPS) | `32` + `9.5` (`9.7k`) | `200` |
| `SWL-1K` (`Closed Alpha`) | `1,000` (`40%`) | `300` -> `60` | `350` (`3.1%` -> `11` active) | `720` (`2,880`) | `52` (`2.6` / `119` QPS) | `277` + `89` (`90.7k`) | `592` |
| `SWL-10K` (`Pilot Hub`) | `10,000` (`45%`) | `2,500` -> `375` | `3,200` (`2.2%` -> `69` active) | `1,409` (`5,635`) | `492` (`23` / `743` QPS) | `2.3k` + `769` (`788k`) | `4,980` |
| `SWL-100K` (`City MVP`) | `100,000` (`48%`) | `22,000` -> `2,640` | `30,000` (`1.6%` -> `480` active) | `10,054` (`40,215`) | `4,725` (`204` / `5.2k` QPS) | `20.3k` + `7.0k` (`7.21M`) | `44,100` |
| `SWL-1M` (`Growth`) | `1,000,000` (`50%`) | `200k` -> `20,000` | `280,000` (`1.3%` -> `3,637` active) | `77,183` (`308,732`) | `45,300` (`1,704` / `39.6k` QPS) | `184.8k` + `68.9k` (`70.6M`) | `402,000` |
| `SWL-10M` (`Global Scale`) | `10,000,000` (`52%`) | `1.8M` -> `162,000` | `2,500,000` (`1.2%` -> `29,455` active) | `630,564` (`2.52M`) | `423,750` (`14,250` / `320k` QPS) | `1.66M` + `620k` (`635M`) | `3.62M` |
| `SWL-100M` (`Planetary`) | `100,000,000` (`55%`) | `16.0M` -> `1.28M` | `22,000,000` (`1.1%` -> `232,728` active) | `5,035,288` (`20.14M`) | `3,945,000` (`122,100` / `2.53M` QPS) | `14.78M` + `5.51M` (`5.64B`) | `32.10M` |

**Three Structural Insights Proven Across `100 -> 100M` (`7` Orders of Magnitude):**
1. **Only `~1.1%–5.0%` of Registered Spaces Ever Occupy Active Compute Simultaneously:** At `100M` registered users (`22M` properties), only **`232,728` spaces** run concurrently in shared pools (`~5.04M vCPU-hrs/mo`), while **`98.9%` sit peacefully in cold object storage (`~3.95 PB`)**.
2. **Global Databases Must Shard by Region & Tenant Below `1M DAU` (`SWL-1M` Hit `~39.6k` QPS Peak):** Beyond `100k–1M` users, single-node primary Postgres saturates under session + ledger writes — necessitating `Vitess/Citus/CockroachDB` regional sharding plus dedicated `ScyllaDB` / `ClickHouse` offloading for chat/telemetry (`Discord NN28` precedent).
3. **India / LMIC `50%–55%` Traffic Dominance Demands Edge Compression & Regional Hubs (`Section 15`):** Keeping `100M` global peers synced across continents at `<80ms` RTT is bounded by the speed of light (~180–250ms Mumbai <-> Virginia). Regional edge clusters (`India/APAC`, `EU`, `Americas`) host 95%+ of local social/retail rooms domestically (`GDPR/India DPDP` residency alignment), syncing only cross-region event rooms and global ownership titles asynchronously across the core control plane.
