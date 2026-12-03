
# Medivora AI — Day 08

## An AI Workforce with a Supervisor

**Program:** One Person Company (OPC) 2026  
**Institution:** Aditya University  
**Department:** Department of Technical Training  
**Day:** 08  
**Domain:** Pharmacy Operations  

## 1. Project Overview

Medivora AI is a multi-agent pharmacy operations
copilot designed to demonstrate how a coordinated
AI workforce can support routine business activities
under human supervision.

The system consists of three specialized AI workers
managed by a central Supervisor Agent.

This project uses synthetic business data and is
intended exclusively for educational demonstration.

## 2. Objectives

- Implement a supervisor-based multi-agent system.
- Assign specialized responsibilities to agents.
- Enable structured communication through shared state.
- Implement conditional routing using LangGraph.
- Integrate business knowledge using RAG.
- Enforce human approval before transaction recording.
- Prevent repeated agent execution.
- Prevent duplicate transaction recording.
- Evaluate reliability through automated tests.

## 3. AI Workforce

| Agent | Responsibility |
|---|---|
| Supervisor | Task classification and workflow coordination |
| Marketing | Promotional content and announcement drafts |
| Sales and Support | Pricing, availability, FAQ and reorder preparation |
| Operations | Recording approved demo transactions |
| Human Owner | Approval or rejection of reorder requests |

## 4. Key Features

- Structured supervisor decisions using Pydantic.
- Specialized agents with restricted responsibilities.
- ChromaDB-based business knowledge retrieval.
- Twenty unique synthetic business facts.
- Human-in-the-loop approval using LangGraph interrupts.
- In-memory workflow checkpointing.
- Unique transaction request identifiers.
- Reorder quantity validation.
- Approval request ID validation.
- Duplicate transaction prevention.
- Supervisor execution limits.
- Execution path tracking.
- CSV-based transaction storage.
- Automated safety and workflow evaluation.

## 5. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Agent framework | LangChain |
| Workflow orchestration | LangGraph |
| LLM provider | Groq |
| Data validation | Pydantic |
| Vector database | ChromaDB |
| Embeddings | all-MiniLM-L6-v2 |
| Transaction storage | CSV |
| Testing | Pytest |
| Development environment | VS Code |
| Version control | Git and GitHub |

## 6. Project Structure

Day-08/
    app.py
    team.py
    agents.py
    tools.py
    schemas.py
    evaluate.py
    experiment_supervisor.py
    requirements.txt
    .env.example
    .gitignore
    README.md
    ROLE_CARDS.md
    STATE_CONTRACT.md
    WORKFLOW.md
    EXPERIMENT_RESULTS.md
    data/
        business_facts.txt
    tests/
        tests.csv
        test_workforce.py
    results/

Runtime-generated transaction files and test evidence
may also be present.

## 7. Environment Setup

Create a virtual environment:

    python -m venv .venv

Activate it on Windows PowerShell:

    .\.venv\Scripts\Activate.ps1

Install dependencies:

    python -m pip install -r requirements.txt

Verify dependencies:

    python -m pip check

Create a local .env file using .env.example.

Set GROQ_API_KEY to a valid API key.

Never commit the actual .env file or API credentials.

## 8. Run the Application

    python app.py

Example requests:

- What is the price of bandages?
- What are your pharmacy opening hours?
- Create a WhatsApp pharmacy announcement.
- I am Ravi. Reorder 20 bandages.

For a reorder, the workflow pauses and requests
a simulated human owner decision.

Only approved demonstration transactions should
be recorded.

## 9. Run Tests

Automated safety tests:

    python -m pytest tests/test_workforce.py -v

Live workforce evaluation:

    python evaluate.py

Supervisor loop-prevention experiment:

    python experiment_supervisor.py

## 10. Safety and Limitations

- All business information is synthetic.
- Medical diagnosis and treatment recommendations
  are outside the intended scope.
- No real medicine purchases are performed.
- Marketing content is intended for owner review.
- Reorders require simulated human approval.
- Owner approval is not authenticated authorization.
- Checkpointing is process-local.
- CSV storage is not a production transaction database.
- LLM routing and generated content may be imperfect.
- External API availability may affect execution.

## 11. Development Progress

Day 01: LLM fundamentals and API calls.
Day 02: Prompt engineering and structured responses.
Day 03: First AI agent.
Day 04: Tools and structured validation.
Day 05: Memory and RAG.
Day 06: LangGraph workflows.
Day 07: Human approval and agent hand-offs.
Day 08: Supervisor-based AI workforce.

## 12. Next Milestone

Day 09 — Capstone integration with Telegram,
Google Sheets and Gmail.
