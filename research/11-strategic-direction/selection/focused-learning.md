# The ten-minute founder lesson

This is a decision aid. Phase 02B remains paused. No lesson result is recorded.

### 1. Follow one label

A creator exports a model in glTF, a format for exchanging 3D content. A custom property is a named piece of data attached to an object. In glTF, extra information may appear under a field called extras. A loader translates the file into objects a program can use. A comparison needs the name and type too. The number 4 and the text “4” can mean different things to software.

### 2. Identify the first difference

| Required value | File | A | B | Defensible conclusion |
|---|---|---|---|---|
| Number 4 | Missing | Missing | Missing | Check authoring or export first |
| Number 4 | 4 | 4 | Missing | Investigate B’s reading path and configuration |
| Number 4 | 4 | 4 | 4 | The field matches. The rest of the lesson remains untested |
| Number 4 | 4 | Two possible handles | 4 | Cannot identify the right object in A |

### 3. Know what goes wrong

A valid file can omit an optional field. A deliberate conversion can also be correct. Record intended conversions before testing. Pin the reader version, meaning use the same exact release for a comparison. Keep originals read-only. Reject unsupported files and outside links. A failed run must never leave a partial report marked successful. Keep data local and remove identifying details from reports.

The important comparison is time spent by people, including setup and fixing the checks. If ten deliveries take 100 minutes with scripts and 85 with NexUP, the saving is 15%, below the proposed 20% requirement. Correctness and privacy still have to pass independently.

Optional background only — [M04 developer infrastructure](../../07-founder-study/modules/M04-developer-infrastructure.md), [M08 interoperability](../../07-founder-study/modules/M08-standards-interoperability.md) and [M12 differentiation](../../07-founder-study/modules/M12-technological-differentiation.md).

### Knowledge check

1. How could a valid file still fail the lesson?
2. If the exported file lacks the tag, should we say Reader B deleted it?
3. Why give both target scripts the same requirement as NexUP?
4. What if a studio saves 15% but one critical error slips through?
5. A developer asks to send a confidential model. What should we do?
6. Does approving the idea permit interviews or development?

<details>
<summary>Answer key · open after answering</summary>

1. The format may allow the property to be absent even though this lesson needs it.
2. No. The first observed difference predates the reader.
3. Otherwise the result might reward access to extra information rather than a better workflow.
4. Reject the test result. The saving misses the threshold and a critical miss independently stops progression.
5. Decline the file. Request a non-sensitive verbal account only after permission.
6. No. Outreach and Phase 07 each require separate approval.

</details>
