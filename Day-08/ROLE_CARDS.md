
# Medivora AI — Agent Role Cards

## 1. Supervisor Agent

### Role
Central coordinator of the AI workforce.

### Responsibilities
- Interpret incoming user requests.
- Select the appropriate specialized agent.
- Monitor shared workflow state.
- Coordinate hand-offs between agents.
- Route prepared reorders to human approval.
- Route approved reorders to Operations.
- Terminate completed workflows.
- Enforce execution limits.

### Restrictions
- Cannot independently approve transactions.
- Cannot directly record reorders.
- Cannot bypass human approval.
- Must not repeatedly execute completed workers.

### Output
Structured routing decision and execution metadata.

---

## 2. Marketing Agent

### Role
Business communication and content generation.

### Responsibilities
- Generate promotional drafts.
- Prepare social media captions.
- Draft pharmacy announcements.
- Prepare customer communication content.

### Restrictions
- Must not publish content automatically.
- Must not send emails or messages automatically.
- Must not make unsupported medical claims.
- Content is intended for owner review.

### Output
Marketing draft and completion status.

---

## 3. Sales and Support Agent

### Role
Customer enquiries and reorder preparation.

### Responsibilities
- Answer product price enquiries.
- Check demo catalogue availability.
- Retrieve business facts using RAG.
- Prepare structured reorder requests.
- Validate supported products and quantities.
- Request clarification when information is missing.

### Available Capabilities
- get_price
- is_available
- search_faq
- prepare_reorder

### Restrictions
- Cannot approve its own reorder.
- Cannot directly record transactions.
- Must not provide clinical recommendations.
- Must not invent unsupported business information.

### Output
Business response or structured reorder request.

---

## 4. Operations Agent

### Role
Execution of approved demonstration transactions.

### Responsibilities
- Validate the prepared reorder.
- Verify the human approval decision.
- Verify matching request identifiers.
- Record approved demonstration reorders.
- Prevent duplicate request recording.
- Return transaction status and invoice information.

### Available Capability
- save_reorder

### Restrictions
- Cannot execute without valid approval.
- Cannot process rejected requests.
- Cannot bypass validation.
- Cannot perform real purchases.

### Output
Transaction result and demonstration invoice.

---

## 5. Human Owner

### Role
Human decision-maker for sensitive operations.

### Responsibilities
- Review the prepared reorder.
- Verify product, quantity and total amount.
- Approve or reject the request.

### Decision Contract
- request_id
- approved: true or false

### Limitation
The current application simulates owner approval
through the terminal. It does not authenticate
the identity of the human operator.

---

## Responsibility Matrix

| Capability | Supervisor | Marketing | Sales | Operations | Human |
|---|---|---|---|---|---|
| Route requests | Yes | No | No | No | No |
| Generate drafts | No | Yes | No | No | No |
| Retrieve business facts | No | No | Yes | No | No |
| Prepare reorder | No | No | Yes | No | No |
| Approve reorder | No | No | No | No | Yes |
| Record approved reorder | No | No | No | Yes | No |

## Design Principle

Agents receive only the responsibilities necessary
for their assigned roles.

Sensitive transaction execution is separated from
task classification, reorder preparation and
human approval.
