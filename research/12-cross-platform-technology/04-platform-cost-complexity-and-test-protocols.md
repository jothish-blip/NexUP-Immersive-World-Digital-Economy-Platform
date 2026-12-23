# 04 · Platform Cost, Complexity Impact, and Repeatable Network/Device Benchmark Recipes

**Phase 12 · 23 December 2026 (Audited & Corrected `P12-AUD-01`) · Reproducible Compatibility Cost Engine (`model.py` · `CPC-01..07`) & 12 Unexecuted Network/Device Tests (`EXP_X01–X12`).** Quantifies explicitly how platform compatibility scope alters store setup vs recurring fees (`Play $25 ONE-TIME + 15% <=$1M XP27/28`, `Apple $99/yr + 3.1.1/3.1.3(d) XP01/04`), consistent Android Play Asset Delivery CDN weighting (`15.75%`), CI/QA testing matrix overhead, and cloud GPU rescue bills under `SWL-1M` (`$485k/mo` B2B/SaaS + `$200k/mo` digital volume stress test), and defines **12 repeatable fault-injection test recipes** handed cleanly to **Phase 15 (`NOT EXECUTED`)**.

[Reproducible Cost & Complexity Model](model.py) · [7 Platform Cost Scenarios CSV](data/platform_cost_and_complexity_scenarios.csv) · [12 Test Recipes & Handoffs CSV](data/network_recovery_and_test_protocols.csv) · [Phase 12 Audit Register](data/audit_and_correction_register.csv)

---

## 1. Compatibility Choices Change Platform Cost Models Dramatically (`CPC-01..07` · `D0` Modeled)

> **Epistemic Boundary (`D0` Scenario Sensitivity):** Store fee triggers (`Apple $99/yr XP04`, `Google Play $25 ONE-TIME setup XP27 + 15% first $1M XP28`), Play Asset Delivery (`XP10`), and cloud infra (`ARCH-02 $68,621.55/mo`) come from documented pricing and audited Phase 10/11 models; Play PAD weighting (`35% Android Play share × 45% asset pack reuse = 15.75%` consistently applied), CI/QA device-lab team rates (`$8.5k -> $125k/mo`), and synthetic `$100k/mo` in-app digital transaction splits are hypothetical sensitivity inputs (`never verified accounting actuals`).

| Scenario (`ID`) | Included Targets (`QA Targets`) | One-Time / Rec Reg | Store IAP Tax | Adjusted Cloud Infra | CI/QA + Eng Delta | Total Burden (`% $485k Rev`) | Economic Verdict vs Web Core (`CPC-01`) |
|---|---|---|---|---|---|---|---|
| **`CPC-01` Open Web / PWA Core (`Baseline`)** | Web Chrome/Safari/Firefox (`4`) | `$0` / `$0` | **`$0`** | `$68,622` (`ARCH-02`) | `$8,500` + `$0` | **`$77,122`** (**`15.9%`**) | **`$0` Baseline**: Fastest iteration, `0%` store toll, EAA HTML DOM compliant |
| **`CPC-02` Web + Google Play (`PAD` + `15%` IAP)** | Web + Android Play AAB (`9`) | `$25` / `$0` | `$15,000` | `$66,420` (`-15.75% PAD`) | `$21,000` + `$12,000` | `$114,420` (`23.6%`) | **`+$37,299/mo`**: Worthwhile post-PMF ONLY if digital purchases stay web-billed! |
| **`CPC-03` Web + Dual Play & iOS (`15-30%` IAP)** | Web + Android + iOS `WKWebView` (`15`) | `$25` / `$8.25` | **`$22,500`** | `$66,420` (`-15.75% PAD`) | `$38,000` + `$24,000` | **`$150,928`** (`31.1%`) | **`+$73,807/mo`**: `3.1.1/4.7` review queue + `WKWebView` QA squeezes margins |
| **`CPC-04` Web + Signed Pro Desktop** | Web + Win `MSIX` + Mac `.dmg` (`8`) | `$0` / `$24.83` | **`$0`** | `$68,622` | `$22,000` + `$16,000` | `$106,646` (`22.0%`) | **`+$29,525/mo`**: Unlocks Enterprise CISO `AppLocker` & `AP01/02` w/ `$0` store tax |
| **`CPC-05` All-Surface incl. 3 Smart TV OS** | Web + Play + iOS + Desk + TVs (`24`) | `$25` / `$24.83` | `$22,500` | `$66,420` (`-15.75% PAD`) | `$68,000` + `$44,000` | **`$200,945`** (`41.4%`) | **`+$123,823/mo`**: Building Tizen/webOS/Android TV pre-PMF triples QA burn |
| **`CPC-06` Maximal + Consoles & OpenXR** | All + Xbox/PS/Nintendo + XR (`34`) | `$25` / `$208.33` | `$25,000` | `$66,420` (`-15.75% PAD`) | `$125,000` + `$85,000` | **`$301,628`** (`62.2%`) | **`+$224,507/mo`**: Dev-kits + NDA cert burn crushes non-game startup runway |
| **`CPC-07` Web + `10%` Cloud GPU Rescue** | Web + `10%` L4 Fallback Old GPUs (`6`) | `$0` / `$0` | `$0` | **`$288,004`** (`4.20x`) | `$14,000` + `$10,000` | **`$312,004`** (**`64.3%`**) | **`+$234,883/mo`**: Rescuing `10%` GPU gaps on cloud blows up infra `4.20×` (`4.05×` burden)! |

**Critical Cost-Model Insight (`Prompt Page 7`):** Broadening compatibility cleanly from **`CPC-01` Open Web Core (`$77.1k/mo`, `4` targets)** to **`CPC-04` Signed Pro Desktop (`$106.6k/mo`, `8` targets)** adds high B2B/enterprise value with **`$0` store fees**. Conversely, adding **dual native mobile digital IAP (`CPC-03`)**, **Smart TV stores (`CPC-05`)**, **NDA game consoles (`CPC-06`)**, or **cloud-GPU compatibility crutches (`CPC-07`)** inflates monthly burden by **`+$73.8k` to `+$234.9k/month` (`31%–64%` of gross D0 revenue)** BEFORE product R&D or marketing CAC!

---

## 2. Twelve Repeatable Network, Recovery & Platform Test Recipes (`EXP_X01–X12` · `PROPOSED / NOT EXECUTED`)

All `12` Phase 12 scenarios (`network_recovery_and_test_protocols.csv`) remain **100% `PROPOSED / NOT EXECUTED`**, structured directly for Phase 15 hardware/network lab execution:
- **Transport & Roaming Resilience (`EXP_X01–X03`):** `180ms/6%` cellular loss WebTransport vs WebRTC DataChannel vs WebSocket HoL stalls (`EXP_X01`), live `Wi-Fi <-> 4G` IP tunnel swap `<3s` without re-fetching `22 MB` scenes (`EXP_X02`), and Android `Doze` / iOS background suspend delta catch-up (`EXP_X03`).
- **Continuity, Offline Revocation & Idempotency (`EXP_X04–X07`):** Laptop/TV cart QR handoff into online-revalidated phone checkout (`EXP_X04`), fired tablet staff `HTTP 403` fail-closed rejection upon cellular reconnect (`EXP_X05`), double-tap order idempotency + zero offline stale-price auto-submit + `HTTP 206` GLB resume (`EXP_X06`), and 90%-full disk `IndexedDB` LRU eviction + `<500ms FB12` shared-phone cache purge (`EXP_X07`).
- **Firewalls, PoPs, Accessibility & Stores (`EXP_X08–X12`):** Corporate UDP-blocked `TLS TURN port 443` voice failover (`EXP_X08`), India Tier-2 CDN timeout -> `2D` HTML fallback (`EXP_X09`), **EU EAA `EN 301 549` TalkBack/VoiceOver/Narrator/TV D-Pad zero-mouse navigation (`EXP_X10`)**, iOS `WKWebView Jetsam` RSS peak & `3.1.1 / 3.1.3(d) / 4.7` + Apple Pay script check (`EXP_X11`), and enterprise Windows `AppLocker MSIX` / macOS Gatekeeper check (`EXP_X12`).