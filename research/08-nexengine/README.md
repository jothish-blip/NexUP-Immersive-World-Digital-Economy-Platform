# 08 · NexEngine

**ACCEPTED FOR PROGRESSION (Corrected 23 December 2026) · Desk Research & Creation Ecosystem Architecture.** Phases `00–08` accepted for progression (preserving unvalidated authoring usability, cross-format `A06` parity, sandbox security red-team `EXP_E09`, creator economics `EXP_E10`, and proprietary `EULA` legal review limitations); Phase `09` (`NexHousing`) `IN REVIEW`; Phases `10–19` `NOT STARTED`. Zero final MVP, engine selection, software stack, pricing, creator split %, prototype build, or customer outreach has occurred. [Roadmap](../00-program-foundation/research-roadmap.md) · [Program Status](../00-program-foundation/research-status.md) · [Assumptions Register](../00-program-foundation/research-assumptions-register.csv)

Start with the [consolidated findings & 12 Founder Q&As](07-consolidated-findings-and-completion-report.md) and [technology & build-vs-reuse comparison](03-existing-technology-comparison-and-build-vs-reuse.md).

## Seven consolidated research reports & eight normalized datasets (`data/`)

| Report | Supporting datasets (`data/`) |
|---|---|
| [01 · NexEngine foundational definition & creator ecosystem](01-nexengine-foundational-definition-and-creator-ecosystem.md) | [12 creator segments (`CS01–CS12`)](data/creator_segments.csv) · [Phase 01 `CR01–CR28`](../01-founder-vision-platform-definition/15-datasets/creator-capability-register.csv) |
| [02 · Creation tools, application development & scripting](02-creation-tools-application-development-and-scripting.md) | [Authoring & scripting capabilities (`CAP01–CAP14`)](data/authoring_and_scripting_capabilities.csv) |
| [03 · Existing technology comparison & build-vs-reuse](03-existing-technology-comparison-and-build-vs-reuse.md) | [15 platforms/engines (`TECH01–TECH15`)](data/technology_comparison.csv) · [5 build-vs-reuse options (`OPT1–OPT5`)](data/build_vs_reuse_options.csv) |
| [04 · 3D asset pipeline, interoperability & AI creation](04-asset-pipeline-interoperability-and-ai-creation.md) | [Formats & exit pipeline (`FMT01–FMT10`)](data/asset_pipeline_formats.csv) · [9 AI capabilities (`AI01–AI09`)](data/ai_generation_and_workflows.csv) |
| [05 · Industry workflows, publishing & marketplace governance](05-industry-workflows-publishing-and-marketplace-architecture.md) | [9 industry workflows (`WF01–WF09`)](data/ai_generation_and_workflows.csv) · [8 pub stages & takedowns (`PUB01–08`)](data/publishing_economics_validation.csv) |
| [06 · Creator economics, cross-system integration & validation](06-creator-economics-integration-and-validation.md) | [Interfaces (`XSYS01–03`), unvalidated `ECON01` & 10 tests (`EXP_E01–10`)](data/publishing_economics_validation.csv) |
| [07 · Consolidated findings & completion report (`12` Q&As)](07-consolidated-findings-and-completion-report.md) | [17 primary/technical/legal sources (`NE01–NE17`)](data/sources.csv) |

Run offline structural integrity audit (checks CSV schemas, FK IDs, URL hygiene, and governance state — does *not* empirically execute tests): `python3 -B research/08-nexengine/verify.py`. All authoring, pipeline, red-team, and WTP experiments (`EXP_E01–EXP_E10`) remain **PROPOSED / NOT EXECUTED (`D0`)**.
