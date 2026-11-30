# Day 05 — Memory and RAG

Faculty tutorial: ChromaDB, one fact per chunk, search_faq, InMemorySaver, separate thread IDs, fresh-thread evaluation, 80% target, Day 06 workflow. RAG Working explains indexing and query flows. Separate PDF notebook follows RAG-2.ipynb: PyMuPDF, OCR fallback, 500/100 chunking, normalized MiniLM embeddings, FAISS inner product, Groq. Upload the original faculty PDF locally; it is not redistributed here.

[Main Colab](https://colab.research.google.com/github/SanthoshArigela/24B11AI019_DriveReady_OPC_2026/blob/main/Day-05/Medivora_AI_Day_05.ipynb) | [PDF Colab](https://colab.research.google.com/github/SanthoshArigela/24B11AI019_DriveReady_OPC_2026/blob/main/Day-05/PDF_RAG_Demo.ipynb)

Run main notebook sequentially. It embeds the Day 04 snapshot and fixtures. 20 facts, 24 independent agent cases and 5 memory turns. Sign-off counts errors as failures. PDF evaluation separate. Actual results pending. Download CSVs and inspect traces. Keyword rubric is approximate; retrieval distance threshold 0.65 is provisional and not calibrated. Prompt grounding reduces but does not eliminate hallucinations. Memory is process-local, not authenticated isolation. Day 04 trusted approval path remains separate from chat. Day 05 uses model-selected tools, not Day 04 deterministic routing, so combined lookup is a regression test. No live inventory or purchases.

Day 04 runtime verified by user; exact V3 score not supplied.

## Day 05 baseline sign-off and V2
Faculty target met: agent 83.33%, memory 100%, PDF 100%, combined agent and memory 86.21%, overall 87.88%. Baseline CSVs archived in Day-05/results/baseline/. V2 targeted fixes committed; live retest and Day 05 Sheets evidence pending. See Day-05/EXPERIMENT_RESULTS.md.

## Day 05 V3 and Day 06
V3 demo session ownership, self-reported names, thread metadata, duplicate output and PDF filename handling committed. Day 06 StateGraph workflow and educational ToolNode notebook committed. Historical results unchanged. Runtime verification pending; demo profiles are not authentication. See Day-06/README.md and OWNER_APPROVAL.md.

## Final evaluation archive (2026-11-30)
Day 05 V3: agent 23/24, memory 5/5, PDF 4/4, total 32/33 (96.97%). Remaining failed case: Can it suggest a reorder list? Preserve rubric result. Day 06 main: 13/13 recorded passes; plain router 10/12 intent cases. Original tools practical: 3/3 automated passes, but citation grounding not verified; raw evidence absent. All five submitted CSV texts archived under Day-05/results/v3 and Day-06/results/original; original line endings may differ. Historical baselines untouched. Tools V2 uses custom arXiv Client, one tool round, extractive source output, raw evidence CSV, and offline assertions. Live V2 execution and dependency resolution pending; do not claim V2 score. Demo profiles are not authentication. Day 07 approval design remains prepared.
