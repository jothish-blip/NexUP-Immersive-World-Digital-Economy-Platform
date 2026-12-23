# 05 · Industry Creation Workflows, Publishing Pipeline, and Marketplace Governance

**Phase 08 · 23 December 2026 · Functional Workflow & Release Architecture.** Traces **9 complete industry-specific creation workflows (`WF01–WF09`)** across retail, K–12/higher-ed, industrial CAD, architecture, concerts, rentals, creators, and API apps (covering all Phase 02 mapped opportunities), and defines the **8-stage publication, immutability, compatibility, and legal withdrawal lifecycle (`PUB01–PUB08`)**.

[Workflows CSV (`WF01–09`)](data/ai_generation_and_workflows.csv) · [Publishing Lifecycle CSV (`PUB01–08`)](data/publishing_economics_validation.csv) · [Phase 02 Engine Mapping](../02-global-industry-application-discovery/23-datasets/nexengine-opportunity-mapping.csv) · [Creator Capabilities (`CR01–28`)](../01-founder-vision-platform-definition/15-datasets/creator-capability-register.csv)

---

## 1. End-to-End Industry Creation Workflows (`WF01–WF09`)

| Workflow (`ID`) | Creator & `AP` Domain | Tooling, Imports & Script Path | Publishing, Access Control & Maintenance | Key Failure Risk & 2D Guard |
|---|---|---|---|---|
| **`WF01` Merchant Store** | `CS07` SME / Retailer (`AP13/14`, `DAX096/103`) | Room template + smartphone SKU capture (`AI02`) + CSV/Shopify feed (`CAP12`) | Verified merchant role (`NexNodes`) -> external site widget (`C`) & optional `NexWorld` booth | Wrong physical dimensions cause returns (`RK09`); dead feed falls back to `2D` product cart |
| **`WF02` School Lesson** | `CS08` Teacher (`AP05/17`, `DAX105`) | Curriculum preset + annotated model + `KHR`-style quiz step triggers + LMS LTI | Minor-isolated class ACL (`SA11`), recording locked (`O118`), light offline/mobile fallback | Prep >`30` min kills teacher uptake (`FPT-04`); unguided free-roam hurts recall (`Makransky`) |
| **`WF03` University Lab** | `CS11/09` Lab (`AP05`, `DAX098/101`) | External Blender/Maya models + hazard state machine + LMS transcript webhook | SSO cohort isolation (`CR05`) + multi-year portable archive export (`RK08`) | Electrical/medical inaccuracies violate `O67` -> mandatory faculty SME sign-off |
| **`WF04` Equipment Twin** | `CS09` Engineer (`AP02/04`, `DAX054`) | Native `STEP` CAD ingestion (`FMT05`) + automated LOD + exploded hatch triggers | Encrypted OEM `NexHousing` vault (`EN06/12`); invite-only service ticket URLs | `100M`-poly CAD crashes phones; stripped tolerances protect proprietary OEM geometry |
| **`WF05` Arch Walkthrough** | `CS04` Architect (`AP01/10`, `DAX001/104`) | Revit/`IFC` import (`FMT05/IfcOpenShell`) + `1.75m`/wheelchair eye-height toggles | Versioned client NDA room + signed `v1/v2` approval audit receipts (`PL08`) | Flattened `IFC` metadata breaks room labels unless schema parser retains tags (`NE11`) |
| **`WF06` Event Venue** | `CS12/02` Promoter (`AP12`, `J24`) | Parametric auditorium (`FMT01`) + spatial stage zones + promoter ticket check + overflow prefabs | Time-bounded `NexHousing` venue (`EN09/13`); `NexNodes` spins twin shards on surge (`INT04`) | Oversold laggy rooms or missing live captions fail event accessibility (`O76` remains open) |
| **`WF07` Rental Templates** | `CS04/10` Operator (`PF03`, `BM05`) | Modular interchangeable shells (`attach_points` `INT08`) + zero-code tenant furniture swaps | Tenant leases clean shell via `NexHousing` (`Phase 09`); creators keep master template IP | Monolithic fixed meshes prevent tenant customization (`O18` modularity balance) |
| **`WF08` Indie Experience** | `CS03/06` Creator (`AP09`, `DAX099`) | External DCC (`Blender/Godot`) + sandboxed triggers + multi-device profiler | Publisher KYC (`O116`) -> IP/malware check (`O14`) -> immutable release + open exit export | Retroactive platform fee shocks (`FPT-04`) or arbitrary account loss without appeal (`O74`) |
| **`WF09` API Business App** | `CS05/10` Developer (`AP04/13`, `BM12/14`) | Headless CLI + TypeScript/Wasm SDK (`CAP11/12`) + `NexNodes` secret proxy & webhooks | Git CI/CD staging twin -> pinned semantic `release_id` (`O14/107`) | Hardcoding merchant API keys in client scene JSON compromises external databases |

---

## 2. Eight-Stage Publication, Immutability, Continuity & Legal Takedown Lifecycle (`PUB01–PUB08`)

Publishing inside a persistent multi-user ecosystem must prevent a creator's unvalidated Friday-night edit from breaking live university exams or active retail stores on Monday morning (`O14`, `O107`, `O117`), while clearly separating **voluntary deprecation** from **mandatory legal/IP removal**:

```mermaid
sequenceDiagram
  autonumber
  actor C as Creator / Developer
  participant D as Draft & Normalize (PUB01-02)
  participant G as Sandbox & Legal Gate (PUB03-04)
  participant R as Immutable Registry (PUB05-07)
  participant W as Active Rooms / Tenants (INT01/08/09)

  C->>D: Edit module -> Upload glTF/USD/IFC + Wasm/Nodes
  D->>G: Auto-scale 1u=1m, generate LODs + 2D card
  G->>G: Enforce VM tick/RAM caps + Malware/IP/AI provenance check (O14/116)
  alt Fails Validation or Legal/Malware Policy
    G-->>C: Reject w/ diagnostic report (Keep v1.0.0 running safely)
  else Passes Gate
    G->>R: Sign & publish immutable release v1.1.0 (Coexists w/ v1.0.0 O107)
    R->>W: Opt-in scheduled tenant upgrade or emergency 1-click rollback (PUB07)
  end
  Note over R,W: Voluntary withdrawal honors licensed tenant snapshot (PUB08).<br/>DMCA infringement / malware / court takedown halts access & notifies tenants immediately.
```

- **Staged Review vs. Velocity (`O14`, `PUB03–04`):** Instant self-contained updates inside a creator's own *private draft* run immediately (`0` wait), whereas shared commercial, school, or discovery marketplace releases undergo automated sandbox resource checks plus tiered publisher trust verification (`O14/O116`).
- **Discovery & Privacy-Preserving Analytics (`CR24`, `CR26`, `PUB06`):** Public discovery mixes opt-in showcases without drowning external direct-URL merchant widgets, and creator engagement dashboards report strictly aggregated privacy-preserving telemetry (`CR24`, honoring `SA04/DPDP`) rather than deanonymized visitor histories.
- **Coexistence & Data Preservation (`O14`, `O107`, `O117`, `PUB05–07`):** Live tenants/classrooms pin specific immutable `release_id` hashes (`v1.0.0`), rolling forward to `v1.1.0` asynchronously after verifying compatibility — so active lessons never break mid-exam and returning tenant annotations/layouts migrate cleanly or roll back safely (`PUB07`).
- **Voluntary Withdrawal vs. Legal Takedown (`O74`, `PUB08`, `INT09`):** If a creator *voluntarily* discontinues a non-infringing tool or store template, licensed buyers/tenants retain scoped archived/runtime snapshots per contract while exporting open master geometry (`glTF/OpenUSD`). Conversely, **confirmed DMCA/copyright infringement, malware, privacy breaches, or unlawful content triggers immediate access and cache revocation**, notifying affected rooms cleanly to swap verified alternatives alongside a transparent creator appeal path (`O74`).
