# Proposed technology decisions

T01–T10 are reversible research choices for the S18 scope. Node and JavaScript use the exercised Apple Silicon setup. No cloud, credentials or new service is required. Read the installed manifest and transitive notices before redistribution. Three.js declares MIT, Babylon packages and the validator declare Apache-2.0. The validator is a development build. Pinning aids replay but requires a new compatibility and security review before accepting untrusted material. Familiar JavaScript reduces setup for web teams, whereas a studio using only native tools may need a different route. Python remains useful for independent analysis. Production language, sandbox, database, networking, identity and incident coverage are open. Re-run the same controls before any substitution.

[Full register](../../03-datasets/proposed-technology-decision-register.csv)

| ID | Decision | Provisional | Alternative | Rationale | Reopen |
| --- | --- | --- | --- | --- | --- |
| T01 | Language | JavaScript | Python bridge or TypeScript build | One language across both readers | Add typed tooling if schema errors dominate |
| T02 | Runtime | Node 26.13.1 research pin | Browser or desktop engine | Recorded M5 execution | Visible playback needs a new protocol |
| T03 | Persistence | Read-only inputs and atomic result files | SQLite or object service | No shared mutable state required | Use transactions for multiple writers |
| T04 | Execution | One deterministic batch per delivery | Scheduler or queue | No background deadlines | Revisit only for repeated queued jobs |
| T05 | Network | Offline after approved install | Hosted API | Avoids sending assets | Cannot demonstrate remote CI |
| T06 | Access | Operator-owned isolated workspace | Managed identity | Single authorized reviewer per copy | No tenant guarantees, reject remote inputs |
| T07 | Testing | Khronos validator 2.0.0-dev.3.10 and direct assertions | Viewer-only review | Keep validation and human adjudication distinct | Development pin requires retest on change |
| T08 | Integration | Local command and JSON | Host plugin or SDK | Simple exit and explicit statuses | Editor convenience untested |
| T09 | Observation | Three.js 0.185.1 and Babylon.js 8.0.0 | Godot, Blender or native target | Two locally exercised loaders | Headless values cannot prove pixels |
| T10 | Reproduction | Lockfile, fixture hashes and fresh processes | Container or hosted CI | Existing machine and local records | Second OS compatibility unknown |
