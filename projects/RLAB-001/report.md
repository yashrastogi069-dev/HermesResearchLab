# Final Research Report: Local-First AI Research and Knowledge Management Systems

**Project ID**: RLAB-001  
**Project Lead**: Research Director, Hermes Research Lab  
**Review Status**: Revised & Approved post-Critical Peer Review Audit  
**Date**: 2026-11-22  
**Canonical Workspace**: `C:/Users/win 10/HermesResearchLab/projects/RLAB-001`  

---

## 1. Executive Summary

This report presents the consolidated, audited, and revised findings of Project RLAB-001, investigating the design, architecture, and operationalization of a reliable, scalable, and practical local-first AI research and knowledge management system deployed on modern Windows 11 host environments. The investigation synthesizes three independent research streams: (A) Academic & Scientific Foundations, (B) Technical System Architecture, and (C) Research Workflows & Knowledge Maintenance.

Key findings demonstrate that naive "retrieve-then-generate" pipelines fail on academic corpora due to hallucination propagation, loss of structural table context, and inability to perform corpus-wide thematic synthesis. A robust local-first research workstation requires a modular, multi-tier hybrid architecture:

1. **Document Ingestion**: Monolithic vision-language parsers are too slow (2–5 p/s) and memory-heavy (6–8.5 GB RAM) for bulk processing, while pure text parsers (PyMuPDF) fail on tables (<20% accuracy). A two-tier layout-aware router deploying PyMuPDF for text-dense pages (~85 p/s) and routing complex visual/table structures to IBM Docling's TableFormer (94% F1 table accuracy) achieves ~35 p/s aggregate throughput while reducing heavy compute overhead by 72%.
2. **Chunking & Representation**: Hierarchical parent-child chunking (linking 128–256 token retrieval chunks to 512–1536 token parent blocks) achieves 84–89% recall@5, resolving the fundamental tension between small chunks for retrieval precision and large chunks for generation coherence. Late Chunking (Jina AI) provides a 6–11% nDCG@10 boost for technical literature with dense cross-references.
3. **Hybrid Search & Embedded Storage**: Combining sparse lexical search (BM25 via SQLite FTS5) with dense bi-encoder embeddings (BGE-M3) via Reciprocal Rank Fusion (RRF, $k=60$) outperforms linear score weighting without requiring uncalibrated score normalization. For storage, disk-backed IVF-PQ via LanceDB scales to 10M+ vectors with sub-10ms queries at a fraction of RAM overhead compared to in-memory HNSW (Chroma). For single-file zero-dependency deployments (<10k vectors), SQLite combining FTS5 and `sqlite-vec` provides transactional simplicity.
4. **Windows 11 Hardware Sizing Reality**: Rigorous VRAM accounting disproves the viability of running 14B models on 8GB VRAM. An **8GB VRAM GPU** constitutes an entry-level tier supporting **8B models** (Qwen 2.5 8B Q4_K_M, ~5.0 GB) only when embedding models (BGE-M3, 2.2 GB) are offloaded to CPU/ONNX. Hosting **14B models** (~9.0 GB) alongside local GPU embeddings and 16k context KV caches requires a **16GB dedicated VRAM** workstation baseline (RTX 4080 / 4090 / 4060 Ti 16GB). Prompt prefix caching (`--prompt-cache`) is mandatory to eliminate 15–40 second prefill delays in multi-turn agent loops.
5. **Reference Management & Windows Concurrency**: Programmatic interaction with Zotero must adhere to a dual-connection protocol: an automated read-only mirror/copy of `zotero.sqlite` prevents Windows NTFS mandatory file locking (`WinError 32`), while all programmatic writes and citation exports must route through the local HTTP API (`localhost:23119`) and Better BibTeX JSON-RPC in Zotero 7. Flat Markdown with standardized YAML frontmatter ensures multi-agent durability over brittle outliner formats.
6. **Provenance & Temporal Maintenance**: Evidence traceability is enforced via W3C PROV-O semantics binding assertions to `source_id`, `sha256_hash`, and character span offsets `[char_start, char_end]`. Temporal knowledge graphs with edge validity intervals ($[t_{\text{start}}, t_{\text{end}}]$) resolve temporal blindness. Metadata-driven document classification (`kind: foundational | dynamic | benchmark`) protects timeless scientific principles from exponential freshness decay.

---

## 2. Research Objective & Scope

### 2.1 Core Objective
Investigate how to engineer an offline-capable, local-first AI research and knowledge management system that matches cloud research rigor while guaranteeing zero-telemetry data privacy, operating strictly within Windows 11 hardware constraints, and maintaining verifiable citation grounding.

### 2.2 Boundaries & Constraints
- **Operating System**: Modern Windows 11 (NTFS filesystem, Windows Defender real-time scanning, MSYS/PowerShell environments).
- **Compute Envelope**: Consumer and workstation GPUs (8GB to 24GB VRAM) and 32GB–64GB DDR4/DDR5 system RAM.
- **Data Residency**: Strictly local execution; no mandatory third-party cloud LLM APIs, cloud vector hosts, or external telemetry.
- **Time Horizon**: Literature and software state-of-the-art spanning 2023–2026, incorporating Zotero 7, modern CSL engines, and modern open-weight LLMs (Qwen 2.5/3, Llama 3.1).

---

## 3. Methodology & Evidence Base

The investigation was executed across three independent, parallel workstreams and subjected to an adversarial independent critical peer review:
- **Stream A (Academic Foundations)**: Investigated RAG taxonomy, sparse/dense fusion, GraphRAG community detection, ALCE citation evaluation, and temporal knowledge decay across 9 academic publications.
- **Stream B (Technical Architecture)**: Evaluated document ingestion engines, chunking mechanics, embedded vector databases, function-calling leaderboards, and Windows kernel/NTFS concurrency across 10 benchmarks and technical specifications.
- **Stream C (Research Workflows & Knowledge Maintenance)**: Analyzed Zotero database/API schemas, CSL v1.0.2 processors, plain-text PKM systems, MemGPT hierarchical memory, and W3C PROV-O provenance standards across 8 technical sources.
- **Stage 6 Critical Review**: Audited all preliminary deliverables, identified 3 critical and 3 high-severity flaws (including VRAM math errors, untracked citations, and NTFS locking hazards), which have been systematically remediated in this final report.

A master register of **27 primary sources** has been cataloged in `sources.json`, categorizing peer-reviewed literature, unrefereed preprints, technical specifications, and commercial benchmark reports with explicit confidence caveats.

---

## 4. Key Findings & Detailed Analysis

### 4.1 Document Ingestion and Layout Reconstruction
Academic PDFs are unstructured vector display streams rather than semantic document trees. Extraction benchmarks reveal severe performance bifurcation:
- **High-Throughput Text (PyMuPDF / MuPDF)**: PyMuPDF4LLM processes ~85 pages/second on CPU with <50MB RAM footprint. As validated on Artifex Software's ExtractBench (370 documents parsed in 2h 24m vs 15h 46m for Docling), it is 6.6x faster for text-dense documents. However, on complex multi-column or merged-cell tables, it fails (<20% accuracy).
- **Structural Table Reconstruction (IBM Docling)**: Docling (AAAI 2025) couples RT-DETR layout analysis with TableFormer, an end-to-end transformer trained on table structural tokens. It reconstructs complex logical row/column spans at 94% F1 table accuracy. However, CPU inference takes 2–6 seconds per complex table (30–60 seconds for complex scientific PDFs), requiring 1.5–3 GB RAM.
- **Hybrid Ingestion Architecture**: A production local system must deploy a two-pass triage pipeline on Windows 11. Pass 1 uses PyMuPDF to extract text blocks and detect bounding boxes of potential table elements. If no complex tables are present, PyMuPDF4LLM emits markdown directly. If complex visual structures are flagged, pages are routed to Docling's `TableStructureOptions(mode=TableFormerMode.ACCURATE)`. This hybrid routing yields ~35 pages/second aggregate speed while maintaining >94% table fidelity.

### 4.2 Chunking Mechanics and Context Preservation
- **Recursive Splitting (Baseline)**: 512-token splits achieve 69% retrieval accuracy in comparative playbooks, serving as a robust general baseline.
- **Semantic Chunking (The Pitfall)**: Measuring cosine distance between sentence embeddings frequently over-fragments technical texts into ~43-token snippets, reducing retrieval accuracy to 54% due to severe context loss.
- **Hierarchical Parent-Child Chunking**: Production standard. Embedding small child chunks (128–256 tokens) maximizes vector similarity precision, while returning the linked parent block (512–1536 tokens) to the LLM provides complete narrative context. Reaches 84–89% recall@5.
- **Late Chunking (Jina AI)**: Passing full 8,192-token sections through a long-context transformer before mean-pooling over chunk boundaries ensures token representations retain bidirectional cross-document context, yielding a 6–11% nDCG@10 gain on technical cross-references.

### 4.3 Hybrid Retrieval and Embedded Storage on Windows 11
- **Sparse + Dense Fusion**: Sparse BM25 handles exact terminology, mathematical symbols, and citations, while dense embeddings capture conceptual equivalence. Reciprocal Rank Fusion ($RRF(d) = \sum \frac{1}{60 + r(d)}$) eliminates fragile score calibration across heterogeneous retrievers.
- **Embedded Vector Stores**: In-memory HNSW stores (Chroma) demand excessive RAM (>5GB for 1M vectors), causing desktop thrashing. LanceDB (Apache Arrow columnar format + disk-backed IVF-PQ) provides scalable local storage (handling 10M+ vectors with sub-10ms queries at ~800MB disk footprint). For lightweight setups (<10k vectors), SQLite combining FTS5 and `sqlite-vec` offers single-file simplicity, though `sqlite-vec` requires native Windows DLL execution.
- **Embeddings & Reranking**: BGE-M3 (568M params, 8192 context) provides dense, sparse, and multi-vector search within 2.2GB VRAM. Quantized cross-encoders (FlashRank on CPU, <100MB RAM, <15ms latency) provide high-precision second-stage reranking without GPU overhead.

### 4.4 Local LLM Runtimes, VRAM Accounting & Hardware Realities
Rigorous VRAM budgeting is defined by:
$$\text{VRAM}_{\text{total}} = \text{VRAM}_{\text{model weights}} + \text{VRAM}_{\text{KV cache}} + \text{VRAM}_{\text{embedding}} + \text{VRAM}_{\text{OS/Display}}$$

- **The 8GB VRAM Reality**: A Qwen 2.5 8B Q4_K_M model requires ~5.0 GB. Windows DWM reserves ~0.8–1.2 GB. An 8k context FP16 KV cache consumes ~1.5 GB. Total: ~7.5 GB. An 8GB GPU (RTX 4060) has zero headroom for GPU embeddings. BGE-M3 (2.2 GB) must be offloaded to CPU via ONNX Runtime / DirectML.
- **The 16GB VRAM Standard**: A 14B model (Qwen 2.5 14B Q4_K_M) requires ~9.0 GB. Co-hosting BGE-M3 (2.2 GB) + 16k context FlashAttention-2 KV cache (~2.0 GB) + OS display (1.0 GB) totals ~14.2 GB VRAM, fitting comfortably within a 16GB workstation GPU (RTX 4080 / 4060 Ti 16GB).
- **Prompt Prefill Latency**: Agent loops feeding 8k–16k token contexts experience 15–40 second prefill delays at 200–400 tok/s. Prompt caching (`--prompt-cache` in llama.cpp) is mandatory to freeze system prompts and conversation prefixes.

### 4.5 GraphRAG: Theory vs. Local Compute Feasibility
While Microsoft GraphRAG enables global thematic summarization via Leiden community clustering, its local indexing budget is prohibitive:
- Indexing a 50-paper corpus (~1,400 chunks) requires 1,600+ LLM extraction and summarization calls.
- On a local 14B model (~30 tok/s), this represents **~8.9 hours** of continuous 100% GPU saturation, alongside risks of JSON schema drift on open-weight models.
- **Verdict**: GraphRAG cannot serve as a standard real-time ingestion pipeline. It must be reframed as an asynchronous, optional offline batch process, or replaced with deterministic local NLP extractors (GLiNER / spaCy) writing to embedded graph databases (Kùzu / SQLite).

### 4.6 Reference Management, CSL Engines & Zotero 7 Integration
- **Zotero Local Architecture**: Zotero 7 (built on Firefox 115 ESR) exposes an unauthenticated local read API and an authenticated write API on `localhost:23119/api/`.
- **Windows NTFS Concurrency Protocol**: Querying the live `zotero.sqlite` file directly risks `WinError 32` file locks and UI freezing. The local agent stack must maintain an automated, read-only snapshot of `zotero.sqlite` (copied during initialization) with WAL mode enabled (`PRAGMA busy_timeout = 30000;`).
- **Better BibTeX (BBT) & CSL**: BBT provides deterministic citekeys (`[auth:lower][year][title:slug]`) and a local JSON-RPC endpoint (`localhost:23119/better-bibtex/json-rpc`). Citation Style Language (CSL v1.0.2) separates metadata from presentation, rendered locally via `citeproc-rs` (<5ms per batch) or `Pandoc --citeproc` for publishing.

### 4.7 Evidence Provenance, Knowledge Obsolescence & PKM Architecture
- **Provenance Pipeline**: Grounded in W3C PROV-O, every extracted snippet records `source_id`, `sha256_hash`, `retrieved_at`, and `char_span: [start, end]`. Reports cite specific claims traceable to these spans.
- **PKM Storage**: Flat Markdown with YAML frontmatter (Obsidian-compatible) ensures long-term multi-agent durability and POSIX tool portability, avoiding proprietary outliner Datalog lock-in (Logseq).
- **Obsolescence Lifecycle**: Exponential decay ($Score = S_{semantic} \times 0.5^{\Delta t / \tau}$) applies strictly to dynamic empirical data (benchmarks, software releases). Foundational literature is tagged with metadata (`kind: foundational`), exempting it from age degradation. Deprecated claims receive tombstone metadata (`status: superseded`) to preserve research lineage.

---

## 5. Architectural Comparison Matrices

### 5.1 Document Ingestion Engines
| Tool | Speed (pages/sec) | Table F1 Accuracy | Memory / Model Weights | Windows Compatibility | Recommended Role |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **PyMuPDF4LLM** | ~85 p/s | < 20% (basic only) | < 50 MB / None | Native C wheels, trivial install | Pass 1: Text-dense digital pages |
| **IBM Docling** | 2–5 p/s | ~94% F1 | 1.5–3 GB / ~2GB weights | PyTorch CPU/CUDA, Python 3.10+ | Pass 2: Complex tables & layouts |
| **Marker-pdf** | 1–3 p/s | ~90% F1 | Up to 8.5 GB RAM | PyTorch + Surya OCR | Fallback for complex OCR books |
| **pdfplumber** | 5–10 p/s | Variable (rule-based) | ~200 MB / None | Pure Python, slow on large files | Ad-hoc rule inspection only |

### 5.2 Embedded Vector Storage Engines on Windows 11
| Engine | Architecture | Index Type | Query Latency (1M) | Scaling Ceiling | Windows Operational Notes |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **LanceDB** | Apache Arrow, Disk-backed | IVF-PQ (mmap) | 2–4 ms | 10M+ vectors | Recommended production engine; low RAM, pre-compiled wheels |
| **ChromaDB** | SQLite + hnswlib | In-Memory HNSW | 1–2 ms | ~500k vectors | Memory-heavy; severe desktop RAM pressure >500k chunks |
| **SQLite-vec** | SQLite C-extension | Brute-force / Flat | ~45 ms | ~100k vectors | Lightweight zero-dependency; requires native C DLL loading |

### 5.3 Local Hardware Sizing Matrix on Windows 11
| Hardware Tier | GPU VRAM | System RAM | LLM Model & Quant | Embedding & Reranker | Operational Profile |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **Tier 1 (Entry)** | 8 GB | 16–32 GB | Qwen 2.5 8B (Q4_K_M, ~5GB) | BGE-M3 on CPU; FlashRank CPU | 8k context; sequential ingestion; 45–60 tok/s |
| **Tier 2 (Workstation)** | 16 GB | 32–64 GB | Qwen 2.5 14B (Q4_K_M, ~9GB) | BGE-M3 on GPU (2.2GB); FlashRank | 16k context; concurrent RAG; 30–40 tok/s |
| **Tier 3 (Heavy Lab)** | 24 GB | 64+ GB | Qwen 2.5 32B (Q4_K_M, ~20GB) | BGE-M3 GPU; BGE-Reranker-v2-m3 | 32k context; multi-agent parallel loops; 25–35 tok/s |

---

## 6. Evidence and Source Register

The project cataloged **27 primary sources** in `sources.json`, categorized across four credibility tiers:
1. **Peer-Reviewed Academic Literature (8 sources)**: IEEE TKDE (SRC-001), ICLR 2024 (SRC-002), ACM SIGIR 2009 (SRC-003), EMNLP 2023 (SRC-005), EACL 2024 (SRC-006), NAACL 2024 (SRC-007), EMNLP 2024 (SRC-008), AAAI 2025 (SRC-009).
2. **Unrefereed Academic Preprints (4 sources)**: Microsoft GraphRAG (SRC-004), Jina Late Chunking (SRC-011), BAAI BGE-M3 (SRC-013), Temporal RAG Freshness (SRC-023).
3. **Technical Specifications & Academic Benchmarks (5 sources)**: BFCL Leaderboard (SRC-015), Zotero Local API (SRC-016), Better BibTeX JSON-RPC (SRC-017), CSL v1.0.2 Schema (SRC-018), W3C PROV-O (SRC-022).
4. **Technical Documentation & Industry Benchmarks (10 sources)**: Intuz (SRC-010), Kanopy Labs (SRC-012), FlashRank (SRC-014), Carly's PKM (SRC-019), MemGPT (SRC-020), Zep Graphiti (SRC-021), Digital Applied (SRC-024), Artifex ExtractBench (SRC-025), Zotero MCP Servers (SRC-026), Logseq Mastery (SRC-027).

---

## 7. Contradictions, Limitations and Uncertainties

1. **Vendor Benchmark vs. Independent Reality**: Commercial claims (Zep Graphiti 18.5% gain, Intuz speed claims) were treated with caution during audit; their figures represent self-reported vendor evaluations rather than independent peer-reviewed trials.
2. **GraphRAG vs. Consumer Hardware**: While GraphRAG excels at global summarization, its ~8.9-hour indexing time for 50 papers on a local 14B model makes it impractical as an everyday interactive pipeline.
3. **Windows NTFS Mandatory File Locking**: Concurrent multi-worker access to SQLite databases on Windows triggers `WinError 32`. SQLite connections must enforce `PRAGMA busy_timeout = 30000;`, WAL mode, and operate against read-only database copies.
4. **Windows Defender Latency Overhead**: High-throughput file creation during chunking and vector index serialization triggers real-time I/O scanning by Windows Defender. Exclusion paths for the research workspace are required.
5. **Long-Context Window vs. Active RAG**: 1M+ context models suffer from "Lost in the Middle" attention decay and quadratic compute costs. Structured hybrid RAG remains factually and computationally superior for local workstations.

---

## 8. Conclusions

Building a fully offline, local-first AI research and knowledge management system on Windows 11 is entirely feasible using modern open-source software and open-weight models. However, achieving enterprise-grade research reliability without cloud APIs requires strict avoidance of naive linear RAG pipelines and unrealistic hardware sizing assumptions.

By combining a two-tier ingestion router (PyMuPDF + Docling), hierarchical parent-child chunking, Reciprocal Rank Fusion over SQLite FTS5 and LanceDB, local Zotero 7 API integration, and cryptographic PROV-O evidence tracking, a single researcher can operate an air-gapped, zero-telemetry research lab capable of deep synthesis and rigorous citation grounding.

---

## 9. Recommendations: Implementation Roadmap

### Phase 1: Core Storage & Document Ingestion
1. Install PyMuPDF4LLM and IBM Docling in Python 3.11 with CUDA acceleration.
2. Deploy the hybrid ingestion router: default digital text pages to PyMuPDF; route complex layouts and tables to Docling TableFormer.
3. Implement hierarchical parent-child chunking (128-token search chunks, 1024-token parent blocks).
4. Deploy LanceDB as the primary vector store (IVF-PQ) and SQLite FTS5 for BM25 lexical search, merged via RRF ($k=60$).

### Phase 2: Local Inference & Runtime Optimization
1. Deploy `llama.cpp` or Ollama running Qwen 2.5 8B (on 8GB VRAM) or Qwen 2.5 14B (on 16GB VRAM) quantized to Q4_K_M.
2. Enable prompt prefix caching (`--prompt-cache`) to eliminate repetitive prefill latency in multi-turn agent loops.
3. Run BGE-M3 for dense/sparse embeddings and FlashRank cross-encoders on CPU for sub-15ms reranking.

### Phase 3: Zotero & Evidence Provenance Pipeline
1. Configure Zotero 7 with Better BibTeX and enable the local HTTP connector on port 23119.
2. Establish an automated read-only mirror script for `%USERPROFILE%\Zotero\zotero.sqlite` with `PRAGMA busy_timeout = 30000;` and WAL mode.
3. Format notes in Obsidian-compatible Flat Markdown with YAML frontmatter.
4. Enforce W3C PROV-O citation grounding, binding synthesized claims to source IDs, SHA-256 hashes, and character span offsets.

---

## 10. Areas Requiring Further Investigation

1. **DirectML & Windows ONNX Runtime for Local Multimodal Models**: Measuring inference stability and memory usage of vision-language models (e.g., Qwen 2.5 VL) on AMD/Intel Windows hardware via DirectML.
2. **Deterministic Entity Extraction vs. GraphRAG**: Benchmarking lightweight local NLP entity extractors (GLiNER / spaCy) paired with embedded graph databases (Kùzu) as a low-compute alternative to full LLM GraphRAG.
3. **Automated Multi-Source Conflict Arbitration**: Developing formal mathematical frameworks for resolving factual contradictions between multiple simultaneous authoritative sources without human arbitration.
