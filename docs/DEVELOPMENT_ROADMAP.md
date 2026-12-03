# Development roadmap

Day 01 original learning prototype executed and documented on 26 November 2026. Revised prompt v2 is implemented but not yet live-tested. Other phases remain planned. Confirm daily assignments against mentor instructions.

| Phase | Deliverable | Exit criteria |
|---|---|---|
| 0 | Day 1 chatbot, Day 2 prompts/Python, Day 3 agent | Source files and actual test outcomes recorded; no invented stock |
| 1 | Customer discovery and sample schema | 5–10 interviews, workflow selected, data permission defined |
| 2 | CSV inventory tools | Validate quantities, product identity, batch expiry, timestamps; test edge cases |
| 3 | Grounded assistant | Tool-based answers with IDs, freshness, missing-data fallback |
| 4 | Pilot backend and dashboard | Authentication, store isolation, audit, backup and approved writes |
| 5 | Controlled pharmacy pilot | Authorized records, pharmacist review, measured baseline and outcomes |
| 6 | Invoice OCR and forecasting | Human verification, forecast backtest versus naive baseline |
| 7 | Commercial readiness | Pricing validation, support plan, security and legal review |

Faculty-confirmed Day 04: tool calling, structured outputs and Google Sheets. Day 05 preparation: 20 business facts for RAG. The official timetable now confirms Days 7–12; see the schedule below.

## Release gates
No real customer pilot without authorization, access controls, tested expiry/stock logic, secret management, manual fallback, audit and data retention policy. No autonomous medicine sales or purchasing.

## Phase 0 progress
- [x] Day 01 source and notebook
- [x] Original live API experiments (student screenshots)
- [x] [Results documented](../Day-01/EXPERIMENT_RESULTS.md) and [CSV](../Day-01/test_results.csv)
- [x] Revised grounding prompt in both source and notebook
- [ ] Live regression test of v2 (planned capabilities, nonexistent dashboard/sales team, stock and clinical boundaries)
- [x] Day 02 prompt engineering and Python source and notebook
- [ ] Day 02 live experiments and observations (student reports completion; evidence pending)
- [x] Day 03 LangChain assistant, no-tool agent preview and ten FAQ tests
- [ ] Day 03 live evaluation (four runs)
- [x] Day 04 preparation: two synthetic catalogue functions
- [x] Day 04 tools, Pydantic, approved draft logging, notebook and test fixtures
- [ ] Day 04 live Groq evaluation and Google Sheets write verification
- [x] Day 05 RAG preparation: 20 synthetic business facts
- [x] Day 04 debugging revision and original 8/17 screenshot baseline preserved
- [ ] Day 04 revised live evaluation and Google Sheets verification

## Day 04 observed results and final revision
Original 8/17; revised 12/17; structured 5/5; no revised API errors. See Day-04/EXPERIMENT_RESULTS.md. V3 code committed; live retest and Google Sheets write evidence pending. New output filenames end in _v3.csv.

## Day 05 transition
Day 04 runtime and Sheets verification confirmed by user; exact V3 score not supplied. Day 05 memory and RAG implementation committed; live evaluation pending. See Day-05/README.md.

## Day 05 baseline sign-off and V2
Faculty target met: agent 83.33%, memory 100%, PDF 100%, combined agent and memory 86.21%, overall 87.88%. Baseline CSVs archived in Day-05/results/baseline/. V2 targeted fixes committed; live retest and Day 05 Sheets evidence pending. See Day-05/EXPERIMENT_RESULTS.md.

## Day 05 V3 and Day 06
V3 demo session ownership, self-reported names, thread metadata, duplicate output and PDF filename handling committed. Day 06 StateGraph workflow and educational ToolNode notebook committed. Historical results unchanged. Runtime verification pending; demo profiles are not authentication. See Day-06/README.md and OWNER_APPROVAL.md.


### Day 08 — An AI Workforce with a Supervisor

Status: Completed (implementation and local testing)

- [x] Specialized Marketing Agent
- [x] Specialized Sales and Support Agent
- [x] Specialized Operations Agent
- [x] Central Supervisor Agent
- [x] Shared state contract
- [x] Structured routing
- [x] Human-in-the-loop approval
- [x] Workflow interruption and resumption
- [x] RAG integration
- [x] Duplicate transaction prevention
- [x] Supervisor loop prevention
- [x] Interactive application
- [x] Automated safety tests
- [x] Live workforce evaluation
- [x] Supervisor experiment
- [x] Technical documentation

Verified automated test result: 28/28 passed (100%).

Next milestone: Day 09 — Capstone integration
with Telegram, Google Sheets and Gmail.


## Final evaluation archive (2026-11-30)
Day 05 V3: agent 23/24, memory 5/5, PDF 4/4, total 32/33 (96.97%). Remaining failed case: Can it suggest a reorder list? Preserve rubric result. Day 06 main: 13/13 recorded passes; plain router 10/12 intent cases. Original tools practical: 3/3 automated passes, but citation grounding not verified; raw evidence absent. All five submitted CSV texts archived under Day-05/results/v3 and Day-06/results/original; original line endings may differ. Historical baselines untouched. Tools V2 uses custom arXiv Client, one tool round, extractive source output, raw evidence CSV, and offline assertions. Live V2 execution and dependency resolution pending; do not claim V2 score. Demo profiles are not authentication. Day 07 approval design remains prepared.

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
