# 01 · Phase 14 Audit, Historical Preservation, Preregistered Protocols & Reproduction Guide

## 1. Phase 14 Security/Governance Audit & Cross-Phase Reconciliation (`P15-AUD-01..06` & `P16-AUD-01..03`)

Before running any Phase 15 experiment or comparing technology stacks, Phase 15 audited [Phase 14 deliverables](../14-security-safety-governance/README.md), verified all four `P14-AUD-01..04` fixes against Phase 14's `model.py` and verification scripts, and traced every Phase `10–14` technical claim (`EXP_B01–B18`, `STEST-01..14`, `EXP_G01–G14`, `EXP_X01–X12`, `EXP_I01–I10`, `EXP_E*`, `EXP_H*`) alongside historical lab runs (`X01–X14`):

- **Phase 14 Audit Confirmed & Repaired (`P15-AUD-01`):** Phase 14 was audited across continuous `730 h/mo` 24/7 trust-and-safety desks (`SEC-OPS-04` rose `+$16,521/mo` to `$49,110/mo`, flipping Phase 06 `S04` `+$11.83k` FCF negative to `-$4.69k`), `SEC-OPS-10` escrow double-count removal, added missing threats `TM21` (untrusted client payload/asset hash tamper) and `TM22` / `SH16` / `STEST-13` / `STEST-14`, split `RTOL-01` CSAM automation vs pilot moderation SLA, and explicitly itemized `P14-AUD-01`, `P14-AUD-02`, `P14-AUD-03`, and `P14-AUD-04` in Phase 14 Report 01 ([`01-p13-audit...md`](../14-security-safety-governance/01-p13-audit-cross-phase-inconsistencies-and-threat-model.md)). All `10/10` Phase 14 verification checks passed before Phase 15 opened. External pentests, live NVDA/VoiceOver EU EAA testing (`STEST-10`), and multi-jurisdictional counsel sign-offs (`LGATE-01..04`) remain unexecuted blockers.
- **Cross-Phase & Phase 16 Pre-Audit Reconciliation (`P15-AUD-02..06` & `P16-AUD-01..03`):** Recorded inside [audit_and_p10_14_reconciliation.csv](data/audit_and_p10_14_reconciliation.csv), confirming where Phase 10's Little's Law concurrency (`true_avg_ccu`), Opus+VAD+TURN bandwidth, R2 `Dec 2026 -> Jan 2027` tariff shift, and `85%` CDN edge cache target meet empirical measurement vs where local testing exposes edge limits (`73.2%–84.9%` Zipf cache boundary, `Buffer.alloc` V8 bypass, `p95` hiding `65.1 ms` TCP HoL stalls), AND explicitly qualifying pre-16 placeholder payroll/legal figures (`P16-AUD-01`), early `S01–S03` vs `SEC-OPS` squeeze (`P16-AUD-02`), and CPU-only room loop bounds (`P16-AUD-03`).

```mermaid
flowchart LR
    H["Preserved History X01-X14 & V01-V05 (M5-005)"] --> P["Preregistered P15 Protocols (P15-PRG-*)"]
    A["Phases 10-14 Audited Specs (EXP_B/G/X/I, STEST-01..14)"] --> P
    P -->|"Executed Locally (102 runs, seed-pinned)"| M["Immutable raw/*.jsonl + SHA-256"]
    P -->|"No Go/Rust, No Android/iOS, No Paid Cloud"| B["BLOCKED Register (failed_and_blocked_tests.csv)"]
    M --> V["model.py (Aggregated Metrics + P10 eval_arch TCO)"]
    H --> V
    B --> V
    V --> D["Conditional ADR-01..06 & Phase 16/17 Handoffs"]
```

## 2. Historical Experiment Preservation (`research/experiments/` `X01–X14` & `validation-r1`)

Phase 15 inspected and preserved byte-for-byte all records in [research/experiments/](../experiments/README.md) (`252` fresh attempts, `210` measured runs, `4,920` benchmark values on historical `M5-005` macOS `27.2.1`):

- **Retained Passes (Scoped Locally):** `X05` (`33/33` post-`V03` hash-bound event log restore `3.3556 ms` median @ 1,024 objects), `X06` (`13/13` post-`V01/V02` idempotent replay `6` vs `3,600` ticks = `99.83%` skip reduction), `X08` (headless Three/Babylon action parity), `X10` (`10/10` delta sync `26,279 B` vs `37,316 B`), `X11` (`35/35` post-`V04/V05` finite transform guard), `X12` (`13/13` versioned entitlement checks), `X13`, and `X14` (after `X14-A-0` setup failure).
- **Retained Failures & Unconfirmed Scopes:** **`X07` FAILED** (`0.0848 ms` worker split lost >34x vs `0.00246 ms` local classification -> never offload synchronous sub-millisecond checks); **`X09` FAILED** (`12/24` physics solver variants breached tolerance -> independently confirmed in Phase 15 by Apple Clang `-O3` FMA contraction divergence!); `X01`/`X02` remain machine-only R1-M (lacking human adjudication); **`X03`/`X04` remain BLOCKED**. All links to engineering questions `08A.01–08E.12` in [`engineering-questions.csv`](../datasets/engineering-questions.csv) remain intact.

## 3. Preregistered Protocols & Host Environment Constraints

Full specifications appear in [preregistered_protocols.csv](data/preregistered_protocols.csv).

- **Local Execution Environment (`2026-12-23T12:46:19Z`):** Single Apple M5 laptop (`arm64`, 10 logical cores, `macOS 27.3`), `Python 3.15.2`, `Node.js v26.13.1`, `Apple clang++ 21.0.0`, `SQLite 3.53.4`. **Explicit Host Compilers Missing (`BLOCKED`):** `go`, `rustc/cargo`, `dotnet`, `docker`, `psql`.
- **Execution Design:** Every executable suite ran `1` warm-up + `5` fresh independent subprocess repetitions with deterministic seeds (`20261223 + offset`). Selection bias & emulation limits (local NVMe page cache vs WAN RTT, single laptop loopback `127.0.0.1` vs cellular carrier NAT, CPU vertex proxy vs real mobile GPU VRAM) are explicitly documented in every protocol.

## 4. Independent Reproduction Guide

To reproduce all Phase 15 local measurements and CSV datasets from scratch on a compatible POSIX workstation:

```bash
# 1. Execute all 6 preregistered suites (1 warmup + 5 subprocess repeats = 102 runs)
python3 research/15-technology-selection-experiments/harness/run_all.py

# 2. Verify SHA-256 digests and regenerate normalized CSV tables via Phase 10 algebra
python3 research/15-technology-selection-experiments/model.py

# 3. Verify Phase 15 structural integrity, raw SHA parity, calculations & repo-wide links
python3 research/15-technology-selection-experiments/verify.py
```

Every raw `.jsonl` record, system version manifest, and SHA-256 hash lives under [`raw/`](raw/). Production throughput or end-to-end WAN SLAs CANNOT be claimed from these local single-node runs.
