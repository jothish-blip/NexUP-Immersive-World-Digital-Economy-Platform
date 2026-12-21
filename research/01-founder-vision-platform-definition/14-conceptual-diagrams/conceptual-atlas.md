# Conceptual atlas

[Phase index](../README.md) · [Evidence notes](../03-ecosystem-definition/evidence-notes.md) · [Data guide](../15-datasets/README.md)

I · Read each arrow as a possible handoff, transition or dependency. Each editable text graph has a plain language reading. Graphs omit implementation choices. The research map highlights selected dependencies. The roadmap governs the full sequence.

## D01 · Complete NexUP ecosystem

Participants reach organizations through shared places. A receipt returns responsibility to the participant.

```mermaid
flowchart TD
  v0["Participants"]
  v1["NexWorld"]
  v2["Real organizations"]
  v3["Creators"]
  v4["NexEngine"]
  v5["NexHousing"]
  v6["NexNodes"]
  v7["NexUP"]
  v8["Receipts"]
  v0 --> v1
  v1 --> v2
  v3 --> v4
  v4 --> v1
  v5 --> v1
  v6 --> v1
  v7 --> v6
  v2 --> v8
  v8 --> v0
```

## D02 · Four internal system relationships

A version describes content while a grant limits action. NexNodes records the accepted result.

```mermaid
flowchart TD
  v0["NexEngine"]
  v1["Version"]
  v2["NexWorld"]
  v3["NexHousing"]
  v4["Grant"]
  v5["NexNodes"]
  v6["Request"]
  v7["Accepted state"]
  v8["Publish"]
  v0 --> v1
  v1 --> v2
  v3 --> v4
  v4 --> v5
  v2 --> v6
  v6 --> v5
  v5 --> v7
  v7 --> v2
  v0 --> v8
  v8 --> v5
```

## D03 · Virtual and physical world integration

An attractive preview can still end in rejection or a remedy.

```mermaid
flowchart TD
  v0["Preview"]
  v1["Consent"]
  v2["Provider check"]
  v3["Confirmation"]
  v4["Physical outcome"]
  v5["Unavailable"]
  v6["Alternative"]
  v7["Failure"]
  v8["Remedy"]
  v0 --> v1
  v1 --> v2
  v2 --> v3
  v3 --> v4
  v2 --> v5
  v5 --> v6
  v3 --> v7
  v7 --> v8
```

## D04 · Participant and stakeholder relationships

One person can occupy several roles without sharing every permission.

```mermaid
flowchart TD
  v0["Visitor"]
  v1["Member"]
  v2["Group"]
  v3["Worker"]
  v4["Employer"]
  v5["Creator"]
  v6["Merchant"]
  v7["Carrier"]
  v8["Customer"]
  v9["Institution"]
  v10["Teacher"]
  v11["Student"]
  v0 --> v1
  v1 --> v2
  v1 --> v3
  v3 --> v4
  v1 --> v5
  v5 --> v6
  v6 --> v7
  v7 --> v8
  v9 --> v10
  v10 --> v11
```

## D05 · Persistent user lifecycle

Coming back requires a fresh rights check even if state survived.

```mermaid
flowchart TD
  v0["Enter"]
  v1["Check rights"]
  v2["Act"]
  v3["Save"]
  v4["Leave"]
  v5["Return"]
  v6["Expired"]
  v7["Recover"]
  v8["Offline change"]
  v0 --> v1
  v1 --> v2
  v2 --> v3
  v3 --> v4
  v4 --> v5
  v5 --> v1
  v1 --> v6
  v6 --> v7
  v4 --> v8
  v8 --> v5
```

## D06 · Creation and publishing lifecycle

Review can return a draft for changes before any distribution.

```mermaid
flowchart TD
  v0["Idea"]
  v1["Import"]
  v2["Customize"]
  v3["Add behavior"]
  v4["Test"]
  v5["Review"]
  v6["Publish"]
  v7["Distribute"]
  v8["Maintain"]
  v9["Retire"]
  v10["Revise"]
  v11["License"]
  v0 --> v1
  v1 --> v2
  v2 --> v3
  v3 --> v4
  v4 --> v5
  v5 --> v6
  v6 --> v7
  v7 --> v8
  v8 --> v9
  v5 --> v10
  v10 --> v4
  v7 --> v11
  v11 --> v8
```

## D07 · Property acquisition and management lifecycle

Transfer ends earlier grants only under the applicable terms.

```mermaid
flowchart TD
  v0["Offer"]
  v1["Check terms"]
  v2["Acquire"]
  v3["Customize"]
  v4["Renew"]
  v5["Transfer"]
  v6["Revoke prior access"]
  v7["Expire"]
  v8["Recover assets"]
  v9["Dispute"]
  v10["Review"]
  v0 --> v1
  v1 --> v2
  v2 --> v3
  v3 --> v4
  v3 --> v5
  v5 --> v6
  v3 --> v7
  v7 --> v8
  v5 --> v9
  v9 --> v10
```

## D08 · Business participation lifecycle

Closure still requires resolution of outstanding promises.

```mermaid
flowchart TD
  v0["Register"]
  v1["Verify"]
  v2["Allocate"]
  v3["Staff"]
  v4["Serve"]
  v5["Fulfil"]
  v6["Support"]
  v7["Evaluate"]
  v8["Expand"]
  v9["Close"]
  v10["Resolve claims"]
  v0 --> v1
  v1 --> v2
  v2 --> v3
  v3 --> v4
  v4 --> v5
  v5 --> v6
  v6 --> v7
  v7 --> v8
  v8 --> v3
  v7 --> v9
  v9 --> v10
```

## D09 · Employment and compensation lifecycle

Acceptance and receipt of pay are separate milestones.

```mermaid
flowchart TD
  v0["Terms"]
  v1["Work"]
  v2["Submit"]
  v3["Accept"]
  v4["Settle"]
  v5["Receipt"]
  v6["Dispute"]
  v7["Review"]
  v8["Missing pay"]
  v0 --> v1
  v1 --> v2
  v2 --> v3
  v3 --> v4
  v4 --> v5
  v2 --> v6
  v6 --> v7
  v7 --> v3
  v4 --> v8
  v8 --> v7
```

## D10 · Physical commerce transaction lifecycle

Unknown charges need reconciliation before another attempt.

```mermaid
flowchart TD
  v0["Compare"]
  v1["Private cart"]
  v2["Authorize"]
  v3["Merchant accepts"]
  v4["Dispatch"]
  v5["Delivery"]
  v6["Unknown"]
  v7["Reconcile"]
  v8["Return"]
  v9["Refund"]
  v0 --> v1
  v1 --> v2
  v2 --> v3
  v3 --> v4
  v4 --> v5
  v2 --> v6
  v6 --> v7
  v5 --> v8
  v8 --> v9
  v7 --> v9
```

## D11 · Education and training lifecycle

A practice result needs an independent transfer check.

```mermaid
flowchart TD
  v0["Enroll"]
  v1["Explain"]
  v2["Practise"]
  v3["Assess"]
  v4["Physical transfer"]
  v5["Gap"]
  v6["Debrief"]
  v7["Review evidence"]
  v0 --> v1
  v1 --> v2
  v2 --> v3
  v3 --> v4
  v3 --> v5
  v5 --> v6
  v6 --> v2
  v4 --> v7
```

## D12 · Digital economy value flows

Arrows follow payment or service direction. The carrier returns value through delivery.

```mermaid
flowchart TD
  v0["Customer"]
  v1["Merchant"]
  v2["Worker"]
  v3["Carrier"]
  v4["Business"]
  v5["Developer"]
  v6["Creator"]
  v7["Buyer"]
  v8["Peer seller"]
  v9["Learner"]
  v10["School"]
  v11["Teacher"]
  v12["Tenant"]
  v13["Operator"]
  v14["Platform fee"]
  v15["Delivery"]
  v0 --> v1
  v1 --> v2
  v1 --> v3
  v3 --> v0
  v4 --> v5
  v4 --> v6
  v7 --> v8
  v9 --> v10
  v10 --> v11
  v12 --> v13
  v1 --> v14
  v3 --> v15
```

## D13 · External service integration

A timeout leaves the original intent open for matching.

```mermaid
flowchart TD
  v0["Intent"]
  v1["Scoped request"]
  v2["Provider"]
  v3["Receipt"]
  v4["Match"]
  v5["Notify"]
  v6["Timeout"]
  v7["Query"]
  v8["Conflict"]
  v9["Human review"]
  v0 --> v1
  v1 --> v2
  v2 --> v3
  v3 --> v4
  v4 --> v5
  v2 --> v6
  v6 --> v7
  v7 --> v4
  v4 --> v8
  v8 --> v9
```

## D14 · Trust and governance relationships

An appeal should reach someone able to change the outcome.

```mermaid
flowchart TD
  v0["Member"]
  v1["Block"]
  v2["Report"]
  v3["Moderator"]
  v4["Decision"]
  v5["Appeal"]
  v6["Independent review"]
  v7["Operator"]
  v8["Incident response"]
  v9["Remedy"]
  v0 --> v1
  v1 --> v2
  v2 --> v3
  v3 --> v4
  v4 --> v5
  v5 --> v6
  v7 --> v8
  v8 --> v9
  v6 --> v9
```

## D15 · Cross-platform experience model

Alternative interfaces must preserve the meaning of the result.

```mermaid
flowchart TD
  v0["Device"]
  v1["Capability check"]
  v2["Full scene"]
  v3["Shared task"]
  v4["Reduced view"]
  v5["Text controls"]
  v6["Same receipt"]
  v0 --> v1
  v1 --> v2
  v2 --> v3
  v1 --> v4
  v4 --> v3
  v1 --> v5
  v5 --> v3
  v3 --> v6
```

## D16 · Research dependency and future investigation map

Evidence about finances and technical options converges before product choices.

```mermaid
flowchart TD
  v0["Vision"]
  v1["Industry discovery"]
  v2["Alternatives"]
  v3["Demand"]
  v4["Economy"]
  v5["Finance"]
  v6["World"]
  v7["Creation"]
  v8["Property"]
  v9["Backend"]
  v10["Graphics"]
  v11["Access"]
  v12["Integration"]
  v13["Governance"]
  v14["Experiments"]
  v15["Resources"]
  v16["Product"]
  v17["Study"]
  v18["Synthesis"]
  v0 --> v1
  v1 --> v2
  v2 --> v3
  v3 --> v4
  v4 --> v5
  v3 --> v6
  v6 --> v7
  v7 --> v8
  v8 --> v9
  v9 --> v10
  v10 --> v11
  v11 --> v12
  v12 --> v13
  v13 --> v14
  v14 --> v15
  v15 --> v16
  v16 --> v17
  v17 --> v18
  v5 --> v15
```
