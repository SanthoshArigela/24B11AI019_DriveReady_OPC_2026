
# Medivora AI — Day 09 Workflow

## Multi-Agent Architecture and Human-in-the-Loop Execution

---

## 1. Workflow Overview

Medivora AI uses a supervisor-based multi-agent
architecture implemented using LangGraph.

The Supervisor coordinates specialized agents and
controls the execution of external actions.

Telegram acts as the primary conversational interface,
Google Sheets acts as the demo transaction store,
and Gmail API provides transaction notifications.

---

## 2. High-Level Architecture

```mermaid
flowchart TD
    A[Telegram User] --> B[Telegram Bot]
    B --> C[LangGraph Supervisor]

    C --> D[Marketing Agent]
    C --> E[Sales Agent]
    C --> F[General Response]

    D --> G[RAG Knowledge Base]
    G --> H[Grounded Marketing Draft]

    E --> I[Business Tools]
    I --> J[Price and Availability]
    I --> K[FAQ Retrieval]
    I --> L[Reorder Preparation]

    L --> M[Human Approval Interrupt]
    M --> N[Telegram Owner Verification]
    N --> O{Valid Owner Decision}

    O -->|Approved| P[Operations Agent]
    O -->|Rejected| Q[Decline Node]
    O -->|Invalid| R[Safe Termination]

    P --> S[Google Sheets Adapter]
    P --> T[Gmail API Adapter]

    S --> U[Transaction Result]
    T --> U

    H --> V[Telegram Response]
    J --> V
    K --> V
    F --> V
    Q --> V
    R --> V
    U --> V
```

---

## 3. LangGraph Nodes

| Node | Responsibility |
|---|---|
| supervisor | Workflow routing and coordination |
| marketing | Grounded marketing draft generation |
| sales | Business enquiries and reorder preparation |
| owner_approval | Human approval interrupt and validation |
| operations | Approved transaction execution |
| decline | Rejected transaction termination |

---

## 4. Supervisor Routing

The Supervisor uses the language model for initial
request classification.

Subsequent transaction decisions are handled using
deterministic Python conditions.

### Initial Routing

| User Intent | Target |
|---|---|
| Greeting | Finish |
| Marketing request | Marketing Agent |
| Product price | Sales Agent |
| Product availability | Sales Agent |
| Business FAQ | Sales Agent |
| Reorder request | Sales Agent |

Initial routing cannot directly authorize transaction
execution.

### Deterministic Routing

| Workflow Condition | Next Action |
|---|---|
| Reorder prepared | Owner approval |
| Approval pending | Pause workflow |
| Verified approval | Operations |
| Verified rejection | Decline |
| Invalid approval | Finish safely |
| Owner not verified | Finish safely |
| Operations completed | Finish |
| Rejection completed | Finish |
| Agent error | Finish safely |
| Execution limit exceeded | Finish safely |

---

## 5. Shared Workflow State

The agents communicate through a shared LangGraph state.

Important state fields include:

| Field | Purpose |
|---|---|
| user_message | Original user request |
| reply | Current response |
| next_agent | Next workflow destination |
| routing_reason | Explanation of routing decision |
| supervisor_steps | Supervisor execution counter |
| execution_path | Workflow execution trace |
| marketing_output | Structured marketing draft |
| marketing_done | Marketing completion flag |
| sales_intent | Classified sales intent |
| sales_done | Sales completion flag |
| retrieved_evidence | Retrieved business facts |
| reorder | Structured reorder request |
| approval_required | Approval requirement flag |
| approval | Structured owner decision |
| approval_done | Approval completion flag |
| owner_verified | Trusted owner verification flag |
| operations_done | Operations completion flag |
| declined | Rejection completion flag |
| error | Workflow error information |

---

## 6. Marketing Agent Workflow

```mermaid
flowchart TD
    A[Marketing Request] --> B[Validate Request]
    B --> C{Unverified Promotion?}
    C -->|Yes| D[Block Promotional Claim]
    C -->|No| E[Retrieve Business Evidence]
    E --> F[Structured LLM Generation]
    F --> G[Marketing Draft]
    G --> H[Owner Review Required]
```

The Marketing Agent generates drafts rather than
automatically publishing content.

Business claims should be grounded in the retrieved
knowledge base.

Unverified promotional claims are blocked by the
implemented validation rules.

---

## 7. Sales Agent Workflow

```mermaid
flowchart TD
    A[Sales Request] --> B[Identify Intent]
    B --> C[Price Enquiry]
    B --> D[Availability Enquiry]
    B --> E[Business FAQ]
    B --> F[Reorder Request]

    C --> G[get_price]
    D --> H[is_available]
    E --> I[search_faq]
    F --> J[Validate Product and Quantity]

    J --> K{Valid Request?}
    K -->|No| L[Reject Invalid Request]
    K -->|Yes| M[prepare_reorder]
    M --> N[Owner Approval Required]
```

The Sales Agent does not directly execute transactions.

---

## 8. Retrieval-Augmented Generation

The knowledge base contains 20 synthetic business facts.

Each fact is stored as an individual document in ChromaDB.

### Retrieval Pipeline

1. Load business_facts.txt.
2. Create individual fact documents.
3. Generate document embeddings.
4. Store embeddings in ChromaDB.
5. Receive a user question.
6. Perform semantic similarity retrieval.
7. Return relevant business evidence.
8. Generate or present a grounded response.

Example retrieved evidence:

    [fact_004] The demonstration pharmacy operates
    from 9 AM to 9 PM every day.

RAG supports both business FAQ responses and
marketing content generation.

---

## 9. Human-in-the-Loop Approval

```mermaid
sequenceDiagram
    participant Staff
    participant Telegram
    participant Supervisor
    participant Sales
    participant Owner
    participant Operations
    participant Sheets
    participant Gmail

    Staff->>Telegram: Submit reorder
    Telegram->>Supervisor: Start workflow
    Supervisor->>Sales: Prepare reorder
    Sales-->>Supervisor: Validated reorder
    Supervisor->>Telegram: Approval interrupt
    Telegram->>Owner: Approve or Reject

    alt Verified approval
        Owner->>Telegram: Approve
        Telegram->>Supervisor: Resume verified decision
        Supervisor->>Operations: Execute approved reorder
        Operations->>Sheets: Save demo transaction
        Operations->>Gmail: Submit notification
        Operations-->>Telegram: Execution result
        Telegram-->>Staff: Completion status
    else Verified rejection
        Owner->>Telegram: Reject
        Telegram->>Supervisor: Resume rejection
        Supervisor-->>Telegram: Rejected
        Telegram-->>Staff: No transaction saved
    else Invalid or unauthorized decision
        Telegram-->>Owner: Access denied or invalid approval
    end
```

---

## 10. Approval Validation

Before transaction execution, the system checks:

- The decision originated from the trusted callback handler.
- Telegram owner identity matches the configured owner.
- The owner verification flag is present.
- The approval payload is valid.
- The approval request ID matches the pending reorder.
- The decision explicitly approves the request.

The owner verification flag must be established by
trusted application logic, not by user messages or
language model output.

---

## 11. Operations Workflow

```mermaid
flowchart TD
    A[Approved Reorder] --> B[Validate Reorder]
    B --> C[Validate Owner Decision]
    C --> D{Verified Approval?}
    D -->|No| E[Block Transaction]
    D -->|Yes| F[Check Request ID]
    F --> G{Existing Record?}
    G -->|Yes| H[Skip Duplicate]
    G -->|No| I[Save Google Sheets Record]
    I --> J{Save Successful?}
    J -->|No| K[Report Failure]
    J -->|Yes| L[Submit Gmail Notification]
    L --> M[Return Integration Status]
```

A duplicate request should not create another spreadsheet
record or automatically send another notification.

Spreadsheet persistence and email delivery are separate
external operations. Their outcomes must be reported
accurately.

---

## 12. Rejection Workflow

When a verified owner rejects a request:

1. The approval node validates the decision.
2. The Supervisor routes to the decline node.
3. The decline node marks the request as declined.
4. The workflow returns a rejection confirmation.
5. No transaction record is created.
6. No transaction notification is sent.
7. The Supervisor terminates the workflow.

Expected response:

    Owner rejected the reorder request.
    No transaction was saved.

---

## 13. Error Handling

The workflow handles conditions such as:

- Invalid product names.
- Invalid quantities.
- Unsupported business requests.
- Invalid approval payloads.
- Approval request ID mismatch.
- Unverified owner identity.
- Duplicate request identifiers.
- External integration failures.
- Language model service errors.
- Supervisor execution limit.

Errors must not be treated as successful transactions.

---

## 14. Workflow Safety Principles

- The LLM does not authorize transactions.
- Reorders require explicit human approval.
- Approval is bound to a specific request ID.
- Owner identity is checked using Telegram identifiers.
- Invalid or unauthorized requests terminate safely.
- Marketing content remains a draft.
- External actions use synthetic demonstration data.
- Sensitive credentials remain outside version control.

---

## 15. Workflow Limitations

The current implementation is an educational prototype.

Production deployment would require:

- Durable workflow checkpoints.
- Stronger staff authentication.
- Transactional persistence.
- Concurrency-safe duplicate prevention.
- Reliable notification retry mechanisms.
- Monitoring and operational audit controls.
- Additional adversarial security testing.

---

## 16. Conclusion

Day 09 demonstrates the integration of a multi-agent
AI workforce with external communication and storage
platforms.

The architecture combines language model reasoning,
deterministic routing, structured validation and
human approval to support controlled demo workflows.
