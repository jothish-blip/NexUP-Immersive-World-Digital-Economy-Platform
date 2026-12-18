# X09 · Simulation Consistency and Reproducibility

**Executed · Rejected**  
NexEngine · PHYS TWIN · 005-v1

## Question and prediction

Do step and precision affect trajectory fidelity despite repeatability? The proposed comparison predicts the following outcome. For flight and bounce require maximum sampled position error ≤0.01 m and velocity error ≤0.02 m/s for every configuration to support interchangeability. Restart drift ≤0.00001 m. Report first breach.

Parity or a required miss defeats the incremental claim. Any breach rejects broad equivalence. Centimeter and velocity bounds are illustrative, not cross-engine specifications.

## Controlled comparison

One second flight under gravity and vertical elastic ground bounce. Compare 60 Hz fixed, alternating steps and 240 Hz, float32/64, semi-implicit and exact segment updates, halfway restart. Baseline availability — Available locally. The intended comparison uses Analytic flight and elastic ground reflection, NumPy numeric integration. See [frozen design](../../protocols/X09.md), [environment](../../environment-assessment.md), [controls](../../experimental-methodology.md) and [evidence register](../../../03-datasets/source-verification-register.csv) for RC13 RC14 C09.

## Observations and interpretation

12 of 24 configurations breached tolerance. All semi-implicit variants failed. Float64 fixed flight reached 0.08333 m error at 60 Hz and 0.02083 m at 240 Hz. All halfway position restarts matched.

The analytic solution fits constant gravity and one elastic collision exactly. A step-end reflection misses impact time. Trace columns are seconds, height, velocity, absolute position and velocity errors, energy deviation per mass and restart displacement. First step zero means no breach.

## Implication and next test

Reject blanket interchangeability. Specify timestep, solver and contact policy per task. Check independent engines and dissipative multi-contact references.

## Reproduction and dispersion

Run `python3 -B run.py NEW X09` from the [lab](../../README.md) in a clean copy after its setup steps. Recorded commands and versions are in the [execution register](../../../03-datasets/experiment-execution-register.csv). Source and fixture generator are in [advanced.py](../../advanced.py). Raw batches [A.jsonl](A.jsonl).

**Failed.** Five measured processes after warm-up. All five reproduced the same gate decision. Identical fixtures constrain inference to this workload. Fixed order can bias timings. Range and sample standard deviation include all measured extremes. Counts are per repetition. See [per-run data](../../../03-datasets/benchmark-result-dataset.csv).

| Metric · unit suffix | Median | Minimum | Maximum | SD |
| --- | --- | --- | --- | --- |
| bounce_alt_float32_exact_energy_Jkg | 2.861023e-06 | 2.861023e-06 | 2.861023e-06 | 0 |
| bounce_alt_float32_exact_first_step | 0 | 0 | 0 | 0 |
| bounce_alt_float32_exact_ms | 0.024041 | 0.022916 | 0.024209 | 0.0005432314 |
| bounce_alt_float32_exact_position_m | 1.615948e-07 | 1.615948e-07 | 1.615948e-07 | 0 |
| bounce_alt_float32_exact_restart_m | 0 | 0 | 0 | 0 |
| bounce_alt_float32_exact_velocity_mps | 6.080978e-07 | 6.080978e-07 | 6.080978e-07 | 0 |
| bounce_alt_float32_semi_energy_Jkg | 1.000005 | 1.000005 | 1.000005 | 0 |
| bounce_alt_float32_semi_first_step | 6 | 6 | 6 | 0 |
| bounce_alt_float32_semi_ms | 0.014 | 0.013875 | 0.014083 | 7.443319e-05 |
| bounce_alt_float32_semi_position_m | 0.09803958 | 0.09803958 | 0.09803958 | 0 |
| bounce_alt_float32_semi_restart_m | 0 | 0 | 0 | 0 |
| bounce_alt_float32_semi_velocity_mps | 10 | 10 | 10 | 0 |
| bounce_alt_float64_exact_energy_Jkg | 5.329071e-15 | 5.329071e-15 | 5.329071e-15 | 0 |
| bounce_alt_float64_exact_first_step | 0 | 0 | 0 | 0 |
| bounce_alt_float64_exact_ms | 0.017875 | 0.017625 | 0.018625 | 0.000390436 |
| bounce_alt_float64_exact_position_m | 3.330669e-16 | 3.330669e-16 | 3.330669e-16 | 0 |
| bounce_alt_float64_exact_restart_m | 0 | 0 | 0 | 0 |
| bounce_alt_float64_exact_velocity_mps | 1.887379e-15 | 1.887379e-15 | 1.887379e-15 | 0 |
| bounce_alt_float64_semi_energy_Jkg | 1 | 1 | 1 | 0 |
| bounce_alt_float64_semi_first_step | 6 | 6 | 6 | 0 |
| bounce_alt_float64_semi_ms | 0.009291 | 0.009 | 0.009833 | 0.0003341242 |
| bounce_alt_float64_semi_position_m | 0.09803903 | 0.09803903 | 0.09803903 | 0 |
| bounce_alt_float64_semi_restart_m | 0 | 0 | 0 | 0 |
| bounce_alt_float64_semi_velocity_mps | 10 | 10 | 10 | 0 |
| bounce_fine_float32_exact_energy_Jkg | 9.782847e-06 | 9.782847e-06 | 9.782847e-06 | 0 |
| bounce_fine_float32_exact_first_step | 0 | 0 | 0 | 0 |
| bounce_fine_float32_exact_ms | 0.093208 | 0.092084 | 0.105417 | 0.005533542 |
| bounce_fine_float32_exact_position_m | 4.655214e-07 | 4.655214e-07 | 4.655214e-07 | 0 |
| bounce_fine_float32_exact_restart_m | 0 | 0 | 0 | 0 |
| bounce_fine_float32_exact_velocity_mps | 2.861023e-06 | 2.861023e-06 | 2.861023e-06 | 0 |
| bounce_fine_float32_semi_energy_Jkg | 0.1562459 | 0.1562459 | 0.1562459 | 0 |
| bounce_fine_float32_semi_first_step | 116 | 116 | 116 | 0 |
| bounce_fine_float32_semi_ms | 0.053292 | 0.051875 | 0.054041 | 0.0009585015 |
| bounce_fine_float32_semi_position_m | 0.01505251 | 0.01505251 | 0.01505251 | 0 |
| bounce_fine_float32_semi_restart_m | 0 | 0 | 0 | 0 |
| bounce_fine_float32_semi_velocity_mps | 10.16667 | 10.16667 | 10.16667 | 0 |
| bounce_fine_float64_exact_energy_Jkg | 1.776357e-14 | 1.776357e-14 | 1.776357e-14 | 0 |
| bounce_fine_float64_exact_first_step | 0 | 0 | 0 | 0 |
| bounce_fine_float64_exact_ms | 0.070542 | 0.069583 | 0.07975 | 0.004252139 |
| bounce_fine_float64_exact_position_m | 1.221245e-15 | 1.221245e-15 | 1.221245e-15 | 0 |
| bounce_fine_float64_exact_restart_m | 0 | 0 | 0 | 0 |
| bounce_fine_float64_exact_velocity_mps | 6.217249e-15 | 6.217249e-15 | 6.217249e-15 | 0 |
| bounce_fine_float64_semi_energy_Jkg | 0.15625 | 0.15625 | 0.15625 | 0 |
| bounce_fine_float64_semi_first_step | 116 | 116 | 116 | 0 |
| bounce_fine_float64_semi_ms | 0.035667 | 0.035084 | 0.045417 | 0.00442061 |
| bounce_fine_float64_semi_position_m | 0.01505292 | 0.01505292 | 0.01505292 | 0 |
| bounce_fine_float64_semi_restart_m | 0 | 0 | 0 | 0 |
| bounce_fine_float64_semi_velocity_mps | 10.16667 | 10.16667 | 10.16667 | 0 |
| bounce_fixed_float32_exact_energy_Jkg | 4.425645e-06 | 4.425645e-06 | 4.425645e-06 | 0 |
| bounce_fixed_float32_exact_first_step | 0 | 0 | 0 | 0 |
| bounce_fixed_float32_exact_ms | 0.026958 | 0.026334 | 0.028334 | 0.0008257725 |
| bounce_fixed_float32_exact_position_m | 2.2797e-07 | 2.2797e-07 | 2.2797e-07 | 0 |
| bounce_fixed_float32_exact_restart_m | 0 | 0 | 0 | 0 |
| bounce_fixed_float32_exact_velocity_mps | 1.243881e-06 | 1.243881e-06 | 1.243881e-06 | 0 |
| bounce_fixed_float32_semi_energy_Jkg | 1.124998 | 1.124998 | 1.124998 | 0 |
| bounce_fixed_float32_semi_first_step | 8 | 8 | 8 | 0 |
| bounce_fixed_float32_semi_ms | 0.014666 | 0.013833 | 0.01675 | 0.001116313 |
| bounce_fixed_float32_semi_position_m | 0.06862789 | 0.06862789 | 0.06862789 | 0 |
| bounce_fixed_float32_semi_restart_m | 0 | 0 | 0 | 0 |
| bounce_fixed_float32_semi_velocity_mps | 0.1352948 | 0.1352948 | 0.1352948 | 0 |
| bounce_fixed_float64_exact_energy_Jkg | 7.105427e-15 | 7.105427e-15 | 7.105427e-15 | 0 |
| bounce_fixed_float64_exact_first_step | 0 | 0 | 0 | 0 |
| bounce_fixed_float64_exact_ms | 0.020333 | 0.02025 | 0.020666 | 0.000166313 |
| bounce_fixed_float64_exact_position_m | 6.661338e-16 | 6.661338e-16 | 6.661338e-16 | 0 |
| bounce_fixed_float64_exact_restart_m | 0 | 0 | 0 | 0 |
| bounce_fixed_float64_exact_velocity_mps | 2.220446e-15 | 2.220446e-15 | 2.220446e-15 | 0 |
| bounce_fixed_float64_semi_energy_Jkg | 1.125 | 1.125 | 1.125 | 0 |
| bounce_fixed_float64_semi_first_step | 8 | 8 | 8 | 0 |
| bounce_fixed_float64_semi_ms | 0.009334 | 0.009208 | 0.009666 | 0.0002049263 |
| bounce_fixed_float64_semi_position_m | 0.06862764 | 0.06862764 | 0.06862764 | 0 |
| bounce_fixed_float64_semi_restart_m | 0 | 0 | 0 | 0 |
| bounce_fixed_float64_semi_velocity_mps | 0.1352943 | 0.1352943 | 0.1352943 | 0 |
| failed_count | 12 | 12 | 12 | 0 |
| flight_alt_float32_exact_energy_Jkg | 1.192093e-05 | 1.192093e-05 | 1.192093e-05 | 0 |
| flight_alt_float32_exact_first_step | 0 | 0 | 0 | 0 |
| flight_alt_float32_exact_ms | 0.016083 | 0.015583 | 0.016625 | 0.0004555599 |
| flight_alt_float32_exact_position_m | 5.986955e-07 | 5.986955e-07 | 5.986955e-07 | 0 |
| flight_alt_float32_exact_restart_m | 0 | 0 | 0 | 0 |
| flight_alt_float32_exact_velocity_mps | 1.907349e-06 | 1.907349e-06 | 1.907349e-06 | 0 |
| flight_alt_float32_semi_energy_Jkg | 1.04167 | 1.04167 | 1.04167 | 0 |
| flight_alt_float32_semi_first_step | 6 | 6 | 6 | 0 |
| flight_alt_float32_semi_ms | 0.014375 | 0.014 | 0.014791 | 0.0003216497 |
| flight_alt_float32_semi_position_m | 0.104167 | 0.104167 | 0.104167 | 0 |
| flight_alt_float32_semi_restart_m | 0 | 0 | 0 | 0 |
| flight_alt_float32_semi_velocity_mps | 1.907349e-06 | 1.907349e-06 | 1.907349e-06 | 0 |
| flight_alt_float64_exact_energy_Jkg | 2.4869e-14 | 2.4869e-14 | 2.4869e-14 | 0 |
| flight_alt_float64_exact_first_step | 0 | 0 | 0 | 0 |
| flight_alt_float64_exact_ms | 0.011375 | 0.011208 | 0.011875 | 0.000273816 |
| flight_alt_float64_exact_position_m | 2.220446e-15 | 2.220446e-15 | 2.220446e-15 | 0 |
| flight_alt_float64_exact_restart_m | 0 | 0 | 0 | 0 |
| flight_alt_float64_exact_velocity_mps | 3.552714e-15 | 3.552714e-15 | 3.552714e-15 | 0 |
| flight_alt_float64_semi_energy_Jkg | 1.041667 | 1.041667 | 1.041667 | 0 |
| flight_alt_float64_semi_first_step | 6 | 6 | 6 | 0 |
| flight_alt_float64_semi_ms | 0.008417 | 0.008166 | 0.008583 | 0.0001729326 |
| flight_alt_float64_semi_position_m | 0.1041667 | 0.1041667 | 0.1041667 | 0 |
| flight_alt_float64_semi_restart_m | 0 | 0 | 0 | 0 |
| flight_alt_float64_semi_velocity_mps | 3.552714e-15 | 3.552714e-15 | 3.552714e-15 | 0 |
| flight_fine_float32_exact_energy_Jkg | 8.463852e-05 | 8.463852e-05 | 8.463852e-05 | 0 |
| flight_fine_float32_exact_first_step | 0 | 0 | 0 | 0 |
| flight_fine_float32_exact_ms | 0.068875 | 0.0635 | 0.091083 | 0.01120723 |
| flight_fine_float32_exact_position_m | 2.527237e-06 | 2.527237e-06 | 2.527237e-06 | 0 |
| flight_fine_float32_exact_restart_m | 0 | 0 | 0 | 0 |
| flight_fine_float32_exact_velocity_mps | 1.239777e-05 | 1.239777e-05 | 1.239777e-05 | 0 |
| flight_fine_float32_semi_energy_Jkg | 0.2082829 | 0.2082829 | 0.2082829 | 0 |
| flight_fine_float32_semi_first_step | 116 | 116 | 116 | 0 |
| flight_fine_float32_semi_ms | 0.053583 | 0.050542 | 0.055916 | 0.001920361 |
| flight_fine_float32_semi_position_m | 0.02083116 | 0.02083116 | 0.02083116 | 0 |
| flight_fine_float32_semi_restart_m | 0 | 0 | 0 | 0 |
| flight_fine_float32_semi_velocity_mps | 1.239777e-05 | 1.239777e-05 | 1.239777e-05 | 0 |
| flight_fine_float64_exact_energy_Jkg | 1.49214e-13 | 1.49214e-13 | 1.49214e-13 | 0 |
| flight_fine_float64_exact_first_step | 0 | 0 | 0 | 0 |
| flight_fine_float64_exact_ms | 0.047083 | 0.046166 | 0.060333 | 0.005941217 |
| flight_fine_float64_exact_position_m | 5.329071e-15 | 5.329071e-15 | 5.329071e-15 | 0 |
| flight_fine_float64_exact_restart_m | 0 | 0 | 0 | 0 |
| flight_fine_float64_exact_velocity_mps | 2.220446e-14 | 2.220446e-14 | 2.220446e-14 | 0 |
| flight_fine_float64_semi_energy_Jkg | 0.2083333 | 0.2083333 | 0.2083333 | 0 |
| flight_fine_float64_semi_first_step | 116 | 116 | 116 | 0 |
| flight_fine_float64_semi_ms | 0.034209 | 0.032375 | 0.037709 | 0.002036125 |
| flight_fine_float64_semi_position_m | 0.02083333 | 0.02083333 | 0.02083333 | 0 |
| flight_fine_float64_semi_restart_m | 0 | 0 | 0 | 0 |
| flight_fine_float64_semi_velocity_mps | 2.220446e-14 | 2.220446e-14 | 2.220446e-14 | 0 |
| flight_fixed_float32_exact_energy_Jkg | 2.723269e-05 | 2.723269e-05 | 2.723269e-05 | 0 |
| flight_fixed_float32_exact_first_step | 0 | 0 | 0 | 0 |
| flight_fixed_float32_exact_ms | 0.019125 | 0.018625 | 0.019708 | 0.0003907438 |
| flight_fixed_float32_exact_position_m | 4.821353e-07 | 4.821353e-07 | 4.821353e-07 | 0 |
| flight_fixed_float32_exact_restart_m | 0 | 0 | 0 | 0 |
| flight_fixed_float32_exact_velocity_mps | 3.496806e-06 | 3.496806e-06 | 3.496806e-06 | 0 |
| flight_fixed_float32_semi_energy_Jkg | 0.8333306 | 0.8333306 | 0.8333306 | 0 |
| flight_fixed_float32_semi_first_step | 8 | 8 | 8 | 0 |
| flight_fixed_float32_semi_ms | 0.020625 | 0.019167 | 0.023583 | 0.00172134 |
| flight_fixed_float32_semi_position_m | 0.08333306 | 0.08333306 | 0.08333306 | 0 |
| flight_fixed_float32_semi_restart_m | 0 | 0 | 0 | 0 |
| flight_fixed_float32_semi_velocity_mps | 3.496806e-06 | 3.496806e-06 | 3.496806e-06 | 0 |
| flight_fixed_float64_exact_energy_Jkg | 4.263256e-14 | 4.263256e-14 | 4.263256e-14 | 0 |
| flight_fixed_float64_exact_first_step | 0 | 0 | 0 | 0 |
| flight_fixed_float64_exact_ms | 0.012 | 0.01175 | 0.012208 | 0.0001965574 |
| flight_fixed_float64_exact_position_m | 2.220446e-15 | 2.220446e-15 | 2.220446e-15 | 0 |
| flight_fixed_float64_exact_restart_m | 0 | 0 | 0 | 0 |
| flight_fixed_float64_exact_velocity_mps | 5.329071e-15 | 5.329071e-15 | 5.329071e-15 | 0 |
| flight_fixed_float64_semi_energy_Jkg | 0.8333333 | 0.8333333 | 0.8333333 | 0 |
| flight_fixed_float64_semi_first_step | 8 | 8 | 8 | 0 |
| flight_fixed_float64_semi_ms | 0.010334 | 0.010208 | 0.01125 | 0.0004457752 |
| flight_fixed_float64_semi_position_m | 0.08333333 | 0.08333333 | 0.08333333 | 0 |
| flight_fixed_float64_semi_restart_m | 0 | 0 | 0 | 0 |
| flight_fixed_float64_semi_velocity_mps | 5.329071e-15 | 5.329071e-15 | 5.329071e-15 | 0 |
