from anamnez.schemas import (
    CandidateDiagnosis,
    Evidence,
    MedicalTestType,
    RetrievedChunk,
    Symptom,
    TestRecommendation,
)


def test_symptom_defaults():
    s = Symptom(raw="ateşim yok", term="fever", cui="C0015967", negated=True)
    assert s.negated is True
    assert s.uncertain is False


def test_pipeline_contracts_fit_together():
    chunk = RetrievedChunk(pmid="123", title="Imaging in suspected renal colic", text="...")
    dx = CandidateDiagnosis(icd11="GB70", name="Kidney stone", rank=1)
    rec = TestRecommendation(
        test_name="Non-contrast CT",
        test_type=MedicalTestType.IMAGING,
        for_icd11=dx.icd11,
        priority="first_line",
        rationale="...",
        evidence=[Evidence(pmid=chunk.pmid, quote="...")],
    )
    assert rec.evidence[0].pmid == chunk.pmid
