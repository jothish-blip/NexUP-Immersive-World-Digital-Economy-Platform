# Report 01 — Global Gaming Expenditure, Consumer Behavior and Motivations

> **Evidence Status:** External comparators (`D4–D5`) compiled from official financial disclosures and market trackers ([gaming_platforms_demand.csv](../data/gaming_platforms_demand.csv), [sources.csv](../sources/sources.csv)). Direct NexUP consumer transferability remains **unvalidated (`D0`)**.

---

## 1. Metric Hygiene: Why Gaming Headline Numbers Mislead Business Plans

Before interpreting any gaming dataset, six incompatible industry metrics must be kept strictly separated:

1. **Cumulative Unit Sales / Accounts / Downloads** (`Minecraft >300M` official Oct 2023 to `~350M+` est; `Epic ~972M` cross-platform accounts; `Free Fire 1B+` historical Play installs) count historical installs across decades and multi-device signups—never current humans.
2. **Quarterly Active Users (`QAU`)** (`Sea Ltd / Garena 666.3M QAU` in Q2 2026) counts an account appearing once inside a 90-day window across distributed titles.
3. **Monthly Active Users (`MAU`)** (`Fortnite 75M+ MAU`; `Discord 200M+ MAU`; `Second Life ~620k–900k MAU`) captures episodic monthly participation.
4. **Daily Active Users (`DAU`)** (`Roblox 127M avg DAU` in FY2025; `VRChat ~370k` est cross-platform DAU) measures high-frequency habit.
5. **Concurrent Users (`CCU`)** (`VRChat >78k–79.6k` all-time Steam peak Feb 2026; `Fortnite Travis Scott 12.3M` live event peak) captures simultaneous load—critical for server provisioning (`NexNodes`) rather than total market reach.
6. **Paying Users & Ratio (`QPU / IAP Conversion`)** (`Garena 68.1M–72.6M QPU`, `10.2%–10.9%`; `Discord ~7.3M` Nitro `~3.6%`; `Lumikai India 25%` post-RMG video gamer ratio): **~75%–96% of digital users pay \$0 directly in F2P models**.

---

## 2. Global Games Market & Flagship Platform Evidence (2025–2026)

Per Newzoo (`SRC21-03`), global consumer gaming software/services reached **\$201.6B–\$203B in 2025** (`~3.6B` players) and tracked toward **\$216.9B across 3.70B players in 2026** (`Mobile \$122.1B / 56%`, `PC \$47.4B / 22%`, `Console \$47.3B / 22%`). Yet revenue concentrates tightly around genre-specific gameplay loops documented in [gaming_platforms_demand.csv](../data/gaming_platforms_demand.csv):

| Platform | Audited / Tracked Activity | Spending & Payer Economics | Transferability to NexUP |
|---|---|---|---|
| **Roblox** (`GM-01`, `SRC21-01/02`) | **127M avg DAU**; **123.9B hrs** (`2.7 hrs/DAU/day`); >24 experiences/mo | **\$6.8B** FY2025 bookings; **\$4.9B** GAAP rev; **\$1,503.1M** DevEx payouts (`31%` rev) | Shows mobile instant-join UGC works for youth (`<18` safety pressure forced 2026 *Kids/Select* age-gating shifts); relies on minigame progression & peer sociality—not real-world retail errands. |
| **Free Fire** (`GM-02`, `SRC21-08`) | **666.3M QAU** (Q2 2026) / **666.5M QAU** (Q1 2026) | **10.2%–10.9% QPU** (`68.1M–72.6M`); **\$2.9B** FY25 Garena bookings | Demonstrates massive emerging-market budget-Android reach, YET spending is anchored to 10-minute combat loops and cheap status skins. |
| **PUBG / BGMI** (`GM-03`, `SRC21-06/07`) | Multi-hundred-million global mobile/PC ecosystem | **Krafton FY25 KRW 3.3266T (~ \$2.28B)**: Mobile `KRW 1.74T` + PC `KRW 1.18T`; Q1–Q3 2026 **KRW 3.633T (+51% YoY)** | Strong APAC/India monetization driven by ranked competition and licensed collabs (*Ferrari/Naruto*)—zero transferability to shopping malls or Zoom alternatives. |
| **Fortnite / UEFN** (`GM-04`, `SRC21-09/10`) | **75M+ Fortnite MAU**; EGS PC **67M avg / 78M peak MAU** | **~ \$4B** est annual ecosystem; **>\$1B** UEFN payouts (`~47%` playtime creator islands) | Proves creators build inside high-fidelity shooter hubs when Epic supplies `75M+` users; standalone empty worlds struggle to cold-start players. |
| **Minecraft** (`GM-05`, `SRC21-11`) | **300M+** (2023) -> **~350M+** units; **~140M–155M** est MAU | Boxed sales + Realms (`~\$7.99/mo`) + verified Marketplace | Strongest *non-combat* comparator: millions retain for years inside small, private friend-hosted realms (`NexHousing` small-group lesson). |
| **GTA V / Online & GTA VI** (`GM-06/07`, `SRC21-05`) | `GTA V` **~235M** units (`>480M` franchise); `GTA VI` launched **Nov 19, 2026** (PS5/Xbox) | Take-Two **\$6.72B** FY26 bookings -> **\$8.0B–\$8.2B** FY27 guide; est `GTA VI` day-1 **\$3.79B / ~32.5M** retail | **See Section 4 below.** |
| **Genshin Impact** (`GM-08`, `SRC21-12`) | **~14M–15M** mobile MAU est (ex-PC/PS/CN Android) | **\$3.7B+** App Store/Play mobile in first 2 yrs | Character gacha probability mechanics do NOT ethically or structurally transfer to open utility worlds. |
| **Call of Duty / LoL** (`GM-09/10`) | CoD tens of millions MAU; LoL **~100M–150M** est MAU | Annual titles, seasonal Battle Passes (`\$10`), competitive cosmetics | Competes purely against NexUP for evening leisure hours—does not feed NexWorld. |

---

## 3. Seventeen Consumer Spending Motivations: What Transfers vs. What Fails

Evaluating all 17 behavioral drivers from Section 3 reveals a sharp split between **combat/progression-locked game spending** and **NexUP-applicable utility/social spending**:

### Weak / Non-Transferable Without Dedicated Game Mechanics
1. **Competition & Ranked Status** (`PUBG / Free Fire / CoD / LoL`): Drives `~70%+` of mass F2P skin spend via combat win bragging rights; **fails in a passive virtual city** unless competitive sub-games are built inside `NexEngine`.
2. **Progression & Variable-Ratio Unlock Loops** (`Genshin Impact / Battle Passes`): Daily quests and character power levels create sunk-cost loops that standard shopping or classroom spaces lack.
3. **Adrenaline / Escapist Outlaw Fantasy** (`GTA Online / CoD`): Core reason `32.5M+` players bought *GTA VI* on launch—incompatible with real-world commercial utility.

### Partially Transferable (Requires Active Friend Graph First)
4. **Social Identity, Self-Expression & Avatar Customization** (`Roblox`, `VRChat`, `ZEPETO`, `Discord Shop`): Consumers only pay to dress an avatar when real friends or high-status peers actually see them.
5. **Belonging, Friendship & Shared Rituals** (`Minecraft Realms`, `Discord 90M+ DAU`): Strongest recurring non-combat driver (`~3.6%` Discord Nitro, millions of Realms subs), **yet incumbent lock-in (`friends stay on Discord/WhatsApp`) makes acquisition the hardest hurdle**.
6. **Live Social Events & Shared Spectacle** (`Travis Scott 12.3M CCU`): Draws huge *free* crowds; paid event conversions stay narrow outside high-intimacy VIP clubs.
7. **Exploration, Collecting & Scarcity Exclusivity**: Fails brutally when tied to artificial land scarcity (`Decentraland/Sandbox -90% to -95%`); works moderately for limited seasonal fan items once trusted ecosystems exist.

### Strongly Transferable Outside Games (B2B / Utility Anchored)
8. **Convenience & Risk Reduction (Confidence Before Purchase)**: `Shopify 3D/AR` (`up to +94%` lift on dimensional SKUs) proves buyers spend more when 3D removes physical size/fit ambiguity.
9. **Practical Skill Mastery & Career Outcomes** (`Labster` institutional STEM trials): Institutions and learners pay when interactive labs overcome hazardous/scarce equipment—not for passive exploration.
10. **Personalization & Creator Commerce** (`Second Life \$650M GDP`, `Unreal Fab`): Real-world creator payouts transfer *only if* buyers exist and platform fees stay competitive (`~10%–15%` rather than `69%` Roblox capture).

---

## 4. GTA VI as a Realism & Expectation Benchmark (Non-Competitor)

Treating `GTA VI` (launched **November 19, 2026** on PS5/Xbox Series X|S, anchoring Take-Two's `\$8.0B–\$8.2B` FY27 net bookings guidance and `~\$3.79B` third-party day-one retail estimates) as a NexUP direct comparator is an analytical error, **yet its existence creates two real demand headwinds for NexUP**:

1. **Expectation Floor vs. Budget Hardware Reality:** Players accustomed to Rockstar's multi-hundred-million-dollar photorealism on consoles (`PS5 / Xbox`) react harshly (`"uncanny / cheap / plastic"`) to stiff web-browser avatars (as seen with early *Meta Horizon* memes). Meanwhile, NexUP cannot impose multi-hundred-GB console installs if targeting global mobile/laptop browsers (`India ~59 Mbps fixed`, budget `4GB Android`).
2. **Realism Rank vs. Gameplay/Social/Accessibility:** Cross-platform evidence proves **visual photorealism does NOT beat gameplay, friend presence, or instant loading**. Stylized/clean worlds (`Roblox 127M DAU`, `Minecraft 350M+`, `Free Fire 666M QAU`) massively outscale photorealistic demos precisely because any phone joins in seconds with friends already inside. Realism increases *first-look PR curiosity*, whereas **friend network, instant utility ROI, and smooth frame rate** govern Day-30 retention.
