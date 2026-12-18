# 07.06 · How developers could call a capability

An **API** is a documented agreement about a request, a result and errors. A **library** contains reusable code an application can call directly. An **SDK** packages developer aids such as libraries, types, examples and debugging tools. An **engine integration** connects a capability to a host’s object and event model. A **plugin** is an installable way of extending a host. A **toolkit** groups related tools for a task. A **runtime** executes code or manages a session. **Middleware** translates between applications and other components, such as between one action declaration and two native event handlers.

A developer can use a local API without a server. A command-line interface lets a person or build process run a task without embedding it. REST models requests around resources, WebSocket maintains a two-way connection and events communicate that something occurred. None of these choices settles who is authorized to change state.

| Model | Advantage | Limitation | Appropriate use |
| --- | --- | --- | --- |
| Local library | Typed return in process | Host dependency coupling | Repeated embedded calls later |
| Command line | Removable across languages | Process startup and errors | First MA option |
| REST over HTTPS | Shared access | Network outage and custody | Only for shared demand |
| WebSocket | Two-way session | Reconnect, ordering, backpressure | Later collaboration |
| Event exchange | Separate publisher from subscriber | Duplicate and late delivery | MB extension only |
| Engine plugin | Immediate context | Host updates break hooks | MC after native comparison |
| Language SDK | Convenient types and error handling | Release matrix growth | Only repeated integration friction |

[Complete table](../../03-datasets/proposed-api-and-sdk-interface-register.csv)

### Illustrative contracts only · no callable API exists

| Proposed operation | Minimum input | Possible reply | Refusal or recovery |
|---|---|---|---|
| Check field | Case ID, source digest, unique object selector, required type and value, reader versions | Source and reader statuses, reason, report digest | Refuse unsupported input, retain original and repeat safely |
| Save layout | Environment ID, authorized owner, expected revision, object and parent IDs | Accepted revision or conflict | Reload latest before deciding whether to retry |
| Restore layout | Environment ID, revision and current grant | Validated graph or withheld view | Resolve missing parent before publication |
| Map selection | Object ID, version, trigger and allowed visibility transition | Host observation or unsupported action | Native handler remains available |
| Schedule later | Authorized operation ID, rule version, deadline and late policy | Recorded intent or conflict | Do not infer completion from receipt |

Only the first row belongs to MA. The second and third are MB illustrations. The fourth is MC. The last is a later hypothesis. A duplicate with a changed payload must be distinguishable from an identical retry. [V01–V05](../../10-experimental-research/validation-r1/root-cause-report.md).
