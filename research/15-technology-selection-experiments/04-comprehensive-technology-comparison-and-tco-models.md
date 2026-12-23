# 04 · Comprehensive 15-Category Technology Comparison & Decomposed TCO Sensitivity

## 1. Cost Dominance Finding: Compute/RAM vs Voice, CDN, GPU & Staffing

A critical Phase 15 mandate is **quantifying backend compute and RAM savings separately from bandwidth, voice, storage, cloud GPU fallback, licensing, and engineering staffing** so benchmark speedups never distort platform economics. Calling Phase 10's verified algebra (`eval_arch()` on `SWL-1M` = `1M` registered users / `200k` DAU / `5,444` time-averaged CCU + `1.25x` headroom) alongside Phase 14's `SEC-OPS` desk model demonstrates why **media transport and human labor completely overshadow backend language RAM/CPU gains**:

```mermaid
xychart-beta
    title "SWL-1M Monthly Cost Drivers: ARCH-02 ($160.6k) vs ARCH-08 ($123.7k) vs ARCH-06 ($2.56M)"
    x-axis ["Compute+RAM (Language)", "DB Reads/Writes", "CDN+Origin+Sync", "Voice SFU", "Cloud GPU Fallback", "SRE+Safety Ops Overhead"]
    y-axis "Monthly USD ($k)" 0 --> 180
    bar [3.8, 5.5, 20.5, 29.3, 0.0, 92.0]
    line [2.0, 5.5, 2.8, 2.1, 0.0, 104.0]
```

*(Note: `ARCH-06` `100%` Cloud GPU reaches `$1,666k/mo` GPU + `$547k/mo` video = `$2,557.8k/mo` off-chart.)*

- **Backend Language Ceiling (`$3,821/mo` of `$160,622/mo`):** Inside `ARCH-02`, Compute (`$2,674.44`) + Memory (`$1,146.19`) equals **`$3,820.62/mo` (`2.38%` of all-in backend, `5.57%` of direct infra)**. Rewriting low-concurrency TypeScript/Python business APIs into C++/Rust to capture `~75%` of CPU/RAM shaves **at most `~$2,865/mo`**, whereas hiring C++/Rust systems specialists for commerce CRUD adds **`+$15k–$35k/mo` in staffing drag** and slows iteration speed. Therefore, AOT systems languages (`Go` or `Rust/C++`) belong **exclusively in hot stateful simulation/SFU nodes**, leaving commerce, billing, auth, and orchestration in `TypeScript`/`Python`.
- **Voice SFU & Network Egress Dominance (`$49,727/mo` = `30.96%` of `ARCH-02`):** Spatial Voice SFU (`$29,257.93`) + Edge CDN (`$13,977.60`) + Sync Transport (`$6,491.52`) drives **72.5% of direct infrastructure**. Moving from `ARCH-02` to `ARCH-08` (OCI `10 TB` free egress + Hetzner bare compute + Cloudflare Realtime `$0.05/GB` SFU) cuts direct infra by **71.4% (`$68,621.55 -> $19,658.55/mo`)** — saving **17x more cash than any backend programming language rewrite**, provided engineering manages multi-cloud SRE complexity (`+$12k/mo` overhead) and `>55–90ms` Singapore->India routing is mitigated via OCI Mumbai PoP.
- **Safety & Moderation Staff Re-Check (`Phase 14 SEC-OPS`):** Continuous `24/7` `730h/mo` L1/L2 moderation (`SEC-OPS-04` `$49,110/mo` at `250k MAU`, `SEC-OPS-05` `$217,057/mo` at `2M MAU`) exceeds *all direct cloud compute, storage, database, and CDN combined* at medium/large scale — turning marginal Phase 06 `S04` `+$11.83k` FCF negative (`-$4.69k/mo`) until B2B ARPU density (`S13`) covers it.

## 2. Empirical CDN Cache Miss Sensitivity (`P15-AUD-03` Reconciled)

Evaluating `SWL-1M`'s **`184,800 GB/mo`** CDN delivery volume under our measured [`p15_exp_assets_cache`](raw/p15_exp_assets_cache.jsonl) Zipf cache hit curve proves why object storage egress pricing matters materially:

| Edge Cache Scenario (`184,800 GB/mo` CDN Load) | Measured / Assumed Hit Rate | Origin Fill Egress (`GB/mo`) | AWS S3 Origin Cost (`$0.09/GB`) | Cloudflare R2 Origin Cost (`$0.00/GB` *) |
|---|---:|---:|---:|---:|
| Phase 10 `ARCH-03` Target | `85.00%` (Assumed `D0`) | `27,720 GB` | **`$2,495/mo`** | **`$0.00`** |
| P15 Zipf `50%` PoP Working Set (`cap 1000`) | `84.94%` (`mean`) / `84.97%` (`med`) | `27,831 GB` | `$2,505/mo` | `$0.00` |
| **P15 Zipf `17.5%` PoP Working Set (`cap 350`)** | **`73.24%` (Measured)** | **`49,452 GB`** | **`$4,451/mo`** | **`$0.00`** |
| **P15 Mutable URL 15-min TTL (`cap 750`)** | **`53.53%` (Measured)** | **`85,877 GB`** | **`$7,729/mo`** | **`$0.00`** |

*\*Qualifying `NN11`: R2 storage itself increases from `$0.015/GB-mo` (Dec 23, 2026) to `$0.0185/GB-mo` effective `2027-01-01` (`+$175/mo` per `50 TB`), leaving `$0` origin-miss egress overwhelmingly net positive against S3.*

## 3. All 15 Stack Categories — Condensed Build vs Buy vs Reuse Summary

Full row-by-row evidence, licensing (`HTTP 200` checked Dec 23, 2026), reversal conditions, and build-vs-buy trade-offs live in [`technology_comparison_and_tco.csv`](data/technology_comparison_and_tco.csv):

1. **Rendering (`ADR-01`):** **Babylon.js** (`Apache-2.0`) web shell + **Three.js** (`MIT`) lightweight viewer option (**UNDECIDED** low-end winner pending 4GB Android thermal run); **Godot 4** (`MIT`) reserved for optional native companion; **UE5 Cloud Pixel Streaming** rejected universally (`$2.39M/mo` @ 1M).
2. **Asset Pipeline:** **glTF 2.0 + KTX2 + Meshoptimizer/Draco** (`MIT/Apache-2.0`) behind memory-capped ingestion containers + sandboxed **OpenUSD/IfcOpenShell** importers (`Blender` offline external DCC).
3. **Authoring & Sandbox (`ADR-03`):** `80%` declarative JSON/glTF templates Day-1; **`Wasmtime` (`Apache-2.0`) + Linux `cgroups`** (`MemoryLimiter`) for any future arbitrary creator scripting (`WARN-P15-V8-BUFFER` prohibits bare Node worker memory limits).
4. **Backend Languages (`ADR-02`):** **TypeScript (`Node v26`) + Python** for B2B/checkout/ingestion/LTI APIs; **`Go` vs `Rust/C++20`** (**UNDECIDED** pending Go/Rust CI check) strictly isolated to stateful world/SFU loops.
5. **Databases:** Single-region **PostgreSQL** (`double-entry ledger + tenant isolation + revocation_wal`) + **ClickHouse** (`Apache-2.0` logs/metering); **CockroachDB** (`$0.092/vCPU-hr` Standard) deferred until multi-continent writes are funded.
6. **Object Storage & CDN:** **Cloudflare R2** (`$0` egress) or **OCI Object** (`10 TB` free) wrapped behind neutral S3 API + mandatory `SHA-256` immutable URLs.
7. **Cache & Pub/Sub:** **Valkey** (`BSD-3-Clause`, zero Redis SSPL/AGPL license friction) strictly for ephemeral presence and `revocation_epoch` invalidation.
8. **Orchestration & Cloud (`ADR-05`):** Single-region Docker/Compose on OCI Mumbai/AWS `ap-south-1` (`<$10k DAU`) -> **Kubernetes + Agones** + OCI/Hetzner multi-region once worker pool `>50` VMs.
9. **Networking:** Dual-plane **WebRTC DataChannel (UDP)** (`0.067 ms` loopback p95, `p99/max` alerting!) for avatar motion + **HTTPS/WebSocket** for checkout/property leases.
10. **Spatial Voice SFU:** **UNDECIDED** between **Cloudflare Realtime SFU** (`$0.05/GB`, zero ops early) vs **Self-Hosted LiveKit** (`Apache-2.0` on OCI once monthly spend `>$3k/mo`), with strict proximity VAD + free-room duration caps.
11. **Events:** **PostgreSQL Transactional Outbox** Day-1 -> **NATS JetStream** (`Apache-2.0`) before heavyweight Kafka (`BSL Redpanda` avoided).
12. **Identity:** **Keycloak** (`Apache-2.0` OIDC/SAML/LTI 1.3) or Supabase Auth early -> self-hosted OIDC before SaaS MAU tax inflates consumer cohorts (`<18` segregated via institutional LTI SSO).
13. **Observability:** **OpenTelemetry + Prometheus + ClickHouse + Grafana** (`Apache-2.0`), tracking `p99/max` packet jitter & bounded labels (`never` bare `user_id`/`room_id`).
14. **Payments (`ADR-06`):** **Merchant-Direct** own-acquirer deep-links (`PS01` Stripe/Razorpay webhooks w/ HMAC + canonical `GET`) + **PO/LTI** invoicing (`PS07`); Connect/Route held behind legal/KYB clearance (`403` fail-closed).
15. **Security & Privacy Services:** Cloudflare WAF/Turnstile + single-resolve pinned egress proxy (`7/7` SSRF blocked) + **YARA/ClamAV/PhotoDNA API** + per-user KMS crypto-shredding (`O16/O86` ledger integrity).
