# Phase 05 independent validation · NEXUP-RD-005-R1

[Formal report](independent-validation-report.md) · [Causes and corrections](root-cause-report.md) · [Workload register](../../03-datasets/r1-workload-reassessment.csv) · [Founder handoff](../final-reports/phase-06-handoff.md)

## Reproduction

Use the [parent environment](../environment-assessment.md) with NumPy 2.5.5. Run from this directory in a working copy. Audit needs only the Python standard library and checks both generations. The suite additionally needs the pinned Node packages. Set LAB_NODE_ROOT to the absolute folder containing node_modules or install the lockfile in the parent lab with the [original setup instructions](../README.md). No new packages were needed for R1. Use unused alphanumeric labels for fresh runs.

```sh
python3 -B audit.py
python3 -B isolate.py baseCheck parent
python3 -B isolate.py correctedCheck r1
python3 -B recheck.py correctedCheck
python3 -B collect.py baseCheck parent suite
python3 -B collect.py correctedCheck r1 suite
```

The original desktop.py is the archived implementation. **Use the r1 option for corrected runs.** [revise.py](revise.py) assembles [corrections.py](corrections.py) inside the copied desktop module before dispatch, so restart subprocesses receive the same implementation. The fragment uses imports and helpers from that module. The integrator receives an explicit public projection. No editing of original evidence is required. To inspect generated source, run the following with a new directory name from this location.

```sh
python3 -B -c "from collect import Path,build; root=Path('inspection'); root.mkdir(); print(build(root,True))"
```

## How to read the records

The [execution register](../../03-datasets/r1-executions.csv) identifies every new workload trial. Paths in R1 tables are relative to this directory. L1 denotes the warm-up in workload logs. L2–L6 are measured processes. [Raw metric extraction](../../03-datasets/r1-benchmark-values.csv) excludes warm-ups. The [median table](../../03-datasets/r1-benchmark-comparison.csv) includes the historical sample, fresh parent, first correction and final correction. Use medians within each batch. Do not pool revisions.

* pre — parent code. The first two setup attempts stopped before any measurement because the temporary tree lacked frozen methodology files. The two setup manifests remain. Copying the files restored the original checksum checks. The first suite recorded an early challenge-file hash because development of the separate challenge harness was still underway. It did not use that harness.
* trial — first correction using the exact original challenges. The snapshot fixture collision is retained.
* post — intermediate R1a. [First corrected hashes](post/suite.json). Reconstructed by apply(dst, initial=True) on the parent copy.
* final — R1b, the current correction. [Final source hashes](final/suite.json). Manifests use r1 for the correction family. The directory, comparison columns and actual hashes distinguish the two implementations.
* [Isolation](isolate.py) changes one temporary path only. [Recheck](recheck.py) records a refused policy write so that later probes still execute. [Audit](audit.py) reconstructs each code version, checks all metric paths, compares identical expected results and verifies the SHA-256 inventory. Hashes detect accidental changes. No external signature or trusted time service was used.

The [105 checks](../../03-datasets/r1-regression-results.csv) include 18 retention trials and both positive and negative controls. They are not 105 independent real-world observations. The separate boundary probes are outside that denominator. The original 85 logged attempts, including the failed X14 warm-up, remain in the parent record.
