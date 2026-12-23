# 05 · Consolidated Findings, Phase 11–12 Audit Reconciliation, and Acceptance Report

**Phase 12 · 23 December 2026 (Audited & Accepted for Progression to Phase 13) · Complete Synthesis (`PLT-01..12`, `CAD-01..07`, `INP-01..08`, `STA-01..11`, `SPC-01..AP18`, `CPC-01..07`, `EXP_X01–X12`, `P12-AUD-01..04`).** Integrates verified Phase 11 corrections (`P11-AUD-01..04`), establishes cross-OS platform compatibility and store boundaries (`Apple 2.5.6/3.1.1/3.1.3(d)(e)/4.7` & `WKWebView` Apple Pay script ban `XP29`, `Play $25 one-time / 15% <=$1M / PAD / Doze`, `EU EAA June 2025`, `IndexedDB LRU`), quantifies audited compatibility-to-cost curves (`CPC-01..07`), preserves local macOS boundaries without fabricating mobile/TV telemetry, and hands exact contracts to **Phases `13`, `14`, and `15` (`Phase 12 Verdict: ACCEPTED FOR PROGRESSION; NO stack, MVP, or pricing committed`)**.

[Phase 12 Audit Register](data/audit_and_correction_register.csv) · [12-Platform Matrix](data/platform_compatibility_matrix.csv) · [Cost Scenarios](data/platform_cost_and_complexity_scenarios.csv) · [Test Recipes & Handoffs](data/network_recovery_and_test_protocols.csv) · [Assumptions Register](../00-program-foundation/research-assumptions-register.csv) · [Sources `XP01–XP30`](data/sources.csv)

---

## 1. Key Evidence-Backed Cross-Platform Conclusions

1. **Open Zero-Install Web/PWA Core (`CAD-01`) + Optional Signed Pro Desktop (`CAD-06`) Maximizes Reach & Minimizes Store Risk:** Universal zero-install URLs (`Chrome/Safari/Firefox`) unlock instant retail/education links (`AP03/13/14`), enforce **$0 App Store tax**, and expose native HTML DOM semantics mandated by the **European Accessibility Act (`EAA` Directive `(EU) 2019/882`, June 28, 2025 `XP21`)**. Pairing Web Core with signed **Windows `MSIX + WebView2` (`XP18`) + Notarized macOS `.dmg` (`XP05`)** satisfies enterprise `AppLocker` CISO rules (`DEV-08`) and local `CAD/IFC` workflows at `+$29.5k/mo` (`CPC-04`) without triggering Apple `3.1.1` IAP cuts.
2. **Six Non-Negotiable Cross-Platform Constraints (`Rejecting SDK/Universal-Parity Myths`):**
   - **iOS `WKWebView`, `3.1.3(d)` Exemption vs `3.1.1/4.7` & Apple Pay (`XP01–03`, `XP29`):** Outside approved regional entitlements (`EU DMA / Japan`), every iOS third-party browser & hybrid wrapper runs WebKit (`WKWebView`), inheriting Jetsam RAM ceilings AND disabling Apple Pay (`13+`) if script injection (`WKUserScript` / `evaluateJavaScript`) runs pre-checkout (`XP29`). Apple `3.1.3(d)` exempts 1-on-1 live services (`AP05/11` tutoring/consults) alongside physical goods (`3.1.3(e)`), whereas 1-to-many courses and digital assets inside native apps incur `15–30%` IAP + `4.7` Mini-App review (`XP01`).
   - **Browser Cache Disposability (`XP22`):** Firefox (`10%/10 GiB`) and Safari/Chrome can purge best-effort `IndexedDB` silently under disk pressure. Never store carts, receipts, `Layer 4` deeds, or user PII in client caches (`STA-05/06/11`).
   - **Online-Only Checkout Re-Pricing & WebView Payment Bridges (`STA-05`, `P12-AUD-02`):** Offline clients may hold draft carts ONLY (`Checkout CTA disabled offline`) — never auto-replaying stale checkout taps on reconnect. Re-locking price/stock/FX online and handing off to the system browser/sheet avoids `WKWebView` Apple Pay blocks (`XP29`), unbridged Android WebView `upi://` intents (`XP12`), and WebAuthn entitlement failures (`XP24`).
   - **Mobile Background & Network Survival (`XP11/23`):** Android `Doze` & iOS background suspension sever persistent sockets; rooms must recover cleanly on focus via `OCC` revision delta sync (`EXP_X03`), preferring `WebTransport QUIC` (`Safari 26.4 / WebTransport XP06/23`) + `WebRTC DataChannel` over blocking `TLS TURN port 443` firewalls (`EXP_X08`).
   - **Offline Staff Revocation Fails Closed (`STA-04`, `EXP_X05`):** Offline field tablets whose employee access expired server-side MUST lock stale admin caches and reject queued mutations cleanly (`HTTP 403`) on reconnect.
   - **Smart TVs (`Tizen/webOS/Android TV`) & Consoles Are Asymmetric Endpoints (`XP14–16/20`):** TVs host passive watch concerts/guided tours via 5-button D-pad (`AP12/17`) — pushing interactive UI/checkout seamlessly to phones (`STA-05`); consoles (`Xbox/PS/Nintendo`) carry NDA certification conflicts (`CPC-06`, `+$224.5k/mo`) and are explicitly **deferred**.

---

## 2. Phase 12 Pre-Phase-13 Audit Corrections (`P12-AUD-01..P12-AUD-04`)

| Audit ID | Defect Caught in Phase 12 | Correction Applied (`model.py / CSVs / Docs`) | Remaining Risk Carried Forward |
|---|---|---|---|
| **`P12-AUD-01`** | Play `$25` one-time reg billed annually; `CPC-02` name contradicted `$15k` IAP; `CPC-03` shrank PAD save; `CPC-07` misstated `3.2x` vs `4.20x` infra | Separated `store_setup_onetime_usd` (`$25`); renamed `CPC-02` accurately; unified `15.75%` Android PAD save cleanly across `CPC-02/03/05/06`; fixed `4.20x` infra (`$301.6k CPC-06`, `$150.9k CPC-03`) | Synthetic QA FTE budgets & `$100k` IAP split stay `D0` scenarios |
| **`P12-AUD-02`** | Omitted Apple `3.1.3(d)` 1-to-1 exemption, `WKWebView` Apple Pay script ban (`XP29`), `upi://`/WebAuthn WebView traps & allowed offline checkout queuing | Updated `PLT-01..03`, `CAD-02/07`, `STA-05` (`NO offline checkout queue`), `AP05/11/13` & `HO-P13-01/02` contracts cleanly | Physical OEM Android `WebView` & `WKWebView` telemetry stays `EXP_X04/X11` |
| **`P12-AUD-03`** | `XP26` bundled 4 repos under 1 URL; uncited Chrome/TV RAM/XR `%` figures presented without provisional qualification | Upgraded [sources.csv](data/sources.csv) (`30` canonical `HTTP 200` URLs incl. `XP27–XP30`); qualified all `%` & RAM caps explicitly provisional | Market telemetry & real TV SoC caps require Phase 15 hardware captures |
| **`P12-AUD-04`** | `Report 05` heading omitted `O01` in table; `EXP_X03` had `NextUP` typo; Phase 12 lacked structured audit register | Added `O01` row below, fixed typo, created [audit_and_correction_register.csv](data/audit_and_correction_register.csv), marked Phase 12 **`ACCEPTED FOR PROGRESSION`** | `A09/A23/A24` remain `OPEN`; all `12 EXP_X01–12` stay `NOT EXECUTED` |

---

## 3. Phase 01 & Upstream Program Traceability (`F21/T21, O01, O07, O53, A09, A23, A24`)

| Anchor (`Origin`) | Requirement / Open Question | Phase 12 Architecture & Governance Response | Verification Status (`All Real Telemetry Open`) |
|---|---|---|---|
| **`F21 / T21` (`Founder §24`)** | Pursue affordable cross-platform accessibility (`C21`, `J01/03/17/25/35`) | `PLT-01..12` + `CAD-07` (`Web/PWA 2D-to-3D` zero-install parity + `INP-01..08` multimodal `TalkBack/VoiceOver/Narrator/EAA 2025` controls) | **DESIGNED / HARDWARE LAB DEFERRED (`Phase 15`)** |
| **`O01` (`VC01` inherited P11)** | Address device exclusion via quality tiers without unacceptable visual variance | Cross-OS `DQT-01..08` (`WebGPU -> WebGL2 -> 2D DOM`) mapped across 12 OS tiers & `EXP_X07/X09/X10/X11` device gates | **PROVISIONAL (`Phase 15 EXP_G01–14 & EXP_X01–12`)** |
| **`O07` (`VC07`)** | Direct actions vs exploration without losing discovery? | Paired accessible action bar + preset camera bookmarks alongside optional walking (`INP-02/03`) | **PROTOTYPE A/B UNEXECUTED (`Phase 15/17`)** |
| **`O53` (`J01`)** | Can guests leave unaided on every platform? | Persistent Top Tab-Stop 1 `Leave / Switch 2D` + TV `Back` + `<500ms` `FB12` shared-phone purge (`INP-08`) | **ACCESSIBILITY FOCUS TEST `EXP_X10` QUEUED** |
| **`A09 & A23` (`OPEN`)** | Accessible realism & `<=22MB KTX2` mobile stability | Bounded by verified Android `<12` WebGL2 split, iOS `WKWebView` Jetsam, and `CPC-01..07` cost sensitivity | **`OPEN` (`Phase 15 EXP_G01–14 & EXP_X01–12`)** |
| **New `A24` (`OPEN`)** | Web/Wrapper continuity (`QUIC/TURN/IndexedDB LRU/EAA 2025`) & App Store `3.1.1/3.1.3(d)/4.7` checkout isolation | Logged **`OPEN`** inside [research-assumptions-register.csv](../00-program-foundation/research-assumptions-register.csv) | **REQUIRES `EXP_X01–12` + PHASE 13/14 LEGAL/PA REVIEW** |

---

## 4. Verification Boundaries & Explicit Downstream Handoffs

- **Zero Fabricated Runtime Coverage (`Host Boundary`):** While the local host spec (`MacBook Air M5 16GB macOS`) was documented in Phase 11, **zero live Android Doze, iPhone `WKWebView` Jetsam, cellular tunnel swap, Windows `MSIX`, or Samsung/LG Smart TV builds were executed in Phase 12**. All `30` primary citations (`sources.csv`) were verified `HTTP 200` on `2026-12-23`.
- **Phase 13 (`Real-World Integration` · `HO-P13-01..02`):** Receives mobile/TV QR checkout -> system browser web merchant acquirer routing (`avoiding Apple 3.1.1 / Play 15% digital IAP on physical commerce & honoring 3.1.3(d) 1-to-1 consults`), `WKWebView` Apple Pay/`upi://` guardrails, billing-nexus vs OS GPS distinction, and **no offline checkout queueing** (`online re-price + single-use idempotency_key` `EXP_X06` / `STA-05`).
- **Phase 14 (`Security, Safety & Governance` · `HO-P14-01..02`):** Receives **EU EAA June 2025 (`EN 301 549`)** compliance mandate, shared-phone zero-PII/instant purge policy (`FB12/STA-11`), offline staff revocation fail-closed lock (`STA-04`), Apple `4.7` mini-app review risk, and native `WKWebView`/`WebView2` CSP security boundaries.
- **Phase 15 (`Technology Selection & Experiments` · `HO-P15-01..02`):** Receives all **`12` unexecuted device/network recipes (`EXP_X01–X12`)** paired with Phase 11 `EXP_G01–G14`, plus the **`CPC-01..07` compatibility-to-cost curves (`$77.1k -> $312.0k/mo`)** so real telemetry drives engine/wrapper commitments cleanly. **Phase 12 stands `ACCEPTED FOR PROGRESSION` (`Audit P12-AUD-01..04 complete`).**