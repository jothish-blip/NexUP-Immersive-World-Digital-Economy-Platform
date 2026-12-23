# 04 · Role Permissions, Due Process, Takedown Governance & Appeal Workflows

**Phase 14 · 23 December 2026 · Reconciled `12`-Role Zero-Trust Access Model (`RBAC01–12`) & `12` Due-Process Workflows (`GOV01–12`).** Integrates Phase 09 `AC01–11` property permissions cleanly with dual-key platform admin rules, India `48h/30d` grievance SLAs, EU DSA `Art 17` Statement of Reasons, `Art 20/21` independent non-self-review appeals, and DMCA vs voluntary creator deprecation continuity (`O11/O113/O117/O124`).

[RBAC & Governance CSV](data/role_permissions_and_governance_appeals.csv) · [Verified Sources `SG12–SG17, SG28–29`](data/sources.csv)

---

## 1. Reconciled Cross-System Role Matrix (`RBAC01–RBAC12`)

Every human and automated role explicitly distinguishes **Authorized Scope** from **Prohibited Lateral Access** and **Dual-Key Break-Glass Controls**:
- **World, Property & Institutional Roles (`RBAC01–06` Reconciling `AC01–10`):** Mall Operators (`AC01`) manage infrastructure leases **with zero RLS read access to tenant customer orders, chat, or school grades (`TM05/DSP10`)**; Merchants/Educators (`AC02`) control layouts, SKU links (`API01`), & `Layer 4` exports; Staff/Guests (`AC04–06`) hold timed JWTs terminated `<5s` active + `HTTP 403` offline (`STA-04`); Students `<18` (`AC08`) stay isolated behind `LTI/SSO` + zero behavioral tracking (`DPDP §9`); and Creators (`AC10`) hold versioned `SHA-256` template publishing rights **with zero runtime access inside tenant spaces (`TM05`)**.
- **Separated Staff & Governance Roles (`RBAC07–12` Closing `R25` Single-Reviewer Bias):**
  - **L1 Moderators (`RBAC07`):** Inspect flagged redacted tickets (`no random room browsing!`) and apply temporary mutes/quarantines ONLY; emit structured `DSA Art 17` notices (`GOV02`).
  - **Independent L2 Appeals & India Grievance Officer (`RBAC08`):** Physically/logically separated from originating L1 actions (`strictly barred from reviewing own flags per R25 / DSA Art 20`), holding authority to reverse errors and reinstate accounts/payouts (`O124`) + owning India `48h/30d` statutory queues (`SG14`).
  - **FinOps (`RBAC09`), SOC/SRE (`RBAC10`), Dual-Key `AC11` Break-Glass (`RBAC11`), & DPO/Counsel (`RBAC12`):** Enforce WebAuthn AAL3 hardware keys, `<2h` peer-audited DB break-glass, mandatory 2-person authorization + room audit beacons for rare emergency `AC11` entries (excluding sealed CSAM statutory holds), & honest acknowledgment that single founders at `S01` stage lack multi-person separation until team hiring!

---

## 2. Proportionate Moderation, IP/Lease Continuity & Appeal Flow (`Mermaid Diagram 2`)

```mermaid
flowchart TD
  TRIG["Trigger: User Silent Report / Hash Alert / DMCA / KYB Hold / Lease Arrears"] --> TRIAGE{"Urgent Harm or CSAM? (GOV01)"}
  TRIAGE -- "Yes: Active Harm / CSAM" --> EMERG["Immediate Mute/Quarantine (<15m Target) + 18 U.S.C. 2258A Hold"]
  TRIAGE -- "No: Policy / IP / Lease / Payout" --> NOTICE["Issue DSA Art 17 Statement of Reasons + Specific Rule/Hash (GOV02)"]
  EMERG --> NOTICE
  NOTICE --> CONT{"Creator Discontinuation vs Infringement? (GOV04/05)"}
  CONT -- "Voluntary Sunset (O117)" --> GRACE["Block New Installs + Honor Live Pinned Manifest & Layer 4 Export >=30d"]
  CONT -- "Verified DMCA Court/Notice" --> DELIST["Quarantine Disputed Mesh + Preserve Tenant Layer 4 Customer Data (RJ05)"]
  CONT -- "User / Seller / Worker Dispute" --> HOLD["Decouple Undisputed Milestone Funds ($540 Released / $400 Held REC-06)"]
  NOTICE --> APPEAL{"User Contests Free Within Portal? (GOV03 / O113)"}
  APPEAL -- "Yes" --> L2["Independent Non-Originating L2 Human Reviewer + IN 48h Ack / <=72h Target"]
  L2 -- "Overturned (Discord ~1-3% / Meta Benchmarks SG28/29)" --> REINST["Restore Reach/Payout + Purge False Strike (O124)"]
  L2 -- "Upheld" --> EXT["Offer Certified Out-of-Court Escalation (DSA Art 21 / India Consumer Comm. GOV08)"]
```

- **Key Anti-Retaliation & Monitoring Safeguards (`GOV10–12`):** Reporters stay confidential from accused harassers/employers (`F22`); blocked users cannot leave retaliatory store reviews (`GOV10`); engineering PRs touching telemetry require DPO privacy checks (`GOV11`); and annual aggregate public transparency reports track takedown rates, overturns, and resolution latency (`GOV12`).
