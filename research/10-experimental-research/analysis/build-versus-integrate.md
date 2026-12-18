# Options before technology selection

[Full comparison](../../03-datasets/build-versus-integrate-comparison.csv) includes maturity, portability, terms, security and staffing. No result requires a new primitive. Check license notices before redistribution. An adapter or schema extension remains a hypothesis until independent maintenance costs are known.

| Area | Tests | Option | Maintenance | Possible distinction | Confidence |
| --- | --- | --- | --- | --- | --- |
| Asset QA | X01 | Integrate validator and authored checks | Maintain expectations per exporter | Semantic checks | Medium |
| Export privacy | X02 | Extend schema checks | Review policy each release | Retention-aware review | Low |
| Anchor and profile QA | X03 X04 | Defer | Maintain device matrix | Independent truth | Low |
| Persistence | X05 | Use existing stores | Test migrations and backup | Little beyond schema | High locally |
| Rule execution | X06 | Integrate scheduler | Maintain event order | Selective continuity | Medium |
| Inference | X07 | Reject tiny serial offload | Maintain model and labels | No speed edge | High locally |
| Host behavior | X08 | Investigate narrow adapter | Update both adapters | Cross-host fixtures | Medium |
| Simulation | X09 | Use existing solvers with error tests | Maintain reference traces | Divergence detection | Medium |
| Synchronization | X10 | Integrate revisions and repair | Monitor repair and retries | Domain merge rules | Medium |
| Reference metadata | X11 | Defer physical extension | Refresh anchors | Recovery evidence | Low |
| Entitlements | X12 | Use central checks | Audit recovery | No ledger need shown | Medium |
| Shared and private views | X13 | Integrate explicit projections | Maintain schema | Boundary tests | Medium |
| External use | X14 | Investigate narrow contract | Version exports | Exit portability | Low |
