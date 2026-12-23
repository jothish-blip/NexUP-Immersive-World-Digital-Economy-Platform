# 03 · Global Phase 02 Industry Workload Taxonomy and Rendering Budgets

**Phase 11 · 23 December 2026 · Complete `17`-Family + `34`-Residual Coverage Across ALL `419` ISIC Industry Classes (`WLG-AP01..WLG-AP18_UNMAPPED`).** Reconciles **Phase 02 / Phase 07** global classifications mathematically (`385` workflow-mapped classes + `34` `Insufficient evidence / default 2D` residuals = `419` total ISIC classes), quantifies spatial footprints, provisional triangle/draw-call budgets, PBR VRAM caps, crowd density, asset reuse, and defines strictly **where 3D graphics are essential, conditional, or cleanly bypassed for superior 2D interfaces**.

[Global 419-ISIC Workload Taxonomy CSV](data/workload_taxonomy_global.csv) · [Phase 07 419-Class Crosswalk](../07-nexworld/data/isic_419_crosswalk.csv) · [Phase 02 Register](../02-global-industry-application-discovery/23-datasets/immersive-application-register.csv)

---

## 1. Complete Cross-Economy Graphics Workload Matrix (`419 / 419` ISIC Classes)

| Workload (`AP` / ISIC Count) | Representative Domains Covered | Footprint (`m²`) | Tri Budget (`Low–Ultra`) | Draw Calls (`Low–High`) | VRAM Pool (`Wire MB`) | Visible Crowd (`Reuse %`) | Accuracy Lock & Graphics Verdict |
|---|---|---|---|---|---|---|---|
| `WLG-AP01` Layout (`33`) | Architectural homes, commercial pre-lease, offices | `180` | `45k–320k` | `55–240` | `18 MB` (`14.5`) | `10` (`65%`) | **`CRITICAL_LOCKED`**: Clashes & mm clearances exact; leases stay `2D` |
| `WLG-AP02` Equipment (`52`) | Industrial plants, robotics/machinery service bays | `120` | `60k–450k` | `65–280` | `20 MB` (`19.0`) | `8` (`50%`) | **`CRITICAL_LOCKED`**: Service hatch reach & lockout tags crisp; checklists `2D` |
| `WLG-AP03` Preview (`21`) | Accessible hotels, theatres, stadium seats, transit ramps | `450` | `35k–190k` | `45–180` | `16 MB` (`12.0`) | `4` (`75%`) | **`CRITICAL_LOCKED`**: Dated dimensions & wheelchair turn checks |
| `WLG-AP04` Support (`14`) | Hardware warranty triage, field tech exploded parts | `25` | `25k–150k` | `35–130` | `10 MB` (`8.5`) | `3` (`80%`) | **`CRITICAL_LOCKED`**: Exact screw/wire colors locked; FAQ stays `2D` |
| `WLG-AP05` Rehearsal (`10`) | Scarce science/clinical/substation/vocational training labs | `350` | `55k–360k` | `70–280` | `22 MB` (`20.5`) | `35` (`60%`) | **`CRITICAL_LOCKED`**: Dials, PPE zones & gauges NEVER blur silently |
| **`WLG-AP06` Physical (`32`)** | Clinical dentistry, physical therapy, hair/manual craft | `0` | **`0–0`** | **`0–0`** | `0` (`0.5`) | `2` (`100%`) | **`2D_PREFERRED` EXCLUSION**: Tactile care cannot virtualize; `2D` booking |
| **`WLG-AP07` Records (`68`)** | Taxes, banking KYC, payroll, permits, regulatory claims | `0` | **`0–0`** | **`0–0`** | `0` (`0.4`) | `2` (`100%`) | **`2D_PREFERRED` EXCLUSION**: `68` admin classes bypass 3D cleanly (`O21`) |
| `WLG-AP08` Gathering (`6`) | Homes, studios, study halls, opt-in recurring clubs | `240` | `30k–210k` | `45–190` | `15 MB` (`11.5`) | `40` (`85%`) | **`ADAPTIVE_FLEXIBLE`**: Graceful shadow/avatar trimming; task lists `2D` |
| `WLG-AP09` Publishing (`14`) | Versioned interactive media/art/3D storefront galleries | `160` | `40k–380k` | `50–260` | `22 MB` (`18.0`) | `20` (`55%`) | **`MODERATE_SCOPED`**: Turntable LOD showcase; licensing stays `2D` |
| `WLG-AP10` Civic (`44`) | Outdoor streetscapes, urban planning, public corridors | `25,000` | `70k–520k` | `85–380` | `24 MB` (`22.0`) | `60` (`70%`) | **`CRITICAL_LOCKED`**: Streamed tiles + impostors; sun/shadow massing faithful |
| **`WLG-AP11` Advice (`8`)** | Confidential legal, medical, financial counseling (`E2EE`) | `16` | `0–90k` | `0–90` | `6` (`2.0`) | `4` (`95%`) | **`2D_PREFERRED`**: Private video first; load 3D popup ONLY if anatomy/site inspected |
| `WLG-AP12` Live Events (`5`) | Concerts, keynote auditoriums & overflow crowd venues | `4,500` | `65k–480k` | `80–340` | `20 MB` (`21.0`) | `80` (`75%`) | **`ADAPTIVE_FLEXIBLE`**: `<=80`-peer GPU-instanced shards + video stage feed |
| `WLG-AP13` Custom Fit (`33`) | Parametric furniture, eyewear, watches, custom workshops | `90` | `35k–260k` | `40–190` | `18 MB` (`14.0`) | `12` (`78%`) | **`CRITICAL_LOCKED`**: `KHR_materials_variants` + real tape scale; groceries `2D` |
| `WLG-AP14` Co-Buying (`21`) | Private household furniture clearance & mall wings | `280` | `40k–240k` | `55–210` | `16 MB` (`13.5`) | `16` (`80%`) | **`CRITICAL_LOCKED`**: Room snap-grid + exact price DOM overlay (`MR14`) |
| `WLG-AP15` Job Tour (`5`) | Pre-hire facility walk, construction & factory orientation | `600` | `45k–290k` | `60–230` | `18 MB` (`16.0`) | `5` (`72%`) | **`MODERATE_SCOPED`**: Guided `N=1` safety waypoints; HR forms stay `2D` |
| **`WLG-AP16` Logistics (`14`)** | Warehouse dock/fleet dispatch (plus rare 3D crane swings) | `1,500` | `0–310k` | `0–250` | `14` (`12.0`) | `12` (`70%`) | **`2D_PREFERRED`**: Daily routing stays `2D` GIS; 3D triggered ONLY on crane lift clash |
| `WLG-AP17` Exhibits (`5`) | Fragile museum heritage & historical multi-era halls | `900` | `50k–390k` | `60–280` | `22 MB` (`19.5`) | `30` (`65%`) | **`MODERATE_SCOPED`**: Hi-res artifact LOD streams strictly on inspection click |
| **`AP18_UNMAPPED` (`34`)** | Residual ISIC classes with insufficient workflow links | `0` | **`0–0`** | **`0–0`** | `0` (`0.5`) | `0` (`100%`) | **`2D_PREFERRED` BY DEFAULT**: Prevents arbitrary 3D overhead until justified |

---

## 2. Three Structural Design Rules Derived From the 419-Industry Envelope

1. **`37%` of Global Classes (`156 / 419`: `AP06, AP07, AP11, AP16, UNMAPPED`) Should Default Immediately to `2D`:** Attempting to force GPU 3D canvases across government tax forms (`AP07`: `68` classes), physical therapy (`AP06`: `32`), private legal counseling (`AP11`: `8`), daily freight dispatch (`AP16`: `14`), and unproven residuals (`34`) wastes battery, bandwidth, and attention while introducing zero net benefit over fast accessible web views (`Phase 04/07` finding).
2. **`50%–85%` Instanced Structural Reuse Makes `<= 25 MB` Realistic Across Shops & Districts (`WLG-AP01..17`):** Retail mall aisles, classroom desks, auditorium seating, and urban street lamps exhibit high geometric repetition. Combining modular architectural kits (`EXT_mesh_gpu_instancing` `GR06`) with compressed `KTX2` texture atlases keeps active wire packs between **`8.5 MB–22.0 MB`** (`fitting smoothly inside Phase 10's 25 MB ceiling / 22 MB over-the-wire budget`), reserving heavier textures strictly for clicked hero items (`OPT-03`).
3. **Simulated Realism Accuracy Is Orthogonal to Polygon Glamour (`CRITICAL_LOCKED` Categories):** A consumer furniture store (`AP14`), hazardous lab (`AP05`), or civic shadow review (`AP10`) does *not* require path-traced neon puddles to prove usefulness — **it DOES require millimeter dimension locks, unwarped fabric albedo colors (`UASTC`), clear dial needles, and verified DOM prices (`never silently simplified` under `FB10`)**.
