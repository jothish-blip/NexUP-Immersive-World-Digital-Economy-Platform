# Phase 05 · local experimental research

[Summary](final-reports/executive-summary.md) · [Status and individual reports](experiment-status.md) · [Founder decisions](final-reports/founder-decision-brief.md) · [Consolidated results](final-reports/consolidated-experimental-report.md)

## Reproduce in a disposable copy of the research tree

Use [the recorded environment](environment-assessment.md) including NumPy 2.5.5. From this directory run the following with a fresh batch label. The npm command requires permitted registry access. If the pinned dependencies are already staged, omit installation and export LAB_NODE_ROOT as the absolute directory containing node_modules. Python-only trials need no npm. Never run with optimizations that disable assertions.

```sh
python3 -B verify.py
npm ci --ignore-scripts --no-audit --no-fund
python3 -B run.py QA X05 X06 X12 X10 X02 X11 X01 X08 X07 X09
python3 -B run.py QA X13 X14
python3 -B verify.py QA
python3 -B run.py S1QA X02 X08
```

Review components before integration. The runner verifies the [freeze](protocols/freeze.json), generates inputs in code, uses temporary storage and creates exclusive JSONL files. Reserve S1 prefixes for supplemental checks. Compare those metrics with S1.jsonl in each report directory. The first line is warm-up. Lines 2–6 are measured. Raw IDs tie to [execution](../03-datasets/experiment-execution-register.csv) and [processed metrics](../03-datasets/benchmark-result-dataset.csv). Group by experiment, batch and metric. Use the median, full range and sample standard deviation. The verifier checks expected negative decisions as well as positive ones. The [reverse patch](experiments/X14-developer-integration/original.patch) reconstructs the original integration script from the repository root in a scratch copy.

## Research interface used by X14

Start provider.py under Python with LAB_TMP set to a private empty scratch directory and BACKEND set to json or sqlite. Each request is one JSON line with v equal to 1 and op equal to get, put, export or erase. Put includes data and is supported once per empty dataset. Responses are a JSON value, stored, missing, removed or version for an incompatible request. Reopen with the same directory to recover. Only use generated test data.

## Analysis and decisions

- [Architecture boundary analysis](analysis/architecture-boundary-analysis.md)
- [Benchmark comparison](analysis/benchmark-comparison.md)
- [Build versus integrate](analysis/build-versus-integrate.md)
- [Foundational capability analysis](analysis/foundational-capability-analysis.md)
- [Limitations and failure analysis](analysis/limitations-and-failure-analysis.md)
- [Resource feasibility](analysis/resource-feasibility.md)
- [Technology gap validation](analysis/technology-gap-validation.md)
- [Consolidated experimental report](final-reports/consolidated-experimental-report.md)
- [Executive summary](final-reports/executive-summary.md)
- [Founder decision brief](final-reports/founder-decision-brief.md)
- [Four technology assessment](final-reports/four-technology-assessment.md)
- [Opportunity reassessment](final-reports/opportunity-reassessment.md)
- [Phase 05 completion report](final-reports/phase-05-completion-report.md)
- [Phase 06 handoff](final-reports/phase-06-handoff.md)
- [Technical feasibility assessment](final-reports/technical-feasibility-assessment.md)


## Evidence provenance

[Dependency records](../03-datasets/environment-and-dependency-register.csv) map L051–L055 to installed manifests. Their registry URLs identify the locked artifacts. They supply package identity only. All measurements are first-party. Python and JavaScript files here contain newly written generators, comparisons and controls. Third-party code is installed separately. [Charter](research-charter.md) · [Method](experimental-methodology.md) · [Status](experiment-status.md).
