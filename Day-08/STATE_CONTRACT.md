
# Medivora AI — Shared State Contract

## 1. Purpose

The shared state enables communication between
the Supervisor and specialized workers without
requiring direct agent-to-agent communication.

The workflow uses a TypedDict named TeamState.

## 2. State Fields

| Field | Type | Purpose |
|---|---|---|
| user_message | str | Original user request |
| reply | str | Response returned to the user |
| next_agent | str | Next workflow destination |
| routing_reason | str | Reason for routing |
| marketing_output | dict | Generated marketing content |
| marketing_done | bool | Marketing completion flag |
| sales_intent | str | Classified sales intent |
| sales_done | bool | Sales completion flag |
| retrieved_evidence | str | Retrieved business knowledge |
| reorder | dict | Structured reorder request |
| approval_required | bool | Approval requirement |
| approval | dict | Human approval decision |
| approval_done | bool | Approval completion flag |
| operations_result | dict | Transaction execution result |
| operations_done | bool | Operations completion flag |
| declined | bool | Rejection indicator |
| supervisor_steps | int | Supervisor decision counter |
| execution_path | list[str] | Ordered workflow trace |
| error | str | Workflow error indicator |

## 3. Reorder Contract

A reorder contains:

- request_id
- staff_name
- item
- quantity
- unit_price

The total is calculated from quantity and unit price.

Example:

    {
        "request_id": "DEMO-001",
        "staff_name": "Ravi",
        "item": "bandages",
        "quantity": 20,
        "unit_price": 50
    }

Calculated total: INR 1000.

## 4. Owner Approval Contract

Example approval:

    {
        "request_id": "DEMO-001",
        "approved": true
    }

Example rejection:

    {
        "request_id": "DEMO-001",
        "approved": false
    }

The approval request ID must match the reorder ID.

## 5. Supervisor Routing Contract

Supported workflow destinations:

- marketing
- sales
- owner_approval
- operations
- decline
- finish

Initial LLM routing is restricted to:

- marketing
- sales
- finish

Approval and operations routing are controlled
by deterministic workflow rules.

## 6. State Ownership

| State Component | Responsible Component |
|---|---|
| Routing decision | Supervisor |
| Marketing output | Marketing Agent |
| Sales response | Sales Agent |
| Reorder preparation | Sales Agent |
| Approval decision | Human approval node |
| Transaction result | Operations Agent |
| Rejection status | Decline node |

## 7. State Invariants

- A prepared reorder must not be recorded before
  approval.
- Approval must correspond to the same request ID.
- A rejected request must not enter Operations.
- Completed workers must not be repeatedly invoked.
- Workflow execution must remain bounded.
- Duplicate request IDs must not create additional
  transaction records.

These are intended safety invariants and must
be verified through automated testing.

## 8. Checkpointing

LangGraph InMemorySaver preserves workflow state
during an approval interruption.

Each application request uses a unique thread ID.

The workflow must resume using the same thread ID
and the same running Python process.

Checkpoint state does not survive process termination.

## 9. Execution Trace

The execution_path field accumulates node names
using an additive reducer.

Example approved reorder:

    [
        "supervisor",
        "sales",
        "supervisor",
        "owner_approval",
        "supervisor",
        "operations",
        "supervisor"
    ]

## 10. Security Limitations

The shared state is an internal workflow contract,
not an authentication or authorization system.

Production deployment would require authenticated
users, persistent checkpoints, access controls and
transactional database storage.
