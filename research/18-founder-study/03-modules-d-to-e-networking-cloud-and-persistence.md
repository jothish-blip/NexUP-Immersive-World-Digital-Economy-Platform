# 03 · Tier 2 Systems Infrastructure: Modules D & E (`Networking, Cloud & Persistence`)

> **Tier Overview (`~8 Hours`):** Moves from single-device frames to how hundreds or millions of participants share actions, survive cellular packet drops cleanly, keep idle infrastructure cheap, and prevent recovered databases from re-admitting blocked accounts.

---

## Module D · Multiplayer and networking (`Area D` · `~4.0h` · Phases `07, 10, 12, 15`)

1. **Prerequisites:** Areas A–C (`Frames, Simulation Ticks, Scene State`).
2. **Beginner-Friendly Definitions:**
   - **Authoritative Server (`20 Hz`):** One trusted coordinator updates room rules `20` times/sec (`50 ms/tick`) so rogue clients cannot spoof prices, object locations, or access.
   - **Spatial Interest Grid (`AOI`):** Dividing a room into cells so each user receives movement packets ONLY from their immediate `3×3` local neighborhood instead of all `1,000` peers.
   - **TCP Head-of-Line (`HoL`) Blocking vs UDP (`WebRTC DataChannel`):** TCP stalls EVERY message waiting for one lost packet (`freezing avatars on cellular trains`), whereas UDP delivers fresh position ticks immediately while leaving checkout/bookings cleanly on reliable HTTPS/TCP.
   - **Tail Latency (`p95` vs `p99`/`max`):** Averages and even `p95` can look spotless while the worst `5%`–`1%` of requests suffer multi-second freezes (`HoL` spikes).
   - **`Opus + VAD + TURN`:** Efficient voice codec (`48 kbps`) paired with Voice Activity Detection (`only sending audio when someone actually speaks`) and NAT Traversal relay (`TURN` when firewalls block direct UDP).
3. **Mechanism (`Dual-Channel Split + AOI Culling`):** User movement (`ephemeral`, stale after `50 ms`) travels on unreliable **WebRTC UDP DataChannels** culled by a `3×3` spatial grid; checkout, grades, and lease edits travel on reliable idempotent HTTPS/TCP; on mobile `4G -> Wi-Fi` hops or Android Doze, clients send their last accepted revision (`OCC rev N`) to sync missed room deltas in one burst without reloading the scene.
4. **Annotated Diagram:**

```mermaid
flowchart LR
    ACT["Client Action"] --> SPLIT{"Channel Class"}
    SPLIT -->|"Transient Pointer / Avatar Motion (20Hz)"| UDP["WebRTC UDP DataChannel + 3x3 AOI Grid (-99.55% Bytes)"]
    SPLIT -->|"Orders / Leases / Access Revokes"| TCP["Reliable Idempotent HTTPS -> PostgreSQL ACID"]
    UDP -->|"Cellular 2-4.5% Drop"| SAFE["Fresh Next Tick Arrives (p95=0.07ms UDP vs 65.1ms TCP Max HoL!)"]
```

5. **Source-Linked Examples (`[PHASE 15 TELEMETRY + P10 AUDIT]`):**
   - **`O(N^2)` vs AOI (`Phase 15 EXP_B03`):** Inside one `1,000`-actor concert/plaza, naive full broadcast emitted **`11,988,000` B/tick** (`~240 MB/s` at `20 Hz`), while the spatial `3×3` cell grid dropped egress to **`53,304–54,768` B/tick (`99.55%` bandwidth reduction)** identically across C++, Node, and Python.
   - **`p95` Monitoring Trap (`Phase 15 P15-EXP-NET-LOSS`):** At `2%–4.5%` packet drops (`4–9/200` packets), `tcp_p95_ms` read `0.064–0.088 ms` (`4/5` runs looked green!), YET `tcp_max_ms` STILL spiked to **`65.10–65.15 ms` (`375×–515×` slower than UDP `0.138 ms` max)**. NexNodes MUST trigger alerts on **`p99/max`**, never `p95` alone.
   - **Audited Voice Math (`Phase 10 P10-AUD-02`):** Naive unmuted PCM/bitrate comment (`45 KB/s = 2.7 MB/min`) was repaired into **`Opus 48 kbps` (`0.36 MB/min`) × `1.45` VAD fan-out + `15%` NAT TURN double-relay = `0.6003 MB/min`** (`42,357 GB/mo` at `SWL-1M`).
6. **Negative Evidence:** Unthrottled free voice rooms in Phase 09 (`HS01`) drove `\$4,700+/mo` SFU relay burn on zero-revenue consumers; forcing `100%` of crowds into `1` single lockstep simulation (`EVE TiDi`) collapses real-time responsiveness globally.
7. **Quantitative Worked Example (`[AUDITED P10 ARCH-02]`):** `5,444.44` true average concurrent users × `1.25` headroom at `8.4M` monthly sessions (`28` min avg) yields `70.56M` spoken voice minutes (`42,357 GB/mo` under `0.6003 MB/min`). Ignoring VAD (`2.70 MB/min`) inflates voice volume to `190,512 GB/mo` — `4.5×` higher!
8. **Trade-Offs:** `WebRTC UDP` low latency vs corporate firewall UDP blocking (forcing TCP/`TLS 443` TURN fallback `EXP_X08`), and regional latency (`<80ms` Mumbai PoP vs cross-continental `200ms+` ocean lag forcing regional shards).
9. **Practical Exercise (`LAB-02`):** Inspect [`bench_net_loss_and_revocation.py`](../15-technology-selection-experiments/harness/bench_net_loss_and_revocation.py) and its raw log (`p15_exp_net_loss.jsonl`). Identify why monitoring `p95` let `4/5` cellular loss runs pass despite `65 ms` freezes.
10. **Expected Answer & Rubric:** Packet loss sits in the upper `5%` (`>p95`), so `95%` of sequential frames look instantaneous right beside multi-millisecond HoL buffer freezes; alerting on `p99/max` exposes cellular stalls cleanly.
11. **Knowledge Check & Founder Decision:** See [`Q-D1..Q-D2`](08-practical-labs-assessments-rubrics-and-glossary.md#area-d). Decide between keeping unrestricted open voice across free social tiers vs applying VAD/DTX + `15`-min free-room caps (`HS01`).

---

## Module E · Cloud and distributed systems (`Area E` · `~4.0h` · Phases `10, 15`)

1. **Prerequisites:** Area D (`Packets, Server Authority, Channels`).
2. **Beginner-Friendly Definitions:**
   - **Shared Compute Pool vs Dedicated Containers:** Packing `300+` lightweight dormant-to-active rooms inside one shared worker OS process vs spinning `1` isolated VM/container per user (`30×–50×` cost gap).
   - **Single-Flight Lock Coalescing:** When `50` students click one cold classroom link at `09:00:00`, loading the snapshot cleanly `ONCE` (`49` waiters reuse that `1` load) instead of hammering the database `50×`.
   - **Monotonic Fencing Token:** Strictly increasing integer issued by the primary database (`Token 42 -> Token 43`) rejecting stale delayed writes from paused or partitioned servers (`never trust NTP wall clocks!`).
   - **`revocation_WAL` Pre-Open Replay:** Re-running access ban/offboarding records captured *after* a backup snapshot (`T0 -> T1`) strictly BEFORE admitting traffic to a restored DB (`O87`).
3. **Mechanism (`Sleeping Millions Without Going Broke`):** At `100M` scale (`SWL-100M`, `22M` spaces), `98.94%` of rooms stay sleeping on cheap object storage (`R2 \$0.015–\$0.0185/GB-mo`). Only **`232,728` active rooms (`1.06%`)** occupy live RAM across regional worker pools (`OCI Mumbai` / edge). If `Cloudflare R2` serves assets directly via immutable `SHA-256` hashes, CDN PoP cache misses pay **`\$0` origin egress**, neutralizing unpredictable edge-cache miss spikes.
4. **Annotated Diagram:**

```mermaid
flowchart TD
    B["Disaster Recovery: Restore DB Backup (T0)"] --> WAL["Mandatory Step: Replay Post-T0 revocation_WAL (0.27ms Local Proxy)"]
    WAL -->|"Banned Staff & Revoked Tokens Blocked First!"| OPEN["Unlock Production Traffic -> Stale Logins Fail HTTP 403"]
    B -.->|"UNSAFE NEGATIVE CONTROL (Bypass WAL)"| BREACH["5/5 Terminated Employees Re-Admitted Instantly (STEST-02 FAIL)!"]
```

5. **Source-Linked Examples (`[PHASE 10 + PHASE 15 TELEMETRY]`):**
   - **Infrastructure Arbitrage (`Phase 10 ARCH-01..08`):** Naive dedicated containers at `SWL-1M` cost **`\$3,481,040/mo`**; pooled AWS + R2 (`ARCH-02`) costs **`\$68,622/mo`** (`\$0.0082/session`); OCI + 10 TB free + R2 arbitrage (`ARCH-08`) drops direct infra to **`\$19,659/mo`** (excluding `\$88k–\$108k/mo` separated SRE team overhead).
   - **Single-Flight & WAL DR Proof (`Phase 15 P15-EXP-WAKE-DR`):** Under a `50`-thread barrier storm, naive loaders triggered **`50` redundant hydrations**, while single-flight coalesced cleanly to **`1` load (`5/5` runs)**; unpatched DR restore (`backup_T0`) re-admitted **`5/5` terminated staff** cleanly blocked (`0/5`) in `0.275 ms` by `revocation_WAL`.
   - **Zipf Cache Miss Cliff (`Phase 15 P15-EXP-ASSETS-CACHE`):** At `17.5%` PoP working set (`350/2,000` objects), cache hit rate dropped to **`73.24%`** (`below Phase 10's 85% target`), and even at `50%` PoP (`1,000` objects) `4/5` runs missed `85.0%` (`84.94%` mean) — while mutable `15`-min URLs collapsed to **`53.53%`**.
6. **Negative Evidence (`Viral Burn` + `P16-AUD-03` Limit):** Viral unmonetized free growth (`ARCH-09`) burns **`\$162,986/mo` infra (`-\$447.6k/mo` full-company FCF)** against `\$45k/mo` rev; AND local NVMe SQLite timings (`0.014 ms` hydration; `1.26 ms` C++ 1k-room loop) omit real WAN RTT (`30–180 ms`), Linux cgroups contention, and packet framing (`cannot size SRE headcount alone`).
7. **Quantitative Worked Example (`[AUDITED P10 SS-R2]`):** Under `SWL-1M` AWS standard origin egress (`\$0.09/GB`), dropping CDN cache hit rate from `85%` to `73.2%` triggers an unexpected origin-miss egress shock (`+\$175.6k–\$297.9k/mo` sensitivity sweep `SS-R2`), whereas immutable `SHA-256` URLs stored on **`Cloudflare R2` (`\$0` origin egress)** keep origin egress charges identically at **`\$0`**.
8. **Trade-Offs:** Single-region `PostgreSQL + Outbox` (`fast <5 ms commits, simple Stage-1 ops`) vs global multi-region Raft (`CockroachDB` adds `30–80 ms` write latency, deferred cleanly until paid enterprise SLAs demand it `ADR-04`).
9. **Practical Exercise (`LAB-02 / LAB-03`):** Inspect [`bench_wake_and_dr.py`](../15-technology-selection-experiments/harness/bench_wake_and_dr.py). Trace why relying solely on an `S3` bucket (`\$0.09/GB`) with mutable `/room/latest.glb` filenames fails under `53.5%` cache misses.
10. **Expected Answer & Rubric:** Mutable paths slash CDN hits (`53.5%`), multiplying origin reads nearly `3×`; immutable `SHA-256` URLs + `\$0`-egress R2 (`ADR-04`) eliminate both stale caches and miss-fee spikes cleanly.
11. **Knowledge Check & Founder Decision:** See [`Q-E1..Q-E2`](08-practical-labs-assessments-rubrics-and-glossary.md#area-e). Decide whether Stage-1 (`MS-1`) uses Kubernetes + CockroachDB + AWS S3 (`pre-scaling complexity`) vs single-region Compose + PostgreSQL + R2 (`ADR-04`).
