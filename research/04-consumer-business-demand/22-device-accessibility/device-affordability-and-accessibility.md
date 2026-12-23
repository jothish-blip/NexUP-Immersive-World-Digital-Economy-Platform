# Device Affordability, Performance & Accessibility Constraints

[Device Register (19 Tiers)](../28-datasets/device-affordability-register.csv) · [Accessibility Register](../28-datasets/accessibility-barrier-register.csv)

*(Technical evidence prepared for Phases 11 & 12 — zero final stack selected.)*

---

## 1. Real-World Hardware & Browser Distribution (2025–2026)

| Benchmark (StatCounter / IDC / HTTP Archive) | Global | India | Constraint Implication |
|---|---|---|---|
| **Mobile / Desktop / Tablet Web Share** | **~60.9% / 37.5% / 1.6%** | **83.77% / 15.61% / 0.62%** | Mobile-browser parity is existential; India cannot require desktop PCs. |
| **OS & Dominant Browser** | Android 42–43% all (69–72% mobile); Windows 76% desktop; Chrome 69–70% | **Android ~80.7%**; **Chrome >90%** | Must run smoothly in mobile Chrome (WebGL2/WebGPU + HTML fallback). |
| **Top Mobile CSS Viewport** | `414x896`, **`360x800`**, `384x832` | **`360x800` (#1 overall at 15.36%)** | UI HUDs must stay crisp inside narrow `360px` viewports without clutter. |
| **Smartphone Price & DRAM Shock (IDC)** | Sub-budget supply squeezed by late-2025/2026 AI DRAM inflation | FY25 ASP $282 → **Q1 2026 $302+**; **sub-$100 −59% YoY** | Base budget tier = **4GB RAM / 64GB storage** passive-cooled LCD Androids (₹6k–₹12k). |
| **XR Headsets & Smart Glasses (IDC/Counterpoint)** | 2024: ~9.6M → **2025: −12% YoY**; 2026 **AI/XR glasses +70%+**; Vision Pro est. 390k→85k | Quest 3S $299.99 US vs **Quest 3 ₹53k–₹65k** India import (~3x urban monthly wage!); Vision Pro/Galaxy XR unavailable | Headsets remain niche (<6% UK adult VR gaming; 60% US teen owners seldom use). **NEVER mandate HMDs.** |
| **Payload & Thermal Stutter Cliff** | Median mobile web page **~2.3–2.5 MB**; Roblox 1–2GB; Fortnite 8–15GB; VRChat 100–500+ MB/hr | Budget SoCs hit **40–45°C thermal saturation in 5–10 min** on uncapped WebGL (`60→20 FPS` cliff) | Require Draco/KTX2 compressed glTF, strict **<20 MB initial load**, explicit **30 FPS cap**, and 2D fallback. |

---

## 2. Photorealism vs. Stylized vs. Lightweight 2D Tradeoffs

- **Photorealism (`DEV-06`):** Only helps when surface materials, lighting, or distant sightlines govern physical accuracy (e.g., architecture, custom finishes) — and **must stay restricted to optional desktop/GPU tiers** so budget phones never overheat or crash.
- **Optimized Lightweight 3D / Stylized (`DEV-02`):** Best default balance for browser product previews, engineering assemblies, and social spaces (`Cluster`/`Roblox` precedent).
- **2D Progressive Fallback (`DEV-01/18`):** Mandatory baseline for intermittent rural connections, low storage, shared family phones, and screen-reader/motor accessibility.

---

## 3. Accessibility & Cybersickness Empirical Gates (`ACC-01..ACC-07`)

- **Disability Exclusion:** **~1.3B people (16%, WHO)** live with significant disabilities (>50% LMIC mobile gap, GSMA). Because WebGL/Unity/Unreal canvases lack semantic DOM trees (`W3C XAUR 2021`), every NexUP module needs a **parallel semantic WCAG 2.2 HTML interface**, full keyboard/switch navigation (`SC 2.5.7/2.5.8`), live speech captions, and calm reduced-motion modes.
- **Cybersickness & Gender Disparity:** Meta-analyses (`Saredakis et al. 2020`, 55 studies, *n*=3,016; `Caserman 2021`; `Stanney 2020`) establish **60%–95%** HMD symptom prevalence, **5%–15.6%** early dropout, and significantly worse female discomfort (**Hedges' *g* ≈ 0.42**, linked to narrower IPD ergonomic mismatch). Teleport navigation, static camera presets, and instant 2D exit protect vulnerable users.
