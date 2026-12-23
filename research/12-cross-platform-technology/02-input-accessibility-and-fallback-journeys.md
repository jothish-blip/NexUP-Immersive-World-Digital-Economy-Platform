# 02 · Input Modes, EU EAA / WCAG Accessibility Mapping, and Fallback Journeys

**Phase 12 · 23 December 2026 · Universal Interaction Matrix (`INP-01..08`), Assistive Technology (`TalkBack`, `VoiceOver`, `Narrator`) & Direct-vs-Exploration Resolution (`O07`, `O53`).** Defines how NexUP functions coherently across **touch (`4–6"` phones)**, **mouse/keyboard**, **gamepads & 5-button Smart TV D-pad remotes**, **microphone/captions**, and **optional XR**, honoring the **European Accessibility Act (`EAA` Directive `(EU) 2019/882` enforced June 28, 2025 via `EN 301 549`)** without pretending a Smart TV remote can perform precision 3D mouse modeling.

[Input & Accessibility CSV](data/input_accessibility_mapping.csv) · [Phase 11 Fallback Rules CSV](../11-graphics-performance/data/fallback_and_accuracy_rules.csv) · [Sources `XP07, XP13, XP14, XP19, XP21, XP24`](data/sources.csv)

---

## 1. Multimodal Input & Legal Accessibility Parity (`input_accessibility_mapping.csv`)

1. **Legally Enforced Baseline (`EU EAA June 2025 / EN 301 549 XP21` + `XP07/13/19`):** Since **June 28, 2025**, e-commerce, educational apps, banking/KYC interfaces, audio-visual streaming services, and Smart TV apps offered in EU markets face mandatory accessibility enforcement requiring full screen-reader semantics (`Android TalkBack XP13`, `Apple VoiceOver XP07`, `Windows Narrator UIA XP19`), visible focus rings (`EN 301 549`), and scalable high-contrast captions. Because `<canvas>` WebGL/WebGPU buffers expose ZERO semantic nodes natively (`W3C XAUR GR13`), **every clickable SKU, room doorway, form submit, hazard dial, and exit control MUST mirror cleanly into native HTML DOM buttons / ARIA live regions (or native OS UIA trees)**.
2. **Eliminating Gesture Traps & Vestibular Barriers (`INP-01, INP-02, INP-06, O07`):**
   - **No Pinch-Only or Dual-Thumbstick Mandates:** Budget Android users with motor impairments or one-handed thumb scrolling cannot cleanly execute continuous 2-finger pinch zoom (`AP13`) or dual virtual joysticks. Every room mounts crisp `>=44×44 px` tap targets, `+/-` zoom buttons, preset camera jump tabs, and snap-grid room-edit sliders (`zero fragile 3-axis gizmo dragging on phones`).
   - **Solving `O07` (`Direct Actions vs Free Exploration`):** Direct action task bars (`View Specs`, `Check Wheel-Chair Turn`, `Measure Sofa`, `Submit Quiz`) appear immediately above/beside the viewport while 3D orbit/teleport walking stays optional — ensuring utilitarian buyers complete tasks fast without sacrificing ambient spatial inspection for browsers who want it!
   - **First-Tab-Stop Exit (`O53` & `DEV-13`):** The persistent `Leave Space / Switch to Accessible 2D` control sits at Tab Index 1 top-of-screen across PC, phone, XR, and TV `Back` keys (`<500ms` cache purge on shared phones `FB12`), guaranteeing zero cognitive or coercive traps.

---

## 2. Asymmetric Cross-Platform Fallback Journeys (Zero Forced Parity Myths)

| Platform Transition or Degradation Event | Intended Asymmetric Behavior Across Platforms (`What Changes Cleanly`) | Preserved Non-Negotiable User Capabilities (`Must NEVER Break`) |
|---|---|---|
| **Desktop/PC (`1080p`) -> Budget Android Phone (`4GB`)** | Drops dynamic CSM shadows, clamps crowds `80 -> 12` detailed peers + impostors, shifts `25 MB -> 12 MB LOD2`, replaces free gizmo editing with snap-arrow picker | Exact cart SKUs, persona scope (`social` vs `work`), millimeter dimensions, verified price DOM, and live captions remain identical |
| **Smart TV (`Android TV / Tizen / webOS`) -> Phone Handoff** | Smart TV runs **passive D-Pad guided camera concerts (`AP12`), family furniture living-room cast (`AP14`), or museum tours (`AP17`)** cleanly (`never typing forms via D-pad!`); pushes QR/WebAuthn handoff directly to phone for checkout or chatting | Clear `0.7°` viewing-angle 10-foot subtitle legibility (`EAA XP21`), Tizen/webOS voice-guidance focus highlights, clean TV `Back` exit |
| **Missing WebGPU (`Android <12`) / Low RAM -> `2D` Parity** | Automatically boots `WebGL 2.0` -> if still RAM-constrained or offline, opens ultra-light **`0.4–2.5 MB` semantic 2D HTML catalog/schedule card (`FB11`)** | Passkeys (`WebAuthn`), UPI/merchant link-out checkout, booking calendars, and tax/admin records (`AP07`) operate 100% smoothly without WebGL |
