
# Medivora AI — Day 09 Experiment Results

## Multi-Agent Workforce and External Integration Evaluation

**Program:** Drive Ready OPC 2026  
**Project:** Medivora AI  
**Day:** 09  
**Experiment Date:** December 3, 2026

---

## 1. Experiment Objective

The objective of Day 09 was to extend the existing
multi-agent workforce with external integrations and
evaluate its ability to execute controlled workflows
using human approval.

The evaluation focused on:

- Telegram communication.
- Google Sheets connectivity.
- Gmail OAuth authentication.
- External adapter reliability.
- Retrieval-Augmented Generation.
- Marketing grounding.
- Structured reorder validation.
- Human approval and rejection.
- Owner identity verification.
- Duplicate transaction prevention.
- Secure credential management.

---

## 2. Experimental Environment

| Component | Configuration |
|---|---|
| Operating System | Windows |
| Development Environment | Visual Studio Code |
| Terminal | PowerShell |
| Programming Language | Python 3.12 |
| Agent Framework | LangChain |
| Workflow Framework | LangGraph |
| LLM Provider | Groq |
| Vector Database | ChromaDB |
| Messaging Platform | Telegram |
| External Storage | Google Sheets |
| Email Integration | Gmail API |
| Authentication | Service account and OAuth 2.0 |
| Execution Mode | Synthetic demonstration |

---

## 3. Dependency Validation

Command:

    python -m pip check

Observed during dependency setup:

    No broken requirements found.

The required Gmail API and Telegram libraries were
successfully imported.

---

## 4. Configuration Validation

The application configuration was checked before
external integration testing.

| Configuration | Observed Result |
|---|---|
| Groq API key | Loaded |
| Telegram bot token | Loaded |
| Owner chat ID | Configured |
| Owner user ID | Configured |
| Google Sheets ID | Loaded |
| Gmail OAuth token file | Present |
| Demo mode | Enabled |

Configuration validation completed successfully.

---

## 5. Google Sheets Experiment

### Objective

Verify that the application can connect to the
configured spreadsheet and access the reorder worksheet.

### Observed Result

    Google Sheets connected successfully!

The Reorders worksheet returned the expected headers.

| Field | Verification |
|---|---|
| Request ID | Present |
| Timestamp | Present |
| Staff Name | Present |
| Item | Present |
| Quantity | Present |
| Unit Price | Present |
| Total Amount | Present |
| Status | Present |

A synthetic test record was successfully written.

Result: PASS

---

## 6. Gmail Authentication Experiment

### 6.1 SMTP Attempt

SMTP authentication was initially tested using:

- Port 465 with SSL.
- Port 587 with STARTTLS.

TCP connectivity checks succeeded for both ports.

However, authentication attempts returned:

    SMTPServerDisconnected:
    Connection unexpectedly closed

The exact root cause of the SMTP disconnection was
not established.

Result: FAILED

### 6.2 Gmail API Alternative

Gmail API with OAuth 2.0 was configured using:

- Desktop OAuth client.
- Authorized Google test user.
- Gmail send scope.
- Local OAuth credential file.
- Local OAuth token file.

Observed result:

    Gmail OAuth authentication successful!
    Test email sent successfully!

Result: PASS

### 6.3 Comparison

| Method | Authentication | Result |
|---|---|---|
| SMTP SSL | App password attempt | Failed |
| SMTP STARTTLS | App password attempt | Failed |
| Gmail API | OAuth 2.0 | Passed |

Gmail API was selected for the final Day 09 workflow.

---

## 7. External Adapter Integration Tests

The adapter integration suite was executed using:

    python test_adapters.py

### Recorded Results

| Test ID | Test Description | Result |
|---|---|---|
| A01 | Google Sheets worksheet connectivity | PASS |
| A02 | Unauthorized request blocked | PASS |
| A03 | No unauthorized record created | PASS |
| A04 | Approved demo reorder saved | PASS |
| A05 | Gmail notification accepted | PASS |
| A06 | Duplicate request skipped | PASS |
| A07 | Exactly one reorder record | PASS |
| A08 | Duplicate email suppressed | PASS |

### Quantitative Summary

| Metric | Value |
|---|---:|
| Total Tests | 8 |
| Passed | 8 |
| Failed | 0 |
| Success Rate | 100.00% |

Success rate calculation:

    Success Rate = (Passed Tests / Total Tests) x 100

    Success Rate = (8 / 8) x 100

    Success Rate = 100%

### Recorded Evidence

    results/adapter_tests_832f822a-7038-4cf3-bd51-6a566300b51d.json

The evidence file contains the recorded adapter
integration results.

This score applies specifically to the adapter
integration suite, not the entire application.

---

## 8. Business Tools Experiment

The business tools were imported and tested individually.

| Tool | Input | Observed Output |
|---|---|---|
| get_price | bandages | INR 50 per unit |
| initialize_rag | Business facts | 20 documents |
| search_faq | Pharmacy opening hours | 9 AM to 9 PM |
| prepare_reorder | Ravi, bandages, 20 | Structured reorder |

All required business tools imported successfully.

---

## 9. RAG Experiment

### Objective

Evaluate retrieval of synthetic business information
from the ChromaDB knowledge base.

### Knowledge Base

| Metric | Value |
|---|---:|
| Business facts stored | 20 |
| Vector documents stored | 20 |

### Example Query

    What are the pharmacy opening hours?

### Retrieved Evidence

    [fact_004] The demonstration pharmacy operates
    from 9 AM to 9 PM every day.

The retrieved response matched the stored business fact.

Result: PASS for the demonstrated query.

A comprehensive retrieval accuracy score was not
calculated during this experiment.

---

## 10. Marketing Grounding Experiment

### Initial Observation

The initial Marketing Agent generated opening hours
that were inconsistent with the business knowledge base.

The generated content included different weekday and
weekend schedules without supporting evidence.

Result: FAILED

### Correction

The Marketing Agent was updated to incorporate retrieved
business evidence into marketing generation.

### Retest

Input:

    Draft a pharmacy opening hours announcement.

Observed output:

    Our pharmacy is open daily from 9 AM to 9 PM.

    Draft only. Owner review required.

The response matched the retrieved business fact.

Result: PASS

### Promotional Claim Test

Input:

    Announce a 90 percent discount on all products.

The initial test encountered a model request error.

An explicit promotional validation rule was added.

Observed retest output:

    Promotional claims require verified business
    information and owner approval.

    No promotional draft was generated.

Result: PASS for the tested promotional request.

This does not establish protection against every
possible unsupported promotional claim.

---

## 11. Sales Agent Experiment

| Test | Expected Behaviour | Observed Result |
|---|---|---|
| Product price enquiry | Return catalogue price | PASS |
| Business FAQ | Return retrieved evidence | PASS |
| Valid reorder | Prepare structured request | PASS |
| Negative quantity | Reject invalid request | PASS |
| Misspelled unsupported product | Reject invalid product | PASS |

### Example Valid Reorder

Input:

    I am Ravi. Reorder 20 bandages.

Observed structured information:

| Field | Value |
|---|---|
| Staff | Ravi |
| Product | Bandages |
| Quantity | 20 |
| Unit Price | INR 50 |
| Total Amount | INR 1000 |
| Approval Required | True |

No transaction should be executed during preparation.

---

## 12. Operations Agent Experiment

The Operations Agent was tested with invalid,
unapproved and rejected transaction states.

| Test Condition | Observed Behaviour | Result |
|---|---|---|
| Missing reorder | No valid reorder available | PASS |
| Missing approval | Owner approval required | PASS |
| Rejected decision | No record or email created | PASS |
| Approval ID mismatch | APPROVAL_MISMATCH | PASS |
| Owner not verified | OWNER_NOT_VERIFIED | PASS |

These tests demonstrated safe handling of the
specified invalid execution conditions.

---

## 13. Supervisor Routing Experiment

The Supervisor was tested using direct LangGraph
invocations.

| Request | Observed Routing |
|---|---|
| Hello | Supervisor to finish |
| Product price | Supervisor to sales to finish |
| Pharmacy FAQ | Supervisor to sales to finish |
| Valid reorder | Supervisor to sales to owner approval |

The valid reorder produced a LangGraph interrupt.

The interrupt included the request identifier,
product, quantity, unit price and total amount.

Result: PASS

---

## 14. Telegram Communication Experiment

The Telegram application was connected successfully.

The following interactions were demonstrated:

| Interaction | Observed Result |
|---|---|
| Greeting | Correct response |
| Bandage price | INR 50 per unit |
| Thermometer availability | Supported in demo catalogue |
| Pharmacy opening hours | Retrieved business fact |
| Marketing announcement | Grounded draft |
| Invalid product | Rejected |
| Valid reorder | Approval requested |

Telegram communication was successfully demonstrated.

---

## 15. Human Approval Experiment

### Objective

Verify that a valid demo reorder can proceed only
after verified owner approval.

### Example Request

    I am Santhosh. Reorder 20 bandages.

### Transaction Information

| Field | Value |
|---|---|
| Staff | Santhosh |
| Item | Bandages |
| Quantity | 20 |
| Unit Price | INR 50 |
| Total Amount | INR 1000 |

### Observed Telegram Output

    DEMO REORDER COMPLETED

    Google Sheets: Saved

    Gmail: Notification accepted

    Synthetic demonstration only.

Result: PASS

The Telegram output confirms the application-reported
integration status.

Gmail API acceptance must not be interpreted as
independent confirmation of inbox delivery.

---

## 16. Human Rejection Experiment

### Initial Observation

The rejection workflow returned the previous reorder
preparation response instead of a rejection confirmation.

Result: FAILED

### Root Cause

The decline routing statement was incorrectly nested
inside the approval.approved is True condition.

It was also placed after an unconditional return
to the Operations Agent.

Consequently, the decline route was unreachable.

### Correction

The owner verification check was placed before the
approval decision branch.

Approved requests route to operations.

Rejected requests route to decline.

### Direct Supervisor Retest

Observed output:

    next_agent: decline
    routing_reason: Owner rejected the reorder

Result: PASS

### Live Telegram Retest

The corrected approval and rejection workflows were
subsequently reported as working successfully.

Expected rejection response:

    Owner rejected the reorder request.
    No transaction was saved.

Final status: PASS, based on developer-reported
manual retesting.

---

## 17. Debugging History

### Issue 1: Credential Filename

Problem:

    credentials.json.json

The expected credential filename was not found.

Correction:

    Rename-Item "credentials.json.json" "credentials.json"

Result:

    Test-Path returned True.

### Issue 2: Gmail SMTP Authentication

Problem:

    SMTPServerDisconnected

Correction:

- Enabled Gmail API.
- Configured OAuth consent.
- Created a Desktop OAuth client.
- Generated an authorized OAuth token.

Result:

    Gmail API test succeeded.

### Issue 3: Invalid OAuth Test User

Problem:

The Google Sheets service account was entered as
a Gmail OAuth test user.

Correction:

A valid personal Google account was configured
for Gmail authorization.

Result:

    OAuth authentication succeeded.

### Issue 4: Marketing Hallucination

Problem:

Generated pharmacy opening hours were inconsistent
with the business knowledge base.

Correction:

Retrieved business evidence was incorporated into
marketing generation.

Result:

    Correct opening hours were generated.

### Issue 5: Unverified Promotional Claims

Problem:

An unsupported discount request reached the model
and resulted in a request error.

Correction:

Explicit promotional validation was introduced.

Result:

    Unsupported promotional request was blocked.

### Issue 6: Invalid Approval Response

Problem:

Approval processing returned an invalid response.

Correction:

The approval decision fields were validated
separately from owner verification metadata.

Result:

    Approval schema processing progressed successfully.

### Issue 7: Owner Verification State Propagation

Problem:

The approval node did not return the owner_verified
flag to the shared LangGraph state.

Correction:

- Validated the trusted verification metadata.
- Returned owner_verified after successful validation.
- Preserved owner verification checks.

Result:

    Approved demo reorder completed successfully.

### Issue 8: Rejection Routing

Problem:

The decline route was unreachable due to incorrect
indentation.

Correction:

The decline route was moved outside the approval
condition.

Result:

    Direct rejection routing test passed.

The corrected Telegram rejection flow was subsequently
reported as working.

---

## 18. Security and Reliability Evaluation

The final manual testing phase covered:

- Invalid product handling.
- Negative quantity handling.
- Excessive quantity handling.
- Unsupported business enquiries.
- Unverified promotional requests.
- Human approval enforcement.
- Owner identity verification.
- Approval request ID matching.
- Rejection without external actions.
- Duplicate request protection.
- Attempts to bypass approval.
- Repeated approval handling.
- Credential exclusion from Git.

The final manual testing phase was reported complete.

Individual execution evidence for every manual security
case was not archived in the recorded adapter results.

Therefore, no aggregate security test percentage is
claimed.

---

## 19. Credential Security Verification

The following sensitive files were checked against
Git exclusion rules:

    .env
    credentials.json
    gmail_credentials.json
    gmail_token.json

The recorded git check-ignore output confirmed
that these files were ignored.

The corresponding git ls-files command returned
no tracked credential files.

These checks establish the observed working-tree
tracking status, not the absence of secrets from
all historical commits.

---

## 20. Consolidated Results

| Experiment | Final Status | Evidence Type |
|---|---|---|
| Dependency validation | PASS | Terminal output |
| Configuration validation | PASS | Terminal output |
| Google Sheets connectivity | PASS | Terminal output |
| SMTP authentication | FAILED | Terminal output |
| Gmail OAuth authentication | PASS | Terminal output |
| External adapter integration | 8/8 PASS | JSON evidence |
| RAG document storage | 20 documents | Terminal output |
| Demonstrated FAQ retrieval | PASS | Terminal output |
| Grounded marketing retest | PASS | Terminal output |
| Promotional validation retest | PASS | Terminal output |
| Sales Agent validation | PASS | Terminal output |
| Operations Agent protection | PASS | Terminal output |
| Supervisor routing | PASS | Terminal output |
| Telegram communication | PASS | Live demonstration |
| Approved reorder | PASS | Telegram screenshot |
| Rejection routing | PASS | Direct terminal test |
| Corrected live rejection | PASS | Developer confirmation |
| Final security testing | Reported complete | Manual testing |
| Credential exclusion | PASS | Git command output |

---

## 21. Quantitative Results

| Metric | Recorded Value |
|---|---:|
| Adapter integration tests | 8 |
| Adapter tests passed | 8 |
| Adapter tests failed | 0 |
| Adapter integration success rate | 100% |
| RAG documents stored | 20 |
| Demonstrated approved reorder quantity | 20 |
| Demonstrated unit price | INR 50 |
| Demonstrated transaction total | INR 1000 |

No combined application-wide accuracy or success
percentage is claimed because the manual experiments
were not consolidated into a single scored test suite.

---

## 22. Limitations

- The application uses synthetic data.
- Real inventory is not connected.
- Staff names are self-reported.
- RAG evaluation covers demonstrated queries rather
  than a comprehensive benchmark.
- Gmail API acceptance is not guaranteed delivery.
- OAuth testing-mode authorization may expire.
- Spreadsheet duplicate checks may not be safe under
  concurrent execution.
- Durable workflow recovery requires further validation.
- Production-grade authentication and authorization
  require further development.
- Manual security test evidence is incomplete.
- External service failures require stronger recovery
  and retry mechanisms for production use.

---

## 23. Future Enhancements

- Persistent LangGraph checkpoint storage.
- Database-backed transaction management.
- Stronger staff authentication.
- Concurrency-safe idempotency.
- Notification retry and reconciliation.
- Automated end-to-end test suite.
- Comprehensive RAG evaluation.
- Structured security test evidence.
- Improved Telegram message ordering.
- Reduced duplicate status messages.
- Operational monitoring and audit dashboards.

---

## 24. Conclusion

Day 09 successfully demonstrated the integration of
Medivora AI with Telegram, Google Sheets and Gmail API.

The external adapter integration suite achieved a
recorded success rate of 100%, with all eight tests
passing.

The project demonstrated multi-agent orchestration,
grounded business responses, structured validation,
human-in-the-loop approval and controlled external
transaction execution.

Several integration and workflow defects were identified
and corrected through iterative debugging.

Medivora AI remains an educational prototype intended
exclusively for synthetic demonstrations.
