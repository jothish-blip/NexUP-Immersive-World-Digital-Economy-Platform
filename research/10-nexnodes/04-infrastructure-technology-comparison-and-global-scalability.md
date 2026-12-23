# 04 · Infrastructure Technology Comparison, Massive-Scale Modeling, and Global Availability

**Phase 10 · 23 December 2026 (Audited & Corrected) · Cloud/Infra Evaluation (`18` Candidates `INF01–18`), 7-Tier Scale Envelopes (`100` to `100M` Users) & Global Regional Strategy (`Section 15`).** Evaluates hyperscalers (`AWS/GCP/Azure`), low-egress/efficiency providers (`OCI/Hetzner/DigitalOcean`), edge runtimes (`Cloudflare R2/DO/Realtime`), WebRTC SFUs (`LiveKit/CF`), SQL/KV engines (`Postgres/CockroachDB/Supabase/Valkey/ClickHouse/ScyllaDB`), and multiplayer orchestration (`Kubernetes/Agones/Nakama/Colyseus/Valve GNS`) — checking real Dec 2026 billing units, deriving Little's Law concurrency and Opus/VAD/TURN media traffic cleanly, and **qualifying future `2027-01-01` price shifts** without selecting a final provider or tech stack.

[18 Infrastructure Candidates CSV](data/technology_comparison.csv) · [7-Scale Workload Envelopes CSV](data/scale_workloads.csv) · [Audit & Correction Register](data/audit_and_correction_register.csv) · [Sources `NN01–NN30`](data/sources.csv)

---

## 1. Authoritative Cloud & Open-Source Technology Audit (`technology_comparison.csv`)

Verifying live billing structures on **23 December 2026 (`NN01–NN30`)** exposes three decisive infrastructure realities:
1. **Effective-Date & Allowance Discipline (`Cloudflare R2 NN11`, `OCI NN08` vs `AWS S3 NN02`):** Today (`2026-12-23`), Cloudflare R2 Standard charges **`$0.015/GB-month` with `$0` egress** — while an **announced rate adjustment to `$0.0185/GB-month` takes effect on `2027-01-01`** for new pay-as-you-go sign-ups. Presenting `$0.0185/GB-mo` without dating it conflates future tariffs with current rates, whereas ignoring `$0` egress misses the far larger cost trap: `AWS S3/CloudFront` internet egress (`$0.085/GB` US -> `$0.109/GB` India `TF05`) costs `>5–7x` more per delivered GB than object storage itself! Wrapping storage cleanly behind standard **S3-compatible APIs** prevents Cloudflare DO vendor lock-in while capturing `$0` origin egress or **Oracle Cloud (`OCI` `NN08`: first `10 TB/month` (`10,000 GB`) free public outbound internet transfer, then `$0.0085/GB`)**.
2. **Geographic PoP Reality Check (`India vs EU/US` `Section 15`):** While `Hetzner Cloud` (`NN10`) delivers unmatched raw Linux VM CPU/bandwidth economics across Germany/Finland/US/Singapore, **Hetzner currently operates ZERO native data centers inside India** — introducing `55–90ms+` extra round-trip hop from Mumbai/Delhi to Singapore! Conversely, **AWS (`Mumbai/Hyderabad`), GCP (`Mumbai/Delhi`), OCI (`Mumbai/Hyderabad`), DigitalOcean (`Bangalore`), and Cloudflare Edge PoPs** serve local Indian users under `<35ms` regional RTT — proving why multi-region hybrid routing outperforms blind single-provider loyalty.
3. **Open-Source Building Blocks Eliminating Lock-In & Licensing Hazards:**
   - **Orchestration:** `Kubernetes + Agones` (`Apache-2.0` `NN18/19`) manages warm-versus-allocated stateful rooms without cloud-proprietary GameLift API lock (`only adopt above ~10k DAU` to avoid premature SRE bloat!).
   - **Voice & Sync:** `LiveKit` (`Apache-2.0` self-hosted on low-egress OCI/Hetzner OR Cloud `$0/$50/$500` validation `NN14`), `Colyseus`/`Nakama` (`MIT/Apache-2.0`), `Valkey` (`BSD-3` Redis successor `NN25`), and `Valve GameNetworkingSockets` (`BSD-3` native UDP `NN22`).
   - **Databases & Observability:** `PostgreSQL` (`MVCC/WAL` core `NN24`), `CockroachDB` (`$0.092/vCPU-hr` Standard multi-region SQL `NN15`), `ClickHouse` (`Apache-2.0` logs `NN17`), and `Prometheus/OpenTelemetry` (`NN26`).

---

## 2. Massive-Scale Workload Analysis (`100` to `100,000,000` Users · Reconciled & Preserved `scale_workloads.csv`)

> **Epistemic & Mathematical Audit Clarification (`P10-AUD-01/02/03`):**
> - The `7` scales below (`SWL-100..SWL-100M`) are **synthetic engineering stress envelopes**, NOT forecast adoption milestones (`D0`).
> - **Little's Law Concurrency (`P10-AUD-01`):** `true_avg_ccu = monthly_sessions × avg_session_min / 43,200` (e.g., `8,400,000 × 28 / 43,200 = 5,444.44 CCU` @ `SWL-1M`, vs the unadjusted `8,400` pre-audit `0.42 × peak` heuristic). An explicit **`1.25×` elastic headroom multiplier** (`6,805.56` provisioned CCU -> `63,677 vCPU-hrs/mo`) is modeled separately while preserving baseline figures (`77,183 vCPU-hrs/mo`) in CSV lineage.
> - **Explicit Voice & Cache Derivation (`P10-AUD-02/03`):** Rather than leaving `45 KB/s -> 2.7 MB/min` vs `0.45 MB/min` ambiguous, `voice_sfu_gb_mo` derives **`48 kbps` (`32 kbps` Opus + `16 kbps` RTP/SRTP/UDP header = `0.36 MB/min` decimal) × `1.45` weighted VAD active speaker fan-out (`0.522 MB/min`) + `15%` NAT TURN double-relay (`0.0783 MB/min`) = `0.6003 MB/min`** (`42,357 GB/mo` @ `SWL-1M` vs `31,752 GB/mo` pre-audit baseline), separately flagging unmuted `45 KB/s` (`2.70 MB/min`, `190,512 GB/mo`) if VAD fails. Scene downloads unify the `<25 MB` initial ceiling with `12%` local browser cache reuse = `22.0 MB/visit` wire transfer (`85%` CDN edge hit vs `15%` origin shield miss).

| Scale ID & Tier | Reg. Users (`India%`) | DAU -> Peak CCU | `true_avg_ccu` -> `1.25×` (`Orig`) | Reg. Props (`Peak%` -> Act) | Corrected vCPU-hrs (`Orig`) | Cold Obj GB (`DB GB` / QPS) | CDN Edge + Miss + Sync GB (`Voice GB` / `No-VAD GB`) |
|---|---|---|---|---|---|---|---|
| `SWL-100` (`Lab`) | `100` (`35%`) | `35` -> `9` | `0.75` -> `0.94` (`3.78`) | `40` (`5.0%` -> `2`) | `720` (`720`) | `5.7` (`1.0` / `18`) | `32.3` + `4.9` + `9.7` (`5.8` / `26.2`) |
| `SWL-1K` (`Alpha`) | `1,000` (`40%`) | `300` -> `60` | `7.00` -> `8.75` (`25.2`) | `350` (`3.14%` -> `11`) | `720` (`720`) | `52` (`2.6` / `119`) | `277` + `41.6` + `90.7` (`54.5` / `245`) |
| `SWL-10K` (`Pilot`) | `10,000` (`45%`) | `2.5k` -> `375` | `60.8` -> `76.0` (`157.5`) | `3.2k` (`2.16%` -> `69`) | `720` (`1,409`) | `492` (`23` / `743`) | `2.31k` + `347` + `788` (`473` / `2.13k`) |
| `SWL-100K` (`MVP`) | `100,000` (`48%`) | `22k` -> `2.64k` | `556` -> `695` (`1,109`) | `30k` (`1.60%` -> `480`) | `6,550` (`10,054`) | `4.73k` (`204` / `5.2k`) | `20.3k` + `3.05k` + `7.21k` (`4.33k` / `19.5k`) |
| `SWL-1M` (`Growth`) | `1,000,000` (`50%`) | `200k` -> `20k` | **`5,444`** -> `6,806` (`8,400`) | `280k` (`1.30%` -> `3,637`) | **`63,677`** (`77,183`) | `45.3k` (`1.70k` / `39.6k`) | `184.8k` + `27.7k` + `70.6k` (**`42.4k`** / `190.5k`) |
| `SWL-10M` (`Global`) | `10,000,000` (`52%`) | `1.8M` -> `162k` | `49,000` -> `61,250` (`68,040`) | `2.5M` (`1.18%` -> `29,455`) | `573,049` (`630,564`) | `424k` (`14.3k` / `320k`) | `1.66M` + `249k` + `635k` (`381k` / `1.71M`) |
| `SWL-100M` (`Planetary`) | `100,000,000` (`55%`) | `16M` -> `1.28M` | `435.6k` -> `544.4k` (`537.6k`) | `22M` (`1.06%` -> `232,728`) | `5,093,265` (`5,035,288`) | `3.95M` (`122k` / `2.53M`) | `14.78M` + `2.22M` + `5.64M` (`3.39M` / `15.2M`) |

**Three Structural Insights Proven Across `100 -> 100M` (`7` Orders of Magnitude):**
1. **Only `~1.06%–5.0%` of Registered Spaces Ever Occupy Active Compute Simultaneously:** At `100M` registered users (`22M` properties), only **`232,728` spaces** run concurrently in shared pools (`~5.09M vCPU-hrs/mo`), while **`98.9%` sit peacefully in cold object storage (`~3.95 PB`)**.
2. **Global Databases Must Shard by Region & Tenant Below `1M DAU` (`SWL-1M` Hit `~39.6k` QPS Peak):** Beyond `100k–1M` users, single-node primary Postgres saturates under session + ledger writes — necessitating `Vitess/Citus/CockroachDB` regional sharding plus dedicated `ScyllaDB` / `ClickHouse` offloading for chat/telemetry (`Discord NN28` precedent).
3. **India / LMIC `50%–55%` Traffic Dominance Demands Edge Compression & Regional Hubs (`Section 15`):** Keeping `100M` global peers synced across continents at `<80ms` RTT is bounded by the speed of light (~180–250ms Mumbai <-> Virginia). Regional edge clusters (`India/APAC`, `EU`, `Americas`) host 95%+ of local social/retail rooms domestically (`GDPR/India DPDP` residency alignment), syncing only cross-region event rooms and global ownership titles asynchronously across the core control plane.
