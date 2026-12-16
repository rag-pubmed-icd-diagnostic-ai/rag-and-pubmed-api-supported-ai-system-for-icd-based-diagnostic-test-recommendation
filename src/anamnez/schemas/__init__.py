"""Data contracts shared between modules.

DRAFT - to be reviewed and agreed by Helin and Gurbet in Sprint 1.
Any change after that needs both people on the PR (see CONTRIBUTING.md).
"""

from __future__ import annotations

from enum import StrEnum

from pydantic import BaseModel, Field


class Symptom(BaseModel):
    """Module 1 output: one symptom found in the anamnesis."""

    raw: str = Field(description="Patient's own words, e.g. 'böbreğime yumruk atılıyor gibi'")
    term: str | None = Field(default=None, description="Standard English term, e.g. 'flank pain'")
    cui: str | None = Field(default=None, description="UMLS CUI; None if it could not be linked")
    negated: bool = False
    confidence: float = Field(default=0.0, ge=0.0, le=1.0)
    uncertain: bool = Field(default=False, description="True if below the linking threshold")
    location: str | None = None
    duration: str | None = None
    severity: str | None = None


class CandidateDiagnosis(BaseModel):
    """Module 2 output: one ranked ICD candidate."""

    icd11: str
    icd10: str | None = None
    name: str
    rank: int = Field(ge=1)
    supporting: list[str] = Field(default_factory=list, description="CUIs that support it")
    conflicting: list[str] = Field(default_factory=list, description="CUIs that argue against it")
    red_flag: bool = False
    rationale: str = ""


class RetrievedChunk(BaseModel):
    """Module 3a output: one evidence passage from PubMed."""

    pmid: str
    title: str
    year: int | None = None
    journal: str | None = None
    pub_type: list[str] = Field(default_factory=list)
    section: str | None = Field(default=None, description="e.g. RESULTS, CONCLUSIONS")
    text: str
    icd_codes: list[str] = Field(default_factory=list)
    score: float = 0.0


class EvidenceLevel(StrEnum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class Evidence(BaseModel):
    pmid: str
    quote: str = Field(description="Must appear verbatim in the source chunk")
    verified: bool = False
    level: EvidenceLevel | None = None


class MedicalTestType(StrEnum):
    LAB = "lab"
    IMAGING = "imaging"


class TestRecommendation(BaseModel):
    """Module 3b output: one recommended test with its evidence."""

    __test__ = False  # keep pytest from collecting this class

    test_name: str
    test_type: MedicalTestType
    for_icd11: str
    priority: str = Field(description="first_line | second_line")
    rationale: str
    evidence: list[Evidence] = Field(default_factory=list)


__all__ = [
    "CandidateDiagnosis",
    "Evidence",
    "EvidenceLevel",
    "RetrievedChunk",
    "Symptom",
    "TestRecommendation",
    "MedicalTestType",
]
