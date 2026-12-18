# Proposed system views · no implementation

### Context and independent adoption

    Creator / external application
        ├── local file check ───────────────→ NexEngine observation
        ├── local restore request ──────────→ NexNodes state boundary
        └── selected event ─────────────────→ NexEngine host adapter
    Possible first-party clients
        NexWorld and NexHousing may choose the same contracts independently.

A third-party app supplies purpose and permissions. It may use only one boundary. A report grants no right to change state. The choice of client does not remove the need for a trusted owner.

### AR1 · component and data flow for MA

    Untrusted local copy     Author requirement       Reader pins
              └───────────────────┼──────────────────────┘
                       Restrict and validate
                                  |
             Source observation + two isolated reader observations
                                  |
                  Compare types, values and object identity
                   ├── ambiguous or invalid → stop and explain
                   └── verified result → atomic minimal report
                                                |
                                   Developer decides and exits

The asset never needs a network service. Reject references outside the workspace before opening content. Keep private field values out of shared logs. An interrupted run cannot promote a partial file. Verify input digest and prior output before repeating. The diagram assumes an isolated environment that has not been built.

### AR2 · application-owned return and behavior

    Application requests accepted revision
       → check current authority → read snapshot → validate schema and parents
       → optional proposed rule change → application accepts or refuses
       → transaction with receipt → audience-specific view

Use only the snapshot path for MB initially. Never restore an expired grant just because it was present in history. If parent identity is missing, return a reason and leave the old layout intact. A scheduled effect cannot be inferred from a correct end balance. For MC, a shorter path runs from host event through the allowed transition to a host observation. No database is needed to preview one behavior.

### AR3 · possible later operated service

    Client → authenticated request → tenant policy → revision authority
      ↑                                                 |
      └── permitted view ← receipt / repair ← durable store
                                            ↕
                                  optional timed worker

For conflicting revision 5 values, neither arrival order nor an identical revision establishes truth. Quarantine the disagreement, have an accountable authority resolve it and issue a newer revision. If a repair is lost, request verified state again. No availability guarantee follows. Operations would require backup recovery, tenant testing, monitoring and incident ownership. [Boundary evidence](../../10-experimental-research/validation-r1/root-cause-report.md).
