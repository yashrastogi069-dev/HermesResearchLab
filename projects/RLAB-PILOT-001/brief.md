# Research Brief: Local-First LLM Knowledge Retrieval Architectures

**Project ID:** `RLAB-PILOT-001`  
**Project Title:** Comparative Performance, Memory Footprint, and Latency Scaling in Local-First Knowledge Retrieval Architectures  
**Authority:** Research Lab Owner  
**Target Workspace:** `C:/Users/win 10/HermesResearchLab/projects/RLAB-PILOT-001`  
**Gate Status:** **Gate G0 Passed (Intake & Framing)**  
**Owner:** Research Director (`@research-head`)  
**Date:** 23 November 2026  

---

## 1. Research Question & Decision Context

### Core Research Question
What are the exact memory overheads, latency trade-offs, and retrieval fidelity boundaries of running local-first knowledge retrieval architectures (vector RAG vs. GraphRAG) on consumer-grade and workstation edge hardware, specifically accounting for quantization block formats (llama.cpp Q4_0/Q8_0), KV-cache allocation mechanisms (PagedAttention vs. contiguous GQA buffers), and document chunking strategies?

### Decision Context
The Lab Owner requires an evidence-based, mathematically grounded technical guide to configure local inference nodes without out-of-memory (OOM) crashes, under-budgeted context windows, or excessive token costs.

---

## 2. In-Scope & Out-of-Scope Boundaries

### In-Scope
- Block storage math vs runtime VRAM for llama.cpp Q4_0 and Q8_0.
- Analytical KV cache memory derivation for Llama-3-8B and Mistral-7B under GQA and MQA.
- GraphRAG indexation token costs, community summary overheads, and query latency vs. dense vector RAG.
- Context window degradation phenomena ("Lost in the Middle") and chunking boundaries.
- Examination of 30–60 full-text peer-reviewed and primary technical sources across $\ge 2$ independent origin families.

### Out-of-Scope
- Proprietary cloud-only closed-weight models (GPT-4, Claude 3.5 Sonnet) except as benchmark baselines.
- Specialized FPGA or ASIC accelerators (focus is strictly standard NVIDIA consumer/workstation GPUs and CPU/system RAM).
- Training from scratch or pre-training data engineering.

---
## 3. Initial Risk & Uncertainty Register

| Risk ID | Description | Severity | Mitigation Strategy |
|---|---|---|---|
| `RSK-01` | Vendor benchmarks reporting peak theoretical TFLOPS rather than sustained memory-bandwidth bounded token generation | High | Audit memory bandwidth ceilings and distinguish nominal block sizes from runtime allocations. |
| `RSK-02` | Conflation of document conversion throughput with extraction accuracy | High | Enforce separate reporting of pages/sec vs. extraction F1/TEDS. |
| `RSK-03` | Citation circularity among secondary developer blogs copying original llama.cpp/vLLM release notes | High | Group sources by `source_family_id` and require $\ge 2$ independent origin families for major conclusions. |
