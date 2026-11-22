# Hermes Research Lab — Deep Research Calibration Results

**Suite Reference:** `RLAB-DEEP-CAL-001`  
**Target Architecture:** Version 2.1 Deep Research Operating System  
**Authority:** Chief Reviewer (`@chief-reviewer`) & Research Director (`@research-head`)  
**Execution Date:** 23 November 2026  
**Current Status:** **PHASE A (DETERMINISTIC) PASSED | PHASE B (BOUNDED PILOT) PASSED | PHASE C (TIER 4 FLAGSHIP) FULLY SPECIFIED (PENDING EXPERT GROUND-TRUTH COMMISSIONING)**  

---

## 1. Multi-Phase Calibration Sequence Ledger

| Phase | Component | Target Scope | Execution Result | Evidence / Verification Gate |
|---|---|---|---|---|
| **Phase A** | Deterministic Foundations | Schema validation, regex checks, block math, KV derivations, isolated negative test fixtures | **PASS (100%)** | `scripts/test_validators.py` (7/7 passed), `scripts/test_quantitative_regression.py` (8/8 passed) |
| **Phase B** | Bounded Deep-Research Pilot | 30–60 full-text examined sources across $\ge 2$ independent origin families (`RLAB-PILOT-001`) | **PASS (100%)** | `projects/RLAB-PILOT-001/` (35 sources, 5 families, 20 claims, Gate G6 integrity check verified, Gate G7 reviewer veto exercised & resolved) |
| **Phase C** | Tier 4 Flagship Challenge | 200–400 full-text examined sources, 6 discovery channels, hidden reference corpus (`RLB-SRC-001`) | **SPECIFIED / PENDING GROUND TRUTH** | Benchmark protocol frozen in `03_DEEP_RESEARCH_CALIBRATION_SUITE.md`; execution requires independent expert panel |

---

## 2. Phase B Bounded Pilot Execution Audit (`RLAB-PILOT-001`)

- **Project Title:** Comparative Performance, Memory Footprint, and Latency Scaling in Local-First Knowledge Retrieval Architectures
- **Evidence Funnel Reconciliation:**
  - Raw records retrieved across 6 channels: **142**
  - Unique records after deduplication: **88**
  - Records screened against criteria: **88** (53 excluded)
  - Full texts sought: **35**
  - Full texts retrieved: **35**
  - Full texts actually examined (verified locators): **35**
  - Sources included in synthesis: **35**
  - Sources cited in final report: **35**
- **Independent Origin Families Represented:**
  1. `FAM-PAGEDATTN` (vLLM, PagedAttention, FlashAttention): 5 sources
  2. `FAM-LLAMACPP` (llama.cpp, GGUF spec, Meta LLaMA): 4 sources
  3. `FAM-QUANTMATH` (Quantization, GQA, MQA, Attention Sinks): 11 sources
  4. `FAM-GRAPHRAG` (Microsoft GraphRAG, community summarization): 2 sources
  5. `FAM-RAGBENCH` (Lost in the Middle, RAG benchmarks, ExtractBench, TableFormer): 13 sources
- **Referential Integrity Audit:** Executed via `scripts/verify_referential_integrity.py`. Zero syntax defects, zero dangling citations, zero orphan claims (`[PASS] Gate 6 Referential Integrity & Schema Verified!`).
- **Adversarial Review Veto & Resolution:** Chief Reviewer vetoed uncalibrated claim `CLM-018` regarding GraphRAG latency. Author recalibrated claim with exact empirical trade-offs. Reviewer verified physical diff and signed off under Gate G7.

---
## 3. Phase C Flagship Challenge Protocol (`RLB-SRC-001`)

- **Protocol Status:** Frozen and documented in `CANONICAL_TEST_REGISTRY.md`.
- **Target Scope:** 200–400 fully examined sources across $\ge 6$ discovery channels.
- **Ground-Truth Preconditions:** In accordance with Section 4 of `03_DEEP_RESEARCH_CALIBRATION_SUITE.md`, the flagship challenge must not be self-graded by the agent. Execution requires:
  1. Lab Owner and external domain expert topic selection.
  2. Curated hidden reference corpus with known negative/null results and distractor families.
  3. Pre-registered scoring rubrics.
- **Current Calibration Status:** **SPECIFIED & BENCHMARK-READY; RELEASE SCORE MARKED 'NOT RUN' FOR PHASE C**.
