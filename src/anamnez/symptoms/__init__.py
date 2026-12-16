"""Module 1 - Symptom extraction and normalization.

- extractor.py   LLM-based structured extraction, negation (Gurbet, T-09)
- normalizer.py  SapBERT linking to the standard symptom list -> UMLS CUI (Helin, T-10)

Input: anamnesis text (Turkish). Output: list[schemas.Symptom].
"""
