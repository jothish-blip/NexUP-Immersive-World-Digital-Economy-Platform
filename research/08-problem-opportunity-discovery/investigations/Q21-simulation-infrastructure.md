# Q21 — Simulation infrastructure

## Research objectives

Determine whether reproducibility and validation require infrastructure beyond existing simulators.

## Research date

13 December 2026

## Search methodology

Read a closed issue for system information and controls, sought successful repeat runs, and checked current development guidance separately. Exact queries appear in the discovery coverage register.

## Current technology landscape

A real-time trainer prioritizes delivery deadlines. Offline synthetic data generation emphasizes throughput and label integrity. A digital twin additionally needs measured correspondence to its physical process. Identical replay can preserve a modeling error.

## Existing infrastructure

Isaac Sim supports robot simulation and synthetic data [A27]. Isaac Lab offers PhysX and Newton paths [C04]. Its development guidance distinguishes rendering from physics-only execution [RC15]. Fixed steps improve repeatability in Unity [C09].

## Developer workflow

Pin scene, controller, assets, solver, step, renderer, driver, seed and sensor cadence. Record inputs by simulation tick. Compare state before rendered observations and compare observations before learned actions. Preserve policy and preprocessing versions when deploying a robot controller.

## Documented developer problems

**P211 · Fixed-seed vision training divergence** (A B). RGB reward curves differ across repeats. Compare state and RGB controls. Version transfer uncertain. [RC13 RC14 RC15]

Issue 3505 specifies five repeats per condition with seed 42 on RTX A6000, Ubuntu 22.04 and Isaac Sim 4.5 [RC13]. It reports divergent vision learning curves. That endpoint alone cannot identify the first differing pixel, contact or optimizer step.

## Existing alternatives

Begin with native determinism controls, archived environment settings and a small reference trajectory. Compare position tolerance, contact order and task completion across engines where bit identity would be inappropriate.

## Recurring technical requirements

Independent rollout workers need unique seed ranges and traceable shard IDs. Coupled distributed simulations additionally need explicit time advancement and synchronization rules. Record dropped sensor frames, checkpoint state and aggregation order. Compare simulated outputs against independent measurements for industrial use.

## Root cause analysis

Changing from state to RGB changes several operations simultaneously. Sensor generation, preprocessing, parallel reductions and learning can each amplify a small difference. A repeated reward curve also cannot prove every internal state matched.

## Potential infrastructure opportunities

Evaluate a run comparison report that locates the first differing stage. Demand for another simulation backend has weak support.

## Evidence and confidence

One vision divergence report and one external counterexample with different robot observations. High confidence in workload dependence, low in portability demand.

## Counterevidence

The state-based control repeated [RC13]. A separate robot walking task reproduced logs on two PCs under a specific contact observation choice [RC14]. Current development documentation distinguishes deterministic modes [RC15].

## Research limitations

No measured cross-engine trajectory, industrial twin validation, cluster utilization or buyer data.

## Relevant NexUP implications

Keep NexEngine outside solver development. Examine Q15 replay reuse and Q10 semantic differences before assuming a common data format transfers behavior.

## Proposed future experiment

Proposed only. Replay fixed controls with state and camera capture on one pinned worker. Repeat on a second GPU and then a distributed batch. Compare earliest divergent tick, image error, task success, wall time and diagnosis effort. Stop if native logging isolates differences equally well.

## Key findings

Scope each reproducibility claim to a workload, a version and a tolerance.

## References

- RC13 [Bug Report Non-reproducible training results in vision-based tasks with identical seeds · Issue #3505 · isaac-sim/IsaacLab · GitHub](https://github.com/isaac-sim/IsaacLab/issues/3505)
- RC14 [Question Unexpectedly Identical Training Results on Different PCs (Seed Fixed, torch_deterministic=False) · isaac-sim IsaacLab · Discussion #4556 · GitHub](https://github.com/isaac-sim/IsaacLab/discussions/4556)
- RC15 [Reproducibility and Determinism — Isaac Lab Documentation](https://isaac-sim.github.io/IsaacLab/develop/source/how-to/reproducibility.html)
- A27 [Isaac Sim - Robotics Simulation and Synthetic Data Generation | NVIDIA Developer](https://developer.nvidia.com/isaac/sim/)
- C04 [Physics Backends | Isaac Lab](https://docs.nvidia.com/isaaclab/concepts/physics-backends)
- C09 [Unity - マニュアル: Manually set physics simulation](https://docs.unity3d.com/ja/current/Manual/physics-optimization-cpu-manual-simulation.html)

[Discovery index](../README.md) · [Coverage and queries](../../03-datasets/research-coverage-matrix.csv)
