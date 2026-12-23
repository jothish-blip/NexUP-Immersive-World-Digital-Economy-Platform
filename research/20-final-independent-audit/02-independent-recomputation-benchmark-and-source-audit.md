# 02 — Independent Recomputation, Benchmark Audit, and Source Verification

**Dataset Links:** [`data/recomputed_decision_math.csv`](data/recomputed_decision_math.csv) · [`data/source_coverage_audit.csv`](data/source_coverage_audit.csv) · [`data/sources.csv`](data/sources.csv)  
**Reproducibility:** All `14` calculations below are recomputed directly from raw scenario inputs inside [`model.py`](model.py) and independently asserted inside [`verify.py`](verify.py).

---

## 1. Independent From-Scratch Recomputation (`MATH-01..14`)

Rather than copying Phase 19 summary outputs, Phase 20 recomputed decision-critical totals directly from lowest-level inputs across Phases `02, 06, 09, 10, 14, 15, 16, 17, 19`:

| Check ID | Metric / Cross-Phase Link | Formula From Raw Disk Inputs | Recomputed | Program Reported | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `MATH-01-ISIC-SUM` | `419` ISIC Conservation (`P02/07/13/17`) | `sum(isic_class_count)` in `17/ap01_ap17_global_coverage.csv` | `419` | `419` | `EXACT_MATCH` |
| `MATH-02-CCU-LITTLE` | `SWL-1M` Little's Law True CCU | `8,400,000 * 28.0 / 43,200.0` (`* 1.25`) | `5444.44` (`6805.56`) | `5444.44` (`6805.56`) | `EXACT_MATCH` |
| `MATH-03-VOICE-RATE` | `Opus+VAD+TURN` Effective MB/min & SFU GB | `0.36 * 1.45 * 1.15` (`* 70.56M mins / 1000`) | `0.6003` (`42357.168 GB`) | `0.6003` (`42357.168 GB`) | `EXACT_MATCH` |
| `MATH-04-SCENE-WIRE` | Scene Wire Cap (Provisional Budget) | `25.0 MB * (1 - 0.12 local cache)` | `22.0` | `22.0` | `EXACT_MATCH` |
| `MATH-05-S04-SEC04` | Reconciled `S04` w/ 24/7 `SEC-OPS-04` | `11,834.3792 - 16,521.0` | `-4686.62` | `-4686.62` | `EXACT_MATCH` |
| `MATH-06-MINOR-SURGE` | Free Minor Traffic T&S Drain (`SEC-OPS-08`) | `(145,084.0 / 45,000.0) * 100` | `322.41%` | `322.41%` | `EXACT_MATCH` |
| `MATH-07-GPU-COLLAPSE` | `45%` L4 Cloud GPU FCF Collapse (`S06`) | `company_scenarios.csv S06 FCF` | `-6538320.8` | `-6538320.8` | `EXACT_MATCH` |
| `MATH-08-MOR-ESCROW` | MoR + RTO + Clawback Drain (`S09+SEC-OPS-10`) | `-187,809.559 - 41,240.08` | `-229049.64` | `-229049.64` | `EXACT_MATCH` |
| `MATH-09-RES02-VS-04` | US vs India 12-Mo Zero-Rev Burn Ratio | `1,405,667.76 / 325,787.32` | `4.31x` | `4.31x` | `EXACT_MATCH` |
| `MATH-10-STAGE1-BUILD` | India Stage-1 `8`-Mo Build Midpoint Cash | `37,600.0 + 8 * 24,015.61` | `229724.88` | `229724.88` | `EXACT_MATCH` |
| `MATH-11-M1-20-CUM` | Cumulative M1–20 Capital (`Stage 0+1+2`) | `20,428 + 229,724.88 + 289,490.08` | `539642.96` | `539642.96` | `EXACT_MATCH` |
| `MATH-12-ARCH02-08` | Client-First Direct Infra @ 1M Users | `ARCH-08 OCI+R2` .. `ARCH-02 AWS+R2` | `19658.55..68621.55` | `19658.55..68621.55` | `EXACT_MATCH` |
| `MATH-13-HS02-WARM` | Warm 24/7 Home RAM vs Hibernated State | `424,108.6003 / 7,746.5503` | `54.75x` | `54.75x` | `EXACT_MATCH` |
| `MATH-14-P15-RAW-SHA` | Phase 15 Immutable JSONL SHA-256 Digest | `sha256(p15_exp_lang_pack.jsonl)[:16]` | `d72bc4016c8a7fcf` | `d72bc4016c8a7fcf` | `VERIFIED_IMMUTABLE_BYTE_MATCH` |

---

## 2. Phase 15 Raw Telemetry & Hardware Audit (`AUD20-06`)

Independent filesystem verification of [`research/15-technology-selection-experiments/raw/`](../15-technology-selection-experiments/raw/) confirms **all `7` artifacts (`6` JSONL logs totaling `102` runs + `p15_summary.json`) match [`manifest_sha256.json`](../15-technology-selection-experiments/raw/manifest_sha256.json) byte-for-byte**:

- **Language & Spatial Scaling Pack ([`p15_exp_lang_pack.jsonl`](../15-technology-selection-experiments/raw/p15_exp_lang_pack.jsonl), `72` runs, `SHA-256 prefix d72bc4016c8a7fcf`):** Zero `world_hash` parity mismatches across Python, Node, and C++20 (`100` to `1,000` rooms; `99.55%` AoI bandwidth reduction). At `1,000` rooms, measured `tick_p95_ms` mean was **C++20 `-O3` (`clang++ 21`) `1.2679 ms`** (`p99 1.3778 ms`, `2.55 MB` RSS) vs **Node `v26` `2.2021 ms`** (`p99 3.6631 ms`, `130.42 MB` RSS) vs **Python `3.15` `6.9604 ms`** (`p99 7.3285 ms`, `19.90 MB` RSS); at `300` rooms: `0.3245 ms` / `0.7546 ms` / `1.9817 ms` `p95` respectively. **Hard Audit Limit:** `go`, `rustc`, `docker`, and `dotnet` binaries were absent on the Mac host—meaning **`ADR-02` cannot close** without Linux CI benchmarks.
- **Network Tail Loss & Revocation ([`p15_exp_net_loss.jsonl`](../15-technology-selection-experiments/raw/p15_exp_net_loss.jsonl), `6` runs, `SHA-256 prefix 0cff7869b9b8e444`):** Across `200` loopback packets (`mean 8.8` injected drops), UDP loopback `p95` held **`0.0663 ms`** (`max 0.1433 ms` mean) while TCP loopback `p50` (`0.0402 ms`) spiked to **`tcp_max_ms 65.1211 ms` mean** (`65.1529 ms` peak)—demonstrating empirically why `p95` averages hide HoL stalls. Local revocation cutoff averaged `0.0067 ms` (`HTTP 403` blocked stale token); **real WAN cellular NAT/TURN remains unmeasured**.
- **Tenant & Runtime Sandbox Isolation ([`p15_exp_sandbox_sec.jsonl`](../15-technology-selection-experiments/raw/p15_exp_sandbox_sec.jsonl), `6` runs, `SHA-256 prefix 7d0e1a05d1a75d43`):** Node `--max-old-space-size` caught JS heap exhaustion (`js_heap_oom_ms 54.2417 ms` mean), while off-heap `Buffer` allocations bypassed V8 heap limits until external watchdog kill (`buf_external_bypass_watchdog_ms 169.0435 ms` mean) and busy-loop watchdog fired at `38.1015 ms` mean; benign sibling execution finished in `7.2455–8.3843 ms`. Note: **OS Linux `cgroups v2` and Wasmtime sandboxing remain unexecuted until Linux CI**.
- **Hibernated Wake, Singleflight & WAL DR ([`p15_exp_wake_dr.jsonl`](../15-technology-selection-experiments/raw/p15_exp_wake_dr.jsonl), `6` runs, `SHA-256 prefix af3d11e2fd1c7940`), Asset/Zipf Cache ([`p15_exp_assets_cache.jsonl`](../15-technology-selection-experiments/raw/p15_exp_assets_cache.jsonl), `6` runs, `e6d04d31202598c4`), & Payment Idempotency ([`p15_exp_pay_ledger.jsonl`](../15-technology-selection-experiments/raw/p15_exp_pay_ledger.jsonl), `6` runs, `48ad6b0cad5cbdfa`):** `200` SQLite room wakes averaged `2.955 ms` vs `5.213 ms` gzip; singleflight collapsed `50` stampede loads to `1`; WAL DR (`0.2743 ms`) eliminated `5` stale reinstatements; vertex quantization+zlib saved `87.13%` bytes (`540,000 B -> 69,485 B`) with `84.94% -> 65.30%` Zipf cache hits (`53.49%` mutable); and `1,000` duplicate checkouts booked `10` balanced entries (`1 HTTP 200 / 99 HTTP 409` lease race, `401` tampered HMAC, `403` unverified KYB, `601.31 ms` ERP timeout quarantine).
- **Blocked Client Hardware:** Zero physical `<$145` `4 GB` Android phones, zero `iOS WKWebView` (`200–350 MB` Jetsam threshold), and zero Smart TV tests ran. All mobile/TV performance targets (`<=22 MB`, `<=2.0 s` wake) carry `PROVISIONAL` status.

---

## 3. Source Coverage & Live `2026-12-23` Curl Verification (`AUD20-05`)

Direct `curl -sL` HTTP status probes run on **`2026-12-23`** tested representative foundational, regulatory, financial, and experimental citations:

| Outcome | Count | Live Probed URLs & Publishers | Audit Conclusion |
| :--- | :---: | :--- | :--- |
| **`HTTP 200 OK`** | `9` | **W3C WCAG 2.2** · **MeitY DPDP Act 2023 PDF** · **1EdTech LTI v1.3** · **AoIR Ethics 3.0** · **Cloudflare R2 Pricing** · **DPIIT SISFS Portal** · **Kohavi ExperimentGuide** · **NN/g 5-Users** · **Evan Miller** | Primary public standards, India grant portal, cloud egress docs & research methodology refs confirmed live |
| **`HTTP 403 WAF`** | `3` | **US BLS Software Developers OOH** · **US BLS ECEC** · **US HHS OHRP Belmont Report** | Gov anti-bot Cloudflare/Akamai WAF blocks headless `curl` (`NOT` dead 404); retained cleanly with transparent `403_WAF_LOGGED` status |

Across [`data/source_coverage_audit.csv`](data/source_coverage_audit.csv) (`SRC-COV-01..08`), historical `28` broken `404` URLs from Phase 04 plus excluded rows `131` (`NPCI`) and `619` (`Ofgem`) remain formally quarantined per Phase 05 §3 (`AUD20-03` confirmed zero lingering active citations across Phases `06–20`).

> [!NOTE]
> Live `HTTP 200` confirmation verifies **document availability only**. It never proves statutory compliance (`§194-O`/RBI/DPDP/COPPA/EAA legal counsel required) and never upgrades `D0` NexUP demand to `D6–D8`.
