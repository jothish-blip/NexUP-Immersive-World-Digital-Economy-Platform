# 05 · Workload-Based Infrastructure Economics and Cost Optimization

**Phase 10 · 23 December 2026 (Audited & Reconciled Edition) · Reproducible Cloud Unit Economics (`model.py`).** Models **10 distinct infrastructure and rendering architectures (`ARCH-01–ARCH-10`)**, separating **direct marginal infrastructure** cleanly (`CDN edge`, `15% origin cache miss`, `real-time state-sync transport`, `Voice SFU/TURN`, and `GPU`) from **shared SRE overhead (`$92k–$108k/mo`)**, deducting Oracle Cloud's **`10 TB/mo` (`10,000 GB`) free outbound transfer (`NN08`)**, reconciling Phase 06 (`S04/S13`) & Phase 09 (`HS05`) full-company non-infra COGS/OpEx without double-counting, and explicitly qualifying **`5–8%` GPU fallback strictly as an unvalidated `D0` scenario-dependent hypothesis**.

[Workload Economics Model](model.py) · [10 Architecture Comparisons CSV](data/architecture_cost_comparison.csv) · [13 Stress & Reconciled Sweeps CSV](data/stress_and_unit_economics.csv) · [Audit & Correction Register](data/audit_and_correction_register.csv)

---

## 1. Ten-Architecture Infrastructure Cost Comparison (`@ 1M & 10M` Reg Users · `D0` Hypothetical)

All `1M`-scale options share identical workload demand from corrected `SWL-1M` (`1,000,000` users, `200,000` DAU, `5,444.44` true `avg_ccu` × `1.25×` headroom = `6,805.56 CCU`, `20,000` peak CCU, `3,637` active rooms, `8.4M` sessions/mo, `42,357 GB/mo` Opus+VAD+TURN voice, `184.8 TB` edge CDN @ `22 MB` wire / `25 MB` cap, `27.7 TB` 15% origin miss, `70.56 TB` decimal sync delta vs `$485k/mo` D0 revenue; `ARCH-10` scales to `10M` users vs `$3.65M/mo` D0 rev):

| Architecture (`Rate Date`) | Corrected Direct Infra (`Baseline Orig`) | Shared SRE | All-In Backend (`% Rev`) | CDN Edge + Miss + Sync (`$/mo`) | Voice SFU (`$/hr`) | `$/Reg U` (`$/DAU`) | `$/Session` (`$/GB Deliv`) |
|---|---|---|---|---|---|---|---|
| `ARCH-01` Dedicated Per Prop (`S3 Current`) | **`$3,481,040`** (`$3,478,261`) | `$185k` | `$3.67M` (`717.7%` dir) | `$17.7k + $2.5k + $6.5k` | `$56.4k` (`$0.048`) | `$3.481` (`$17.41`) | `$0.414` (`$0.279`) |
| `ARCH-02` Pooled + Hibernate (`Dec 26 R2`) | **`$68,622`** (`$72,915`) | `$92k` | `$160,622` (`14.1%` dir) | `$14.0k + $0.0k + $6.5k` | `$29.3k` (`$0.025`) | `$0.069` (`$0.343`) | **`$0.0082`** (`$0.167`) |
| `ARCH-03` K8s/Agones (`15%` Warm + S3) | `$76,685` (`$74,730`) | `$108k` | `$184,685` (`15.8%` dir) | `$17.7k + $2.5k + $6.5k` | `$29.3k` (`$0.025`) | `$0.077` (`$0.383`) | `$0.0091` (`$0.188`) |
| `ARCH-04` Serverless/Edge (`Jan 27 R2 Qual.`) | **`$33,633`** (`$34,863`) | `$88k` | `$121,633` (`6.9%` dir) | `$9.3k + $0.0k + $3.6k` | `$2.1k` (`$0.002`) | `$0.034` (`$0.168`) | `$0.0040` (`$0.050`) |
| `ARCH-05` Static `24/7` Peak+15% Cluster | `$113,600` (`$109,174`) | `$95k` | `$208,600` (`23.4%` dir) | `$17.7k + $2.5k + $6.5k` | `$56.4k` (`$0.048`) | `$0.114` (`$0.568`) | `$0.0135` (`$0.279`) |
| `ARCH-06` **100% Cloud L4 GPU Streaming** | **`$2,392,810`** (`$2,390,604`) | `$165k` | `$2.56M` (`493.4%` dir) | `$17.7k + $2.5k + $547.5k` | `$29.3k` (`$0.025`) | `$2.393` (`$11.96`) | `$0.285` (`$0.097`) |
| `ARCH-07` Hybrid `95%` Local + `5%` Cloud GPU | `$178,313` (`$188,780`) | `$98k` | `$276,313` (`36.8%` dir) | `$14.0k + $0.0k + $27.7k` | `$29.3k` (`$0.025`) | `$0.178` (`$0.892`) | `$0.0212` (`$0.120`) |
| `ARCH-08` **Low-Egress OCI (`10TB Free`) + CF** | **`$19,659`** (`$19,534`) | `$104k` | `$123,659` (`4.1%` dir) | `$2.2k + $0.0k + $0.6k` | `$2.1k` (`$0.002`) | **`$0.020`** (`$0.098`) | **`$0.0023`** (`$0.017`) |
| `ARCH-09` Weak-Monetization Surge (`$45k` Rev) | `$162,986` (`$171,262`) | `$95k` | `$257,986` (`362.2%` dir) | `$14.0k + $0.0k + $19.2k` | `$56.4k` (`$0.048`) | `$0.163` (`$0.815`) | `$0.0194` (`$0.189`) |
| `ARCH-10` Global Federated (`10M` / `Jan 27`) | `$718,705` (`$715,472`) | `$420k` | `$1.14M` (`19.7%` dir) | `$47.6k + $0.0k + $55.6k` | `$19.0k` (`$0.002`) | `$0.072` (`$0.399`) | `$0.0095` (`$0.029`) |

---

## 2. Reconciled Full-Company GPU Sensitivity & Cost Drivers (`stress_and_unit_economics.csv`)

1. **GPU Streaming Sensitivity Reconciled With Phase 06 & 09 Non-Infra Business Costs (`P10-AUD-04`):** Pre-audit sweeps compared `modeled_d0_rev_usd - all_in_backend_usd` (`+$320k` at `0%` GPU), obscuring real business costs (`payment fees 3.2%`, `creator share 8.0%`, `T&S/onboarding $52,964`, and `incremental R&D/S&M/G&A Corp OpEx $230,000` after deducting `$92k` Phase 10 SRE strictly ONCE so zero SRE salary is double-counted!):
   - **Low-ARPU Stress (`SWL-1M` @ `$485k/mo` rev, `1M` active base):** Once full Phase 06 `S04` business costs are included, even **`SS-GPU-0` (`0%` GPU) sits near breakeven (`-$12,906` EBITDA / `-$16,956` FCF)**, and **`SS-GPU-5` (`5%` GPU) turns sharply negative (`-$122,597` EBITDA / `-$126,647` FCF)** because `3.92M` user-hours on a small `$485k` B2B revenue base cannot subsidize heavy cloud GPU minutes (`-$346k` FCF at `15%`, `-$565k` at `25%`).
   - **High-ARPU Comparison (`SS-GPU-5-S13-RECON` @ `$3.429M/mo` Phase 06 `S13` / Phase 09 `HS05` parity):** Holding non-infra COGS (`$907k`) and net Corp OpEx (`$1.953M`) reconciled at `S13` ARPU, **`5%` cloud GPU yields `+$298,345/mo` EBITDA (`+$213,638/mo` FCF)**!
   - **Strict Epistemic Qualification:** Any **`5–8%` GPU fallback ceiling is strictly a scenario-dependent `D0` hypothesis** under mid/high SaaS ARPU — NEVER a hardware law! Low-ARPU viral usage tolerates `~0%` free GPU fallback (`must gate via seat add-ons`), whereas `$50–$100/seat` CAD buyers can fund dedicated GPU sessions cleanly (`SS-GPU-0..25`).
2. **Dedicated vs Shared Pools (`177x` Delta) & OCI `10 TB` Offset:** Pooled compute + hibernation (`ARCH-02` `$68,622/mo`; `ARCH-08` `$19,659/mo` after deducting OCI's `10,000 GB` free allowance `-$85/mo` from outbound sync) slashes marginal backend cost to **`$0.0023–$0.0082/session`**.
3. **Egress & Voice Relay Exceed Storage `>100×` (`SS-R2-*`):** Comparing `Dec 2026` R2 (`$0.015/GB-mo`) vs announced `Jan 2027` R2 (`$0.0185/GB-mo`) @ `10M` scale adds just **`$1,557/mo`** (`$717,147 -> $718,705`), whereas losing `85%` CDN edge caching (`SS-R2-POOR-62` hitting S3 origin misses = **`+$175,636/mo`**, collapsing FCF from `+$196.8k` to `+$59.8k`) or India `+28%` egress penalties (`SS-R2-INDIA-98` = **`+$297,850/mo`**, pushing FCF to **`-$45,554/mo`**) dominates risk!
4. **Unmonetized Viral Adoption Trap (`SS-VIRAL-REV-0..80`):** At `$0–$65k/mo` viral revenue, all-in full-company burn reaches **`-$389.9k` to `-$447.6k/mo` FCF** (`-$160.6k` backend deficit alone @ `$0`), mandating strict free-room voice/GPU circuit breakers.
