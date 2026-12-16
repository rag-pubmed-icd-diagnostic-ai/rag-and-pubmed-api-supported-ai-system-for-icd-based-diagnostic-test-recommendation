"""Module 3a - Evidence retrieval (the "R" in RAG).

- queries.py   PubMed query templates per diagnosis (Helin, T-16)
- indexer.py   Chunking + MedCPT article embeddings -> vector store (Helin, T-16)
- search.py    Hybrid search: BM25 + MedCPT query encoder (Helin, T-18)
- live.py      Live PubMed fallback when the index has too little evidence (Helin, T-20)

Output: list[schemas.RetrievedChunk].
"""
