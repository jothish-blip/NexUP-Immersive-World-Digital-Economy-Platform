# 02 · Backend Language Matched Benchmarks, Room Packing & Creator Sandbox Isolation

## 1. Matched Multi-Language Room-Packing Benchmark (`P15-EXP-LANG-PACK` · `EXP_B01`, `EXP_B03`)

To avoid anecdotal backend language claims, three matched implementations — [`bench_lang_sim.cpp`](harness/bench_lang_sim.cpp), [`bench_lang_sim.mjs`](harness/bench_lang_sim.mjs), and [`bench_lang_sim.py`](harness/bench_lang_sim.py) — executed identical `20 Hz` (`50 ms` frame budget) shared-room physics updates (`100`, `300`, `500`, and `1,000` rooms × `10` actors = `1,000` to `10,000` active actors, `200` ticks each) plus a `1,000`-actor single-plaza spatial interest-grid AOI check (`20` ticks).

### Critical Compiler/Precision Discovery (`X09` Extension)

During validation, default `clang++ -O3` produced a different 64-bit FNV-1a final state hash (`6659abce6be208a3`) than Node.js V8 and Python `3.15.2` (`1030e5aeeb472643`) despite identical initial coordinates and packet counts (`620,066` AOI checks), because Apple Clang `-O3` applies default FP contraction (`fmadd`) to `a.x += a.vx * 0.05`. Recompiling with `-ffp-contract=off` restored **0/20 bit-exact `world_hash` mismatches** across C++, Node, and Python ([`raw/p15_summary.json`](raw/p15_summary.json)), extending historical failure `X09` with concrete compiler-flag evidence against heterogeneous client-side lockstep.

### Measured Performance & Memory Footprint (Medians Across 5 Fresh Subprocesses + 1 Warm-Up)

| Rooms (Actors @ 10/room) | Language / Runtime | Tick `p95` (ms) | Tick `p99` (ms) | 200-Tick Wall (ms) | Peak RSS (MB) | Verdict vs `50 ms` Frame Budget |
|---|---|---:|---:|---:|---:|---|
| **100** (`1,000`) | **C++20 (`clang -O3 -ffp-contract=off`)** | **0.0844** | **0.1021** | **14.82** | **1.625** | PASS (`0.17%` of 50ms budget) |
| **100** (`1,000`) | Node.js `v26.13.1` (V8 JIT) | 0.3319 | 0.5343 | 36.91 | 67.094 | PASS (`41.3x` RSS of C++) |
| **100** (`1,000`) | Python `3.15.2` (CPython) | 0.6592 | 0.6961 | 126.82 | 16.000 | PASS |
| **300** (`3,000`) | **C++20 (`clang -O3 -ffp-contract=off`)** | **0.3238** | **0.3726** | **57.87** | **1.844** | PASS (`1.69x` faster wall, `41.2x` less RAM vs Node) |
| **300** (`3,000`) | Node.js `v26.13.1` (V8 JIT) | 0.7923 | 1.4149 | 97.99 | 76.000 | PASS (`0.79 ms` << `25 ms` room budget) |
| **300** (`3,000`) | Python `3.15.2` (CPython) | 1.9665 | 2.2489 | 383.30 | 16.594 | PASS (`6.62x` slower wall vs C++) |
| **500** (`5,000`) | **C++20 (`clang -O3 -ffp-contract=off`)** | **0.5900** | **0.6188** | **109.49** | **2.062** | PASS |
| **500** (`5,000`) | Node.js `v26.13.1` (V8 JIT) | 0.9780 | 1.7725 | 155.91 | 79.594 | PASS |
| **500** (`5,000`) | Python `3.15.2` (CPython) | 3.4807 | 3.7779 | 675.80 | 17.297 | PASS (`~11.6x` slower p95 vs C++) |
| **1,000** (`10,000`) | **C++20 (`clang -O3 -ffp-contract=off`)** | **1.2640** | **1.3055** | **239.75** | **2.562** | PASS (`33.4x`–`82.6x` lower RSS than Node!) |
| **1,000** (`10,000`) | Node.js `v26.13.1` (V8 JIT) | 1.7937 | 3.1314 | 329.10 | **85.547** *(max **211.641**)* | PASS CPU yet GC Map churn spiked RSS to `211.6 MB` |
| **1,000** (`10,000`) | Python `3.15.2` (CPython) | 6.9670 | 7.3218 | 1,365.51 | 19.844 | PASS (`5.5x` slower p95 than C++; saturates w/ real I/O) |
| **Go / Rust / C# / Java** | *Local Compiler Check* | `BLOCKED` | `BLOCKED` | `BLOCKED` | `BLOCKED` | Zero local toolchain (`BLK-COMP-GO-RUST`) |

- **Dense Crowd Spatial Grid AOI (`EXP_B03` / `NN29`):** Inside one `1,000`-actor concert/plaza room, naive $O(N^2)$ broadcast emitted **`11,988,000` bytes/tick** (`~240 MB/s` @ 20 Hz), whereas the `3x3` spatial cell AOI filter reduced traffic identically across all three runtimes to **`53,304–54,768` bytes/tick (`99.55%` reduction)**.
- **Selection-Bias & Fleet-Sizing Caution (`P16-AUD-03`):** Local single-process memory loops omit kernel `epoll/kqueue` socket framing, protobuf/JSON packet encoding, Linux Docker cgroup memory contention, collision physics, and external database RTT. Phase 15 results measure **pure single-node CPU math & spatial-grid traversal ceiling only** — they CANNOT independently size multi-node backend SRE headcount or production worker density without live network IO load tests (`BLK-NET-WAN-CLOUD-GPU`). Even so, V8 GC spikes (`211.6 MB` RSS max at `1,000` rooms vs C++ `2.56 MB`) demonstrate why dense stateful simulation favors AOT systems runtimes (`C++`, `Rust`, or `Go` pending Linux CI validation) over Python/Node.

## 2. Creator Script Sandbox, Wasm Watchdog & SSRF Containment (`P15-EXP-SANDBOX-SEC`)

Executed in [`bench_sandbox_sec.mjs`](harness/bench_sandbox_sec.mjs) (`EXP_E09`, `EXP_B17`, `STEST-01`, `STEST-13`, `STEST-14`, `5/5` measured runs):

1. **MVP Wasm Execution & Loop Watchdog (`RTOL-04`):** A valid binary `(module ... calc)` completed `50,000` calls in **`8.3909 ms` median** (`exact 1252075000`); an adversarial infinite-loop Wasm binary was forcefully terminated by the host watchdog in **`38.2408 ms` median (`38.3748 ms` max — well inside `50 ms`)** while a sibling benign room worker executed concurrently in **`7.2114 ms` median**.
2. **Critical Security Discovery — V8 `maxOldGenerationSizeMb` Bypass (`WARN-P15-V8-BUFFER`):**
   - Pure JS heap spray (`new Array`/string bloat) inside an isolated `worker_threads` instance triggered `ERR_WORKER_OUT_OF_MEMORY` cleanly in **`53.2608 ms` median**.
   - **HOWEVER**, external `Buffer.alloc(4MB)` backing store allocations **bypassed `maxOldGenerationSizeMb: 24` completely** and continued allocating RAM until the external `150 ms` execution timer terminated the worker (`169.0765 ms` median). This provides concrete local proof that Node `worker_threads` alone MUST NOT run untrusted multi-tenant creator code without OS Linux `cgroups` RSS limits and Wasmtime's linear-memory `MemoryLimiter`!
3. **DNS Rebinding SSRF & Spec Tampering (`STEST-13`, `STEST-14`):** Double-DNS lookup negative control (`93.184.216.34` -> `169.254.169.254`) hit the mock internal IMDS endpoint on `5/5` unpatched runs, while single-resolve CIDR validation pinned directly to the resolved IP blocked **`7/7` SSRF targets** (`127.0.0.1`, `169.254.169.254`, `::ffff:169.254.169.254`, RFC1918, `::1`, `fe80::1`). Tampered SKU price manifests failed server `HMAC-SHA256` verification on `5/5` runs.
