"""Module 2 - ICD candidate diagnoses.

- candidates.py  Symptom-disease table lookup (Gurbet, T-11)
- icd.py         ICD-11 validation + ICD-10 mapping (Gurbet, T-12)
- ranker.py      LLM ranking with supporting/conflicting symptoms (Helin, T-13)
- red_flags.py   Hard-coded red-flag and emergency rules (Helin, T-14)

Input: list[schemas.Symptom]. Output: list[schemas.CandidateDiagnosis].
"""
