"""Anamnez: anamnesis -> symptoms -> ICD candidates -> evidence-based test recommendations.

Package layout (see docs/adr/0001 and 0002):

- symptoms/   Module 1 - symptom extraction and normalization
- diagnosis/  Module 2 - ICD candidate diagnoses
- retrieval/  Module 3 - evidence retrieval (PubMed, MedCPT, vector store)
- recommend/  Module 3 - cited generation and quote verification
- explain/    Module 4 - explainability (evidence level, trace)
- adapters/   Ports to external services (LLM, UMLS, ICD, PubMed, vector store, DB)
- schemas/    Pydantic contracts shared between modules
- api/        FastAPI endpoints
- pipeline.py Orchestrates the modules in a fixed order
"""

__version__ = "0.0.1"
