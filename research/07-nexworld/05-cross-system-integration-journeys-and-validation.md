# 05 · Cross-System Integration, End-to-End Journeys, and Validation Plan

**Phase 07 · 23 December 2026 (Corrected Review Edition) · Integration Architecture & Unexecuted Validation Design.** Defines conceptual boundaries across **NexWorld**, **NexEngine**, **NexHousing**, **NexNodes**, and **External Commerce/Payment Rails** (`INT01–INT10`), maps **12 end-to-end user journeys (`J01_AVATAR–J12_HANDOFF`)**, compares **8 external world architectures (`CMPW01–CMPW08`)**, and defines **8 strictly UNEXECUTED validation experiments (`EXP_N01–EXP_N08`)**. Leaves pricing/splits unapproved (`88/12` omitted as NexUP policy) and keeps **Phase 13 payment paths open** beyond the evaluated Merchant-Direct model.

[Interfaces CSV](data/cross_system_interfaces.csv) · [12 User Journeys CSV](data/user_journeys.csv) · [Comparators & Experiments CSV](data/comparative_platforms_and_experiments.csv) · [Phase 01 Dependencies](../01-founder-vision-platform-definition/15-datasets/system-dependency-matrix.csv)

---

## 1. Cross-System Integration, Licensing & Legal Withdrawal Boundaries (`INT01–INT10`)

NexWorld neither authors scenes (`NexEngine` — Phase 08), administers tenant space leases (`NexHousing` — Phase 09), nor clears legal identities and settlement obligations (`NexNodes` — Phase 10 / `Phase 13` payments). Crucially, **`INT08/INT09` enforce a clear legal distinction on content withdrawal**:
- *Voluntary Creator Deprecation:* Non-infringing paid/commissioned tenant rooms may retain scoped runtime snapshots or exported backups strictly as permitted under their license contracts (`Phase 08/09` licensing rules).
- *Mandatory Legal / Safety Takedowns (DMCA/IP Infringement, Malware, Privacy Violation, Court Order):* NexUP cannot preserve illicit access or copies; infringing or unsafe releases must terminate distribution/execution cleanly while alerting affected spaces to substitute compliant alternatives (`Phase 14` security & IP governance).
- *Unapproved Creator Economics (`INT09`):* External benchmarks cited in Phase 06 (`Fab 88/12`, `Roblox 30.7% DevEx`) are **comparators only — NexUP has NOT approved any revenue-split ratio**.

```mermaid
sequenceDiagram
  autonumber
  actor U as Participant (Browser / XR)
  participant W as NexWorld Experience
  participant H as NexHousing Access (P09)
  participant E as NexEngine Content (P08)
  participant N as NexNodes Ledger/Auth (P10)
  participant M as Merchant / Payment / LMS (P13)

  U->>W: Open deep URL or walk portal (Free to leave anytime)
  W->>N: Validate persona token & block/recording rules (INT05/06)
  W->>H: entry_request(room_id, active_user) (INT03)
  H-->>W: ACL OK + Wake room from cold snapshot (INT04)
  W->>E: Request device-tier release_id + shader cap check (INT01/02)
  E-->>W: Compact LOD stream / 2D fallback (N=1 ready)
  opt Shared Collaborative Activity
    U->>W: Mutate object layout / ask question (CAS rev N)
    W->>N: Atomic intent commit -> return rev N+1 tail (flows 13)
  end
  opt Physical Purchase or Compliant Service Settlement
    U->>W: Approve configuration / initiate external checkout
    W->>N: Log attribution / assessment event (INT07)
    N->>M: Handoff (Evaluated Merchant-Direct OR Phase 13 compliant rail)
  end
  U->>W: Quiet Leave / Disconnect -> Occupants == 0 -> H flushes snapshot & hibernates
```

---

## 2. Representative End-to-End User Journeys (`user_journeys.csv`)

| Journey ID & Focus (`Phase 01/02`) | Entry (`URL` vs `World`) | Collaborative & Economic Value Flow | Failure Mode & Graceful Fallback | Strongest `2D` Alternative |
|---|---|---|---|---|
| **`J01_AVATAR`** Customization (`J02/O54`) | App config / deep URL | Stylized-to-realistic preset preview inside private room (`EN01`) | Invalid/heavy asset reverts cleanly to prior safe revision | Standard `2D` profile photo |
| **`J02_FRIENDS`** Private Regrouping (`J03/O55`) | Non-forwardable invite link | Audible roster check -> club room (`AP08`) -> spatial voice + captions -> silent exit | Forwarded invite stopped by revocable ACL link (`O55`); zero location tracking | Discord / WhatsApp group call |
| **`J03_SHOPPING`** Household Sofa Fit (`DAX103`) | Merchant product page URL | Household dyad + advisor inspect clearance -> checkout via evaluated merchant-direct or Phase 13 rail | Drops cleanly to dimensioned `2D` spec sheet & cart | Retailer gallery + WhatsApp |
| **`J04_CONCERT`** Cultural Concert (`J24/O76`) | Promoter ticket portal URL | Ticket verified -> crowd-capped stage shard -> spatial applause & overflow routing | Stream interruption shifts to `2D` replay / promoter refund rules | YouTube Live + 2D seat chart |
| **`J05_CONF`** Engineering CAD Review (`DAX038/040`) | Calendar invite direct link | Engineers orbit BIM clash (`v4`), pin approval -> optional opt-in mixer lounge (`J25`) | Slow link switches smoothly to annotated orthographic `2D` snapshots | Autodesk Viewer `2D` + Zoom |
| **`J06_SUPPORT`** Hardware Part Triage (`DAX054`) | Support ticket deep URL | Customer & specialist point at exploded fastener twin before parts dispatch | Instant downgrade to labelled `2D` parts callout PDF | Video call + annotated manual |
| **`J07_EDULAB`** Hazardous / Anatomy Lab (`DAX098/101`) | University LMS LTI launch | Cohort rehearses step-locked hazard procedure (`AP05`), minor ACLs isolated -> LMS grade sync | Low-resource device/offline loads lightweight `2D` step quiz | Lab videos / physical lab |
| **`J08_PROPERTY`** Showroom & Venue (`EN03/BM05`) | Browser portal / direct link | Tenant configures room, publishes merchant site embed + portal pin | Cold dormancy avoids hypothetical `24/7` server costs (`SW-OCC-10`) | Standalone Shopify + Calendly |
| **`J09_CIVIC`** Urban Transit Hearing (`DAX001/AP10`) | Municipal notice QR / link | Citizen toggles Proposed vs Existing at eye/wheelchair height -> logs structured objection | `2D` side-by-side slider guarantees universal civic access | PDF plans + municipal web form |
| **`J10_RETURN`** Long-Absence Return (`J31/O83`) | Re-login / email link | Views calm `"What Changed"` digest (`0` streak penalties) + restores draft or legal export | Expired space permits compliant export of user-owned content (`RK08`) | Web account changelog |
| **`J11_WARP`** Deep-Link vs World Walk (`VC21/O21`) | Public plaza / bookmark URL | Compares instant portal jump vs ambient aisle discovery across adjacent spaces | Slow transfer cancels cleanly to `2D` card (`O21`) + disconnect option | Hyperlinked browser tabs |
| **`J12_HANDOFF`** Cross-Device Reconnect (`PL07/10`) | Mobile `4G` -> Desktop resume | Phone user inspects low-resource LOD; reconnects cleanly mid-session on desktop | Offline mobile edit queue merges via `checkpoint + delta` (`flows 12`) | Notion / Google Docs cloud sync |

---

## 3. Existing Platform Comparisons (`CMPW01–CMPW08`) & Unexecuted Validation Plan (`EXP_N01–EXP_N08`)

> **Epistemic Guardrail:** Rows `CMPW01–CMPW08` compare documented external systems (`VRChat`, `Roblox`, `EVE TiDi`, `Second Life`, `Meta Horizon/Workrooms`, `Gather 2.0`, `Rec Room/ENGAGE XR`, `Browser BIM/2D`). Rows **`EXP_N01–EXP_N08`** are **100% PROPOSED / NOT EXECUTED (`D0`)** protocols designed for future Phases `10–15`; zero runtime latency, retention, or financial viability claims are proven here.

1. **Structural Lessons From Comparable Platforms (`CMPW01–CMPW08`):** Bounded instance capacity (`Roblox MaxPlayers` `W02`, `VRChat ~80-player` instance shielding `W04`) prevents single-node lockups (`EVE TiDi` `W03`); always-on region charges (`Second Life` `E10`), headset friction (`Workrooms`), and `2026` insolvency closures (`Rec Room`, `ENGAGE XR`) demonstrate why cold hibernation, mobile/2D parity, and non-proprietary export options matter.
2. **Conceptual Pre-Build Validation Experiments (`EXP_N01–EXP_N08` — Strictly Unexecuted):**
   - **`EXP_N01` (`EXP-09`):** Direct URL deep-link vs walking navigation (`DAX103`, `DAX100`) — measuring bounce & task time directly.
   - **`EXP_N02` (`EXP-05`):** Cross-task workflow comparison (`Approach C` modular tabs vs client-rendered `Approach D` under matched fidelity).
   - **`EXP_N03` (`EXP-07A`):** Cellular disconnect/packet-loss stress testing `PL06` wake-latency targets (testing provisional `<2s` hypothesis) & `PL07/08` conflict recovery (`<=3s` target).
   - **`EXP_N04` (`EXP-07B`):** Spatial audio (`W11/W12`) + captions vs flat mono video call across desktop headphones & mono phone speakers (`NASA-TLX` fatigue).
   - **`EXP_N05` (`EXP-07C`):** Absentee return comprehension (`O83/J31`) testing `"What Changed"` digest vs cold world landing.
   - **`EXP_N06` (`EXP-06`/`EXP-07D`):** Voluntary club/study retention testing **`A05`** without forced streaks (`W10`).
   - **`EXP_N07` (`EXP-07E`):** Usability & safety walk-through calibrating provisional personal boundary spacing (`W05` comparator), audience visibility, invite revocation (`O55`), & recording notices (`O118`).
   - **`EXP_N08` (`EXP-08`):** Field device performance across low-resource smartphones (provisional `~4GB` target) testing lightweight client 3D vs `2.3 MB` `2D` fallback.
