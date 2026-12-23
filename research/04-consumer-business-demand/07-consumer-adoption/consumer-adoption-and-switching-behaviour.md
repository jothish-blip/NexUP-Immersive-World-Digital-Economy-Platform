# Consumer Adoption & Switching Behaviour

[Dataset: switching-cost-register.csv](../28-datasets/switching-cost-register.csv) · [Consumer Demand Register](../28-datasets/consumer-demand-register.csv) · [Adoption Barriers](../28-datasets/adoption-barrier-register.csv)

---

## 1. The Voluntary-Choice Test Across 11 Incumbent Categories

Applying Section 10's core filter — *"Would a customer voluntarily choose the NexUP experience when a simpler alternative is available?"* — yields a sharp bifurcation:

| Activity Domain | Simpler Alternative | Voluntary Choice Verdict | Specific Advantage Required (If Yes / Conditional) |
|---|---|---|---|
| **Daily friend messaging & voice** | WhatsApp, Discord, Telegram | **NO** | Instant contact graph & E2EE; 3D opening time & battery drain lose immediately. |
| **Commodity & basic apparel shopping** | Amazon, Flipkart, Q-commerce | **NO** | 1-click checkout, reviews, 10-min delivery, and free returns dominate. |
| **Appointments, forms & legal/medical advice** | Web forms, Calendly, Zoom, local clinics | **NO** | Direct forms & clean 2D video preserve privacy, speed, and WCAG access. |
| **Furniture / Eyewear / Watches / Custom Fit** | Photos + tape measure / IKEA Kreativ | **CONDITIONAL YES (Embedded WebAR)** | True-scale room/wrist clearance & customization directly in browser (<20 MB, zero avatar). |
| **Stadium / Venue Seat & Accessibility Check** | 2D section map + photos | **YES (Embedded Checkout Widget)** | Exact row/seat sightline & verified continuous wheelchair path inside booking flow. |
| **Remote Rental / Property Discovery** | Wide-angle photos + WhatsApp video | **CONDITIONAL YES** | Un-cropped true-scale layout dollhouse preventing wasted relocation travel. |
| **Hazardous / Anatomy / Engineering Learning** | YouTube + slides + textbook | **UNCERTAIN (CONDITIONAL)** | Pre-trained, scaffolded procedural manipulation beating passive video on delayed transfer (`EXP-03`). |
| **Scheduled Hobby / Cultural Clubs & Co-Events** | Discord voice + YouTube Live | **UNCERTAIN (CONDITIONAL)** | Co-attended interactive spatial clubs/stages for already-formed friend groups (`EXP-06`). |

---

## 2. Five Dominant Switching Barriers Protecting Incumbents

1. **Setup & Payload Shock:** HTTP Archive shows median mobile web pages weigh **2.3–2.5 MB**; Shopify/e-commerce studies note bounce spikes past **3–4 seconds**. Requiring app installs (1–15 GB), mandatory registration, or avatar creation before value delivery destroys top-of-funnel conversion.
2. **Social Graph Lock-In:** Messaging and social apps (`Instagram` 3B MAU, `WhatsApp`, `Discord`) derive utility from everyone already being there; consumers will not migrate their entire contact list to a new world for routine chat.
3. **Hardware, Storage & Thermal Tax:** 83.77% of India's web traffic is mobile (`360x800`), budget Androids throttle after 5–10 minutes of continuous WebGL, and 60% of US teen VR owners seldom touch headsets.
4. **Learning Curve & Non-Gamer Alienation:** 3D dual-stick/WASD navigation and multi-week onboarding (Second Life `F09`) immediately deter mainstream non-gamers.
5. **Privacy & Fraud Distrust:** Mandatory facial age checks (`F22`), cross-context identity exposure on shared phones (51.6% rural Indian women), and ₹22,495 Cr/yr Indian cyber-fraud fear prevent blind trust in unfamiliar downloads or up-front subscriptions.

**Core Conclusion:** Never confuse *initial D1 novelty* with long-term switching. NexUP can only bypass these walls by leading with **instant browser-embedded utility modules** (`Approach C/B`) that deliver tangible value in under 15 seconds with optional guest access.
