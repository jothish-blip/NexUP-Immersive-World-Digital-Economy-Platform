# 01 · NexWorld Foundational Vision and Functional Architecture

**Phase 07 · 23 December 2026 (Corrected Review Edition) · Desk & Conceptual Architecture Research.** Defines **NexWorld** as the primary human-facing immersive world of NexUP (`SR01`), preserving the complete founder vision (`R01`, `R32`, `F01–F05, F18, F20–F23`) without narrowing the platform into a gaming world, shopping-only mall, or enterprise-only telemetry backend. Zero final MVP, pricing, or software stack (`Phases 11–15`) is selected.

[Program Charter](../00-program-foundation/research-program-charter.md) · [Complete Founder Vision](../01-founder-vision-platform-definition/01-founder-vision/nexup-complete-founder-vision.md) · [Environment Facets](../01-founder-vision-platform-definition/15-datasets/environment-classification-register.csv) · [Applications Matrix](data/applications_nexworld.csv) · [Verified Sources](data/sources.csv)

---

## 1. Foundational Definition & Role Inside NexUP

**NexWorld** is the persistent, multi-participant, navigable 3D/2D experience layer where individuals, households, workers, creators, businesses, and institutions explore spaces, communicate, collaborate, learn, work, host cultural events, and initiate physical-economy commerce. It strictly preserves every participant's unilateral freedom to enter, remain passive, leave quietly, disconnect, or reject immersive mode at any point. Architecturally, it respects two non-negotiable lessons established across Phases 01–06:

1. **Coexistence of Persistent World Context and Direct Entry (`F02/F03`, `O21/VC21`, `EXP-09`):** Users can either traverse public plazas, neighborhoods, and themed districts as an embodied continuous world **or** jump straight via a standard web hyperlink (`N=1` instant entry) into a private room, retail inspection desk, engineering review bay, or lecture theatre — eliminating mandatory virtual street-walking before useful work begins.
2. **Equal-Footing Client-First Affordability (`Phase 06 S05 vs S13 vs S06` Hypothetical Scenarios):** High visual aspiration (AAA realism benchmarks on capable workstations/headsets) must degrade gracefully into compact client-rendered browser experiences and accessible `2D WCAG` fallbacks (`W01`) so mobile users in India (provisional low-RAM smartphone targets e.g. `~4GB` class pending `EXP_N08` testing) and low-bandwidth students are not locked out or forced onto costly continuous server-side GPU streams (`$0.805–$0.9664/GPU-hr` tariff ref, `T09`).

```mermaid
flowchart TB
  User["Participant Device\n(Low-Resource Phone / Laptop / Desktop / TV / XR)"] -->|Direct Deep URL - 0 Walk Delay| Router["Entry & Access Controller\n(NexNodes Auth + 2D Fallback Check)"]
  User -->|World Portal / District Street| Plaza["NexWorld Public Commons\n(Physical Twins EN15 & Fiction EN16)"]
  Router -->|Low-Bandwidth or Unsuitable 2D Task\nAP06 AP07 AP11 AP16| Fallback2D["2D Web Parity & Form Interface\n(Accessible Fast Checkout / Forms)"]
  Router -->|Single-User Utility\nN=1 CAD / Fit / Job Preview| PrivateRoom["Direct Scoped Room\n(Wakes From Cold Snapshot)"]
  Plaza -->|Opt-In Navigation or Teleport| SharedHub["Shared Interactive Spaces\n(Retail Co-Buy / Labs / Events / Clubs)"]
  PrivateRoom <-->|Invite Peers or Advisor| SharedHub
  SharedHub -->|Attribution or Phase 13 Payment Handoff| Merchant["External Merchant / Employer / LMS\n(Merchant-Direct Evaluated or Phase 13 Compliant Rail)"]
```

---

## 2. Seventeen Physical, Hybrid, and Digital Environment Classes (`EN01–EN17`)

Drawing directly on Phase 01's [environment classification register](../01-founder-vision-platform-definition/15-datasets/environment-classification-register.csv), NexWorld organizes participation across **all 17 non-speculative environment facets (`EN01–EN17`)** administered with clean privacy boundaries (`NexHousing`, Phase 09) rather than a single undifferentiated public street:

| Space Class Cluster | Registered Facets (`EN01–EN17`) | Representative NexWorld Use Cases | Default Visibility & Entry Policy | Economic / Sustenance Hypothesis |
|---|---|---|---|---|
| **Personal & Domestic** | `EN01` Personal studio · `EN02` Residential home/apartment · `EN14` Persistent archive | Hobby bench, saved spatial research layout, hosting invited family/friends (`DAX102`, `J03`) | Private-by-default (`0` uninvited drop-ins); explicit guest link with expiry | Free baseline (`<=quota`) or optional hobby storage tier (`BM01`, unvalidated `D0`) |
| **Commercial & Service** | `EN03` Retail showroom · `EN07` Advisory booth · `EN17` Hybrid delivery link | Household sofa clearance (`DAX103`), hardware support exploded-part triage (`DAX054`), eyewear fit | Instant deep-link from merchant site **or** opt-in commercial district pin (`BM02/BM14`) | B2B SaaS / attribution; evaluated Merchant-Direct checkout (`S04`) + Phase 13 options open |
| **Institutional, Civic & Learning** | `EN04` Civic hall · `EN05` Classroom · `EN06` Industrial plant · `EN10` Lab | Hazardous substation rehearsal (`DAX098`), anatomy lab (`DAX101`), transit redesign hearing (`DAX001`) | Verified cohort roster (`W14/W15`) or open civic consultation URL (`AP10`) | Institutional/enterprise/public procurement contracts (`BM03/BM08`) |
| **Cultural, Social & Public** | `EN08` Club room · `EN09` Theatre · `EN11` Plaza · `EN12` Office · `EN13` Temporary booth | Recurring hobby clubs (`AP08`), concerts (`J24`), fragile museum artefacts (`AP17`), design review (`DAX040`) | Opt-in public discovery plazas (provisional `SA08` boundaries active) vs locked club/office rooms | Timed venue hosting, white-label ticketing software, opt-in sponsors (`BM05/BM10`) |
| **Representational Dualism** | `EN15` Physical-world twins · `EN16` Original fictional/abstract worlds | Airport/hotel wheelchair route check (`AP03`), fictional sci-fi festival gallery (`AP09/AP12`) | Strict metadata labeling (`Real Venue Date vs Fictional Concept` `F01/EN15`) | Referral/venue validation vs creator entertainment/publishing (`BM06/BM18`) |

---

## 3. Navigation, Discovery, Real-Time vs. Asynchronous Continuity, and Provisional Realism Tiers

1. **Navigation Without Compulsory Friction (`O21`, `EXP_N01`/`EXP-09`):** Traditional virtual worlds force users to install gigabytes and "walk" across empty avenues to browse a catalog — a pattern linked in Phase 04 secondary findings (`YouGov 85%` rejection; `26%` registration drop). NexWorld must support **continuous spatial walking**, **district waypoint hopping**, **searchable directory maps**, and **single-click web URL teleportation** equally — preserving instant exit/disconnect at every step.
2. **Real-Time Presence vs. Asynchronous Continuity (`O83`, `J31`):** Not every productive interaction happens simultaneously across timezones (`F04`, `R12`). NexWorld decouples **shared live sessions** (spatial voice/pointers during booked windows) from **persistent ambient state** (`pinned design notes`, `versioned object proposals`, `event schedules`, `What Changed` digests upon return). A user can inspect an architect's annotated kitchen layout offline at midnight in Mumbai and leave timestamped spatial comments for a London contractor without synchronized presence or idle server compute.
3. **Graceful Multi-Tier Realism (`Section 7`):** True to the founder's long-term goal of high visual quality without hardware elitism (`F20/F21`), NexWorld adapts from one canonical scene description through candidate device tiers (**exact budgets remain provisional design hypotheses pending Phases 11–12 & `EXP_N08`**):
   - *Tier A (High Fidelity):* Full PBR shading, detailed lighting, high-polygon LODs, optional VR/AR stereo or desktop displays (`S05/S13` desktop/headset mode).
   - *Tier B (Light Browser Client):* Simplified LOD geometry, baked lighting, compressed textures targeted provisionally at low-resource laptops/smartphones without overheating (`EXP_N08` required).
   - *Tier C (Accessible 2D Parity):* Orthographic/photo card views, captions, screen-reader landmarks (`W01` `XAUR`), and clean keyboard/form controls so nobody loses access due to hardware cost, slow links, or vestibular motion sensitivity.
