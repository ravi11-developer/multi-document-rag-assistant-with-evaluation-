# Progression Log
## 2026-02-12 — Day 1: Setup + Architecture Draft
- created base folder structure (src, data/raw, data/processed, logs, notebooks, scripts)
- added initial README with scope and high-level flow
- added starter entrypoint in src/main.py
- created .gitignore and progression.md scaffold
- testing: not run yet (setup only)
- bugs fixed: none

## 2026-02-15 — Day 2: Document Ingestion System
- added pdf/txt ingestion pipeline with basic cleanup
- stored doc_id, page, and source_path metadata per record
- added jsonl writer for processed output
- added a small cli wrapper for ingestion
- testing: ran ingestion on sample txt file, output jsonl created
- bugs fixed: none

## 2026-02-18 — Day 3: Chunking Strategies
- implemented fixed-size and overlapping chunking (token-based)
- added chunk stats logging (min/max/avg + distribution buckets)
- added chunking cli script for running experiments
- testing: chunked sample data with 512 size and 10% overlap
- bugs fixed: none

## 2026-02-21 — Day 4: Embeddings + Vector Database
- added sentence-transformers embedding step
- built faiss index creation pipeline
- stored chunk metadata mapping for index ids
- testing: built faiss index and metadata for sample chunks
- bugs fixed: none

## 2026-02-24 — Day 5: Basic Retrieval System
- added faiss search and query embedding pipeline
- added cli script to query the index
- testing: ran query against sample index, single result returned
- bugs fixed: none

## 2026-02-27 — Day 6: LLM Response Generation
- added prompt builder for context-only answers with citations
- switched generation to gemini api
- testing: gemini generation successful with gemini-flash-latest
- bugs fixed: none

## 2026-03-07 — Day 7: Integration + Testing
- added end-to-end pipeline script (ingest -> chunk -> embed -> retrieve -> answer)
- validated pipeline flow on sample data
- testing: full pipeline run completed with gemini response
- bugs fixed: none

## 2026-03-10 — Day 8: Reranking System
- added cross-encoder reranker for top-n selection
- added rerank cli (retrieve top-k then rerank to top-n)
- testing: ran reranker on sample data; initial and reranked lists matched
- bugs fixed: none

## 2026-03-13 — Day 9: Query Improvement
- added gemini-based query rewriting
- added cli to rewrite queries
- testing: rewrite success ("Role and mechanism of reranking in Retrieval-Augmented Generation (RAG) systems.")
- bugs fixed: none

## 2026-03-16 — Day 10: Evaluation Framework
- added precision@k and mrr evaluation helpers
- added eval queries dataset and cli runner
- testing: ran eval on 2 queries (precision@5=0.2, mrr=1.0)
- bugs fixed: none

## 2026-03-19 — Day 11: Faithfulness Check
- added gemini-based faithfulness checker
- added cli to evaluate answer support against context
- testing: supported=true on sample answer (gemini json response)
- bugs fixed: none

## 2026-03-22 — Day 12: Logging System
- added jsonl logging for query, retrieved chunks, answer, and latency
- integrated logging into answer_query flow
- testing: answer_query run logged to logs/runs.jsonl
- bugs fixed: none

## 2026-03-25 — Day 13: Failure Analysis
- added failure classification and summary
- added cli to analyze logged runs
- testing: analyzed logs (ok=1, failures=0)
- bugs fixed: none

## 2026-03-28 — Day 15: Streamlit Dashboard Setup
- added streamlit app shell with query input and latest run view
- styled layout and answer panel
- testing: streamlit ui loads, latest run + answer visible
- bugs fixed: none

## 2026-03-31 — Day 16: Retrieval Visualization
- added retrieval details panel to show chunks and similarity scores
- connected panel to latest run logs
- testing: streamlit ui shows retrieval detail list
- bugs fixed: none

## 2026-04-03 — Day 17: Metrics Dashboard
- added evaluation and failure summary metrics panel
- connected to eval_results and failure_summary json
- testing: streamlit ui shows metrics panel
- bugs fixed: none

## 2026-04-06 — Day 18: Answer Traceability View
- added traceability json view for query, retrieval, and answer
- connected view to latest run logs
- testing: streamlit ui shows traceability json
- bugs fixed: none

## 2026-04-09 — Day 19: Failure Analysis Dashboard
- added failure cases section in the dashboard
- connected to log data for failed queries
- testing: streamlit ui shows failure cases section
- bugs fixed: none

## 2026-04-12 — Day 20: UI/UX Improvements
- added tabs for chat, analytics, and debug views
- reorganized dashboard layout for readability
- testing: streamlit ui loads with tabs
- bugs fixed: none

## 2026-04-15 — Day 21: Final Testing + Deployment Prep
- updated README with run instructions and env vars
- testing: final checklist completed (answer, eval, failure analysis, ui)
- bugs fixed: none
