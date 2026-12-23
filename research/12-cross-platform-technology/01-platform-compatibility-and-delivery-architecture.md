# 01 · Platform Compatibility, Distribution Policy, and Client Delivery Architecture

**Phase 12 · 23 December 2026 (Audited & Corrected) · OS Compatibility (`PLT-01..12`), Store Governance & Client Architecture (`CAD-01..07`).** Integrates the audited findings of **Phase 11 (`ACCEPTED FOR PROGRESSION`, `P11-AUD-01..04`)** and **Phase 10 (`P10-AUD-01..05`)**, maps **12 client operating environments** across verified SDK/storefront policies (**zero runtime phone/TV telemetry fabricated**), rejects universal SDK myths cleanly (`WKWebView` lock outside EU DMA, `WKWebView` Apple Pay script bans `XP29`, `3.1.3(d)` 1-to-1 live consult boundaries `XP01`, Android `<12` WebGPU absence, TV remote limits, and NDA console gates), and compares **7 client delivery architectures** without locking the final Phase 15 tech stack.

[12-Platform Compatibility CSV](data/platform_compatibility_matrix.csv) · [7 Client Architectures CSV](data/client_architecture_and_distribution.csv) · [Phase 12 Audit Register](data/audit_and_correction_register.csv) · [Sources `XP01–XP30`](data/sources.csv)

---

## 1. Phase 11 & Earlier Boundary Audit Check (`P11-AUD-01..04`)

Before modeling cross-platform delivery, Phase 12 verified every upstream dependency:
1. **Reconciled Phase 11 Cost & Device Corrections:** Confirmed `research/11-graphics-performance/model.py` now derives `RCM-01..08` algebraically from Phase 10's `eval_arch()` (`SWL-1M = 3.92M user-hrs/mo`), fixing the `RCM-05` `+17.2%` mismatch (`$0.1190 -> $0.1015/hr`), exposing `Voice/DB/Ops` explicitly (`$0.0113/hr`), syncing `DQT-01` portrait DRS (`360×800 CSS -> 468×1040–540×1200`), and preserving `0` fabricated mobile benchmarks.
2. **Rejected Unsupported Portability Assumptions (`P12-AUD-02/03`):** Verified against official OS/store documentation (`XP01–XP30`) that: *(a)* iOS third-party browsers and hybrid wrappers globally MUST use **Apple `WKWebView`** (`Guideline 2.5.6`, alternative engines gated strictly to EU DMA / Japan `XP02`), AND `WKWebView` disables Apple Pay (`13+`) if `WKUserScript`/script injection runs (`XP29`); *(b)* Apple **`3.1.3(d)`** exempts 1-to-1 live consultations/tutoring alongside physical goods (`3.1.3(e)`), whereas 1-to-many courses and digital assets hit `3.1.1` IAP + `4.7` Mini-App indexing (`XP01`); *(c)* WebGPU reaches Android `12+` Qualcomm/ARM via `Chrome 121+` (`GR16`), leaving budget older Androids on **WebGL 2.0 / 2D HTML** while hybrid Android WebViews need explicit `upi://` URL scheme bridging (`XP12`); and *(d)* VR/Console SDKs (`OpenXR / GDK / PlayStation / Nintendo`) remain incompatible with zero-install browser URLs and external commerce (`XP20/25`). Browser/TV RAM limits remain labeled provisional estimates pending hardware profiling.

---

## 2. Adaptive Cross-Platform Continuum (`Mermaid Diagram 1`)

```mermaid
flowchart TB
  URL["Single HTTPS Entry URL / QR / Deep Link<br/>Core Web/PWA Shell (<=2.5MB Boot + Semantic ARIA DOM)"]
  PROBE{"Runtime Capability & Store Policy Probe<br/>GPUAdapter (WebGPU vs WebGL2) | Screen | Input | EAA"}

  MOBILE["Android / iOS Browser (PLT-01..03/06)<br/>Chrome WebGPU/WebGL2 + Safari WebKit<br/>Physical Pay via Merchant URL ($0 Store IAP)"]
  WRAP["Optional Thin Push Wrapper Post-PMF (CAD-02)<br/>Capacitor Android Play PAD + WorkManager (`15% <=$1M`)<br/>iOS WKWebView (Digital Checkout Kept on Web!)"]
  DESK["Pro Workstation Desktop App (PLT-04/05 · CAD-06)<br/>Signed Win MSIX WebView2 + Notarized macOS App<br/>Unlocks IFC/STEP Disk Access + Enterprise MDM"]
  CAST["Smart TV Watch Mode (PLT-07..09)<br/>Android TV / Tizen / webOS D-Pad Only<br/>Guided Tours & Concerts (AP12/17) + EAA Captions"]
  BYP["Clean 2D Fallback / Bypass (AP06/07/11/16)<br/>Zero WebGL Load · WebAuthn Passkeys · 1-Tap Shared Exit"]

  URL --> PROBE
  PROBE -->|"Mass Shoppers / Classes / India 4G"| MOBILE
  PROBE -->|"Engaged Native Mobile Cohorts"| WRAP
  PROBE -->|"Architects / CAD Creators"| DESK
  PROBE -->|"Living-Room TV Remote"| CAST
  PROBE -->|"Regulatory Forms / Low RAM / Weak 3G"| BYP
```

---

## 3. Summary Platform Support & Distribution Verdict (`platform_compatibility_matrix.csv` & `client_architecture_and_distribution.csv`)

- **Recommended Candidate Continuum (`CAD-07` — Awaiting Phase 15 `EXP_G13 / EXP_X01–12`):** Lead with an **Open Progressive Web Core (`CAD-01`)** delivering `<2.5 MB` boot + `<=22 MB` progressive `glTF/KTX2/meshopt` scenes with a parallel **WCAG 2.2 / EU EAA (`June 2025` `EN 301 549` `XP21`)** semantic HTML overlay; pair cleanly with an optional **Signed Desktop Pro Companion (`CAD-06` Windows `MSIX + WebView2` `XP17/18` & Notarized macOS `.dmg` `XP05`)** for enterprise IT `AppLocker` & local `IFC/STEP` workflows; defer heavy **All-Surface Smart TV (`Tizen/webOS/Android TV`)** apps and **Console/OpenXR** binaries until revenue justifies their high certification/QA cost (`CPC-05/06`).
- **Why Full Game-Engine WASM Everywhere (`CAD-05`) & Pure Native (`CAD-03`) Fail Universal Access First:** Pure native mobile (`CAD-03`) kills anonymous URL conversion (`DEV-10`); full-engine WASM exports (`15–50MB+` provisional engine runtime overhead per Phase `08/11` notes) hurt budget `4 GB` India mobile cold loads AND trap controls inside `<canvas>` pixels violating EU **EAA 2025** statutory screen-reader enforcement (`XP21`).
