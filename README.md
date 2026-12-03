# Medivora AI

**Intelligent Pharmacy. Better Operations.**

Medivora AI is a proposed B2B HealthTech startup building an AI operations copilot for independent pharmacies in India. This repository is the Drive Ready OPC 2026 learning and product-discovery workspace of Arigela Tejasri Sai Santhosh (24B11AI019).

## Problem and product
Pharmacy staff may struggle with fragmented stock, batch expiry, purchasing and sales records. Medivora Copilot aims to make these records searchable and actionable with source-backed AI assistance. These are hypotheses to validate through interviews and a pilot.

## Initial MVP
Staff question → intent extraction → validated inventory lookup → deterministic stock/expiry analysis → grounded answer → staff review → audit record.

Planned capabilities: inventory lookup, low-stock alerts, batch expiry reporting, natural-language sales summaries and draft reorder lists. Later: invoice OCR and demand forecasting.

## Status
**Learning prototype with partial runtime verification; not a production system.** No live pharmacy integrations, clinical capabilities, customer data or commercial launch. Day 01 original learning prototype executed successfully in Colab; screenshot-backed results are recorded. Revised prompt v2 awaits live regression testing. Day 02 execution reported complete by the student; detailed results pending. Day 03 agent execution reported working; full evaluation evidence pending. Day 04 implementation committed; live Groq and Sheets tests pending. The company name and legal structure are unverified.

## Official OPC schedule — 23 November to 5 December 2026

Days 1–6 online, 2–4 PM; days 7–12 offline at DoTT, 9:30 AM–4:30 PM. Topics below follow the supplied university timetable; deliverables and acceptance gates are project proposals, subject to daily faculty instructions.

| Day/date | Official topic | Medivora deliverable and gate |
|---|---|---|
| 01 / Nov 23 | How LLMs work and your first API call | Grounded chatbot; preserve baseline |
| 02 / Nov 24 | Prompts that work, JSON and Python basics | Structured intent and response; validate JSON |
| 03 / Nov 25 | Your first AI agent | Pharmacy FAQ agent; record live evaluation |
| 04 / Nov 26 | Tools, Pydantic and Google Sheets | Synthetic inventory tools, typed drafts and logging; verify writes |
| 05 / Nov 27 | Memory and RAG | Thread isolation and business facts; archived V3 32/33 |
| 06 / Nov 28 | Workflows with LangGraph | Main workflow 13/13; separate tools practical Wikipedia regression remains open |
| 07 / Nov 30 | Hand-offs and owner approval | Interrupt/resume approval workflow; approve, reject, edit, unauthorized and duplicate request tests; no actual orders |
| 08 / Dec 1 | An AI workforce with a supervisor | Supervisor routes FAQ, inventory, reorder and reporting workers; bounded handoffs, shared typed state and approval gate |
| 09 / Dec 2 | Capstone: Telegram, Google Sheets and Gmail | Telegram intake, synthetic Sheets records, Gmail draft/notification preview; sandbox credentials and explicit approval before external writes or sends |
| 10 / Dec 3 | Reliable, safe and affordable agents | Timeouts, bounded retries, token/cost accounting, injection defenses, isolation, idempotency and audit; failure tests |
| 11 / Dec 4 | Test it, prove it, show it | End-to-end regression, evidence CSVs, architecture diagram, demo script and limitations; no fabricated metrics |
| 12 / Dec 5 | Demo Day | Demonstrate inquiry, grounded stock lookup, reorder draft, owner rejection/approval and audit; offline synthetic fallback |

### Integration contract for Days 7–12
Use existing Day 06 intent router and Day 05 knowledge retrieval rather than rewriting historical notebooks. Shared state: request ID, demo profile, intent, evidence, draft, approval status, audit events and error. Owner approval must bind to the exact draft version; edits invalidate approval. No real purchases, medicine sales, clinical advice or customer data. Demo profiles are not real authentication. External integrations remain opt-in and sandboxed; no automatic email sending. Keep daily source, notebook, README, tests and versioned results; extract reusable modules only after regression checks. Day 06 tools failure is a separate open issue, not a blocker for implementing Day 07 with synthetic data. Commercial pilot is outside the 12-day course.

## Documentation
- [Company profile](docs/COMPANY_PROFILE.md)
- [Product vision](docs/PRODUCT_VISION.md)
- [Business model](docs/BUSINESS_MODEL.md)
- [System architecture](docs/SYSTEM_ARCHITECTURE.md)
- [Development roadmap](docs/DEVELOPMENT_ROADMAP.md)
- [Security and safety](docs/SECURITY_POLICY.md)
- [MVP acceptance tests](docs/MVP_TEST_PLAN.md)

## Planned repository layout
```text
Day-01/task.py, README.md, Medivora_AI_Day_01.ipynb, EXPERIMENT_RESULTS.md, test_results.csv
Day-02/task.py, README.md, Medivora_AI_Day_02.ipynb
Day-03/task.py, README.md, tests.csv, Medivora_AI_Day_03.ipynb
Day-04/task.py, README.md, tests.csv, structured_output_tests.csv, business_facts.txt, Medivora_AI_Day_04.ipynb
docs/
src/
tests/
requirements.txt
.env.example
.gitignore
```
Day 01 source, notebook and dependencies are available. See [actual experiment results](Day-01/EXPERIMENT_RESULTS.md) and [CSV](Day-01/test_results.csv). Day 02 execution reported complete; outputs pending verification. Day 03 implementation is ready for live evaluation.

## Setup (for future implementations)
Use Python in a virtual environment or Google Colab. Install Day 01 dependencies using `pip install -r requirements.txt`. See [Day 01 instructions](Day-01/README.md). Store API keys in environment variables or Colab Secrets. Never commit credentials, prescriptions or identifiable customer data.

## Principles
Use deterministic code for inventory, arithmetic and dates; use LLMs for language understanding and explanation. Show record IDs, freshness and missing-data warnings. Require authorized human approval for consequential changes. No diagnosis, prescribing, dosage advice or automatic medicine substitution. No claims of compliance or business impact without verification.

## Day 04 observed results and final revision
Original 8/17; revised 12/17; structured 5/5; no revised API errors. See Day-04/EXPERIMENT_RESULTS.md. V3 code committed; live retest and Google Sheets write evidence pending. New output filenames end in _v3.csv.

## Day 05 transition
Day 04 runtime and Sheets verification confirmed by user; exact V3 score not supplied. Day 05 memory and RAG implementation committed; live evaluation pending. See Day-05/README.md.

## Day 05 baseline sign-off and V2
Faculty target met: agent 83.33%, memory 100%, PDF 100%, combined agent and memory 86.21%, overall 87.88%. Baseline CSVs archived in Day-05/results/baseline/. V2 targeted fixes committed; live retest and Day 05 Sheets evidence pending. See Day-05/EXPERIMENT_RESULTS.md.

## Day 05 V3 and Day 06
V3 demo session ownership, self-reported names, thread metadata, duplicate output and PDF filename handling committed. Day 06 StateGraph workflow and educational ToolNode notebook committed. Historical results unchanged. Runtime verification pending; demo profiles are not authentication. See Day-06/README.md and OWNER_APPROVAL.md.


## Day 08 — An AI Workforce with a Supervisor

Implemented a coordinated multi-agent workforce for
Medivora AI using LangChain and LangGraph.

### Key Achievements

- Central Supervisor Agent with structured routing.
- Specialized Marketing, Sales and Operations agents.
- Shared state communication and conditional hand-offs.
- ChromaDB-based RAG with 20 unique business facts.
- Human-in-the-loop owner approval.
- Workflow interruption and resumption.
- Reorder validation and duplicate prevention.
- Supervisor loop-prevention safeguards.
- Automated testing and live workforce evaluation.
- Execution tracing and experimental documentation.

### Verified Automated Test Results

| Metric | Result |
|---|---:|
| Total automated tests | 28 |
| Passed | 28 |
| Failed | 0 |
| Pass rate | 100% |
| Execution time | 4.70 seconds |

Additional live evaluation results and experimental
evidence are documented inside the Day-08 directory.

### Documentation

- [Day 08 Implementation](Day-08/)
- [Project README](Day-08/README.md)
- [Agent Role Cards](Day-08/ROLE_CARDS.md)
- [Shared State Contract](Day-08/STATE_CONTRACT.md)
- [Workflow Architecture](Day-08/WORKFLOW.md)
- [Experiment Results](Day-08/EXPERIMENT_RESULTS.md)

### Next Milestone

Day 09 — Capstone integration with Telegram,
Google Sheets and Gmail.


## Final evaluation archive (2026-11-30)
Day 05 V3: agent 23/24, memory 5/5, PDF 4/4, total 32/33 (96.97%). Remaining failed case: Can it suggest a reorder list? Preserve rubric result. Day 06 main: 13/13 recorded passes; plain router 10/12 intent cases. Original tools practical: 3/3 automated passes, but citation grounding not verified; raw evidence absent. All five submitted CSV texts archived under Day-05/results/v3 and Day-06/results/original; original line endings may differ. Historical baselines untouched. Tools V2 uses custom arXiv Client, one tool round, extractive source output, raw evidence CSV, and offline assertions. Live V2 execution and dependency resolution pending; do not claim V2 score. Demo profiles are not authentication. Day 07 approval design remains prepared.
