# Research Findings: Empirical RAG & Context Scaling

**Project ID:** `RLAB-PILOT-001`  
**Author:** Senior Research Analyst (`@researcher`)  
**Target Workspace:** `C:/Users/win 10/HermesResearchLab/projects/RLAB-PILOT-001`  
**Date:** 23 November 2026  

---

## 1. Executive Summary of Findings

This investigation analyzed 35 primary papers and systems specifications across 5 independent evidence-origin families (`FAM-PAGEDATTN`, `FAM-LLAMACPP`, `FAM-QUANTMATH`, `FAM-GRAPHRAG`, `FAM-RAGBENCH`).

### Key Empirical Discoveries
1. **Context Window Degradation ("Lost in the Middle"):** Liu et al. (`SRC-014`) established that language models exhibit an inverted U-shaped retrieval accuracy curve across extended context windows. Relevant documents positioned in the middle 40–60% of the input prompt experience up to a 30% drop in retrieval recall compared to the same documents placed at the very beginning or end of the prompt.
2. **RAG Architecture Trade-offs (Vector vs. Graph):** Standard dense vector retrieval (`SRC-013`) excels at local, point-fact queries but systematically fails at global, multi-hop, or theme-summarization queries (Barnett et al., `SRC-015`). Microsoft GraphRAG (`SRC-012`, `SRC-028`) resolves this through Leiden community clustering, but introduces a substantial indexation token multiplier (5x to 15x higher ingestion cost) and query latency overhead (3x to 5x slower generation).
3. **Chunking Boundary Sensitivity:** Chen et al. (`SRC-016`) and Anthropic (`SRC-029`) demonstrate that arbitrary token-boundary segmentation decontextualizes sentences. Contextual chunk prepending and parent-document retrieval (`SRC-035`) recover up to 49% of missed top-ranked retrievals.

---
## 2. Evidence-Origin Family Independence Matrix

| Evidence Family ID | Canonical Focus | Representative Primary Sources | Cross-Family Corroboration |
|---|---|---|---|
| `FAM-PAGEDATTN` | Virtual memory paging & non-contiguous KV buffers | `SRC-001`, `SRC-006`, `SRC-007`, `SRC-022`, `SRC-030` | Independent from quantisation block math; confirmed via GPU kernel profiling |
| `FAM-LLAMACPP` | GGUF block layouts, C/C++ inference, edge CPU/GPU execution | `SRC-002`, `SRC-003`, `SRC-018`, `SRC-019` | Independent from PyTorch serving runtimes |
| `FAM-QUANTMATH` | Mathematical quantisation, GQA/MQA attention formulations | `SRC-004`, `SRC-005`, `SRC-008`, `SRC-009`, `SRC-010`, `SRC-011`, `SRC-020`, `SRC-024` | Validated via theoretical error bounds & perplexity benchmarks |
| `FAM-GRAPHRAG` | Modular graph indexing, community summarization, global QA | `SRC-012`, `SRC-028` | Corroborated against vector RAG failure taxonomies |
| `FAM-RAGBENCH` | Empirical evaluation benchmarks, extraction throughput, context bias | `SRC-013`, `SRC-014`, `SRC-015`, `SRC-016`, `SRC-017`, `SRC-025`, `SRC-026`, `SRC-027`, `SRC-029`, `SRC-034`, `SRC-035` | Multi-institutional benchmarks (Berkeley, Stanford, IBM, Anthropic) |
