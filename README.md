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

## Notes
- keep code simple and readable
- prefer prints and TODOs while iterating
