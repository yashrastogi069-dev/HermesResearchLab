# Research Protocol & Execution Plan: RLAB-PILOT-001

**Project ID:** `RLAB-PILOT-001`  
**Target Workspace:** `C:/Users/win 10/HermesResearchLab/projects/RLAB-PILOT-001`  
**Gate Status:** **Gate G1 & G2 Passed (Protocol Frozen & Team Staffed)**  
**Owner:** Research Director (`@research-head`)  
**Date:** 23 November 2026  

---

## 1. Methodological Protocol & Channel Strategy

In accordance with `SYSTEM/RESEARCH_METHODOLOGY.md` and `SYSTEM/RESEARCH_DEPTH_AND_BUDGET_POLICY.md`, this investigation employs **Empirical Technical Evaluation**, **Analytical Complexity Modeling**, and **Secondary Synthesis** across five distinct discovery channels:

1. **Scholarly Discovery:** arXiv, Semantic Scholar, IEEE/ACM digital libraries.
2. **Official Technical Documentation & Source Code:** llama.cpp GGUF specification, vLLM GitHub documentation, Microsoft GraphRAG repository.
3. **Benchmark Datasets & Evaluations:** ExtractBench, TableFormer (IBM), Lost in the Middle (Liu et al.).
4. **Preprint & Conference Proceedings:** SOSP, EMNLP, NeurIPS, ICLR.
5. **Engineering Repositories & Specifications:** PyTorch, FlashAttention (Dao et al.), GQA (Ainslie et al.).

---

## 2. Inclusion & Exclusion Criteria

- **Inclusion Criteria:**
  - Primary papers introducing quantisation techniques (GPTQ, AWQ, QLoRA, GGUF Q4_0/Q8_0).
  - Primary systems papers on KV-cache management (PagedAttention, FlashAttention-2, vLLM).
  - GraphRAG vs. vector RAG comparative evaluations with declared token and latency metrics.
  - Explicit architectural parameters provided (layer count, hidden dim, KV heads, context window).
- **Exclusion Criteria:**
  - Marketing whitepapers lacking reproducible experimental setups.
  - Secondary blog posts recycling primary vendor benchmarks without independent measurements.
  - Abstract-only indexing entries where full text cannot be verified.

---

## 3. Team Assignment Matrix & Single-Writer Isolation

| Permanent Profile | Assigned Responsibilities | Output Path |
|---|---|---|
| `@researcher` | Empirical literature analysis, multi-channel discovery, and RAG chunking comparisons | `projects/RLAB-PILOT-001/findings_researcher.md` |
| `@technical-quantitative-analyst` | Mathematical block storage derivations, KV cache analytical equations, GraphRAG token models | `projects/RLAB-PILOT-001/findings_technical_analyst.md` |
| `@research-librarian` | Source registry curation, `source_family_id` lineage tracking, and screening log audit | `projects/RLAB-PILOT-001/sources.json`, `screening_log.md` |
| `@chief-reviewer` | Independent adversarial audit, claim-support checking, calculation verification, and veto power | `projects/RLAB-PILOT-001/review.md` |
| `@research-head` | Intake framing, cross-stream synthesis, referential integrity verification, and final report | `projects/RLAB-PILOT-001/report.md`, `run_manifest.json` |

---
## 4. Stopping Rules & Saturation Thresholds

- **Target Funnel Scope:** $\ge 30$ full-text examined sources across $\ge 2$ independent origin families.
- **Saturation Trigger:** Two consecutive search waves yielding $<5\%$ new eligible independent-origin sources.
- **circualrity Guardrail:** If citation circularity exceeds 70%, branch out into adjacent database/systems literature.
