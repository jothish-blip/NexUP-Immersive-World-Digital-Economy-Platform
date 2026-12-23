# 02 — Independent Recomputation, Benchmark Audit, and Source Verification

**Datasets:** [`data/recomputed_decision_math.csv`](data/recomputed_decision_math.csv) · [`data/source_coverage_audit.csv`](data/source_coverage_audit.csv) · [`data/sources.csv`](data/sources.csv)
**Verification Method:** Every number below is derived directly from lowest-level constituent columns inside [`model.py`](model.py) and checked non-mutatingly inside [`verify.py`](verify.py) with explicit numeric differences (`WITHIN_TOLERANCE`) rather than copied upstream summary totals.

---

## 1. Independent From-Scratch Recomputation (`MATH-01..16`)

| Check ID | Domain & Verification | Raw Derivation From Component Columns | Recomputed | Program Target | Numeric Diff & Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `MATH-01` | `419` ISIC & `AP01–17` Set Symmetry | `Set(P02 class) == Set(P07 isic)` + `P07/13/17 AP01–17` sets | `419` (`sym_diff=0`) | `419` (`sym_diff=0`) | `0` (`WITHIN_TOLERANCE`) |
| `MATH-02` | `SWL-1M` Little's Law True CCU | `8,400,000 * 28.0 / 43,200.0` (`×1.25 = 6,805.56`) | `5444.44` | `5444.44` | `0.0` (`tol=0.01`) |
| `MATH-03` | `Opus+VAD+TURN` Rate & `1M` SFU GB | `(0.36 * 1.45 * 1.15) * 70,560,000 / 1000` | `42357.168` | `42357.168` | `0.0` (`tol=0.005`) |
| `MATH-04` | Scene Wire Cap (Provisional) | `25.0 MB * (1 - 0.12 local cache)` | `22.0` | `22.0` | `0.0` (`tol=0.01`) |
| `MATH-05` | Synced `RES-05 == CF-STAGE-3-GROWTH` | Sum raw 7 `S04` cols `- $2,125` EAA + `SEC04 $49.11k` + `$375` D&O | `466841.62` (`-$5,061.62`) | `466841.62` (`-$5,061.62`) | `diff=0.0/0.0` (`tol=0.01`) |
| `MATH-06` | `SEC-OPS-08` Free Minor Sub-Sum / `$45k` | `(24090+8400+60644+34750+17000+200) / 45000 * 100` | `322.41%` | `322.41%` | `0.0` (`tol=0.01%`) |
| `MATH-07` | `S06` (`45%` L4 + `25%` On) Raw 7-Cost FCF | `rev - (infra+cogs+disp+ts+opex+capex+tax)` | `-6538320.8` | `-6538320.8` | `0.0` (`tol=0.05`) |
| `MATH-08` | `S09` Raw 7-Cost Sum - `SEC-OPS-10` Delta | `S09 raw FCF - SEC-OPS-10 incremental delta` | `-229049.64` | `-229049.64` | `0.0` (`tol=0.05`) |
| `MATH-09` | Founder Existing-HW `RES-00-MINIMAL` | `12 * ((50 + 25 + 50) * 1.15)` (`$0` setup) | `1725.0` | `1725.0` | `0.0` (`tol=0.01`) |
| `MATH-10` | US BLS `$135,980×1.4286` vs India `₹85×1.168` | Raw wage multipliers `(45k+12*RES04)/(37.6k+12*RES02)` | `4.31x` | `4.31x` | `0.0` (`tol=0.01x`) |
| `MATH-11` | Stage-1 Dedup Build (`M5–12` post-Stg0 `$3.5k`) | `($37,600 - $3,500) + 8 * $24,015.61` | `226224.88` | `226224.88` | `0.0` (`tol=0.05`) |
| `MATH-12` | Stages `0–2` Cash (`With Rev` vs `$0`-Rev) | `w/ rev=$536,142.96`; **`$0-rev=$665,673.36`** (`$669.2k` pre-dedup) | `536142.96 / 665673.36` | `536142.96 / 665673.36` | `0.0` (`tol=0.05`) |
| `MATH-13` | `ARCH-02` & `08` `12`-Col Sum (`480k MAU`) | Sum all 12 infra cost columns (`compute..contingency`) | `19658.55..68621.55` | `19658.55..68621.55` | `0.0069` (`tol=0.01`) |
| `MATH-14` | `HS02 / HS01` `7`-Cost Infra Sum Ratio | `sum(HS02 7 sub-infra cols) / sum(HS01 7 cols)` | `54.75x` (`424108.60/7746.55`) | `54.75x` | `0.0` (`tol=0.01x`) |
| `MATH-15` | Phase 15 `7/7` SHA-256 + Raw JSONL Means | Parse `17` warmup vs `85` measured JSONL rows vs summary | `max_diff=0.0 ms (7/7)` | `diff=0.0 / 7/7 SHA` | `0.0` (`tol=0.0001`) |
| `MATH-16` | Phases `07–11` Verified Source Row Total | `15 + 17 + 21 + 30 + 28` rows on disk (`Fixed 81 -> 111`) | `111` | `111` | `0` (`exact=111`) |

---

## 2. Phase 15 Raw Telemetry, Warmup Separation & Host Toolchain Audit (`AUD20-06`)

All `7` files in [`research/15-technology-selection-experiments/raw/`](../15-technology-selection-experiments/raw/) remain untouched on disk and match [`manifest_sha256.json`](../15-technology-selection-experiments/raw/manifest_sha256.json) byte-for-byte (`7/7` exact SHA-256 matches). Direct parsing confirms **`102` total JSONL records split cleanly into `17` `warmup=True` rows and `85` `warmup=False` measured rows**, with `max_diff = 0.0` between raw measured means and `p15_summary.json` across all `12` language-pack groups (`60` measured / `12` warmup) and all `52` suite metrics (`5` measured / `1` warmup per suite):

- **Language & Spatial Scaling (`p15_exp_lang_pack.jsonl`, `12` warmup + `60` measured, SHA-256 `d72bc4016c8a7fcf`):** `0` `world_hash` parity mismatches; `99.55%` AoI bandwidth reduction; `1,000`-room measured `tick_p95_ms` mean = **C++20 `-O3` (`clang++ 21`) `1.2679 ms`** (`p99 1.3778 ms`, `2.55 MB` RSS) vs **Node `v26` `2.2021 ms`** (`p99 3.6631 ms`, `130.42 MB` RSS) vs **Python `3.15` `6.9604 ms`** (`p99 7.3285 ms`, `19.90 MB` RSS). `go`, `rustc`, `cargo`, `docker`, and `wasmtime` were **checked via `command -v` and confirmed `NOT_INSTALLED`**, leaving `ADR-02` cleanly open for Linux CI.
- **Network Tail Loss & Revocation (`p15_exp_net_loss.jsonl`, `1` warmup + `5` measured, `0cff7869b9b8e444`):** Loopback UDP `p95` `0.0663 ms` vs TCP `p50` `0.0402 ms` / **`tcp_max_ms 65.1211 ms` mean**; local revocation cutoff `0.0067 ms` (`HTTP 403`). Real cellular WAN/TURN remains unmeasured.
- **Sandbox Watchdog (`p15_exp_sandbox_sec.jsonl`, `1` warmup + `5` measured, `7d0e1a05d1a75d43`):** V8 `--max-old-space-size` caught JS heap exhaustion (`54.2417 ms` mean), whereas Node external `Buffer` bypassed V8 caps until external watchdog termination (`169.0435 ms` mean); OS `cgroups` and `Wasmtime` remain blocked (`docker`/`wasmtime` `NOT_INSTALLED`).
- **Wake/DR, Assets/Cache & Payment Ledger (`1` warmup + `5` measured each):** SQLite `200` wakes averaged `2.955 ms`; singleflight `50 -> 1`; WAL DR (`0.2743 ms`, `0/5` zombie); quantization+zlib `-87.13%` bytes (`84.94% -> 65.30%` Zipf cache hits); `1,000` idempotent checkouts (`1 HTTP 200 / 99 HTTP 409`, `401` HMAC, `403` KYB, `601.31 ms` ERP timeout). Physical `<$145` `4 GB` Android, `WKWebView`, and Smart TV remain blocked.

---

## 3. Three-Tier Source Coverage Audit (`URL Access != Claim Verification != Corroboration`)

[`data/source_coverage_audit.csv`](data/source_coverage_audit.csv) corrects the prior `P07–11` sum from **`81 -> 111`** (`15+17+21+30+28`) and strictly separates three distinct source properties:

1. **URL Accessibility (`Live Reachability`):** On `2026-12-23`, live `curl -sL` probes verified **`9/12` `HTTP 200`** (**W3C WCAG 2.2**, **MeitY DPDP 2023 PDF**, **1EdTech LTI 1.3**, **AoIR 3.0**, **CF R2**, **DPIIT SISFS**, **Kohavi**, **NN/g**, **Evan Miller**) and **`3/12` `HTTP 403 WAF`** (**US BLS OOH/ECEC**, **HHS Belmont** — anti-bot WAF, not dead `404`s). Across repo CSVs, Phases `06–08` (`63` rows) log `verification_scope`, Phases `09–14` (`174` rows) log `http_status_checked`, and Phases `15–20` (`102` rows) log `http_status`.
2. **Claim-Level Verification:** Checks that quoted tariffs, statutes, or formulas match the primary text (e.g., Dec 2026 R2 `$0.015` vs Jan 2027 `$0.0185`, Apple `3.1.1`/`3.1.3(d)`, P05 exclusion of `Ofgem` row 619, `NPCI` row 131, & `28` P04 `404` URLs).
3. **Independent Corroboration:** Separates audited third-party records (`13` SEC EDGAR filings, BLS/MeitY official data, `85` local M5 measured runs) from uncorroborated `D0` NexUP market/engineering hypotheses (`A01–A35`). Live `HTTP 200` availability **never** establishes commercial demand or statutory legal clearance.
