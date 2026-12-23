# 03 · Cross-Device State Synchronization, Recovery Model, and 419-ISIC Sector Constraints

**Phase 12 · 23 December 2026 · Complete Journey Continuity (`STA-01..11`) & Sector-to-Platform Mapping (`SPC-01..AP18_UNMAPPED` Across ALL `419` ISIC Classes).** Specifies authoritative sync vs disposable cache boundaries across identity, sessions, friends, ACL permissions, purchases, `Layer 4` assets, leases, saved edits, learning steps, accessibility preferences, and `.glb` blobs — enforcing **fail-closed offline staff revocation (`STA-04`)** and honest `idempotency_key` protections (`STA-05`) across `Wi-Fi <-> 4G` transitions.

[11-Entity State Sync Model CSV](data/state_sync_and_recovery_model.csv) · [419-ISIC Sector Constraints CSV](data/sector_platform_constraints.csv) · [Phase 10 Transport & Consistency](../10-nexnodes/02-persistent-world-distributed-systems-and-networking.md)

---

## 1. Cross-Device Handoff & Offline Revocation Protection (`Mermaid Diagram 2`)

```mermaid
sequenceDiagram
  autonumber
  actor User as Shopper / Staff / Student
  participant DEV1 as Device A (Home Laptop / Smart TV)
  participant CORE as NexNodes ACID Core (SVC01/09/13)
  participant DEV2 as Device B (Mobile Phone / Field Tablet)
  participant CACHE as Disposable Local IndexedDB (SHA-256 GLB ONLY)

  User->>DEV1: Browse Sofa (`AP14`) or Room Layout (`STA-02/05/08`)
  DEV1->>CORE: Save Authoritative Cart ID + Room rev N + Persona Scope
  User->>DEV2: Scan QR / Passkey Handoff onto Phone (`<3s` target `EXP_X04`)
  DEV2->>CORE: Verify Persona Token + Check `revocation_epoch` (`STA-01/04`)
  DEV2->>CACHE: Request Mobile LOD2 Mesh (`<=22MB` HTTP 206 Range Resume)
  opt Tablet Disconnected Offline While Admin Fires Employee (`EXP_X05`)
    CORE-->>CORE: Increment `revocation_epoch` + Broadcast Kill
    User->>DEV2: Fired Staff Queues Layer-3 Edits Offline on Field Tablet
    DEV2->>CORE: Cellular Returns -> Reconnect Check Sees Stale `revocation_epoch`
    CORE-->>DEV2: FAIL CLOSED HTTP 403 -> Flush Admin Queue & Drop Session!
  end
  opt Shopper Taps Submit Order Twice Under 4G Tunnel Drop (`EXP_X06`)
    DEV2->>CORE: Forward Stored `Idempotency-Key K1` Online -> 1 Merchant Settlement
  end
```

---

## 2. Synchronized vs Cached vs Online-Confirmed State Rules (`state_sync_and_recovery_model.csv`)

1. **Disposability Principle (`STA-11` vs `STA-05/06` — Fighting Browser LRU Eviction `XP22`):** Because **Firefox (`10% / 10 GiB`) and mobile iOS/Android browsers (`60% disk` best-effort)** can silently evict `IndexedDB` data via Least-Recently-Used sweeps (`XP22`), **IndexedDB MUST NEVER store authoritative carts, financial receipts, `Layer 4` ownership deeds, or confidential PII!** IndexedDB caches strictly read-only `SHA-256` immutable `glTF/KTX2` meshes (`<=40–120 MB`), while accounts, personas (`STA-01`), friends/blocks (`STA-03`), purchases (`STA-05`), `Layer 4` manifests (`STA-06`), property leases (`STA-07`), and accessibility flags (`STA-10`) live server-side in `NexNodes` SQL/checkpoints.
2. **Offline Queuing & WebView Checkout Boundaries (`STA-04/05/08/09`, `P12-AUD-02`):** Students completing quiz steps on flaky rural school Wi-Fi (`STA-09`) or offline room designers (`STA-08`) can safely buffer `OCC` drafts tied strictly to `base_rev`, **WHEREAS offline carts allow SKU draft edits ONLY (`Checkout CTA disabled offline`)**: final checkout (`STA-05/07`) strictly requires online re-pricing/stock lock + single-use `idempotency_key` (`no auto-replay of stale offline checkout clicks!`) and routes payments through system browsers/native sheets (`avoiding Apple Pay WKWebView script ban XP29 & Android WebView unbridged upi:// schemes`), while **revoked staff devices fail cleanly (`HTTP 403`) on reconnect BEFORE any queued offline edits apply (`STA-04`, `EXP_X05`)**.
3. **Transport Evolution (`Phase 10 TR01–04` + `XP23`):** **WebTransport (`HTTP/3 QUIC` — Baseline `2026` incl. `Safari 26.4` `XP06/23`)** paired with **WebRTC DataChannels + `TCP TLS 443 TURN` (`XP23`)** solves Wi-Fi-to-4G IP roaming and corporate UDP firewall blocks, while legacy OSes gracefully fall back to **`WSS` WebSocket**.

---

## 3. Global 419-ISIC Sector Constraint Highlights (`sector_platform_constraints.csv`)

Mapping ALL **`17 AP01–17 + 34 UNMAPPED = 419` ISIC classes** exposes five concrete compatibility bottlenecks requiring honest scoping (NOT magic universal claims):
- **Physical Commerce (`AP13/14`: `54` classes):** Works strongest via **zero-install mobile browser links** (`Safari/Chrome`), avoiding Apple `3.1.1` IAP cuts because physical shipped goods & web links bypass native app digital tolls (`XP01`).
- **Creator Digital Stores (`AP09`: `14` classes):** **HIGH STORE RISK** — selling digital avatar items or 3D packs *inside* native iOS/Android binaries triggers **`15%–30%` Play/Apple IAP cuts (`XP01/08`)** + Guideline `4.7` HTML5 mini-app review queues. Checkout MUST stay web-browser-first unless priced for app store tolls.
- **Work & Enterprise CAD (`AP01/02/04/08/15/16`: `124` classes):** Signed Windows **`MSIX + WebView2`** / Notarized macOS desktop builds resolve `AppLocker` CISO rejections (`DEV-08`), while heavy confidential `STEP/IFC` assemblies use scoped cloud streaming (`RCM-08`) rather than leaking NURBS geometry to mobile RAM.
- **Edu & Healthcare-Adjacent (`AP05/06/11/17`: `55` classes):** `AP05/17` (`15` classes) mandate **EU EAA (`June 2025`)** keyboard + `TalkBack/VoiceOver/Narrator` DOM parity (`XP21`) and note Apple `3.1.3(d)` exempts 1-to-1 live tutoring while 1-to-many B2C apps still hit `3.1.1` IAP; `AP06/11` (`40` classes) bypass 3D into `2D E2EE` video/forms + `FB12` 1-tap shared-phone cache purge (`DEV-13`).
- **Civic, Regulatory Forms & Residuals (`AP07/10` + `34` Unmapped: `146` classes):** All `68` `AP07` KYC/tax classes + `34` unmapped residuals stay **100% 2D WCAG HTML** (`0` 3D bloat); `AP10` civic reviews pair `22 MB` urban previews with accessible HTML objection logs (`XP21`).
