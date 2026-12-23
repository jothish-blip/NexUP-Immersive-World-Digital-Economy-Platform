# 05 · Cross-System Integration, End-to-End Journeys, and Validation Plan

**Phase 07 · 23 December 2026 · Integration Architecture & Pre-Build Validation Design.** Defines exact conceptual boundaries between **NexWorld**, **NexEngine**, **NexHousing**, **NexNodes**, and **External Merchant/Service Systems** (`INT01–INT10`), maps **12 complete end-to-end user journeys (`J01_AVATAR–J12_HANDOFF`)**, evaluates **8 real-world platform benchmarks (`CMPW01–CMPW08`)**, and specifies **8 unexecuted validation experiments (`EXP_N01–EXP_N08`)**. Leaves **Phases 08–10** design unstarted cleanly.

[Interfaces CSV](data/cross_system_interfaces.csv) · [12 User Journeys CSV](data/user_journeys.csv) · [Comparators & Experiments CSV](data/comparative_platforms_and_experiments.csv) · [Phase 01 Dependencies](../01-founder-vision-platform-definition/15-datasets/system-dependency-matrix.csv)

---

## 1. Cross-System Integration & Ownership Boundaries (`INT01–INT10`, `SD01–SD18`)

NexWorld neither authors assets (`NexEngine` — Phase 08), administers tenant leases (`NexHousing` — Phase 09), nor clears legal identities or financial escrow (`NexNodes` — Phase 10 / `Phase 13` real-world checkout). Keeping strict ownership separation prevents circular state corruption when rooms expire, creators withdraw assets, or mobile connections drop:

```mermaid
sequenceDiagram
  autonumber
  actor U as Participant (Browser / XR)
  participant W as NexWorld Experience
  participant H as NexHousing Access (P09)
  participant E as NexEngine Content (P08)
  participant N as NexNodes Ledger/Auth (P10)
  participant M as Merchant / LMS (External P13)

  U->>W: Open deep URL or walk portal to Showroom / Lab
  W->>N: Validate persona token & block/recording rules (INT05/06)
  W->>H: entry_request(room_id, active_user) (INT03)
  H-->>W: ACL OK + Wake room from cold snapshot (INT04)
  W->>E: Request device-tier release_id + shader cap check (INT01/02)
  E-->>W: Compact LOD stream / fallback card (N=1 ready)
  opt Shared Collaborative Activity
    U->>W: Mutate object layout / ask question (CAS rev N)
    W->>N: Atomic intent commit -> return rev N+1 tail (flows 13)
  end
  opt Physical Purchase / Institutional Grade
    U->>W: Approve final configuration / click buy
    W->>N: Log attribution / assessment event (INT07)
    N->>M: Hand off directly to Merchant Acquirer or LMS API (0 retail escrow)
  end
  U->>W: Quiet Leave -> Occupants == 0 -> H flushes snapshot & hibernates
```

---

## 2. Representative End-to-End User Journeys (`user_journeys.csv`, Section 6 Coverage)

| Journey ID & Focus (`Phase 01/02`) | Entry (`URL` vs `World`) | Collaborative & Economic Value Flow | Failure Mode & Graceful Fallback | Strongest `2D` Alternative |
|---|---|---|---|---|
| **`J01_AVATAR`** Customization (`J02/O54`) | App config / deep URL | Stylized-to-realistic preset preview inside private room (`EN01`) | Invalid/heavy asset reverts cleanly to prior safe revision | Standard `2D` profile photo |
| **`J02_FRIENDS`** Private Regrouping (`J03/O55`) | Non-forwardable invite link | Audible roster check -> club room (`AP08`) -> spatial voice + captions -> silent exit | Forwarded invite stopped by revocable ACL link (`O55`) | Discord / WhatsApp group call |
| **`J03_SHOPPING`** Household Sofa Fit (`DAX103`) | Merchant product page URL | Household dyad + sales specialist inspect true clearance -> link to merchant cart (`$0` NexUP escrow) | Drops cleanly to dimensioned `2D` spec sheet & cart | Retailer gallery + WhatsApp |
| **`J04_CONCERT`** Cultural Concert (`J24/O76`) | Promoter ticket portal URL | Ticket verified -> crowd-capped stage shard -> spatial applause & overflow routing | Stream interruption shifts to `2D` audio replay / promoter refund | YouTube Live + 2D seat chart |
| **`J05_CONF`** Engineering CAD Review (`DAX038/040`) | Calendar invite direct link | Engineers orbit BIM clash (`v4`), pin approval -> optional opt-in mixer lounge (`J25`) | Slow 4G switches smoothly to annotated orthographic `2D` snapshots | Autodesk Viewer `2D` + Zoom |
| **`J06_SUPPORT`** Hardware Part Triage (`DAX054`) | Support ticket deep URL | Customer & remote specialist point at exploded fastener twin before parts dispatch | Instant downgrade to labelled `2D` parts callout PDF | Video call + annotated manual |
| **`J07_EDULAB`** Hazardous / Anatomy Lab (`DAX098/101`) | University LMS LTI launch | Cohort rehearses step-locked hazard procedure (`AP05`), minor ACLs isolated -> LMS grade sync | Budget phone/offline loads lightweight `2D` procedural assessment | Lab videos / physical lab |
| **`J08_PROPERTY`** Showroom & Venue (`EN03/BM05`) | Browser portal / direct link | Tenant configures room, publishes merchant site embed + portal pin; pays active hosting only | Empty periods hibernate (`$0` idle GPU bleed `S13`) | Standalone Shopify + Calendly |
| **`J09_CIVIC`** Urban Transit Hearing (`DAX001/AP10`) | Municipal notice QR / link | Citizen toggles Proposed vs Existing at eye/wheelchair height -> logs structured objection | `2D` side-by-side slider guarantees universal civic access | PDF plans + municipal web form |
| **`J10_RETURN`** Long-Absence Return (`J31/O83`) | Re-login / email link | Views concise `"What Changed"` digest (`0` streak penalties) + restores draft or exports ZIP (`RK08`) | Expired space still permits portable asset export | Web account changelog |
| **`J11_WARP`** Deep-Link vs World Walk (`VC21/O21`) | Public plaza / bookmark URL | Tests smooth portal jump vs ambient aisle discovery across adjacent showrooms | High-latency transfer cancels cleanly to `2D` room preview card | Hyperlinked browser tabs |
| **`J12_HANDOFF`** Cross-Device Reconnect (`PL07/10`) | Mobile `4G` -> Desktop resume | Phone commuter inspects `mobile LOD`; reconnects cleanly mid-session on desktop at exact revision | Offline mobile edit queue merges via `checkpoint + delta` (`flows 12`) | Notion / Google Docs cloud sync |

---

## 3. Existing Platform Comparisons (`CMPW01–CMPW08`) & Proposed Validation Suite (`EXP_N01–EXP_N08`)

> **Epistemic Status:** Rows `CMPW01–CMPW08` cite external empirical architectures (`VRChat`, `Roblox`, `EVE TiDi`, `Second Life`, `Meta Horizon/Workrooms`, `Gather 2.0`, `Rec Room/ENGAGE XR`, `Browser BIM/2D`). Rows **`EXP_N01–EXP_N08`** remain **100% PROPOSED / NOT EXECUTED (`D0`)** — prepared solely for authorized **Phase 15** prototyping without any fabricated survey metrics or user outreach here.

1. **Structural Lessons From Comparable Virtual Worlds (`CMPW01–CMPW08`):**
   - **`Roblox` (`W02`) & `EVE TiDi` (`W03`) vs. `VRChat` (`W04`):** Single giant uninstanced rooms freeze simulation ticks (`0.1x` in EVE fleet battles), while unmoderated user avatars crash mid-range clients (`VRChat`). Dynamic per-room capacity shards (`MaxPlayers`) + client Trust shader limits (`VRChat`) preserve frame rate without crashing adjacent rooms.
   - **`Second Life` (`E10`), `Workrooms` (`F03`), `Rec Room` & `ENGAGE XR` (2026 failures):** Always-on parcel fees, enterprise single-client dependency, heavy headset requirements, and consumer hype collapsed all three high-profile 2026 competitors despite `150M+` legacy accounts — validating `PL06` hibernation, `2D/web` parity, and open export guarantees.
2. **Conceptual Pre-Build Validation Experiments (`EXP_N01–EXP_N08` — Strictly Unexecuted):**
   - **`EXP_N01` (`EXP-09`):** Direct `1`-URL deep-link vs forced plaza walking (`DAX103` sofa & `DAX100` stadium). *Disproof condition:* Any unrequested walking friction causes `>=2x` bounce or negligible accidental discovery lift.
   - **`EXP_N02` (`EXP-05`):** Cross-task workflow completion comparing `Approach C` modular web tabs vs client-rendered hibernated `Approach D` under identical rendering (`S05` vs `S13`).
   - **`EXP_N03` (`EXP-07A`):** Packet-loss (`5%–20%`) and `30s` cellular disconnect recovery validating `checkpoint + tail` sync (`PL07/PL08`) with zero silent overwrite or duplicate booking.
   - **`EXP_N04` (`EXP-07B`):** 6-person design discussion comparing directional spatial audio + captions (`W11/W12`) vs flat mono video call (measuring turn overlaps and `NASA-TLX` listening fatigue).
   - **`EXP_N05` (`EXP-07C`):** Day-30 absentee return (`O83/J31`) testing concise `"What Changed"` orientation card vs unguided cold spawn into altered workspace.
   - **`EXP_N06` (`EXP-06`/`EXP-07D`):** Private study/hobby club retention with zero streaks vs streak/decay reminders (`SA06` / testing core assumption **`A05`**!).
   - **`EXP_N07` (`EXP-07E`):** Usability & safety red-team probing `2-ft` boundary (`W05`), visible audience roster, forward-invite revocation (`O55`), and `O118` recording notice (`J02/J03`).
   - **`EXP_N08` (`EXP-08`):** `4GB` budget-Android over `4G` comparing lightweight browser 3D LOD vs pure `2.3 MB` `2D` parity fallback (`thermal throttle <5 min` & battery guard).
