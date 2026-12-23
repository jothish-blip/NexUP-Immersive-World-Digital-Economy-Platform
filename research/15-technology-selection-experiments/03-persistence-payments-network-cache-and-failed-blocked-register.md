# 03 · Persistence, Loopback Ledger Idempotency, Network Tail Loss, CDN Cache & Failed/Blocked Tests

## 1. Cold Property Wake, Stampede Protection & Disaster Recovery (`P15-EXP-WAKE-DR`)

Executed in [`bench_wake_and_dr.py`](harness/bench_wake_and_dr.py) across `1,000` seeded dormant properties (`EXP_B02`, `EXP_B06`, `EXP_H10`, `EXP_B12`, `STEST-02`):

- **Dormant Hydration Latency (`local SSD NVMe proxy`):** Hydrating `200` randomly sampled compressed snapshots from SQLite WAL (`PRAGMA synchronous=NORMAL`, `zlib level 6`) achieved **`0.0141 ms` p50 (`0.0168 ms` p95)** vs **`0.0267 ms` p50 (`0.0278 ms` p95)** for individual `.json.gz` files. Because local NVMe APFS caching removes network object-fetch latency (`~30–180 ms` WAN RTT to Cloudflare R2/S3 in production), real cold wakes remain bounded primarily by network fetch + client glTF transfer rather than local SQLite deserialization.
- **Single-Flight Burst Protection (`EXP_B06`):** Under a `50`-thread barrier storm requesting one cold room simultaneously, the unguarded control triggered **`50` redundant loads** while single-flight lock coalescing reduced execution to **`1` load (`5/5` runs)**.
- **`STEST-02` Disaster Recovery Regression Verification (`O87`):** Restoring pre-incident `backup_T0` directly (negative control) silently reinstated **`5/5` terminated staff accounts**, whereas replaying the segregated `revocation_wal` BEFORE opening traffic took **`0.2746 ms` median** and achieved **`0/5` unauthorized logins (`5/5` `HTTP 403`)**.

## 2. Loopback Payments, Double-Entry Ledger, Leases, ERP Circuit Break & KYB (`P15-EXP-PAY-LEDGER`)

Executed over genuine local `127.0.0.1` HTTP TCP sockets (`http.client` -> `socketserver.ThreadingMixIn`) + SQLite WAL ACID ledger in [`bench_payments_and_ledger.py`](harness/bench_payments_and_ledger.py) (`$0` real funds):

- **Payment Idempotency & Accounting Parity (`EXP_B09`, `EXP_I01`, `STEST-03`):** `1,000` concurrent burst checkout requests across `20` threads (`10` unique orders × `100` retries, `203.59 ms` median total wall, **`3.989 ms` p50**, **`4.450 ms` p95**) generated strictly **`10` unique booked charges** with **`Sum(Debits) == Sum(Credits) == 19,990` cents (`0` double charges across `5/5` runs)**.
- **Webhook Spoofing & Out-of-Order Safety (`EXP_I02`):** Tampered HMAC-SHA256 payloads returned **`HTTP 401`**, and out-of-order `charge.succeeded` webhooks arriving on an already-refunded mock order queried canonical PSP `GET` state and blocked shipment (`fulfill = False` on `5/5` runs).
- **Concurrency & Degradation Resilience (`EXP_H07`, `EXP_B08`, `EXP_I03`, `EXP_I05`, `EXP_I07`):** A `100`-thread concurrent lease barrier yielded strictly **`1` `HTTP 200` winner + `99` `HTTP 409` rejections**. During a simulated `2.5s` hung mock merchant ERP endpoint, checkout failed gracefully to offline verification within **`601.292 ms` median** while the concurrent `20 Hz` world loop stayed bounded at **`<= 0.1032 ms` max tick (`<25 ms`)**. KYB verification blocked unverified payouts (`HTTP 403`), quarantined `$400.00` (`40,000` cents) disputed funds, and released `$540.00` cleanly.

## 3. Preserved Mixed/Borderline Outcomes: Network Tail Loss (`P15-EXP-NET-LOSS`) & Zipf CDN Cache (`P15-EXP-ASSETS-CACHE`)

Per Phase 15 rules requiring strict preservation of negative and borderline observations:

- **Packet Loss HoL Alerting Trap (`P15-EXP-NET-LOSS` · [`raw/p15_exp_net_loss.jsonl`](raw/p15_exp_net_loss.jsonl)):** Across `5` runs (`4–14` dropped packets out of `200`), loopback UDP stayed at **`0.0666 ms` p95 (`0.1383 ms` max)**. On `1/5` runs (`14/200` drops = `7%`), TCP HoL stalled `p95` to `65.07 ms` (`PASS` vs `>50 ms` HoL delta); however on **`4/5` runs (`4–9/200` drops = `2–4.5%`), `tcp_p95_ms` read `0.064–0.088 ms` (`FAIL` on `p95` detector)** EVEN THOUGH **`tcp_max_ms` STILL spiked to `65.10–65.15 ms` on `5/5` runs (`375x–515x` slower than UDP)!** *Engineering conclusion:* real-world telemetry monitoring ONLY `p95` misses `2–4.5%` cellular HoL freezes; NexNodes observability MUST alert on **`p99/max` percentiles**. Meanwhile local `revocation_epoch` broadcast terminated active access in **`0.0064 ms` median** and stale offline queues returned `HTTP 403` (`STEST-04`).
- **CDN Edge Cache `85%` Target Knife-Edge (`P15-EXP-ASSETS-CACHE` · [`raw/p15_exp_assets_cache.jsonl`](raw/p15_exp_assets_cache.jsonl)):** While binary `float32 -> int16 + zlib` compressed test geometry by **`87.13%` (`540,000 B -> 69,484 B`)**, decompression bomb & magic-byte checks blocked `5/5` adversarial payloads, `50`-tenant SQLite queries had `0` cross-tenant leaks, L1 template takedown preserved L3/L4 records (`STEST-11`), and per-user DEK crypto-shredding kept double-entry tax records balanced (`5,000 == 5,000` `STEST-07`), **Zipf (`α = 1.05`, `2,000` objects) `10,000`-request edge cache simulation failed Phase 10's `85%` assumption at smaller PoP capacities:**
  - `10%` PoP capacity (`200` objects): **`65.54%` median hit rate**
  - `17.5%` PoP capacity (`350` objects): **`73.24%` median hit rate**
  - `37.5%` PoP capacity (`750` objects): **`82.25%` median hit rate**
  - `50%` PoP capacity (`1,000` objects): **`84.97%` median / `84.94%` mean (`84.41%–85.40%` — missed `85.0%` on `4/5` repeats!)**
  - **Mutable URL 15-min TTL (`cap 750`):** Collapsed cleanly to **`53.53%` median** (`1.8x–3.1x` origin-miss amplification).

## 4. Complete Failed & Blocked Register

Full lineage of ALL `9` failed/warn/blocked entries is normalized in [failed_and_blocked_tests.csv](data/failed_and_blocked_tests.csv):

| ID | Category | Concrete Blocker or Observed Failure | Next Unblocking Protocol |
|---|---|---|---|
| `FAIL-HIST-X07` | Historical Fail Preserved | Distributed micro-AI worker split (`0.0848 ms`) lost `>34x` vs local (`0.00246 ms`) | Restrict async remote inference to slow/heavy asset tasks |
| `FAIL-HIST-X09` | Historical + P15 Precision | `12/24` solver configs failed tolerances; `-O3` FMA drifted C++ hash until `-ffp-contract=off` | Lock server authority; ban cross-CPU lockstep |
| `FAIL-P15-NET-P95` | Local Tail-Metric Trap | `4/5` runs at `2–4.5%` drop hid `65.1 ms` TCP HoL stalls inside `p95` | Alert on `p99/max`; execute `tc/netem` WebRTC cellular stall lab |
| `FAIL-P15-CACHE-85` | Cache Hit Borderline | `50%` Zipf PoP working set averaged `84.94%`; `17.5%` yielded `73.24%`; mutable hit `53.53%` | Enforce SHA-256 immutable URLs + `$0`-origin storage (`R2`/`OCI`) |
| `WARN-P15-V8-BUFFER` | Runtime Sandbox Hazard | Node `Buffer.alloc` bypassed V8 `maxOldGenerationSizeMb` until external `169 ms` timer kill | Use Wasmtime `MemoryLimiter` + OS `cgroups` before untrusted scripts |
| `BLK-COMP-GO-RUST` | Missing Host Compilers | `go`, `rustc`, `dotnet`, `javac` absent locally | Run identical `bench_lang_sim` spec (`world_hash 1030e5aeeb472643`) in Linux CI |
| `BLK-HW-ANDROID-IOS-TV` | Physical Device Lab Missing | Zero `4GB` Android (`EXP_G01..09`), iOS `WKWebView` (`EXP_X11`), TV D-pad (`EXP_G11`), XR (`X04`) | Phase 17 Step-0 4-device physical thermal/VRAM/Jetsam lab |
| `BLK-NET-WAN-CLOUD-GPU` | Paid Cloud / WAN Forbidden | Multi-region Mumbai/EU RTT (`EXP_B05`), Cockroach Jepsen (`EXP_B07`), AWS `L4` (`EXP_G12`), Corp NAT (`EXP_X08`) | Staged `<$500` Phase 17 cloud canary + corporate firewall TURN matrix |
| `BLK-HUMAN-A11Y-LEGAL-BIZ` | Human / A11y / Legal Scope | Manual NVDA/VoiceOver (`STEST-10`), IN/US/EU counsel (`LGATE-01..04`), creator/merchant cohorts (`EXP_E01/H02/I09`) | External EAA audit + signed legal memos + closed PS01/LTI pilot |
