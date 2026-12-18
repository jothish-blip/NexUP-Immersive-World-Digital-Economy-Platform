# R13 — Technical Feasibility, Resources and Team Requirements

**Research date** · 13 December 2026

## 3. Research objectives

Bound the labor, dependencies and financial exposure of evidence collection, prototyping and ongoing operation.

## 4. Executive summary

**TECHNICAL INFERENCE · Medium.** A solo founder can screen existing evidence and compare authorized artifacts. A small team could test one release workflow. Always-on infrastructure introduces a separate organization with support, incident response and compliance duties.

## 5. Scope and methodology

Model four capability stages with hypothetical inputs. Use R05–08 for dependencies, R09–12 for demand uncertainty and the [risk register](../03-datasets/risk-register.csv) for control owners.

## 6. Foundational concepts

A prototype answers a question. A service takes responsibility for availability, upgrades, recovery, abuse handling and deletion even when the original engineer is absent.

## 7. Current technology landscape

|Capability|Solo|Three people|Funded team|Mature operator|
|---|---|---|---|---|
|Historical triage|Manual|Blind comparison|Multi-engine coverage|Maintained compatibility lab|
|Localization|Study provider|Controlled site drill|Multiple sites and CV specialist|Provider portfolio|
|State and sync|Trace edits|Test ownership and recovery|Managed regional pilot|On-call and multi-region failover|
|Security|Inventory|Independent review|Dedicated owner|Assurance and incident rotation|
|GPU streaming|Cost model|Rented baseline if approved|Partner capacity|Only after utilization proof|

## 8. Detailed technical analysis

First recruit an XR integration engineer with graphics profiling, runtime lifecycle, transforms and accessibility experience. Pair with a systems engineer covering networking, databases, identity, restore testing, trace design and developer tooling. Founder owns customer research, product, procurement and unit economics. Use a fractional privacy and licensing reviewer before handling real data. For site work substitute a field localization specialist if the harder problem is measurement. Hire computer vision expertise only after isolating tracking as a cause, ML expertise after collecting rights-cleared labeled examples, and SRE after an operating commitment. Requiring every specialty at founding is economically weak.

A lab needs supported headsets or phones from the target configurations, a compatible build host and signing account, a controlled network, stable reference markers, accessible alternatives and a clean test tenant. Use an offline worksheet first. For a subsequent authorized comparison, save version tuples, clock source, network class and outcomes. Verify clean runs alongside instrumented ones. Track device battery decline per completed run, GPU-hours, bytes retained, eviction and region. Avoid continuous streaming for occasional checks.

## 9. Existing technologies and solutions

Integrate engines (C01 C03), provider tracking (D11), existing test automation (D39), network services (D13 D33), spatial queries (C24) and cloud identity where appropriate. Own the test definition, expected outcomes, recovery policy and documented limits. Buy specialist review and lab access when sporadic. PostGIS distinguishes ordinary use from distribution obligations (D36). Audit each dependency version, notices, SDK redistribution, telemetry terms and end-of-support separately.

## 10. Architecture and technology diagrams

```mermaid
flowchart LR
A[Approved evidence] --> B[Native baseline]
B --> C[Matched comparison]
C --> D[Independent review]
D --> E{Paid repeat}
E -->|Yes| F[Consider staffing]
E -->|No| G[Stop or narrow]
```

## 11. Industry and developer evidence

D06 D09 D32 motivate a versioned lab. D27 shows that even managed infrastructure may require custom tests. D35 makes indiscriminate capture a poor starting assumption.

## 12. Comparative analysis

**ASSUMPTIONS · USD, incremental program envelopes.** Person-month rates are planning inputs including benefits or founder opportunity cost. They are unrelated to a particular labor market. Hardware includes accessories and replacement allowance. Services include hosting, software and external review. Apply contingency to the subtotal.

|Phase|Elapsed time and staffing|Labor|Equipment|Services and travel|Reserve|Total|
|---|---|---:|---:|---:|---:|---:|
|Solo evidence screen|1 month × 1 × $3k|3,000|0 borrowed|500|10%|3,850|
|Small comparison|3 months × 3 × $6k|54,000|5,000|6,000|20%|78,000|
|Funded multi-site trial|6 months × 7 × $10k|420,000|25,000|65,000|25%|637,500|
|Operations illustration|12 months × 20 × $12k|2,880,000|120,000|600,000|25%|4,500,000|

These are alternatives, excluding taxes, custom hardware R&D and owned global capacity. The solo envelope includes $3,000 imputed labor. Direct cash before reserve could be $500. A one-month delay at small-team staffing adds $18,000 labor before reserve. Doubling hardware there adds $6,000 after reserve. Without borrowed targets, defer physical testing or reprice. Contract quotes and local payroll must replace all inputs.

## 13. Existing limitations

A three-person team cannot credibly guarantee continuous global incident coverage while developing multiple engines. Independent release sign-off is harder when the author is the sole evaluator.

## 14. Unresolved technical problems

Feasibility depends on export rights, trustworthy reference measurements, repeatable hardware access and identifying changes across unsynchronized clocks.

## 15. Commercial implications

Use R11’s support sensitivity before selling private installations. Reserve budget for patching, travel, procurement diligence and exit support. Revenue from one-off visits cannot automatically fund fixed regional obligations.

## 16. Relevance to NexUP

Stage funding around the cheapest informative failure. Treat one engine and two configurations as a research boundary, with no permanent language, stack or architecture selected.

## 17. Potential opportunities

Historical comparisons can invalidate O1 without building an SDK. A manual recovery drill can expose whether O2 is a training issue. A field inventory can test O3 without ingesting raw traces.

## 18. Counterarguments and contradictory evidence

A consultant may perform the job faster. Existing tools already automate tests (D39) and capture traces (D40). A high iteration burden alone does not justify permanent headcount.

## 19. Technical and commercial risks

Require scoped short-lived credentials, object-level authorization, private storage, signed dependencies, tenant-level negative tests, key rotation, quotas, restore checks and immutable administrative records with limited retention. Treat device claims as signals subject to server authorization. No diagnosis should bypass revocation. Stop collection on unexpected sensitive fields.

## 20. Research limitations

No salary survey, contract quote, physical trial, audited financial model or staffing guarantee. Illustrations omit fundraising delays and customer-specific compliance regimes.

## 21. Key findings

**ASSUMPTION · Low cost confidence.** Access and support workload drive feasibility more than raw storage in the proposed local comparison. Reprice after learning the actual workflow.

## 22. Recommendations for further investigation

1. **Weeks 1–2, founder and reviewer.** With future approval, sample ten independent teams split between release owners and site integrators. Include single-vendor teams as negative cases. Collect incident dates, native workaround, labor and payer. Stop if fewer than three can show a recurring material loss in the same category.
2. **Weeks 3–4, analyst.** Obtain rights to ten sanitized incidents from multiple teams before comparisons. Randomize review order and use different reviewers for matched cases. Compare median time to correct disposition, missed blockers, abstentions and setup time. O1 requires at least 30% lower median time, no missed critical cases and positive net savings after setup.
3. **Alternative field path, months 2–3.** Only with a site sponsor, repeat saves and returns across two sites, devices, lighting changes, revoked access and a changed landmark. Agree placement tolerance by task before tests. Record wrong bindings, unresolved fraction and manual recovery time. Any silent wrong placement stops expansion. Zero observed errors cannot certify safety.
4. **Before hiring for operations.** Seek two independent paid repeats, positive contribution after support, an export and deletion rehearsal and permission for every signal. A single tailored contract supports a services thesis only. Timelines assume immediate access, no procurement delay and an approved follow-on. No external action is authorized by this plan.

## 23. Confidence assessment

Medium for sequence given documented dependencies. Low for time and budget because all rates, availability and hiring assumptions are unverified.

### Phase 01 review

|Capability boundary|Minimum evidence or skill|Resource consequence and uncertainty|
|---|---|---|
|Solo learning exercise|Explain a trace and compare documentation using synthetic examples|Existing computer. Cannot certify device behavior.|
|Research prototype|XR integration, reference geometry and reliability analysis|Access to two representative targets and a known reference. Godot C03, Nakama D33 and PostGIS D36 are alternatives to custom foundations.|
|Production service|Security operations, lifecycle support, recovery and accessibility|Budget for backup, deletion, support rotation, signing, dependencies and incident response. A funded pilot alone demonstrates none of these.|
|Global platform|Regional operations, compliance, capacity management and partner support|Contractual demand and redundancy per region are unknown. The 20-person cost scenario cannot establish global service readiness.|

Every budget is hypothetical. The staffing envelope changes with scope. A customer-hosted review may avoid central storage while increasing version support. Central hosting reverses that trade and introduces retention duties. No hiring or infrastructure decision follows.

## 24. References

- C01 · [XR Performance Features in Unreal Engine](https://dev.epicgames.com/documentation/en-us/unreal-engine/xr-performance-features-in-unreal-engine)
- C03 · [Setting up XR — Godot Engine (stable) documentation in English](https://docs.godotengine.org/en/stable/tutorials/xr/setting_up_xr.html)
- C24 · [ST_3DDWithin](https://www.postgis.net/docs/manual-3.3/ST_3DDWithin.html)
- D06 · [Quest Pro body tracking over Link broken on Quest OS v2.3 (works on v2.1.1034) · Issue #136 · oculus-samples/Unity-Movement](https://github.com/oculus-samples/Unity-Movement/issues/136)
- D09 · [Unity Issue Tracker - XR Interaction Toolkit XR Controllers are inverted by Y-axis when using Meta Quest 3 with OpenXR Plugin](https://issuetracker.unity3d.com/issues/xr-interaction-toolkit-xr-controllers-are-inverted-by-y-axis-when-using-meta-quest-3-with-openxr-plugin)
- D11 · [Cloud Anchors developer guide for iOS  |  ARCore  |  Google for Developers](https://developers.google.com/ar/develop/ios/cloud-anchors/developer-guide)
- D13 · [Photon Fusion Pricing – Free 100 CCU & Plans | Photon Engine](https://www.photonengine.com/fusion/pricing)
- D27 · [Launching Ghostbusters: Rise of the Ghost Lord – How nDreams scale tested with AWS Fargate | AWS for Games Blog](https://aws.amazon.com/blogs/gametech/launching-ghostbusters-rise-of-the-ghost-lord-how-ndreams-scale-tested-with-aws-fargate/)
- D32 · [PICO 4 Ultra: SIGSEGV inside PICO's XRRuntime on the first system query (xrGetSystem / xrGetSystemProperties) · Issue #525 · GodotVR/godot_openxr_vendors · GitHub](https://github.com/GodotVR/godot_openxr_vendors/issues/525)
- D33 · [Nakama: The leading open source game backend for studios and publishers - Heroic Labs](https://heroiclabs.com/nakama/)
- D35 · [Inferring Private Personal Attributes of Virtual Reality Users from Head and Hand Motion Data](https://arxiv.org/abs/2305.19198)
- D36 · [Will the GPL license used by PostGIS force me to release my source code? | PostGIS](https://postgis.net/documentation/faq/gpl-license/)
- D39 · [Pricing](https://www2.gamedriver.io/en-us/pricing)
- D40 · [How to Take Perfetto Traces with Meta Quest Developer Hub | Meta Horizon OS Developers](https://developers.meta.com/vr/documentation/unity/ts-perfettoguide/)

[Program index](../README.md) · [Source register](../03-datasets/source-verification-register.csv)

---

**Continue** · [R14 · long term industry evolution](../01-research-reports/R14-long-term-industry-evolution.md) · [All reports](../README.md)
