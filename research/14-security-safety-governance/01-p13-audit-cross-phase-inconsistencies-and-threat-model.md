# 01 · Phase 13 Audit Reconciliation, Cross-Phase Inconsistencies & Threat Model

**Phase 14 · 23 December 2026 · Audited Phase 13 (`ACCEPTED FOR PROGRESSION`, `P13-AUD-01..05`) & Phase 14 (`P14-AUD-01`, `P14-AUD-02`, `P14-AUD-03`, `P14-AUD-04`), Reconciled Cross-Phase (`07–13`) Architecture, & `22`-Asset Threat Model (`TM01–TM22`).** Separates **Stated Policy**, **Enforcement Mechanism**, and **Observed Evidence (`D0` unverified designs only)** across accounts, passkeys, multi-persona boundaries, RBAC tenancy, ledger webhooks, asset pipelines, Wasm/WebView sandboxes, SLSA supply chain, backups, client tamper (`TM21`), cross-border residency (`TM22`), and shared client storage.

[Threat Model CSV](data/threat_model_and_assets.csv) · [Phase 14 Audit Register](data/audit_and_correction_register.csv) · [Phase 13 Audit Register](../13-real-world-integration/data/audit_and_correction_register.csv) · [Verified Sources `SG01–SG09`](data/sources.csv)

---

## 1. Phase 13 Audit & Cross-Phase (`07–13`) Consistency Corrections (`P13-AUD-01..05`)

Before initiating Phase 14 security design, a forensic audit of [research/13-real-world-integration/](../13-real-world-integration/README.md) caught and corrected five concrete defects in place ([audit_and_correction_register.csv](../13-real-world-integration/data/audit_and_correction_register.csv)):

1. **`P13-AUD-01` (`RWI-08` Dispute Double-Counting & MDR Misallocation):** Under Stripe Connect Direct Charges (`PS02` `RW13`), the connected seller/advisor absorbs BOTH Stripe card MDR (`$2.04`) and negative dispute/chargeback debits (`$0.054`). Phase 13 `model.py` previously charged NexUP `$0.045` *and* the advisor `$0.054` for the same `$15` chargeback fee, assigned `$2.04` MDR onto NexUP, and orphaned `+$0.138` merchant net on `$0` merchant COGS. Fixed cleanly (`worker gross $50.898 -> $50.13 net`, `NexUP contrib +$3.54`, `dispute_clawback_plat = $0.00`, `$0.0000` phantom residual).
2. **`P13-AUD-02` (`RWI-09` Mobile Store IAP Cash Reconciliation):** Fixed applying `22.5%` Store IAP to pre-refund `$20.00` (`$4.50`) while leaving `$2.38` phantom merchant surplus (`$18.40` net settled now reconciles `$4.14` Store IAP + `$1.38` net NexUP platform cut [`+$0.90` contrib, `-$0.48` at full `30%` IAP] + `$12.88` creator pre-tax share [`$12.62` net] = `$18.40` exact).
3. **`P13-AUD-03` (`RWI-04` India ECO Tax Line-Item Transparency):** Itemized explicit `18%` GST on NexUP fee (`$0.3326`) plus `0.6%` statutory ECO withholding (`0.1%` §194-O + `0.5%` CGST §52 = `$0.1848` on `$30.80`) reducing immediate Indian merchant settlement from `$4.20` to `$3.68` (`recoverable ITC/TDS caveats apply`).
4. **`P13-AUD-04` (`REC-04` Ledger Credit Correction):** Changed `REC-04`'s refund credit account from backwards `'PSP_Fee_Expense ($4.65)'` to `'PSP_Clearing_Shortfall ($4.65)'` so processor fees remain an unreversed cash sink cleanly (`Debits == Credits = $154.65`).
5. **`P13-AUD-05` (Cross-Phase `07–13` Identity, Recovery & Economic Rights Gaps Resolved Here):**
   - *Ledger `7–10 yr` vs Erasure (`FLD09` / `O16/O86`):* Formalized **per-user KMS crypto-shredding** separating wiped auth PII (`PRIV01`) from immutable pseudonymized accounting journals (`PRIV05`).
   - *Creator `Layer 1` Withdrawal vs Lease Continuity (`PUB03` / `RJ03` / `O117`):* Separated legal **DMCA infringement quarantine (`GOV04`)** from voluntary template deprecation (`GOV05` `30–60d` notice + `Layer 4` export `O85`).
   - *Offline Queues vs Revocation & Restore (`STA-04/08/09` / `O87`):* Unified monotonic `revocation_epoch` fail-closed enforcement across ALL offline queues (`STA-08` edits & `STA-09` LTI grades, not just `STA-04`) plus mandatory pre-traffic `revocation_wal` replay on backup restores (`SLO-08`, `STEST-02`).
   - *Merchant-Direct `PS01` Minor & KYB Enforcement (`FLD03/08`):* Locked `<18` personas out of retail tracking/checkout (`DPDP §9/COPPA`) and gated mall store CTAs behind verified merchant authority (`FLD10`).
   - *Missing Trust & Safety Staffing (`P06/P10/P13`):* Reconciled bottom-up moderation, SOC `6h` CERT-In IR, DPO/legal, and fraud budgets cleanly in [model.py](model.py) without double-counting upstream WAF/QA baselines.

---

## 2. Trust Boundaries, Identity Isolation & Egress Flows (`Mermaid Diagram 1`)

```mermaid
flowchart LR
  subgraph Client["Untrusted Client & Shared Phone Boundary"]
    UI["Web / PWA / Wrapper Shell"]
    IDX["IndexedDB: Public .glb/KTX2 Only (Zero PII STA-11)"]
    WV["Sandboxed Creation Viewport (No Native Bridge TM14)"]
  end

  subgraph CoreIAM["Trusted Identity, Auth & Dual-Key Boundary"]
    AUTH["SVC01 Passkeys AAL2/AAL3 & Per-User KMS Vault"]
    PERS["Multi-Persona Claims (Social / LTI Edu / Work)"]
    ADMIN["SVC18 T&S Console + AC11 Dual-Key Break-Glass"]
  end

  subgraph MultiTenant["Runtime Compute & Isolated Tenant Plane"]
    SHARD["SVC07 Ephemeral Rooms + TURN Relay (Zero Peer IP)"]
    WASM["SVC10 Creator Wasm Sandbox (50ms / 32MB Cap)"]
    TENANT["SVC09/13 Postgres RLS + Double-Entry Ledger"]
    WAL["WORM Immutable Revocation WAL (DR Pre-Gate SLO-08)"]
  end

  subgraph External["External Verified Boundaries"]
    PSP["Stripe / Razorpay / Own Acquirer (Raw HMAC + GET Intent)"]
    REG["NCMEC 2258A / CERT-In 6h / GDPR 72h / LTI 1.3"]
  end

  UI -->|"Short-Lived JWT <=5m"| AUTH
  AUTH -->|"Opaque Salted Lookup"| PERS
  WV -.->|"BLOCKED: Strict CSP / No Cookies"| UI
  UI -->|"TLS/QUIC + DTLS-SRTP"| SHARD
  SHARD -->|"No Ambient Net/FS"| WASM
  TENANT -->|"RLS tenant_id + rev_epoch"| SHARD
  WAL -->|"Mandatory Replay Before Boot"| TENANT
  TENANT -->|"RFC1918 Blocked Proxy SVC16"| PSP
  ADMIN -->|"Redacted Evidence Queue ONLY"| SHARD
  ADMIN -->|"Warranted Statutory Filings"| REG
```

---

## 3. Comprehensive `22`-Boundary Threat Model (`threat_model_and_assets.csv`)

Following **NIST CSF 2.0 (`SG02`), NIST SP 800-63-4 (`SG01`), OWASP ASVS (`SG04`), OpenSSF SLSA (`SG03`), and CISA Secure by Design (`SG07`)**, every critical asset is modeled across *policy rule*, *enforcement mechanism*, and *observed evidence status (`D0` design only)*:

- **Identity, Multi-Persona & Tenant Boundaries (`TM01–TM06`):** Mandate WebAuthn/FIDO2 phishing-resistant auth (`SG01/08`: AAL2 user option, AAL3 hardware/passkey mandatory for ALL staff, creators & payout triggers; no SMS-only admin fallback given IBM 2025 `$4.8M` average phishing breach benchmark `SG30`). Isolate `NexWorld` public aliases strictly from carrier legal names (`TM02`), enforce `<5s` active SFU + `STA-04` offline `HTTP 403` revocation (`TM03/04`), partition mall/school PII via PostgreSQL RLS (`TM05` blocking landlord snooping `DSP10`), and gate admin emergency room access (`TM06`) behind 2-person cryptographic break-glass logs (`AC11`).
- **Ledger, Network & Ingest Surfaces (`TM07–TM12`):** Prefer `PS01` (`$0` NexUP escrow) while forcing raw-byte HMAC signature + `GET /intents` canonical pull + RFC1918 SSRF blocks on webhooks (`TM07/09`). Route non-mutual plaza voice via SFU/TLS TURN relays rather than leaking residential peer IPs (`TM10`), serve immutable `SHA-256` CDN bundles (`TM11`), and transcode `.glb/.usd/.ktx2` meshes inside unprivileged `gVisor`/Wasm worker pods with decompression caps & CSAM texture hash screens BEFORE CDN promotion (`TM12`).
- **Sandboxes, `WebView` Bridges, CI/CD, Client Tamper & Cross-Border Residency (`TM13–TM22`):** Cap creator scripts with deterministic CPU fuel (`<=50ms`) & `<=32MB` memory isolation (`TM13`), prohibit creator scripts inside privileged native `WKWebView` / `WebView2` wrapper origins (`TM14` closing Apple Pay/cookie XSS risks `HO-P14-02`), sign desktop MSIX/macOS artifacts via HSM KMS under `SLSA v1.0` (`TM15/16`), replay immutable WORM `revocation_wal` prior to opening backup DBs (`TM17`), keep shared phones clean of PII via `<500ms` `FB12` wipe (`TM18`), scrub logs of bearer secrets (`TM19`), treat AI agent text as untrusted suggestions blocked from changing server prices/privileges (`TM20`), reject unverified client transforms/forged `signed_spec_sha256` millimeter claims server-side (`TM21`), and pin regional EU/India PII vaults & `180d` CERT-In ICT logs away from unauthorized third-country replication (`TM22`).
