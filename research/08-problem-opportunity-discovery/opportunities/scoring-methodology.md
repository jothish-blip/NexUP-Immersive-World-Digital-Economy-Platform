# Reproducing the provisional scores

Read phase3_ fields in the [score history](../../03-datasets/opportunity-scoring-revised.csv). The original and revised_base columns are frozen history. The [rating ledger](../../03-datasets/opportunity-rating-evidence.csv) contains each judgment, rationale, evidence set, assumption, challenge and confidence. Sum weight × rating ÷ 5. The scale is 20–100. Weights sum to 100 in each column.

| Dimension | Base % | Demand % | Team % |
| --- | --- | --- | --- |
| Severity | 15 | 15 | 10 |
| Demand | 15 | 30 | 10 |
| SolutionGap | 10 | 10 | 10 |
| Differentiation | 10 | 5 | 5 |
| Commercial | 10 | 10 | 10 |
| Feasibility | 10 | 10 | 15 |
| SmallTeam | 10 | 5 | 25 |
| Scale | 5 | 5 | 5 |
| Portability | 5 | 5 | 5 |
| Defense | 5 | 5 | 5 |
| Fit | 5 | 0 | 0 |

One means weak, severely constrained or little residual gap. Three means material but bounded, five exceptional. Higher feasibility means easier execution. Demand uses the earlier rule — 1 no direct purchase signal, 2 adjacent or isolated needs, 3 repeated work or substitute use, 4 observed comparable payment, 5 repeat purchases for the specific service. Three is the maximum supported here. Commercial potential concerns a plausible funding path, separate from observed demand.

All six are **provisional**. The same opportunity evidence set is repeated for traceability. Scores for scale, business, defense and fit are analyst judgments. Source evidence constrains a judgment without proving its number. No fully assessed commercial opportunity exists. Ideas with no discriminating technical question were screened out separately. Platform expansion has zero additional scoring weight.

[Discovery index](../README.md) · [Verification register](../../03-datasets/source-verification-register.csv)
