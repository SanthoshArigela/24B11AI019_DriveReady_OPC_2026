# Medivora AI — Day 07

## Hand-offs and Owner Approval

**Program:** Drive Ready OPC 2026  
**Institution:** Aditya University  
**Business:** Medivora AI — Pharmacy Operations Copilot

## Objective

Implement a multi-role AI workflow using LangGraph, structured Pydantic hand-offs, checkpoints and human-in-the-loop approval.

## Features

- Sales & Support Agent
- Operations Agent
- Pydantic structured output
- Synthetic pharmacy inventory
- Automatic reorder cost calculation
- LangGraph state management
- InMemorySaver checkpoints
- Human-in-the-loop approval
- Workflow interruption and resumption
- Conditional routing
- CSV persistence
- Sequential duplicate-record prevention

## Workflow

Staff Request → Sales & Support → Owner Approval → Operations or Decline → End

Only approved reorder requests are saved.

## Technology Stack

- Python
- LangChain
- LangGraph
- Groq API
- Pydantic
- Python-dotenv
- CSV
- VS Code

## Installation

```bash
python -m pip install -r requirements.txt
```

Configure GROQ_API_KEY in a local .env file.

## Execution

```bash
python app.py
```

## Intentional Failure Experiment

```bash
python experiment_unsafe.py
```

The experiment demonstrates the consequences of performing a file-saving operation before LangGraph's interrupt() function.

| Metric | Observed result |
|---|---:|
| Records before approval | 1 |
| Records after resumption | 2 |
| Premature writes | 1 |
| Duplicate records | 1 |
| Experiment status | PASS |

## Key Learning

An interrupted LangGraph node restarts when resumed. Side effects before interrupt() may therefore execute repeatedly.

The main application separates approval from persistence to prevent premature writes.

## Day 08 Preparation

The following three agent roles are proposed:

1. Marketing Agent — Business promotion and awareness content.
2. Sales & Support Agent — Customer inquiries and reorder preparation.
3. Operations Agent — Approved operational actions and record management.

A Supervisor Agent will coordinate these roles on Day 08.

## Security and Limitations

- API keys are excluded from GitHub.
- All inventory records and prices are synthetic.
- Owner approval is simulated through the terminal.
- Checkpoints are stored in memory.
- CSV duplicate prevention is designed for sequential execution.
- No actual purchases or clinical recommendations are performed.

## Status

Core implementation completed. Manual approval, rejection and invalid input testing reported complete. Intentional duplicate-save experiment verified through terminal output. GitHub integration pending.