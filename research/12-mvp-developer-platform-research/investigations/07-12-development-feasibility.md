# 07.12 · Feasibility and resource exposure

The [prior machine record](../../10-experimental-research/environment-assessment.md) reports an Apple M5 MacBook Air with 16 GiB RAM. That permits reasoning from earlier desktop runs. It supplies neither independent operators nor a device lab. No Phase 07 implementation time or cash was incurred for the proposed builds.

| Candidate | Scope | Hours | Assumed hourly USD | Nonlabor USD | Total economic USD | Pair weeks |
| --- | --- | --- | --- | --- | --- | --- |
| MA-Low | Two reader comparison, local M5, no hosting | 100 | 50 | 300 | 5300 | 2.5 |
| MA-Base | Two reader comparison, local M5, no hosting | 180 | 50 | 700 | 9700 | 4.5 |
| MA-High | Two reader comparison, local M5, no hosting | 300 | 50 | 1900 | 16900 | 7.5 |
| MB-Low | Local migration and restore, no shared service | 160 | 55 | 400 | 9200 | 4.0 |
| MB-Base | Local migration and restore, no shared service | 300 | 55 | 1200 | 17700 | 7.5 |
| MB-High | Local migration and restore, no shared service | 520 | 55 | 3000 | 31600 | 13.0 |
| MC-Low | Two host event mappings, no native devices | 140 | 55 | 400 | 8100 | 3.5 |
| MC-Base | Two host event mappings, no native devices | 260 | 55 | 900 | 15200 | 6.5 |
| MC-High | Two host event mappings, no native devices | 440 | 55 | 2500 | 26700 | 11.0 |

[Complete table](../../03-datasets/engineering-resource-assessment.csv)

These estimates concern a bounded future comparison, not a commercial MVP. Economic total equals person-hours times assumed hourly labor value plus the nonlabor allowance. Pair weeks divide hours by 40, assuming two contributors each provide 20 hours per week. Calendar waits, new licensing, hosting, tax, ongoing maintenance and production hardening are excluded. If labor is contracted, its actual price also becomes cash expenditure. No spending has been approved.

MA carries the prior [pair scenario](../../11-strategic-direction/planning/resource-and-cost-scenarios.md). MB base planning assumes 100 hours for schema and save lifecycle, 120 for restoration and faults and 80 for migration review and documentation. MC assumes 80 hours per host and 100 for parity, documentation and maintenance review. Low cases reuse working controls. High cases include one major adapter or migration revision. The allowances are hypothetical reviewer, fixture and equipment costs. No paid cloud is assumed.

A solo founder can map the workflow and learn the tools. AI can help draft documentation or review assumptions but cannot substitute for evidence from independent engineers. A small pair needs software engineering, technical art, secure file handling, developer experience and documentation skills. MB also requires transaction and recovery expertise. MC needs host lifecycle and graphics expertise. A funded team would be needed for sustained backend operations, distributed systems, device calibration, simulation or graphics research and independent security review. Stop if those obligations appear before a customer case exists.
