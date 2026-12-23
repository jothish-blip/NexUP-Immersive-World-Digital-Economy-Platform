# 03 · Data Rights, Crypto-Shredding Retention & Multi-Jurisdictional Applicability

**Phase 14 · 23 December 2026 · `12`-Class Data Retention Schedule (`PRIV01–PRIV12`) & `12`-Framework Legal Applicability Matrix (`JM01–JM12`).** Explicitly separates **Documented Official Law (`HTTP 200` primary statutes/rules)** from **Architectural Engineering Interpretation** and **Mandatory Qualified Counsel Review Gates (`LGATE-01..04`)**.

[Privacy & Jurisdictions CSV](data/privacy_retention_and_jurisdictions.csv) · [Verified Sources `SG10–SG26, SG32`](data/sources.csv)

---

## 1. Data Lifecycle, Crypto-Shredded Erasure & Export Schedule (`PRIV01–PRIV12`)

- **Solving the `7–10 yr` Tax Lock vs GDPR/DPDP Erasure Collision (`O16 / O86` `P13-AUD-05`):** Each user's personal identity vault (`SVC01`: email, legal name, shipping tokens) uses envelope encryption with a per-user KMS key (`PRIV01`). Deleting an account enforces **immediate `0h` processing/visibility suspension** with optional irreversible immediate wipe OR a bounded `<=30d` user recovery window before **destroying the per-user KMS key (`crypto-shredding`)** while erasing `NexWorld` persona links (`PRIV02`). Double-entry accounting ledgers (`SVC13`) retain strictly immutable pseudonymized invoice references (`GDPR Art 17(3)(b)` statutory tax/fraud retention `7–10 yrs`, `PRIV05`) without allowing room/chat re-identification (`verified in STEST-07`).
- **Biometrics, Voice & XR Telemetry Exclusion (`PRIV03, PRIV04`):** Server-side voiceprints and raw iris/face biometric geometry are **disabled by design** (`client blendshapes ephemeral only; 0s raw audio retention`), neutralizing exposure under **US COPPA 2025 biometrics (`SG23`)**, **GDPR `Art 9`**, and state biometric laws (`e.g. Illinois BIPA 740 ILCS 14`) pending local legal verification.
- **Portability & Post-Shutdown / Lease Rights (`PRIV07, PRIV08, PRIV12`):** Tenant `Layer 4` `.glb/.ktx2` configurations, JSON inventory specs, and merchant order/LTI grade records (`O85`) remain decoupled from property leases cleanly (`>=30d` post-expiry / `>=60d` platform sunset export window), excluding copyrighted third-party `Layer 1` master templates (`RJ03`) and `18 U.S.C. §2258A` quarantined contraband (`PRIV09`). Shared phones keep zero PII in `IndexedDB` (`PRIV12 <500ms FB12 wipe`), while database DR snapshots replay `revocation_wal` BEFORE opening restored traffic (`PRIV08`).

---

## 2. Multi-Jurisdictional Law Matrix (`Documented Mandate` vs `Open Counsel Gate`)

| Jurisdiction (`ID`) | Documented Primary Authority (`Verified HTTP 200`) | Operational Impact on NexUP Design | Open Legal/Counsel Gate (`No Legal Clearance Claimed`) |
|---|---|---|---|
| **India Privacy & Children (`JM01`)** | **DPDP Act 2023 `§9` (`SG10`) & DPDP Rules 2025 Nov 13 2025 `Rule 10` (`SG11`)** | `<18` minor ban on tracking, behavioral monitoring & targeted ads; verifiable guardian/DigiLocker virtual-token consent; 18-mo phased rollout | Confirm Rule 10 DigiLocker API accreditation & school institutional consent boundary (`LGATE-01/02`) |
| **India Cyber & Intermediary (`JM02/03`)** | **CERT-In `§70B(6)` (`SG13`), IT Rules `2021` (`SG12`), CPA `2019` Rules (`SG14`)** | **6-hour cyber incident report**, **`180-day` IN ICT logs** + NTP sync, **`48h` grievance ack / `30d` redress**, `24h` NCII lock, & dark-pattern ban | Confirm SSMI threshold (`5M` users), IN log residency scope, & SaaS vs marketplace status (`LGATE-03`) |
| **US Federal Minors & Fraud (`JM04/05/06`)** | **COPPA 2025 Final Rule (`SG23` eff. June 23 2025 / comp. Apr 22 2026), `18 U.S.C. §2258A` (`SG26`), `INFORM` (`SG32`), `16 CFR 435`** | Separate third-party opt-in VPC, expanded biometrics, mixed-audience rules; mandatory **NCMEC** CSAM/enticement reports (`21.3M` in `2025`); seller KYB (`>=200/$5k`) | Register NCMEC ESP pre-UGC (`LGATE-01`); US counsel check on state `BIPA`/MTLs (`ilga.gov` timed out `000`; old `ftc.gov` slugs `404` `LGATE-04`) |
| **EU Data, DSA & EAA (`JM07/08/09`)** | **GDPR (`SG15`), Digital Services Act (`SG16/17`), EAA `Dir 2019/882` (`SG18`) & `EN 301 549` (`SG19`)** | `72h` GDPR breach (`Art 33`), `Art 17/20/25`, **DSA `Art 16/17` Statement of Reasons, `Art 20/21` independent appeals**, `Art 28` minor ad ban, & **EU EAA June 28 2025** accessibility parity | Appoint EU representative/SCCs (`EUR-Lex returned 202 WAF`), confirm micro-enterprise DSA exemption edges & external EAA audit (`LGATE-02/03/05`) |
| **UK Safety, Privacy & Work (`JM10/11/12`)** | **Online Safety Act & Ofcom Codes (`SG21` eff. July 25 2025, `<=GBP 18M/10% rev`), DSIT (`SG22`), `HMRC SI 2023/817`** | Mandatory UK Children & Illegal Harms Risk Assessments prior to UK open UGC/chat (`assessments due July 24 2025`); default-high minor privacy (`ICO AADC`); zero algorithmic shift control on contractors (`JM12`) | UK solicitor sign-off on Ofcom assessment & Age Assurance (`legislation.gov.uk` `202`, `ICO` `403` blocked `curl` — verify locally `LGATE-01/04`) |
