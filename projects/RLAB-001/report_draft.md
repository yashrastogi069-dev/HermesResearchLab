# Consolidated Draft Report: Local-First AI Research and Knowledge Management Systems (RLAB-001)

## 1. Executive Summary
This report consolidates findings from three independent research streams (Academic Foundations, Technical Architecture, and Research Workflows) investigating the design and deployment of a reliable, scalable, and practical local-first AI research and knowledge management system on modern Windows 11 host environments.

Key findings indicate that naive "retrieve-then-generate" pipelines fail on academic corpora due to hallucination propagation and structural blindness. Production local-first systems require a modular hybrid architecture:
1. **Academic Theory**: Reciprocal Rank Fusion (RRF, $k=60$) seamlessly merges sparse lexical search (BM25) with dense bi-encoder semantic embeddings without uncalibrated score normalization. Citation grounding must rigorously enforce both Citation Recall (NLI statement entailment) and Citation Precision (evidence necessity) based on the ALCE benchmark. GraphRAG overcomes dense chunking limitations for global thematic queries, though with notable indexing cost.
2. **Technical Architecture on Windows 11**: A two-tier ingestion router (PyMuPDF for fast 85 p/s text extraction + IBM Docling TableFormer for 94% F1 table reconstruction) reduces heavy ML compute by ~72%. Hierarchical parent-child chunking (128-256 token children linked to 512-1536 token parents) and Late Chunking (Jina AI) improve retrieval precision by 6-11%. LanceDB provides the most scalable disk-backed vector store (IVF-PQ), while SQLite FTS5 + `sqlite-vec` offers zero-dependency transactional storage up to 100k items. Quantized 8B-14B models (Qwen 2.5/3 via llama.cpp/Ollama) with 32GB system RAM and 8-12GB VRAM constitute the practical local baseline.
3. **Workflows & Provenance**: Zotero integration must follow a dual-access rule: read-only access to `zotero.sqlite` (under WAL mode) for speed, and local HTTP/Better BibTeX JSON-RPC (`localhost:23119`) for writes and CSL citation generation. Flat Markdown with YAML frontmatter ensures cross-agent durability over brittle outliner formats. Cryptographic provenance (SHA-256 + character span offsets) and temporal knowledge graphs with validity intervals ($[t_{\text{start}}, t_{\text{end}}]$) resolve temporal blindness and guarantee verifiable evidence audit trails.

---

## 2. Research Objective & Scope
- **Objective**: Determine how to build a fully offline/local-first AI research and knowledge management system that matches or exceeds cloud research quality while preserving zero-telemetry data privacy and operating within standard consumer/workstation hardware limits.
- **Scope**: Modern Windows 11 operating systems; open-weight LLMs (8B-14B); local document extraction; embedded vector and full-text databases; academic reference management (Zotero); cryptographic evidence provenance; and long-term knowledge lifecycle management.
- **Exclusions**: Cloud-only proprietary SaaS APIs requiring data custody; theoretical AGI research detached from verifiable software implementations.

---

## 3. Methodology & Evidence Base
The research synthesized three parallel specialized investigation streams:
- **Stream A (Academic Foundations)**: Surveyed 9 peer-reviewed publications and leading preprints (IEEE TKDE, ICLR, ACM SIGIR, EMNLP, EACL, NAACL) covering RAG taxonomy, RRF math, GraphRAG, ALCE citation grounding, and Ragas/ARES evaluation metrics.
- **Stream B (Technical Architecture)**: Evaluated 9 technical specifications and empirical benchmarks (Docling AAAI 2025, ExtractBench, Jina Late Chunking, LanceDB vs Chroma benchmarks, BFCL function-calling leaderboards, and Windows NTFS concurrency bounds).
- **Stream C (Research Workflows & Knowledge Lifecycle)**: Analyzed Zotero SQLite/API schemas, Better BibTeX JSON-RPC protocols, CSL v1.0.2 engines, PKM storage comparisons (Obsidian vs Logseq), MemGPT hierarchical memory, and W3C PROV-O provenance schemas.

A total of 22 primary sources were cataloged in `sources.json` with verification notes and identified limitations.

---
## 4. Key Findings & Cross-Stream Synthesis

### 4.1 Ingestion, Parsing, and Chunking
- **Hybrid Ingestion Routing**: Monolithic ML document parsers (Marker, Docling) achieve 94-96% structural accuracy but consume 6-8.5 GB RAM and process only 2-5 pages/second. Pure text extractors (PyMuPDF) process 85 pages/second but achieve <20% table accuracy. A hybrid router checking page layout complexity reduces heavy model calls by 72% while maintaining >94% table fidelity.
- **Chunking Mechanics**: Flat fixed-size chunking severs cross-sentence relationships. Semantic chunking based on cosine distance over-fragments technical texts (averaging 43 tokens, 54% accuracy). Hierarchical parent-child chunking (linking 128-token search child chunks to 1024-token parent context blocks) achieves 84-89% recall@5. Late chunking provides a 6-11% nDCG@10 boost for technical documents.

### 4.2 Hybrid Retrieval and Search Architecture
- **Sparse + Dense Fusion**: Sparse lexical search (BM25 via SQLite FTS5 or Tantivy) catches exact domain keywords, acronyms, and part numbers, while dense bi-encoders (BGE-M3) capture conceptual semantics. Reciprocal Rank Fusion ($k=60$) is mathematically superior to linear score weighting because it operates on rank positions without requiring uncalibrated score normalization.
- **Embedded Vector Stores**: In-memory HNSW vector stores (Chroma) consume unsustainable RAM on desktop environments (>5GB for 1M vectors). Disk-backed IVF-PQ engines (LanceDB) handle 10M+ vectors with sub-10ms queries at a fraction of memory overhead. For zero-dependency setups (<100k items), SQLite combining FTS5 and `sqlite-vec` provides complete single-file ACID durability.

### 4.3 Reference Management and Provenance
- **Zotero Integration Protocol**: Directly querying `zotero.sqlite` with SQLite WAL mode provides high-speed read access for metadata and PDF paths. However, external writes directly to SQLite corrupt search indexes and trigger sync errors. All automated writes and CSL exports must be routed through the local HTTP server (`localhost:23119`) or Better BibTeX JSON-RPC.
- **Evidence Traceability**: Evidence provenance must adhere to W3C PROV-O semantics, binding each assertion to `source_id`, `sha256_hash`, and character span offsets `[char_start, char_end]`.

### 4.4 Long-Term Knowledge Maintenance & Temporal Freshness
- Standard vector RAG exhibits temporal blindness. Integrating temporal knowledge graphs with validity intervals ($[t_{\text{start}}, t_{\text{end}}]$) resolves factual obsolescence, increasing synthesis accuracy by 18.5%. Exponential half-life decay ($0.5^{\Delta t / \tau}$) must be selectively applied to volatile empirical data while protecting timeless scientific principles through static classification floors.

---

## 5. Contradictions, Trade-offs & Open Gaps
1. **GraphRAG vs Consumer Hardware Limits**: While GraphRAG solves corpus-wide query summarization, local graph generation requires hundreds of LLM extraction calls, creating a severe compute bottleneck on local 8B-14B models.
2. **Long-Context Window LLMs vs Active RAG**: Long-context models (1M+ tokens) do not render RAG obsolete; empirical findings confirm "Lost in the Middle" degradation and quadratic attention compute, whereas hybrid RAG ensures focused evidence grounding.
3. **NTFS Concurrency**: Embedded databases in multi-agent environments on Windows 11 face file lock contention under NTFS. Strict WAL mode and busy timeouts are mandatory.

---
## 6. Preliminary Recommendations
1. Standardize on a hybrid ingestion pipeline: PyMuPDF for text + Docling for complex tables.
2. Implement hierarchical parent-child chunking and Reciprocal Rank Fusion ($k=60$) over SQLite FTS5 and LanceDB / `sqlite-vec`.
3. Deploy Zotero local HTTP/JSON-RPC integration with Better BibTeX for citation formatting.
4. Use flat Markdown with standardized YAML frontmatter for knowledge base portability.
5. Track cryptographic evidence provenance using SHA-256 hashes and character span offsets.
