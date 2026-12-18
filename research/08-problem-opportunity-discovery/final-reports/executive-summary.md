# Phase 03 · What can a team verify before release?

**Two questions merit controlled research.** Can a team tell when a controller action stopped working on one supported host? Can it tell when a required animation disappeared between export and playback? Both have independent examples, observable expected results and strong existing alternatives.

The evidence is most useful where routine success is ambiguous. A simulator can finish playback without checking the outcome (RA19). A player can import more texture coordinate sets than its shaders use (RA12). The team still needs to specify what must happen. Existing test scripts or validator plugins may be enough.

| ID | Hypothesis | R1 | Base | Demand | Team | Provisional assessment |
| --- | --- | --- | --- | --- | --- | --- |
| O1 | Cross-device release diagnosis | 63 | 63 | 63 | 67 | Strong candidate for experimental research |
| O6 | Asset transfer checks in target players | New | 63 | 62 | 67 | Strong candidate for experimental research |
| O2 | Anchor return and recovery audit | 60 | 58 | 54 | 57 | Promising but insufficiently evidenced |
| O3 | Spatial trace disclosure review | 59 | 57 | 50 | 61 | Promising but insufficiently evidenced |
| O4 | Managed shared state | 53 | 50 | 47 | 46 | Requires deeper problem discovery |
| O5 | Dedicated GPU edge fleet | 38 | 38 | 34 | 32 | Technically unsuitable at founding scale |

**Founder decision requested** — Review the evidence and decide separately whether to authorize a desktop comparison. X1 would measure extra confirmed catches, false alarms and total review time. Physical-device diagnosis would be a separate X4 decision. No test has run.

The historical privacy and anchor evidence supports limited follow-up. No case establishes an incremental purchase, a general-purpose platform, or the need for owned infrastructure. [Decision brief](founder-decision-brief.md) · [Full synthesis](consolidated-discovery-report.md)

[Discovery index](../README.md) · [Verification register](../../03-datasets/source-verification-register.csv)
