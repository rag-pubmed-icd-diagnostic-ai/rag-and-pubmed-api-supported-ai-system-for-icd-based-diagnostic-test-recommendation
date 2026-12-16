"""Ports to external services (docs/adr/0002). Modules never call external services directly.

- llm.py          LLMClient: Gemini / Ollama behind one interface (Helin, T-08)
- umls.py         UMLSClient: UMLS REST API (Gurbet)
- icd.py          ICDClient: local WHO ICD-11 API (Gurbet, T-05 / T-12)
- pubmed.py       PubMedClient: E-utilities with rate limiting (Helin, T-15)
- vector_store.py VectorStore: ChromaDB -> Qdrant (Helin, T-16 / T-18)
- repository.py   Repository: SQLite -> PostgreSQL (Gurbet)
"""
