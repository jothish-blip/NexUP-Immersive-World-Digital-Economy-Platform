# Pre-registration draft · revision 0

Every test is conjunctive. Preserve X01 unchanged. The two real holdouts, the all-seeded-detections requirement and added AT03–AT08 limits are planning assumptions. A 25% machine overhead budget trades speed against less human work. The 512 MiB and 120 second bounds fit a small local batch. An hour limits onboarding exposure. The 20% labor margin must justify maintaining two adapters. Freeze cases, raw forms, cost accounting, versions, ordering and thresholds with a dated checksum before any execution. Document amendments as new revisions.

[Full register](../../03-datasets/acceptance-criteria-register.csv)

| ID | Measure | Method | Required result | Failure |
| --- | --- | --- | --- | --- |
| AT01 | Consequential detection | 12 paired assets on both readers plus two independent historical holdouts | At least two distinct confirmed additional detections across targets over routine review, both real failures caught, no critical misses | Count each underlying failure once, any critical miss rejects |
| AT02 | Clean behavior | 24 clean imports and seeded controls per repeat | At most one false alert in 24, all 24 altered imports correctly classified, absolute error at most 0.00001 for unchanged samples, exact metadata | Excess alert, silent loss or numeric breach rejects |
| AT03 | Resources and performance | Same M5 profile, three cold repetitions per method, all cases | Median machine time at most 1.25 times scripts, peak process RSS at most 512 MiB and zero service spend | Exceed any cap or timeout at 120 seconds per target batch |
| AT04 | Recovery | Interrupt before and after publication on both hosts, corrupt one input and one report | All six trials either preserve a verified result or refuse it, rerun matches clean digest after restoration | Partial success or changing inputs rejects |
| AT05 | Integration and portability | Two unrelated unaided integrators each configure both targets then remove tool | Both finish setup within 60 minutes each, one shared declaration without reader-specific rewrites, working exports and clean removal | Coaching, failed removal or extra target logic in manifest fails |
| AT06 | Trust | Unknown version, unsupported track, malformed numeric value, external URI, private marker, denied path | All six safely classified, no secret in output and zero unauthorized reads or network requests | Any leak or false success stops immediately |
| AT07 | Developer value | Two blinded reviewers, equal truth, ten-release amortization | Median paired review time no higher than routine and total median labor at least 20% below best equally correct scripts, no accuracy decline | Parity, quality loss or inability to measure setup blocks advance |
| AT08 | Repeatability | Three clean-process repeats per method | All semantic outputs identical across repeats and reproducible by second operator from lockfile | Unexplained disagreement blocks advance |
