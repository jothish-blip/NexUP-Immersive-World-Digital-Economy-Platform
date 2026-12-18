# Proposed requirements · revision 0

Only approved local fixtures, two readers and a single comparison. Each PR maps to a test and historical rationale.

[Full register](../../03-datasets/proof-of-concept-requirements.csv)

| ID | Requirement | Limit | Tests |
| --- | --- | --- | --- |
| PR1 | Record authored intent once | Stable path, extras key, second UV sample and translation keys only | AT01 AT02 |
| PR2 | Read two supported targets | Pinned loaders, no pixels or physical conclusions | AT01 AT05 |
| PR3 | Separate mismatch, intentional conversion, unknown and error | Unknown cannot pass silently | AT02 AT06 |
| PR4 | Export minimal evidence | No names of users, local paths or raw asset in report | AT06 |
| PR5 | Recover after interruption | No partial success, immutable input | AT04 |
| PR6 | Reproduce offline | Locked packages and fixture fingerprints | AT03 AT08 |
| PR7 | Measure unaided adoption and incremental labor | Comparable scripts and routine review | AT05 AT07 |
| PR8 | Independent truth | Licensed real failures and blinded counterbalancing | AT01 AT07 |
