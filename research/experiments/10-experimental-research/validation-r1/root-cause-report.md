# Why the original checks passed and the edge cases failed

The [five frozen examples](pre/cases.jsonl) reproduce the reviewer’s exact values. [Final examples](final/isolated.jsonl) use the same first five inputs. [Finding register](../../03-datasets/independent-finding-register.csv) · [Implementation](corrections.py) · [Regression source](challenge.py).

## V01 and V02 · event loss and repeated effects

A timestamp dictionary retained only B, producing 12. A per-call ID dictionary then let A earn a second credit in a later window, producing 20. Neither issue occurred in the original X06 fixture, where duplicate records shared their timestamp and distinct actions had distinct times.

R1 accrues at the prior rate up to each timestamp in (start, end]. It then applies every distinct event in ascending, case-sensitive identifier order. Additions take effect immediately. The last ordered rate sets the next interval. For A, B, C and D at time 3, two additions and rates 4 then 2 produce 19 at time 5. Each of the 24 input permutations passed in tick, scheduled and lazy modes. V01 ends at 17 with A and B.

The processing record stores ID, operation and argument alongside the cursor and state. Repeated identical payloads use the earliest in-window occurrence. An already accepted ID with the same payload is ignored even if delivered with a different timestamp. V02 ends at 15 with one A. A changed payload rejects the call. Unseen late events require replay from an earlier checkpoint. Future records must be resubmitted. The original caller state is copied, so a rejected invocation cannot partially mutate it.

X06-restart-json and X06-restart-sqlite reopened in a fresh Python process after staged interruption. Both produced 19 and one A plus R. One envelope contains the state and ledger. A file replacement or SQLite transaction commits that envelope. The caller still controls when to save. No external effects, concurrent writers, ledger pruning or distributed exactly-once delivery were proven. Legacy checkpoints with nonempty seen lists but no payload ledger need reconstruction.

## V03 · a valid revision number did not protect its contents

X05 originally hashed the checkpoint alone. Replacing position 123 with 999 preserved revision order and replayed successfully. The revised immutable generation validates indices and sequential revisions before publication. It stages the tail, replaces it, then publishes the checkpoint with a raw-byte SHA-256 digest, count, terminal revision and final-state digest. Restoration verifies the full chain of checks before returning state. The ordinary snapshot and SQLite controls remain in the workload.

[Boundary output](final/boundaries.jsonl) shows that a partial staging file left 123 readable. A missing file or same-length edit was rejected. Missing, duplicate and conflicting revisions were rejected at ingestion. Replacing both files with another internally consistent pair returned 999. A writer who controls both records can regenerate the hashes. These checks detect accidental corruption and do not authenticate an author. No keys are managed. An external trust anchor would be needed for adversarial integrity or rollback protection.

Use a fresh path for each generation. An interruption before first publication can leave an orphan tail. No latest-generation catalog, power-loss flush guarantee, multiwriter transaction or automatic fallback to a prior generation was tested. SQLite rollback and uniqueness are stronger controls for competing records. See the [equal-retention measurements](final/isolated.jsonl) before comparing sizes.

## V04 and V05 · invalid transforms

NaN failed to compare below the confidence threshold. The old transform also returned a NaN coordinate. R1 requires a known schema and XY frame, exact fields, a two-number list, finite coordinates, offset and angle, finite confidence between zero and one and finite transformed output. Booleans are excluded from numeric fields. Placement additionally requires confidence of at least 0.8, presence and matching typed object, site, revision, reference and map values. Invalid placement returns None. The lower-level projection cannot establish identity or freshness. The NaN strings in raw logs are explicit encodings of nonfinite results.

All 35 X11 checks passed. A moved point with plausible metadata still projected to [9, 1] in the [boundary probe](final/boundaries.jsonl). Only calibrated observations could establish physical truth.

## Additional findings beyond the five reviewer cases

The [paired matrix](../../03-datasets/r1-regression-results.csv) records negative-index writes, nonfinite synchronization values, malformed authorization inputs, unknown modes and an invalid scene whose checksum matched. R1 validates update shape and bounds, checks policy metadata and validates basic scene identity and positions. This leaves other scene properties and arbitrary nested payloads outside the schema checks.

[First probes](post/boundaries.jsonl) exposed a new issue in the public projection and an equal-revision JSON overwrite. [Final probes](final/boundaries.jsonl) show an empty public seen list for private-id and a refused sequential overwrite retaining owner a. Only the two declared public action IDs are projected. This rule cannot protect a secret encoded in a public value. The JSON guard is a sequential check on policy-shaped writes. Two writers could both pass the read before replacement. The SQLite race control accepts one primary key.

Two clients at revision 5 with values 10 and 99 stayed split under a revision-5 repair. Both accepted value 10 at revision 6. The conservative merge refuses equal-revision changes and cannot choose which writer was right. Neither a lost repair nor a stale authority guarantees convergence. A newer authoritative repair or independent conflict resolution is required.
