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
- status: failed (model not found for generateContent)
- retrieval: ok (index loaded and top-1 returned)
- generation: not executed due to model error
- warning: google.generativeai package is deprecated; consider switching to google.genai

## TODO
- add more documents to data/raw
- rebuild indexes for 256/512/1024 with 10-20% overlap
- compare top-k results across chunking configs
