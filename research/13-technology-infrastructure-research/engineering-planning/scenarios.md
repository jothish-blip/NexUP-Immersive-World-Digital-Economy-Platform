# Engineering effort, capacity and operating exposure

**Planning model in USD.** The earlier [machine record](../../10-experimental-research/environment-assessment.md) documents an Apple M5 MacBook Air with 16 GiB RAM. No independent device fleet, calibrated test site, cloud allocation, paid licence or staffed operation is assumed. All figures below are illustrative allowances. No vendor quote, actual spend, delivery date or forecast is implied.

## How to read the numbers

The [nine scenarios](../../03-datasets/phase08-resources.csv) use hours × assumed hourly value plus one-time cash for setup. Monthly economic cost adds monthly support and operations time at the same rate to compute, storage, traffic, optional AI, software and monitoring allowances. Year one means build plus twelve operating months, irrespective of build duration. Paid labor would also require cash. Do not add it twice.

| Scope | Low / base / high build hours | Rate | Base setup cash | Base one-time economic | Base monthly nonlabor | Base monthly economic | First-year economic range |
|---|---|---:|---:|---:|---:|---:|---:|
| Local comparison | 100 / 180 / 300 | 50 | 700 | 9,700 | 0 | 250 | 6,500–24,460 |
| Small managed room service | 600 / 1,400 / 3,000 | 60 | 3,500 | 87,500 | 480 | 5,280 | 52,160–399,000 |
| Regional operation | 5,000 / 12,000 / 30,000 | 80 | 40,000 | 1,000,000 | 14,800 | 86,800 | 674,000–6,396,000 |

Local reuses Phase 07 MA. Here support is added as a sensitivity. At base, five hours per month add $3,000 annually even with zero hosted cost. One operator and an independent reviewer could examine a file workflow. This comparison does not cover a commercial release.

Hosted assumes one region and room authority, managed identity and storage, limited support hours and no uptime guarantee. Base hours allocate 400 to transaction and recovery, 300 to host integration, 300 to access and review, 250 to monitoring and restore procedures and 150 to documentation. Setup could cover $1,500 of test hardware access and $2,000 of review fixtures or facilities. Base monthly allowances are $200 compute, $60 storage, $80 traffic, $40 optional inference, $50 software and $50 monitoring. Eighty support hours add $4,800. Doubling traffic cost alone adds $80 per month. Doubling support time adds $4,800.

Regional assumes two sites with independent room ownership, protected backup and planned failover. Base effort represents six workstreams of roughly 2,000 hours each for service, replication, client integration, security, reliability and migration. Setup allows $20,000 each for device access and recovery environments. Nine hundred monthly operations hours equal 5.625 full-time equivalents at 160 hours each. A single permanently occupied position alone consumes about 730 hours per average month before leave, training, backup or escalation. This budget does not demonstrate continuous coverage.

Low cases assume reuse, limited traffic and manual intervention. High cases allow adapter replacement, more retention, heavier delivery, extended support and additional device review. They model scope changes, not statistical confidence. Hardware access could require tracked phones, headsets, comparison devices, controlled reference fixtures and independent observers. Physical calibration, specialist licensing, tax, legal review, moderation at scale, first-party content production, insurance and provider exit penalties are unpriced. These totals cannot serve as a company budget.

## Capacity arithmetic rather than benchmarks

For U senders, frequency F, payload B and K recipients per update, payload delivery per second is U × F × B × K. At 20 × 5 × 200 × 19 this is 380,000 bytes per second per room. Ten such rooms for one hour transfer 13.68 decimal GB outbound before overhead, retries, voice, assets and state repair. Limiting recipients to four reduces that example to 2.88 GB. A full-room teaching task may prevent this optimization.

At 10 rooms × 100 accepted changes per day × 2 KB × 30 days, history alone is 60 MB before indexes, assets and copies. A 2 GB asset retained in five separate versions across three full copies consumes 30 GB if nothing is shared. Simultaneous reconnects can dominate average traffic. Model queue delay, restore bandwidth and policy refresh separately. Never derive supported users from these formulas.

[Seven operating contexts](../../03-datasets/phase08-scale.csv) · [Skill responsibilities](../../03-datasets/phase08-skills.csv)

The founder can learn data flows, review evidence and define acceptable losses. A potential early pair combines technical art and software engineering with independent review. A hosted decision needs backend, incident and security owners with relief coverage. Simulation, vision and AI require task specialists and independent evaluation. No hiring decision follows.
