
# Medivora AI — Workforce Architecture

## 1. Architecture

The system follows a centralized supervisor-worker
architecture implemented using LangGraph.

## 2. Workflow Diagram

```mermaid
flowchart TD
    A[User Request] --> S[Supervisor]
    S -->|Marketing| M[Marketing Agent]
    S -->|Sales or FAQ| B[Sales Agent]
    M --> S
    B --> S
    S -->|Prepared reorder| H[Human Owner Approval]
    H --> S
    S -->|Approved| O[Operations Agent]
    S -->|Rejected| D[Decline Node]
    O --> S
    D --> S
    S -->|Completed| E[Final Response]
```

## 3. Marketing Workflow

1. User submits a content generation request.
2. Supervisor classifies the request.
3. Marketing Agent generates a draft.
4. Marketing Agent reports completion.
5. Supervisor terminates the workflow.
6. Application displays the draft.

No automatic publication is performed.

## 4. Sales and Support Workflow

1. User submits a business enquiry.
2. Supervisor routes the request to Sales.
3. Sales identifies the required capability.
4. Relevant tools or RAG retrieval are used.
5. Sales returns the response.
6. Supervisor terminates the workflow.

## 5. Approved Reorder Workflow

1. User submits a reorder request.
2. Supervisor routes the request to Sales.
3. Sales validates product and quantity.
4. A structured reorder request is prepared.
5. Supervisor routes to human approval.
6. LangGraph interrupts the workflow.
7. Human reviews the reorder.
8. Human approves the request.
9. Workflow resumes using the same thread ID.
10. Supervisor validates the approval.
11. Operations records the approved demo reorder.
12. Transaction result is returned.
13. Supervisor terminates the workflow.

## 6. Rejected Reorder Workflow

1. Sales prepares a valid reorder.
2. Workflow pauses for human approval.
3. Human rejects the request.
4. Supervisor routes to the Decline node.
5. No transaction should be recorded.
6. Workflow terminates.

## 7. RAG Architecture

Business facts are stored in a local knowledge base.

Retrieval pipeline:

    Business facts
        -> Embedding generation
        -> ChromaDB storage
        -> User question
        -> Similarity retrieval
        -> Evidence-based response

The knowledge base contains twenty synthetic
business facts.

## 8. Loop Prevention

The supervisor implements:

- Completed worker checks.
- Completed operations checks.
- Rejection checks.
- Error-state termination.
- Maximum supervisor execution limit.

The application additionally configures a LangGraph
recursion limit.

## 9. Transaction Safety

The intended transaction safeguards include:

- Structured input validation.
- Human approval before execution.
- Matching approval and reorder identifiers.
- Catalogue price validation.
- Duplicate request detection.
- Rejection without transaction recording.

## 10. Observability

Workflow evaluation records:

- Test identifier.
- User request.
- Expected agent.
- Actual execution path.
- Approval status.
- Retrieved evidence.
- Transaction count changes.
- Supervisor decision count.
- Execution latency.
- Pass, fail or error status.

## 11. Current Scope

The application is a local educational prototype.

It does not perform real pharmacy purchases,
authenticate owners or automatically communicate
with external customers.

External communication integrations are reserved
for subsequent development milestones.
