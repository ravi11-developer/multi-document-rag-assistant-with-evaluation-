# Multi-Document RAG Assistant

A practical, end-to-end RAG assistant with reranking and an observability dashboard.

## Goals
- Multi-document ingestion (pdf, txt)
- Chunking strategies with logging
- Embeddings + faiss vector search
- Reranking for better relevance
- Evaluation + failure analysis
- Streamlit dashboard for observability

## Architecture (high level)
- ingest -> clean -> chunk
- embed -> index (faiss)
- retrieve -> rerank -> generate
- log -> dashboard

## Project structure
- src/: core pipeline code
- data/raw/: raw documents
- data/processed/: cleaned text, chunks, indices
- logs/: run logs and metrics
- notebooks/: experiments
- scripts/: helper scripts

## Setup
- conda + pip install (see day 1 notes in progression.md)

## Run
- ingest: python scripts/ingest_docs.py --raw-dir data/raw --output data/processed/ingested.jsonl
- chunk: python scripts/chunk_docs.py --input data/processed/ingested.jsonl --output data/processed/chunks_512_10.jsonl --chunk-size 512 --overlap 0.1
- index: python scripts/build_index.py --model sentence-transformers/all-MiniLM-L6-v2
- answer: python scripts/answer_query.py --query "what is reranking in rag" --top-k 3
- dashboard: streamlit run app.py

## Environment
- GEMINI_API_KEY: required for generation and query rewrite
- GEMINI_MODEL: optional, defaults to gemini-flash-latest

## Notes
- keep code simple and readable
- prefer prints and TODOs while iterating
