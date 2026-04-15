# Retrieval Result Analysis

## Test run
- command: python scripts/query_index.py --query "what is reranking in rag" --top-k 5
- index size: 1 chunk
- model: sentence-transformers/all-MiniLM-L6-v2
- result: rank=1 distance=0.9274 doc_id=sample page=1 chunk_id=sample_1_0
- notes: hugging face warning about unauthenticated requests (safe to ignore)

## Output interpretation
- with a single chunk in the index, the system always returns that chunk as rank 1.
- distance 0.9274 is not meaningful for quality here because there is no competing chunk.
- this validates the retrieval path (embed -> faiss search -> metadata mapping), not relevance.

## Quick quality summary
- relevance: weak signal (single chunk)
- retrieval health: pass (index load and query embedding worked)
- mapping: pass (chunk_id and metadata aligned)

## Chunking comparison (256/512/1024 + overlap)
- current dataset is too small to compare chunking quality.
- for fair comparison, each index should contain multiple documents and multiple chunks per document.
- next step: ingest 5-10 small docs and rebuild indexes for each chunking config, then compare.

## Efficiency notes
- embedding is the slowest step on first run due to model download.
- faiss search latency is minimal at this scale.
- expect higher gains from chunking and reranking once the corpus is larger.

## LLM test (gemini)
- status: pass (gemini-flash-latest)
- retrieval: ok (index loaded and top-1 returned)
- generation: response returned with source citation
- warning: hf hub unauthenticated warning is safe for now

## End-to-end pipeline run
- query: "what is reranking in rag"
- ingest: 1 txt document, 1 record
- chunking: 1 chunk (avg length 25 tokens)
- embedding: index + metadata written
- retrieval: rank 1 result from sample doc
- answer: "reranking improves the relevance of retrieved chunks" with citation [sample:1]

## Reranker test
- query: "what is reranking in rag"
- initial top-1: sample_1_0 (distance 0.9274)
- reranked top-1: sample_1_0 (score 5.6987)
- note: only one chunk available, so no change in ordering

## Query rewrite test
- original: "what is reranking in rag"
- rewritten: "Role and mechanism of reranking in Retrieval-Augmented Generation (RAG) systems."
- note: rewrite is longer and more formal, likely better for retrieval

## Evaluation run
- queries: 2
- precision@5: 0.2
- mrr: 1.0
- note: single-chunk index makes precision@k low when k > 1

## Faithfulness check
- answer: "reranking improves the relevance of retrieved chunks"
- supported: true
- reason: context explicitly mentions reranking improves relevance

## Logging run
- query: "what is reranking in rag"
- answer: "reranking is used to improve relevance of retrieved chunks"
- log: logs/runs.jsonl written

## Failure analysis
- runs analyzed: 1
- ok: 1
- retrieval_failure: 0
- generation_failure: 0

## Streamlit UI
- page loads with header and query input
- latest run panel shows query + latency + retrieved count
- answer box renders latest response text

## Retrieval panel
- retrieval detail section shows chunk_id and distance
- verified visible in UI

## Metrics panel
- evaluation metrics visible (precision@k, mrr)
- failure summary visible (ok, retrieval_failure, generation_failure)

## Traceability view
- json trace shows query, retrieved chunks, answer, and latency
- verified visible in UI

## Failure panel
- failure cases section visible in UI
- no failed queries shown (current log has only ok runs)

## Tabbed UI
- chat, analytics, debug tabs visible
- chat tab renders latest run and answer

## Final checklist
- answer_query: response returned with citation
- evaluation: precision@5=0.2, mrr=1.0 (2 queries)
- failure analysis: ok=2, failures=0
- streamlit: app served on http://localhost:8501

## TODO
- add more documents to data/raw
- rebuild indexes for 256/512/1024 with 10-20% overlap
- compare top-k results across chunking configs
