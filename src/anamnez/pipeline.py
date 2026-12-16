"""Fixed pipeline that runs the four modules in order.

Owner: shared (T-25).

Flow:
    anamnesis -> symptoms.extract -> symptoms.normalize
              -> diagnosis.generate_candidates -> diagnosis.rank
              -> retrieval.search -> recommend.rerank -> recommend.generate -> recommend.verify
              -> explain.build_trace

The LLM is only called inside specific steps; the order is decided here, in code.
"""
