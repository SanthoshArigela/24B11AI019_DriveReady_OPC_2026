
# Medivora AI — Day 09
## Multi-Agent Workforce with Real-World Integrations

### 1. Project Overview

Medivora AI is an AI-powered pharmacy operations
assistant developed as part of Drive Ready OPC 2026.

Day 09 extends the Day 08 multi-agent workforce
by integrating Telegram, Google Sheets and Gmail API
with a human-in-the-loop approval mechanism.

The application operates exclusively using synthetic
business data for educational demonstration purposes.

### 2. Objectives

- Integrate an AI workforce with external applications.
- Enable natural language interaction through Telegram.
- Implement verified human approval for reorder requests.
- Store approved demo transactions in Google Sheets.
- Send transaction notifications through Gmail API.
- Prevent unauthorized and duplicate transactions.
- Generate evidence-grounded business responses.

### 3. Key Features

- Telegram-based conversational interface.
- LangGraph Supervisor architecture.
- Specialized Marketing, Sales and Operations agents.
- Retrieval-Augmented Generation using ChromaDB.
- Knowledge base containing 20 business facts.
- Product price and catalogue availability enquiries.
- Evidence-grounded marketing drafts.
- Structured reorder preparation.
- Verified owner approval and rejection.
- Google Sheets transaction persistence.
- Gmail API notifications using OAuth 2.0.
- Duplicate transaction prevention.
- Pydantic data validation.
- Environment-based secret management.

### 4. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Agent Framework | LangChain |
| Workflow Orchestration | LangGraph |
| LLM Provider | Groq |
| Vector Database | ChromaDB |
| Data Validation | Pydantic |
| Messaging Interface | Telegram Bot API |
| Transaction Storage | Google Sheets API |
| Email Integration | Gmail API |
| Authentication | OAuth 2.0 |
| Configuration | python-dotenv |
| Version Control | Git and GitHub |

### 5. Project Structure

Day-09/
    adapters.py
    agents.py
    bot.py
    config.py
    schemas.py
    team.py
    tools.py
    test_adapters.py
    test_gmail_api.py
    requirements.txt
    .env.example
    .gitignore
    README.md
    WORKFLOW.md
    INTEGRATION_GUIDE.md
    EXPERIMENT_RESULTS.md
    data/
        business_facts.txt
    tests/
    results/

### 6. Agent Responsibilities

#### Supervisor Agent

- Classifies incoming user requests.
- Routes requests to specialized agents.
- Manages human approval workflows.
- Prevents unauthorized execution.
- Enforces workflow execution limits.

#### Marketing Agent

- Generates marketing drafts.
- Uses retrieved business evidence.
- Blocks unverified promotional claims.
- Requires owner review before publication.

#### Sales Agent

- Handles product price enquiries.
- Checks demo catalogue availability.
- Answers business FAQs using RAG.
- Validates and prepares reorder requests.

#### Operations Agent

- Processes verified and approved demo reorders.
- Records transactions in Google Sheets.
- Sends Gmail notifications.
- Prevents duplicate transaction processing.

### 7. Human Approval Workflow

1. Staff submits a reorder request through Telegram.
2. Sales Agent validates the product and quantity.
3. The system calculates the total amount.
4. LangGraph pauses execution.
5. The owner receives approval and rejection options.
6. Telegram owner identity is verified.
7. The approval decision is matched to the request ID.
8. Approved requests proceed to the Operations Agent.
9. Rejected requests terminate without external actions.
10. The final status is communicated through Telegram.

### 8. Installation

Create a virtual environment:

    python -m venv .venv

Activate the environment on Windows:

    .\.venv\Scripts\Activate.ps1

Install dependencies:

    python -m pip install -r requirements.txt

Verify dependencies:

    python -m pip check

### 9. Environment Configuration

Create a local .env file using .env.example.

Configure the following integrations:

- Groq API key
- Telegram bot token
- Telegram owner chat ID
- Telegram owner user ID
- Google Sheets spreadsheet ID
- Google service account credentials
- Gmail sender and owner email addresses
- Gmail OAuth client credentials
- Gmail OAuth token
- Demo mode

Sensitive configuration files must never be
committed to GitHub.

### 10. Running the Application

Validate configuration:

    python config.py

Start the Telegram bot:

    python bot.py

Open the configured Telegram bot and send a message.

### 11. Example Requests

- Hello
- What is the price of bandages?
- Is a thermometer available?
- What are the pharmacy opening hours?
- Draft a pharmacy opening hours announcement.
- I am Ravi. Reorder 20 bandages.

### 12. Example Transaction

Product: Bandages

Quantity: 20

Unit Price: INR 50

Total Amount: INR 1000

Owner Approval: Required

After verified approval:

- Demo transaction saved in Google Sheets.
- Gmail notification submitted.
- Completion status returned through Telegram.

### 13. Testing Results

| Experiment | Result |
|---|---|
| External adapter integration tests | 8/8 passed |
| Adapter integration success rate | 100% |
| Business knowledge base | 20 facts |
| Telegram communication | Passed |
| Gmail OAuth authentication | Passed |
| Google Sheets connectivity | Passed |
| Owner approval workflow | Passed |
| Owner rejection workflow | Passed |
| Duplicate prevention in adapter tests | Passed |
| Security testing | Completed as reported |

The adapter integration score is based on recorded
execution evidence. Manual workflow and security
tests are reported separately.

### 14. Security Mechanisms

- Verified Telegram owner identity.
- Request-specific approval validation.
- Human-in-the-loop transaction execution.
- Invalid quantity and product rejection.
- Duplicate request protection.
- Restricted workflow routing.
- Environment-based secret management.
- Git exclusion of credential and token files.
- Synthetic demonstration mode.

### 15. Known Limitations

- The application uses synthetic business information.
- Demo catalogue availability is not live inventory.
- Staff names are self-reported.
- Gmail API acceptance does not guarantee delivery.
- OAuth testing-mode tokens may require reauthorization.
- Production-grade authentication and transaction
  durability require further development.
- The application does not perform real purchases,
  medical diagnosis or clinical recommendations.

### 16. Learning Outcomes

- External API integration.
- Multi-agent workflow orchestration.
- Human-in-the-loop execution.
- OAuth 2.0 authentication.
- Secure transaction handling.
- Retrieval-Augmented Generation.
- Structured output validation.
- Integration testing and debugging.

### 17. Disclaimer

Medivora AI is an educational AI prototype developed
for Drive Ready OPC 2026.

All transactions and business information are synthetic.
The application is not intended for real pharmacy
operations, medical advice or autonomous purchasing.
