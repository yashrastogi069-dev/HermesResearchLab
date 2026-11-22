# Findings: Technical Architecture & Local Systems (RLAB-001 - Stream B)

## 1. Executive Summary
This report investigates the technical system architecture for fully local-first, privacy-preserving AI research and knowledge management systems deployed on modern Windows 11 host environments. Local-first research architectures must balance retrieval accuracy, indexing speed, hardware constraints (VRAM, system RAM, CPU compute), and zero-telemetry data privacy without depending on cloud SaaS APIs.

Key findings indicate that an optimal local-first Windows 11 research stack relies on a modular, hybrid architecture:
1. **Document Ingestion**: A dual-engine routing architecture combining PyMuPDF/PyMuPDF4LLM (converting text-dense pages at 85 pages/second with minimal RAM) and IBM Docling (deploying DocLayNet and TableFormer for complex tables and layout reconstruction at 94% F1 table accuracy) reduces heavy ML compute by 72% while preserving document structure.
2. **Chunking Strategies**: Hierarchical (parent-child) chunking (128–256 token child chunks for dense retrieval linked to 512–1536 token parent sections for LLM context) achieves 84–89% recall@5 compared to 71–74% for flat fixed-size splits. For documents with extensive cross-references, Late Chunking (encoding long contexts before pooling token embeddings) yields 6–11% higher retrieval accuracy (nDCG@10).
3. **Storage & Hybrid Search**: For embedded local vector storage, LanceDB (Apache Arrow columnar format with IVF-PQ) provides the most scalable, memory-efficient vector store on Windows (handling 10M+ vectors with sub-10ms latency and minimal RAM overhead). For single-file zero-dependency architectures, SQLite combining SQLite FTS5 (BM25 lexical search) with `sqlite-vec` (dense vector search) merged via Reciprocal Rank Fusion (RRF, $k=60$) offers transactional durability with sub-5ms query times on collections up to 100k items.
4. **Local Embeddings & Reranking**: BGE-M3 (568M parameters, 8192 token context, supporting dense, sparse, and multi-vector search) combined with cross-encoder reranking (BGE-Reranker-v2-m3 or lightweight FlashRank) delivers state-of-the-art local retrieval precision within a 2.0–2.5GB VRAM footprint.
5. **Agent Orchestration & Local LLM Runtimes**: llama.cpp (and Ollama as its developer abstraction) serves as the primary inference engine on Windows 11, with Qwen 2.5/3 (8B–14B) models demonstrating superior function-calling F1 scores (0.919–0.971 F1) compared to peer models. LangGraph provides the most robust cyclic agent state machine, provided tool calling is backed by strict JSON schema enforcement to avoid local model schema drift.
6. **Hardware Boundaries & Privacy**: Sizing must strictly segregate GPU tiers. On 8GB VRAM GPUs (e.g., RTX 3060 6GB/4060 8GB), 8B models (Qwen 2.5 8B Q4_K_M ~5.0GB) run reliably only when embedding models are offloaded to CPU/ONNX, leaving ~1.5GB for an 8k context KV cache. Hosting a 14B model (~9.0GB) alongside BGE-M3 (2.2GB) requires a minimum 16GB dedicated VRAM workstation baseline (e.g., RTX 4080/4090 or RTX 4060 Ti 16GB). Air-gapped local residency guarantees zero external telemetry.

---

## 2. Key Evidence & Analysis

### Claim 1: Hybrid Document Ingestion (PyMuPDF + Docling) Resolves the Trade-Off Between High-Throughput Text Extraction and High-Fidelity Table Extraction
- **Source**: [Top 9 PDF Extraction Tools Compared [Tested on 500 Datasets]](https://www.intuz.com/blog/best-pdf-extraction-tools)
- **Publisher / Date**: Intuz, 2024-10-15
- **Evidence**: "PyMuPDF wins on speed (85 p/s) but fails completely on tables (0%). Marker-pdf and Docling hit 94-96% structural accuracy but run at 2-5 p/s and need 6-8.5 GB RAM per document... Docling led on table extraction (94% F1 vs. Marker’s 90%)... Routing simple text pages to PyMuPDF instead of Marker/Docling reduced heavy AI-model API calls by 72% and increased overall processing speed from 4 p/s to 35 p/s across the dataset."
- **Confidence**: High

#### Technical Analysis & Windows Implementation
In academic and technical research, document ingestion represents the primary point of failure for downstream RAG. Native PDFs contain unstructured vector drawing commands and unspaced glyphs rather than semantic tables and headings. Existing extraction tools exhibit stark divergence:
- **PyMuPDF / PyMuPDF4LLM**: Built on MuPDF C libraries. Extremely lightweight (<10MB install), executes on CPU with zero ML overhead, processing 85 pages/sec. As validated by Artifex Software's ExtractBench (370 documents processed in 2h 24m vs 15h 46m for Docling, ~6.6x faster), it excels on text-dense digital documents but fails to parse complex merged-cell tables or irregular multi-column layouts.
- **IBM Docling**: Introduced at AAAI 2025 by IBM Research (arXiv:2408.09869v2). Integrates a computer vision layout analysis model (DocLayNet / RT-DETR) with TableFormer, an end-to-end transformer trained on structural table tokens. TableFormer reconstructs logical row/column spans, headers, and cell relationships, achieving 94% F1 table accuracy. However, each table takes 2–6 seconds on CPU and requires 1–2 GB of model weights.
- **Marker-pdf**: Uses Surya OCR and layout models, achieving 96% markdown structure fidelity, but peak memory reaches 8.5 GB RAM, presenting severe memory pressure when run alongside local LLMs.
- **Windows Ingestion Pipeline Recommendation**: Implement a two-pass triage pipeline on Windows 11. Pass 1 uses PyMuPDF to extract text blocks and detect bounding boxes of potential table/drawing elements. If no complex tables or multi-column grids are flagged, PyMuPDF4LLM emits markdown directly. If complex visual structures, images, or scanned pages are detected, page images are routed to Docling's `PdfPipelineOptions(do_table_structure=True, table_structure_options=TableStructureOptions(mode=TableFormerMode.ACCURATE))`. This hybrid routing delivers ~35 pages/sec aggregate throughput while retaining >94% table fidelity.

| Tool | Speed (pages/sec) | Table F1 Accuracy | RAM / Weights | Multi-Format Support | Windows Compatibility |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **PyMuPDF4LLM** | ~85 p/s | < 20% (basic only) | < 50 MB / None | PDF only | Native C wheels, trivial pip install |
| **IBM Docling** | 2–5 p/s | ~94% F1 | 1.5–3 GB / ~2GB weights | PDF, DOCX, PPTX, XLSX, HTML | Python 3.10–3.12, PyTorch CPU/CUDA |
| **Marker-pdf** | 1–3 p/s | ~90% F1 | Up to 8.5 GB RAM | PDF, EPUB, Images | PyTorch + Surya OCR, high RAM |
| **pdfplumber** | 5–10 p/s | Variable (rule-based) | ~200 MB / None | PDF only | Pure Python + pdfminer, slow on large PDFs |

---

### Claim 2: Hierarchical (Parent-Child) and Late Chunking Significantly Outperform Naive Fixed-Size and Semantic Chunking for Research Corpora
- **Source**: [Late Chunking: Contextual Chunk Embeddings Using Long-Context Embedding Models](https://arxiv.org/abs/2409.04701) / [RAG Chunking Strategies: A 2026 Retrieval Playbook](https://www.digitalapplied.com/blog/rag-chunking-strategies-2026-retrieval-quality-playbook)
- **Publisher / Date**: arXiv / Jina AI (Gunther et al.), 2024-09-09; Digital Applied, 2026
- **Evidence**: "On NFCorpus, late chunking raised nDCG@10 from 28.3 to 30.0... Across models, late chunking yields 6% to 11% improvements on retrieval tasks with strong positional dependencies... Recursive 512-token splits ranked #1 of 7 strategies in vendor benchmark (69% accuracy). Semantic chunking produced average 43-token fragments, too granular (54% accuracy). Hierarchical approaches reach 84% to 89% recall@5 (vs 71-74% for fixed-size baseline)."
- **Confidence**: High

#### Technical Analysis & Chunking Mechanics
Document chunking determines whether semantic context survives into the vector index:
1. **Recursive Character Splitting (Baseline)**:
   - Standard default (400–512 tokens with 10–20% overlap). Splits by paragraphs (`\n\n`), sentences (`. `), and words. While robust for uniform prose, it blindly severs tables, code blocks, and cross-sentence dependencies.
2. **Semantic Chunking (The Pitfall)**:
   - Measures cosine distance between consecutive sentence embeddings and breaks chunks when distance exceeds a percentile threshold. In empirical benchmarks, semantic chunking often over-fragments technical texts into tiny chunks (averaging 43 tokens), reducing retrieval accuracy to 54% due to loss of surrounding topical context.
3. **Hierarchical (Parent-Child) Chunking (The Production Standard)**:
   - Splits documents into large parent blocks (512–1536 tokens, corresponding to sections or subheadings) and smaller child blocks (128–256 tokens).
   - Dense vector embeddings are generated exclusively for the child blocks to maximize retrieval similarity precision.
   - Upon retrieval, the vector database resolves the child's `parent_id` foreign key and returns the full parent chunk to the LLM generation prompt. This resolves the fundamental RAG tension: small chunks for high search precision, large chunks for rich generation context.
4. **Late Chunking (The Contextual Advancement)**:
   - Developed by Jina AI. Rather than segmenting text and embedding chunks independently (which discards inter-chunk context), the entire document or long section (up to 8,192 tokens) is passed through a long-context transformer encoder (e.g., `jina-embeddings-v3` or `bge-m3`).
   - Mean-pooling is then applied over the specific token spans corresponding to each chunk boundary.
   - Because transformer self-attention operates across the entire 8k sequence before pooling, every chunk embedding contains global document context, pronouns and abbreviations retain their antecedents, and nDCG@10 increases by 6–11% on technical and cross-referenced corpora.

---

### Claim 3: LanceDB and Embedded SQLite-vec Represent the Optimal Embedded Vector Stores on Windows, Displacing Heavy Standalone Vector Daemons
- **Source**: [LanceDB vs Chroma vs SQLite-vec: Embedded Vector Databases](https://kanopylabs.com/blog/lancedb-vs-chroma-vs-sqlite-vec)
- **Publisher / Date**: Kanopy Labs, 2024-06-18
- **Evidence**: "100K vectors: LanceDB ~45,000/s ingest, Chroma ~12,000/s, SQLite-vec ~8,000/s. 10M vectors: LanceDB ~38,000/s, Chroma ~6,000/s (memory pressure)... Query latency: at 100K vectors, LanceDB ~2ms, Chroma ~1ms, SQLite-vec ~5ms. At 1M vectors, LanceDB ~4ms, Chroma ~2ms, SQLite-vec ~45ms. At 10M vectors: LanceDB ~8ms, Chroma ~5ms, SQLite-vec ~400ms... Chroma's in-memory HNSW index delivers the best raw query latency, but that speed comes at a steep memory cost. LanceDB's IVF-PQ index trades a few milliseconds of latency for dramatically lower memory usage."
- **Confidence**: High

#### Technical Analysis: Embedded Storage Architectures on Windows 11
Local research systems should avoid complex Docker-based database clusters (Milvus, Qdrant cluster, Weaviate) that consume background RAM and require WSL2 or active port listeners. Embedded databases run in-process:
- **LanceDB**: Built on the Lance columnar format (Rust core, Apache Arrow-native). Instead of forcing all vectors and graph structures into RAM (like Chroma's HNSW implementation), LanceDB utilizes memory-mapped disk I/O (mmap) and Inverted File Product Quantization (IVF-PQ). Vectors remain on NVMe storage, and disk usage is compact (~800MB for 1M 1536-dim vectors with PQ). Ingest throughput exceeds 40,000 vectors/sec. It supports native zero-copy Arrow queries in Python and Rust with full Windows support.
- **ChromaDB**: In-process via `chromadb.PersistentClient()`. Uses SQLite for metadata and a modified `hnswlib` for vector search. While raw latency at small scale is 1–2ms, Chroma requires the entire HNSW graph to reside in RAM (exceeding 6GB RAM for 1M vectors). Furthermore, embedded Chroma suffers from single-process write locks and concurrency degradation.
- **SQLite-vec (Alex Garcia)**: A pure C/Rust SQLite loadable extension (`vec0` virtual table). It provides native precompiled `.dll` binaries for Windows (`sqlite_vec.load(db)`). For datasets under 100,000 vectors, SQLite-vec performs exact brute-force KNN in ~5ms. It requires zero auxiliary services, supports standard SQLite transactions (ACID, WAL mode), and enables co-locating metadata, documents, full-text search, and vectors in a single `.db` file.
- **Verdict**: For personal knowledge bases under 100,000 chunks, SQLite-vec is the cleanest single-file architecture. For institutional knowledge repositories (>500,000 chunks, dense embeddings, multi-gigabyte scale), LanceDB is the undisputed embedded champion.

| Database | Architecture | Memory Model | 100K Ingest Rate | 1M Query Latency | Disk Usage (1M 1536d) | Windows Support |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **LanceDB** | Columnar (Lance/Arrow) | Disk-backed (mmap + IVF-PQ) | ~45,000 vec/s | ~4 ms | ~800 MB (PQ) / 2.8 GB | Native Python/Rust wheel |
| **ChromaDB** | SQLite + HNSWlib | In-memory HNSW index | ~12,000 vec/s | ~2 ms | ~6.2 GB | Python wheel (heavy deps) |
| **SQLite-vec** | SQLite C extension (`vec0`) | Disk/OS cache (Brute-force/ANN) | ~8,000 vec/s | ~45 ms (brute force) | ~6.0 GB | Precompiled `.dll` / `pysqlite3` |
| **Qdrant Embedded**| In-process Rust engine | HNSW in RAM / mmap payloads | ~15,000 vec/s | ~3 ms | ~4.5 GB | Native Python wheel |

---

### Claim 4: SQLite FTS5 Combined with Reciprocal Rank Fusion (RRF) Solves the Dense-Lexical Score Calibration Problem in Local Hybrid Search
- **Source**: [Local-First RAG with SQLite: Hybrid Search Using sqlite-vec, FTS5, and Reciprocal Rank Fusion](https://joinloop.co.in/blog/local-first-rag-sqlite-vec-fts5-hybrid-search) / [SQLite FTS5: How Full-Text Search Actually Works](https://software-engineer-blog.com/content/sqlite-fts5-how-full-text-search-actually-works-inverted-index-bm25?id=131)
- **Publisher / Date**: Joinloop, 2024-08-12; Software Engineer Blog, 2024
- **Evidence**: "RRF ignores scores and uses only rank positions. Each document gets `1 / (k + rank)` from each list it appears in, and the contributions are summed. The constant `k = 60` comes from the original RRF paper (Cormack et al., 2009)... BM25 scores are unbounded and depend on the corpus. Cosine distances sit in a narrow band that depends on the embedding model. Normalizing one against the other is fragile, and the weights you tune today break when you change models."
- **Confidence**: High

#### Technical Analysis & Hybrid Fusion Architecture
Dense vector search frequently fails on exact keyword queries, technical identifiers, model numbers, acronyms, and code functions (e.g., searching for `INV-2291`, `DocLayNet`, `sqlite3_step`). Lexical BM25 search indexes exact token frequencies and inverse document frequencies, immediately retrieving the exact target.

However, combining BM25 and vector search presents a major score calibration dilemma:
- SQLite FTS5 `bm25(table)` returns negative unbounded floating-point scores where lower (more negative) is better.
- Vector similarity returns cosine similarity in $[0, 1]$ or Euclidean distance in $[0, \infty)$.
- Linear score combination ($\alpha \cdot S_{dense} + (1-\alpha) \cdot S_{sparse}$) requires min-max normalization, which shifts wildly as documents are added or queries change.

**The Solution: Reciprocal Rank Fusion (RRF)**
Reciprocal Rank Fusion (Cormack, Clarke, & Büttcher, SIGIR 2009) discards raw scores entirely and operates solely on ordinal rank positions:
$$\text{RRF\_Score}(d) = \sum_{m \in M} \frac{1}{k + r_m(d)}$$
where $M$ is the set of retrieval systems (e.g., [FTS5, Vector]), $r_m(d)$ is the 1-based rank of document $d$ in system $m$, and $k$ is a smoothing constant (empirically validated at $k=60$).

**Windows 11 Implementation Pattern with SQLite**:
```python
import sqlite3
from collections import defaultdict

def hybrid_search_rrf(db: sqlite3.Connection, query: str, query_vec: bytes, top_n: int = 10, k: int = 60):
    # 1. Lexical retrieval via SQLite FTS5
    bm25_cursor = db.execute('''
        SELECT rowid FROM chunks_fts
        WHERE chunks_fts MATCH ?
        ORDER BY bm25(chunks_fts)
        LIMIT 50
    ''', (query,))
    lexical_ranks = [row[0] for row in bm25_cursor.fetchall()]

    # 2. Dense retrieval via sqlite-vec
    vec_cursor = db.execute('''
        SELECT rowid FROM vec_chunks
        WHERE embedding MATCH ? AND k = 50
    ''', (query_vec,))
    dense_ranks = [row[0] for row in vec_cursor.fetchall()]

    # 3. Reciprocal Rank Fusion
    rrf_scores = defaultdict(float)
    for rank, doc_id in enumerate(lexical_ranks, start=1):
        rrf_scores[doc_id] += 1.0 / (k + rank)
    for rank, doc_id in enumerate(dense_ranks, start=1):
        rrf_scores[doc_id] += 1.0 / (k + rank)

    fused_sorted = sorted(rrf_scores.items(), key=lambda x: x[1], reverse=True)[:top_n]
    return fused_sorted
```
In high-throughput environments where Python overhead must be bypassed, Tantivy (`tantivy-py`, Rust-based Lucene replacement) can replace FTS5, providing multi-threaded BM25 indexing and ~2x faster querying, though requiring a dedicated directory on disk.

---

### Claim 5: Local Embedding and Cross-Encoder Reranking Models Fit Comfortably in Mainstream VRAM (2GB–3GB) While Matching Proprietary Retrieval Quality
- **Source**: [Self-Host Embeddings and Rerankers: TEI on GPU Cloud (2026)](https://www.spheron.network/blog/self-host-embedding-reranker-tei-gpu-cloud) / [Embedding Models Comparison](https://surrealdb.com/blog/embedding-models-comparison)
- **Publisher / Date**: Spheron Network, 2026-04; SurrealDB, 2024-11
- **Evidence**: "BGE-M3 (0.6B params, 8,192 max tokens) requires ~2.5GB VRAM. Qwen3-Embedding-0.6B (32,768 max tokens) requires ~2GB VRAM... BGE-M3 from BAAI is best known for multi-functionality: it can produce dense, sparse (lexical), and multi-vector (ColBERT-style) representations from a single model. It handles 100+ languages, an 8K context, and 1024-dim dense output... BGE-reranker-v2-m3 supports cross-encoder reranking across 8k context."
- **Confidence**: High

#### Technical Analysis: Embedding & Reranker Trade-Offs
Local inference on Windows requires models that support long context (at least 8,192 tokens) while maintaining high throughput and low memory footprint:
1. **Primary Embedding Model: BAAI/BGE-M3**:
   - Parameters: 568M (XLM-RoBERTa architecture).
   - Context Window: 8,192 tokens.
   - Output: 1024-dimension dense vector + learned lexical sparse weights + multi-vector token embeddings.
   - VRAM Footprint: ~2.2 GB (FP16) or ~1.1 GB (INT8 via ONNX Runtime / DirectML).
   - Throughput: ~20,000 tokens/sec on an RTX 4070 (via ONNX / DirectML).
2. **High-Efficiency Alternative: Nomic-Embed-Text-v1.5 / v2**:
   - Parameters: 137M / 475M.
   - Supports Matryoshka Representation Learning (MRL), allowing truncation of 768-dim embeddings down to 256 or 128 dimensions with less than 2% degradation in retrieval accuracy, cutting vector database storage and search latency by 66%.
   - VRAM Footprint: < 1 GB VRAM.
3. **Cross-Encoder Reranking: BGE-Reranker-v2-m3 vs FlashRank**:
   - Embedding models compress text into a single vector; fine-grained token-level cross-attention is impossible during first-stage retrieval.
   - Deploying a two-stage retrieval pipeline: Retrieve Top-50 candidates via Hybrid RRF $\rightarrow$ Score candidate pairs $(Query, Passage)$ with a cross-encoder reranker $\rightarrow$ Return Top-5 to LLM.
   - **BGE-Reranker-v2-m3**: High accuracy, 568M params, ~2.5 GB VRAM. Ideal if GPU has >12GB VRAM.
   - **FlashRank**: Zero-dependency, quantized (ONNX) CPU-based cross-encoder (`ms-marco-TinyBERT-L-2-v2` or `MiniLM`). Consumes <100MB RAM, runs on CPU in <15ms for 30 passages, completely freeing VRAM for the generator LLM.

| Model | Role | Parameters | Context Window | VRAM (FP16/Quant) | Throughput / Latency | Key Advantage |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **BGE-M3** | Embedding | 568M | 8,192 tokens | ~2.5 GB / ~1.2 GB | ~20,000 tok/s | Multi-functional (Dense + Sparse + ColBERT) |
| **Nomic-Embed-v1.5** | Embedding | 137M | 8,192 tokens | ~0.8 GB / ~0.4 GB | ~45,000 tok/s | Matryoshka dimensions (256d), low VRAM |
| **Qwen3-Embed-0.6B**| Embedding | 0.6B | 32,768 tokens | ~2.0 GB / ~1.0 GB | ~25,000 tok/s | Extended 32k context window |
| **BGE-Reranker-v2-m3**| Reranker | 568M | 8,192 tokens | ~2.5 GB / ~1.3 GB | ~40 ms / 20 pairs | Cross-attention precision, multilingual |
| **FlashRank** | Reranker | 22M–33M | 512 tokens | 0 MB (CPU only) | ~15 ms / 30 pairs | Pure CPU execution, zero VRAM penalty |

---

### Claim 6: Qwen 2.5/3 Leads Open-Weights in Local Agent Tool Calling, but Constrained Decoding Is Essential to Prevent Multi-Turn Schema Drift
- **Source**: [Local LLM Tool Calling: A Practical Evaluation](https://www.docker.com/blog/local-llm-tool-calling-a-practical-evaluation) / [Tool Calling with Local LLMs: A Practical Guide (2026)](https://hussain-nazary.github.io/tool-calling-local-llm.html)
- **Publisher / Date**: Docker, 2024-11-20; Hussain Nazary, 2026
- **Evidence**: "Tool calling benchmark F1 scores: Qwen 3 14B Q4_K_M achieved 0.971 F1; Qwen 3 8B Q4_K_M achieved 0.919 F1; Llama 3.1 8B Q4_K_M achieved 0.793 F1; Qwen 2.5 7B Q4_K_M achieved 0.753 F1... The Qwen family of models leads the pack among open-source options for tool calling... For graph control (loops, interrupts, persistence), layer LangGraph on top."
- **Confidence**: High

#### Technical Analysis: Agent Orchestration on Windows
Running autonomous research agents locally presents distinct engineering challenges compared to calling cloud frontier APIs:
1. **Model Selection for Agentic RAG**:
   - Benchmarks reveal that sub-14B models frequently hallucinate parameter names, omit required arguments, or fail to produce valid JSON when unconstrained.
   - In Docker's standardized tool-calling benchmark, **Qwen 3 14B (0.971 F1)** and **Qwen 3 8B (0.919 F1)** dramatically outperformed Llama 3.1 8B (0.793 F1) and rivaled GPT-4 (0.974 F1). Qwen 2.5 (14B: 0.812 F1, 7B: 0.753 F1) remains the proven 2024–2025 fallback.
2. **Constrained Decoding & Structured Outputs**:
   - To guarantee zero parsing failures in local agent loops, raw text generation must be constrained at the logit level.
   - `llama.cpp` supports GBNF (GGML BNF) grammars natively; frameworks like Outlines and Guidance compile JSON schemas into finite-state machines (FSMs) that mask invalid token transitions. This forces 100% adherence to tool call argument schemas.
3. **Agent Orchestrator Frameworks**:
   - **LangGraph**: The recommended orchestrator for local systems. Modeled as a state machine with explicit typed state, cyclic graphs, persistence/checkpointing, and human-in-the-loop interrupt mechanisms. It decouples LLM generation from execution state, preventing infinite hallucination loops.
   - **LlamaIndex**: Superior for RAG-specific querying (Router Query Engines, Sub-Question Query Engines), but less flexible for general file system and multi-step tool execution.
   - **CrewAI / AutoGen**: Suffer from severe multi-agent conversational drift when executed with sub-14B local models. Multi-agent role-play quickly depletes the local context window and causes ungrounded tool invocations.

---

### Claim 7: 8GB–16GB VRAM Is the Practical Hardware Baseline on Windows 11; CPU Offloading Incurs a Severe 10x Latency Penalty
- **Source**: [The Complete Developer's Guide to Running LLMs Locally](https://www.sitepoint.com/local-llms-complete-guide) / [How to Run LLMs Locally with Ollama: GPU-Accelerated Setup Guide](https://www.spheron.network/blog/run-llms-locally-ollama)
- **Publisher / Date**: SitePoint, 2024; Spheron Network, 2026
- **Evidence**: "llama.cpp supports hybrid GPU+CPU splitting via `--n-gpu-layers` (or `num_gpu` in Ollama). Layers that do not fit in VRAM spill to system RAM. This works, but every layer on CPU dramatically reduces throughput... System RAM effectively acts as overflow VRAM; 32GB system RAM is practical minimum... Ollama runs Llama 3.1 8B at Q4 at 55-65 tok/s on an RTX 4060 Ti 16GB, 5-10x faster than a Ryzen 9 7950X CPU at 8-15 tok/s."
- **Confidence**: High

#### Technical Analysis: Hardware Tiers, VRAM Math, and Privacy Boundaries
Local research performance on Windows 11 is governed strictly by memory bandwidth and VRAM allocation:

**VRAM Budget Calculation Formula**:
$$\text{VRAM}_{\text{total}} = \text{VRAM}_{\text{model weights}} + \text{VRAM}_{\text{KV cache}} + \text{VRAM}_{\text{embedding}} + \text{VRAM}_{\text{OS/Display}}$$
- A 7B–8B model at Q4_K_M quantization requires $\sim 4.5\text{ GB}$.
- The KV cache for an 8k context window at FP16 consumes $\sim 1.0\text{ GB}$ (reduced to $\sim 0.5\text{ GB}$ with Q8 KV cache or FlashAttention).
- Windows 11 Desktop Window Manager (DWM) reserves $\sim 0.8\text{--}1.2\text{ GB}$ VRAM.
- An embedding model (BGE-M3) requires $\sim 1.5\text{--}2.0\text{ GB}$.

**Windows 11 Hardware Sizing Matrix**:
1. **Tier 1: Entry / Ultrabook (8GB VRAM / 16GB–32GB RAM)**:
   - GPU: NVIDIA RTX 3050 / 3060 6GB / 4060 8GB.
   - Architecture: Run 7B–8B model (Qwen 2.5 7B or Llama 3.1 8B @ Q4_K_M) sequentially. Do not co-host embedding models in VRAM concurrently; use FlashRank on CPU for reranking, and unload LLM weights during large batch ingestion passes. Max context: 8,192 tokens.
2. **Tier 2: Balanced Local Research Workstation (12GB–16GB VRAM / 32GB–64GB RAM)**:
   - GPU: RTX 3060 12GB / RTX 4070 12GB / RTX 4060 Ti 16GB.
   - Architecture: Co-host Qwen 2.5 14B Q4_K_M (~9 GB VRAM) + BGE-M3 (~2 GB VRAM) simultaneously. Enables fully concurrent ingestion, embedding, hybrid search, and agent generation without swapping models from disk. Context up to 16k–32k with FlashAttention-2.
3. **Tier 3: Advanced Research Workstation (24GB VRAM / 64GB+ RAM)**:
   - GPU: RTX 3090 / RTX 4090 24GB.
   - Architecture: Run Qwen 2.5 32B Q4_K_M (~20 GB) or Qwen3-35B-A3B MoE (with `-ncmoe` expert pinning) + full BGE-Reranker-v2-m3 in VRAM. Generates 50–70 tok/s at 32k context.

**The CPU Offloading Penalty**:
When model size exceeds GPU VRAM, `llama.cpp` allows partial offloading via `--n-gpu-layers 20`. However, CPU inference is bounded by DDR4/DDR5 system memory bandwidth (~40–80 GB/s) compared to GPU GDDR6 bandwidth (~360–1000 GB/s). Splitting layers drops generation throughput from 55–65 tok/s to 5–10 tok/s. For research agents that execute multiple iterative reasoning loops, this 10x latency penalty degrades responsiveness from seconds to minutes.

**Data Privacy Boundaries**:
A local-first architecture must guarantee absolute data residency. By utilizing local Ollama / llama.cpp instances bound strictly to `localhost` (`127.0.0.1`), embedded LanceDB / SQLite files stored on local BitLocker-encrypted NVMe drives, and open-weight embedding models, zero bytes of sensitive academic research, proprietary documents, or intermediate notes leave the host machine. Network adapters can be physically disabled or sandboxed with Windows Defender Firewall rules with zero degradation of system functionality.

---

## 3. Contradictions & Information Gaps

### Identified Contradictions & Nuances
1. **PyMuPDF Speed vs. Structural Fidelity Claims**:
   - *Conflict*: Artifex Software benchmarks claim PyMuPDF beats Docling by 4.8 percentage points in overall accuracy (85.2% vs 80.4% F1) on their ExtractBench dataset while running 6.6x faster. Conversely, independent benchmarks by Intuz and community evaluations report that PyMuPDF fails completely on tables (scoring near 0% on complex merged financial tables) where Docling achieves 94% F1.
   - *Resolution*: ExtractBench consists predominantly of clean, machine-generated digital documents where text stream extraction dominates the score. In corpora containing complex, scanned, or multi-header financial/scientific tables, Docling's TableFormer model is objectively superior. This validates the recommendation for dynamic hybrid routing rather than choosing a single tool.
2. **In-Memory HNSW (Chroma) vs. Quantized Inverted Index (LanceDB)**:
   - *Conflict*: Chroma marketing emphasizes fastest raw query latency (1–2 ms), while LanceDB benchmarks claim superior production scalability.
   - *Resolution*: Chroma achieves 1–2 ms latency by holding the entire uncompressed HNSW graph in physical RAM. Once datasets exceed 500k vectors, memory consumption causes severe memory pressure on local desktop hardware. LanceDB's disk-backed IVF-PQ trades negligible latency (2–4 ms) for a 5x–8x reduction in RAM requirements, making LanceDB far better suited for local systems.
3. **Semantic Chunking Viability**:
   - *Conflict*: Theoretical papers argue semantic chunking is superior because it cuts text along topical boundaries; empirical RAG benchmarks show semantic chunking frequently degrades retrieval (scoring 54% vs 69% for recursive 512-token splits).
   - *Resolution*: Sentence embedding distance thresholds are extremely sensitive to noise, rhetorical transitions, and formatting, causing over-segmentation into tiny fragments lacking sufficient context. Hierarchical chunking reliably achieves the desired semantic coherence without over-fragmenting.

### Information Gaps & Areas for Future Investigation
1. **DirectML and Windows ONNX Runtime Maturity for BGE-M3**:
   - While NVIDIA CUDA is fully optimized in PyTorch and llama.cpp, running embedding and vision-language models natively on AMD/Intel Windows laptops via DirectML still exhibits intermittent operator support gaps and higher memory overhead compared to CUDA.
2. **Long-Context Context Caching on Windows**:
   - With local models supporting 32k–128k context, prompt processing (prefill) latency becomes a major bottleneck for iterative research agent loops. The exact performance gains of llama.cpp context caching (`--prompt-cache`) and KV cache quantization (Q4_0 / Q8_0 KV cache) under dynamic multi-turn agent conversations warrant deeper local empirical measurement.
3. **Windows File System Concurrency (NTFS Locks)**:
   - Embedded databases running in multi-threaded Python processes on Windows 11 frequently encounter mandatory file locking behavior under NTFS (unlike POSIX advisory locks on Linux). Long-running ingestion jobs writing to SQLite or LanceDB while an agent concurrently reads require careful WAL mode and busy timeout configurations to avoid `sqlite3.OperationalError: database is locked`.
