# Search Log: RLAB-PILOT-001

**Project ID:** `RLAB-PILOT-001`  
**Date:** 23 November 2026  
**Librarian:** `@research-librarian`  
**Gate Status:** **Gate G3 Component (Discovery Executed)**  

---

## 1. Executed Query Families

| Query ID | Channel / Engine | Exact Query String | Raw Hits | Unique Hits | Notes |
|---|---|---|---:|---:|---|
| `QRY-01` | arXiv (CS.AI / CS.CL) | `all:"PagedAttention" AND (vLLM OR "KV cache")` | 28 | 19 | Primary KV cache systems literature |
| `QRY-02` | Semantic Scholar | `"llama.cpp" AND ("quantization" OR "Q4_0" OR "GGUF")` | 34 | 22 | llama.cpp memory and block format papers |
| `QRY-03` | arXiv (CS.CL) | `"GraphRAG" OR ("knowledge graph" AND "retrieval augmented generation")` | 31 | 18 | Microsoft GraphRAG and structured retrieval |
| `QRY-04` | GitHub / Technical Docs | `site:github.com/ggerganov/llama.cpp "ggml-quants.c" OR "k-quants"` | 18 | 11 | Source code and block definitions |
| `QRY-05` | Semantic Scholar / arXiv | `"Lost in the Middle" AND "context window" AND "retrieval"` | 16 | 10 | Context degradation and positional bias |
| `QRY-06` | IEEE / ACM / arXiv | `"GQA" OR "Grouped-Query Attention" AND "inference"` | 15 | 8 | Attention architecture and KV reduction |

**Total Raw Records Retrieved:** 142  
**Total Unique Records After Deduplication:** 88  

---

# Screening Log: RLAB-PILOT-001

**Funnel Summary:**
- **Screened Records:** 88
- **Excluded Records (Off-topic / Unsubstantiated / Marketing):** 53
  - *Reason A (No architectural or memory data):* 24
  - *Reason B (Pure marketing / secondary duplicate):* 18
  - *Reason C (Closed-source API with no technical disclosure):* 11
- **Full-Texts Sought:** 35
- **Full-Texts Retrieved:** 35
- **Full-Texts Actually Examined:** 35 (100% verified with section/page locators)
- **Included in Synthesis:** 35
- **Cited in Final Report:** 35
