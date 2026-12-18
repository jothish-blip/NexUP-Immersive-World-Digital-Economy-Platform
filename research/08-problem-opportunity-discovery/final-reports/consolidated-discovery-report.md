# NexUP · Problem and opportunity discovery

> **004-R1 · 14 December 2026** — The six discovery hypotheses address limited jobs. Technical scores and potential expansion paths do not establish division scope, external platform demand or first-party adoption. [Current interpretation](../../09-commercial-validation/strategic-reconciliation/opportunity-technology-mapping.md).

**NEXUP-RD-003 · public evidence through 14 December 2026**  
Submitted for founder review. No product selected.

## 1. The strongest recurring question concerns observable results

A studio can pass file validation, load a model and still see the wrong material. A test runner can replay a grab and exit while the object remains on the table. The common technical requirement is to specify an expected outcome and compare it with the result on a named target. The evidence is strongest for a narrowly scoped comparison at release time. Whether it saves work beyond an ordinary test script is unknown.

The review links 39 problem groups to original evidence and alternatives across [19 lifecycle stages](../analysis/developer-lifecycle-analysis.md) and [14 application contexts](../analysis/application-infrastructure-analysis.md). Of these, four have independent examples of similar symptoms, six involve fragmented workflows, five have recorded corrections or case remedies, and 20 include historical components. Classifications overlap. Two carry a possible unmet requirement and none has commercial validation.

## 2. Where the evidence converges

### Runtime and content · Q01, Q08–Q11, Q14–Q16

The PICO startup report (D32) was open at review. P011 concerns a later stage where controller input disappeared after a focus change. Logging only a final frame rate would discard the distinction. Even a working session can map grip to a click or miss an action entirely (P091). Both binding threads closed, so current support must be retested. Treat missing hardware capability as an expected exclusion.

RA06 and RA07 document different losses at export and import. RA15 and RA16 concern animated texture transforms in different implementations. One experimental path received a fix. RA12 gives a precise boundary between available and consumed attributes. A practical check could compare required property names, object counts and sampled values across builds. If a baked material produces an equivalent result, a structural difference alone is a poor failure signal.

The existing baseline is substantial. Khronos validation, OpenUSD plugins, conformance testing, application assertions and device labs cover different layers. RA19 describes a replay mechanism with judgment left to the harness. RA22 limits emulator coverage. Deployment channels and rollback exist (RC08–10). O1 must improve correct attribution. O6 must find material losses beyond manual target inspection. Neither should claim savings from skipping the baseline.

### Durable state and return · Q02–Q07, Q13, Q17

Consider a technician returning to an annotated machine. An indexed query may find an object but use an outdated frame. A versioned save can load while referring to an expired binding. A map can resolve while the object has moved. Successful sign-in can restore the wrong set of possessions if ownership was assigned only to a guest account. Check identity, entitlement, logical revision, provider scope and physical reference independently.

RB01 shows the value of a narrow configuration fix. A reset in P031 can restore loading at the cost of previous state. P131 separates a live editing session from a durable commit. RE06 and RE25 show why surface access and local storage require separate decisions. These ordinary data responsibilities become harder to reconcile when identity changes on shared hardware.

D01 and RB09 record one resolved Google service incident. RB07 measured mean walk-return drift of 3.4 cm and 25.1 cm on two historical phone and SDK combinations. Those values cannot isolate hardware, runtime or site effects and are inappropriate as current acceptance thresholds. RB14 describes preservation across a provider API transition. RB15 and RB16 show hosting migrations can succeed with support. None proves transferable maps, low migration labor or a recurring recovery budget.

### Multiplayer, simulation and regional execution · Q12, Q21, Q22

Authority determines whose change wins. Interpolation determines what another person sees. A durable checkpoint determines what survives disconnection. The Photon workaround (RC01) and the earlier interpolation fixes (D10) illustrate different interventions for a similar symptom. A shared state service must outperform explicit application rules in the presence of concurrent changes. There is no such comparison yet.

In simulation, an identical seed can coexist with different observations. RC13 and RC14 point in opposite directions on different workloads. Identify the earliest divergent state, rendered image or learning update before proposing more compute. In streaming, record usable minutes, path quality and client recovery. RC16 and RC17 document historical interruptions while RC18 and RC19 show existing network assessment and latency controls. Even a faster server cannot guarantee path quality. Capacity, occupancy, staffing and egress remain unpriced together.

### Privacy, security and inference · Q18–Q20

Detailed diagnostics can recreate sensitive behavior. RE23 found a historical disclosure gap, and A30 and D35 show that motion carries information beyond explicit identity fields. The more a release check relies on raw movement, the larger its review burden. Compare expected events and minimal result records first. A field comparison cannot establish what a separate SDK sends.

A recognized client, a role, a permitted sensor and permission to change a shared object are different facts. Existing integrity, authorization and moderation tools address parts of this chain. RE24 demonstrates that a viewpoint can change model scores on one mobile setup. RE21 addresses reasoning under a different benchmark. Neither is a repeated failure of spatial AI hosting. For an inferred object, preserve uncertainty and a way to decline the action.

## 3. Research priorities

| ID | Hypothesis | R1 | Base | Demand | Team | Provisional assessment |
| --- | --- | --- | --- | --- | --- | --- |
| O1 | Cross-device release diagnosis | 63 | 63 | 63 | 67 | Strong candidate for experimental research |
| O6 | Asset transfer checks in target players | New | 63 | 62 | 67 | Strong candidate for experimental research |
| O2 | Anchor return and recovery audit | 60 | 58 | 54 | 57 | Promising but insufficiently evidenced |
| O3 | Spatial trace disclosure review | 59 | 57 | 50 | 61 | Promising but insufficiently evidenced |
| O4 | Managed shared state | 53 | 50 | 47 | 46 | Requires deeper problem discovery |
| O5 | Dedicated GPU edge fleet | 38 | 38 | 34 | 32 | Technically unsuitable at founding scale |

All scores are provisional. The comparison tests whether integration adds value over existing work. New O6 ties O1. O2 loses two points because site-specific verification and provider boundaries constrain portability and defensibility. O3 loses two because an earlier audit system already performs a broader comparison. O4 loses three because evidence of recurring demand for managed reconciliation is thin. O5 stays excluded. [Every rating](../opportunities/opportunity-evaluations.md) · [Sensitivity](../opportunities/scoring-sensitivity-analysis.md).

## 4. What could be reused

A release record could connect an artifact revision, target, expected behavior, actual observation and reason for uncertainty. A fixture for one headset or material can be useful without a service. A shared reporting convention earns a broader role only if independent teams maintain it, reuse it across releases and can leave with their data. The identity, physical reference and policy needed for a site visit are different enough to keep separate. [Primitive analysis](../analysis/infrastructure-primitives.md) · [Expansion constraints](../analysis/platform-expansion-analysis.md).

## 5. Implications for the four concepts

- **NexNodes** could study session evidence, state revision and provider transitions. Regional ownership has no demonstrated advantage.
- **NexEngine** could investigate target playback and input checks within current tools. No replacement engine is justified.
- **NexWorld** could examine how authority passes between participants and which edits survive reconnection. Existing room services are a strong baseline.
- **NexHousing** could explore account handoff, durable possessions, permission expiry and independently verified placement. Neither a universal ownership system nor portable physical maps are established.

These are research connections. No division is assigned an architecture or commercial responsibility.

## 6. Decision boundary

The desktop comparison is the cheapest way identified to challenge the O6 hypothesis given existing equipment. Its proposed thresholds deliberately permit rejection. Evidence that current releases already preserve all required fields would be a valuable negative result. [Founder brief](founder-decision-brief.md) · [Limits](research-limitations.md). Phase 02 B remains paused and all later phases require further authorization.

[Discovery index](../README.md) · [Verification register](../../03-datasets/source-verification-register.csv)
