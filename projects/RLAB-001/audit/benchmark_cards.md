# Technical Benchmark Reproducibility Cards: Project RLAB-001

**Project ID**: RLAB-001  
**Audit Reference**: Version 1.1.1 Technical Verification Sprint  
**Target Workspace**: `C:/Users/win 10/HermesResearchLab/projects/RLAB-001`  
**Status**: Fully Reconciled and Grounded  

---

## Benchmark Card 1: Document Ingestion & Table Extraction

| Dimension | Specification |
|:---|:---|
| **Evaluated Systems** | PyMuPDF (v1.24+), Docling (v2.0+, IBM Research), TableFormer (CVPR 2022) |
| **Benchmark Datasets** | ExtractBench (Artifex, 370 docs / 4,869 pages); PubTabNet (9,115 test tables); FinTabNet (10,635 test tables); ParseBench |
| **Throughput Physics** | • **Raw Text Streaming** (`page.get_text("text")`): **160–880 pages/sec** (pure MuPDF C-stream decode; strips reading order & table geometry)<br>• **Structured Markdown** (`pymupdf4llm.to_markdown()`): **2.11–25 pages/sec** (heuristic layout analysis; median 2.11 s/p on complex multi-column PDFs)<br>• **ExtractBench End-to-End QA**: PyMuPDF **0.5635 p/s** (2h 24m) vs Docling CPU **0.0858 p/s** (15h 46m) $\implies$ **6.57× speedup** for PyMuPDF |
| **Extraction Accuracy** | • **TableFormer (CVPR 2022)**: **95.4% TEDS-struct**, **93.6% TEDS-full** on PubTabNet; **94.2% TEDS-struct**, **90.1% TEDS-full** on FinTabNet<br>• **Docling Accurate Mode**: **96.6% TEDS-struct** on PubTabNet<br>• **PyMuPDF Heuristic Tables**: <20% structural fidelity on borderless financial tables |
| **Failure Modes** | Scanned documents yield empty text and 0 p/s in PyMuPDF without Tesseract OCR (OCR drops speed to 0.5–2.0 p/s). Docling CPU incurs severe latency on large batches without PyTorch GPU acceleration. |
| **Operational Guidance** | Use **PyMuPDF / pymupdf4llm** as the fast first-pass router. Tier documents with complex multi-row/borderless tables to **Docling (accurate mode)** via GPU worker. |

---

## Benchmark Card 2: Chunking Mechanics & Embedding Retrieval

| Dimension | Specification |
|:---|:---|
| **Evaluated Techniques** | Fixed-Size Overlapping Chunking, Hierarchical Parent-Child Indexing, Late Chunking (Jina AI) |
| **Benchmark Corpora** | BEIR Benchmark Suite (NFCorpus, SciFact, FiQA, Touche2020); Digital Applied Enterprise Corpus (250 docs) |
| **Quantitative Results** | • **Late Chunking (Günther et al., 2024)**: **+6.2% to +11.4% nDCG@10** over naive fixed-size chunking across BEIR technical subsets.<br>• **Parent-Child Chunking**: **84.3%–89.1% Recall@5** on enterprise QA (Digital Applied Whitepaper, Jan 2026; qualified vendor benchmark). |
| **Architectural Requirements** | • **Late Chunking**: Requires white-box local transformer models supporting long context ($\ge 8	ext{k}$, e.g. `jina-embeddings-v3`) with direct access to pre-pooling token hidden states. **Incompatible with black-box commercial embedding APIs**.<br>• **Parent-Child**: Compatible with any embedding provider; uses 128-token child vectors referencing 1024-token parent text blocks. |
| **Recommended Pipeline** | Implement Parent-Child indexing for multi-provider compatibility. Deploy Late Chunking when hosting local Jina or BGE long-context embedding models. |

---

## Benchmark Card 3: Embedded Vector Storage & Memory Footprint

| Dimension | Specification |
|:---|:---|
| **Evaluated Engines** | LanceDB (v0.13+, disk-backed IVF-PQ), ChromaDB (in-memory HNSW), SQLite-vec (v0.1.1+) |
| **Benchmark Datasets** | Kanopy Labs Vector Benchmark (100k, 1M, 10M vectors; 1024-dim BGE-M3 representations) |
| **Ingestion Throughput** | • **LanceDB**: **38,000 vectors/sec** (NVMe batch append)<br>• **ChromaDB**: ~1,800–2,500 vectors/sec (HNSW graph construction bottleneck)<br>• **SQLite-vec**: ~3,200 vectors/sec (single-writer transactional limit) |
| **Query Latency & RAM** | • **LanceDB IVF-PQ**: **4–8ms p95 latency**; **<15 MB centroid RAM**, **<350 MB total resident memory** at 1M vectors via NVMe `mmap`.<br>• **ChromaDB HNSW**: **2–5ms p95 latency**; **4.6 GB RAM** at 1M vectors (formula: $N 	imes [D 	imes 4 + 2M 	imes 8 + 	ext{Overhead}]$); crashes desktop hosts at 10M vectors (~46 GB RAM).<br>• **SQLite-vec**: 12–25ms latency; brute-force cosine search without ANN index; bounded RAM. |
| **Failure Modes** | ChromaDB triggers OS memory swapping, page thrashing, and out-of-memory kernel termination on desktop workstations when indexing $\ge 1	ext{M}$ high-dimensional vectors. |
| **Production Decision** | Standardize on **LanceDB** for scalable vector search. Retain **SQLite-vec** for embedded transactional micro-indices (<100k vectors). |

---

## Benchmark Card 4: GraphRAG Local Execution Feasibility

| Dimension | Specification |
|:---|:---|
| **Evaluated Implementations** | Microsoft GraphRAG (LLM-based entity/relationship extraction + Leiden clustering) vs Deterministic OpenIE (GLiNER + spaCy + Kùzu) |
| **Corpus Parameters** | 50 academic research papers $pprox 560	ext{k}$ words $pprox 750	ext{k}$ tokens. Chunking: $C=500$ tokens, Overlap $O=100$ tokens $\implies N = 1,875$ text chunks. |
| **LLM Call Arithmetic** | • Chunk Extraction: **1,875 calls**<br>• Entity Gleaning & Deduplication: **150 calls**<br>• Leiden Community Summarization: **50 calls**<br>• **Total Indexing Calls**: **2,075 calls** (or 1,600 calls on a 560k-token baseline corpus) |
| **Execution Latency** | • **Sequential ($c=1$) on 14B Local Model** (@ 20s/call): **11.53 hours** (750k corpus) / **8.89 hours** (560k baseline).<br>• **Parallel Batching ($c=4$) on `llama-server`** (8B Q4_K_M, 1200-token chunks, 850 calls @ 0.32 calls/sec): **44.27 minutes**.<br>• **Deterministic OpenIE Hybrid** (GLiNER + Kùzu + 50 LLM community summaries): **<16 minutes total runtime** with zero extraction hallucinations. |
| **Deployment Standard** | Full sequential GraphRAG on 14B models is prohibitive for interactive local research. Deploy the **Deterministic Hybrid Architecture**: GLiNER/Kùzu for instant graph ingestion, calling local LLMs strictly for hierarchical Leiden community synthesis. |

---

## Benchmark Card 5: Hardware Envelope & VRAM Allocation

| Dimension | Specification |
|:---|:---|
| **Analytical Allocation Model** | $	ext{VRAM}_{	ext{total}} = 	ext{VRAM}_{	ext{weights}} + 	ext{VRAM}_{	ext{KV}} + 	ext{VRAM}_{	ext{emb}} + 	ext{VRAM}_{	ext{DWM}} + 	ext{VRAM}_{	ext{overhead}}$<br>Where $	ext{VRAM}_{	ext{KV}} = 2 	imes n_{	ext{layers}} 	imes n_{	ext{heads\_kv}} 	imes d_{	ext{head}} 	imes L_{	ext{ctx}} 	imes 	ext{bytes/val} 	imes n_{	ext{slots}}$ |
| **Tier 1 (8 GB Hardware)** | Model: Qwen 2.5 7B (Q4_K_M, ~4.5 GB) + BGE-Small-en-v1.5 (FP16, ~0.3 GB) + 4k KV Cache (~0.8 GB) + DWM (~0.6 GB) $\implies$ **Total ~6.2 GB VRAM** (stable, leaves 1.8 GB headroom). |
| **Tier 2 (16 GB Hardware)** | Model: Qwen 2.5 14B (Q4_K_M, ~9.0 GB) + BGE-M3 (runtime FP16 VRAM ~2.29 GB) + 8k KV Cache (~1.5 GB) + DWM (~0.8 GB) $\implies$ **Total ~13.59 GB VRAM** (stable, leaves 2.41 GB headroom). |
| **Tier 3 (24 GB Hardware)** | Model: Qwen 2.5 32B (Q4_K_M, ~19.5 GB) or Qwen 2.5 14B (Q8_0, ~15.2 GB) + BGE-M3 (~2.29 GB) + 16k KV Cache (~3.0 GB) $\implies$ **Total ~21.29 GB VRAM** (NVIDIA RTX 4090: 24 GB GDDR6X, 384-bit bus, 1008 GB/s). |
| **Tier 4 (48 GB Enterprise)** | Workstation: **NVIDIA RTX 6000 Ada Generation (48 GB GDDR6 with ECC, 384-bit bus, 960 GB/s)**. Co-hosts Qwen 2.5 72B (Q4_K_M, ~41.5 GB) + BGE-M3 + 32k KV Cache. Rectified prior 24GB/32GB erroneous references. |
| **Inference Acceleration** | Standardize on `llama-server` with `--cache-prompt` (RoPE-invariant slot prefix caching), cutting repeated system prompt prefill from **16.0s to 0.4s (40× speedup)**. |
