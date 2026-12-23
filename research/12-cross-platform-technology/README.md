# Phase 12 — Cross-Platform Technology

**Phase Status:** `ACCEPTED FOR PROGRESSION` (Audited pre-Phase 13 `P12-AUD-01..04` with Phase 11 accepted `P11-AUD-01..04`; verified primary documentation across Apple `App Store 2.5.6/3.1.1/3.1.3(d)(e)/4.7 / WKWebView / Apple Pay Web`, Google Play `One-Time $25 Reg / 15% Tier / PAD / Doze / TalkBack`, Windows `WebView2/MSIX/Narrator`, macOS Notarization, Browser Storage `LRU`, `WebTransport/WebAuthn`, Smart TVs `Android TV/Tizen/webOS`, Consoles/XR, & **EU EAA June 28 2025 (`EN 301 549`)**; mapped all `419` ISIC classes; modeled `7` store/QA cost curves `CPC-01..07`; designed `12` unexecuted network/device tests `EXP_X01–X12`; **zero stack/MVP locked**).

**Dependencies:** Accepted findings and open limits from **Phase 10 (`NexNodes`)** and **Phase 11 (`Graphics & Performance`, `P11-AUD-01..04`)**.

## Five Consolidated Reports

1. [01 · Platform Compatibility, Store Governance & Client Delivery Architecture](01-platform-compatibility-and-delivery-architecture.md) — Verifies Phase 11 audit corrections, rejects unsupported SDK/device myths, classifies `12` OS/hardware tiers (`PLT-01..12`), and evaluates `7` client architectures (`CAD-01..07`, leading unselected `Web Core + Optional Pro Desktop` continuum) + `Mermaid Diagram 1`.
2. [02 · Input Modes, EU EAA / WCAG Accessibility Mapping & Fallback Journeys](02-input-accessibility-and-fallback-journeys.md) — Maps touch, keyboard/mouse, gamepad/TV D-pad, voice/captions & optional XR across `8` actions (`INP-01..08`), resolving EU **EAA June 2025 (`EN 301 549`)**, reduced motion, pinch-free controls, `O07` direct UI, & asymmetric device fallbacks.
3. [03 · Cross-Device State Sync, Recovery Model & 419-ISIC Sector Constraints](03-cross-device-state-sync-network-recovery-and-sectors.md) — Traces `11` journey objects (`STA-01..11`) across laptop/TV -> phone switches, isolates disposable `IndexedDB` asset caches against silent LRU purges (`XP22`), enforces fail-closed offline staff revocation & online-only checkout re-pricing (`STA-04/05` + `Mermaid Diagram 2`), and maps all `419/419` ISIC classes (`SPC-01..AP18`).
4. [04 · Platform Cost, Complexity Impact & Network/Device Test Protocols](04-platform-cost-complexity-and-test-protocols.md) — Quantifies `CPC-01..07` compatibility-to-cost shifts (`$77.1k/mo` Open Web Core vs `$150.9k` Dual Store vs `$200.9k` Smart TV vs `$312.0k` 10% Cloud Rescue) and specifies `12` repeatable unexecuted protocols (`EXP_X01–X12`).
5. [05 · Consolidated Findings, Traceability & Phase 12 Completion Report](05-consolidated-findings-p11-audit-and-completion-report.md) — Documents `P12-AUD-01..04`, traces `F21/T21, O01, O07, O53, A09, A23, A24`, logs host measurement boundaries cleanly, and details downstream handoffs to **Phases `13`, `14`, and `15`**.

## Normalized Datasets (`data/`), Reproducible Model & Verification

- [model.py](model.py) · [verify.py](verify.py)
- [audit_and_correction_register.csv](data/audit_and_correction_register.csv) (`P12-AUD-01..04` audit and fix lineage)
- [sources.csv](data/sources.csv) (`30` canonical `HTTP 200` official URLs `XP01–XP30` accessed `2026-12-23`)
- [platform_compatibility_matrix.csv](data/platform_compatibility_matrix.csv) (`12` OS/device tiers `PLT-01–12`: Android, iOS, Win, macOS, Browser, Android TV, Tizen, webOS, Consoles, Optional XR/AR)
- [client_architecture_and_distribution.csv](data/client_architecture_and_distribution.csv) (`7` cross-platform client/wrapper/engine approaches `CAD-01–07`)
- [input_accessibility_mapping.csv](data/input_accessibility_mapping.csv) (`8` multimodal input + EAA 2025 accessibility parity specs `INP-01–08`)
- [state_sync_and_recovery_model.csv](data/state_sync_and_recovery_model.csv) (`11` identity/session/lease/cart/cache sync & offline revocation specs `STA-01–11`)
- [sector_platform_constraints.csv](data/sector_platform_constraints.csv) (`18` sector mappings reconciling all `419/419` Phase 02 ISIC classes `SPC-AP01..AP18`)
- [platform_cost_and_complexity_scenarios.csv](data/platform_cost_and_complexity_scenarios.csv) (`7` store fee, CI/QA & compatibility-to-cost shifts `CPC-01–07`)
- [network_recovery_and_test_protocols.csv](data/network_recovery_and_test_protocols.csv) (`12` unexecuted network/device protocols `EXP_X01–X12` + `6` handoffs `HO-P13/14/15-*`)