"""Module 3b - Cited generation (the "G" in RAG).

- reranker.py   MedCPT cross-encoder reranking, top 50 -> top 5-8 (Gurbet, T-19)
- generator.py  LLM writes test recommendations only from retrieved chunks (Gurbet, T-17)
- verifier.py   Every quote must appear verbatim in its source; otherwise drop it (Gurbet, T-17)

Input: list[schemas.CandidateDiagnosis] + list[schemas.RetrievedChunk].
Output: list[schemas.TestRecommendation].
"""
