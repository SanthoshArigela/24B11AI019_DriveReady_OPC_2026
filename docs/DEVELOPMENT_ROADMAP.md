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

Faculty-confirmed Day 04: tool calling, structured outputs and Google Sheets. Day 05 preparation: 20 business facts for RAG. Later topics remain unconfirmed.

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

## Final evaluation archive (2026-11-30)
Day 05 V3: agent 23/24, memory 5/5, PDF 4/4, total 32/33 (96.97%). Remaining failed case: Can it suggest a reorder list? Preserve rubric result. Day 06 main: 13/13 recorded passes; plain router 10/12 intent cases. Original tools practical: 3/3 automated passes, but citation grounding not verified; raw evidence absent. All five submitted CSV texts archived under Day-05/results/v3 and Day-06/results/original; original line endings may differ. Historical baselines untouched. Tools V2 uses custom arXiv Client, one tool round, extractive source output, raw evidence CSV, and offline assertions. Live V2 execution and dependency resolution pending; do not claim V2 score. Demo profiles are not authentication. Day 07 approval design remains prepared.
