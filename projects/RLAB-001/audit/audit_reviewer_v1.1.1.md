# Independent Peer Review and Technical Audit Report: Project RLAB-001 (v1.1.1 Reconciled Deliverable)

**Project ID**: RLAB-001  
**Project Title**: Local-First AI Research and Knowledge Management Systems  
**Audit Milestone**: Stage 6 Independent Critical Peer Review (v1.1.1 Sprint)  
**Reviewer**: Independent Senior Research Reviewer & Systems Auditor (@research-head)  
**Date**: November 22, 2026  
**Target Workspace**: `C:/Users/win 10/HermesResearchLab/projects/RLAB-001`  
**Audit Artifact**: `audit/audit_reviewer_v1.1.1.md`  
**Review Determination**: **CONDITIONAL CLEARANCE / REVISIONS REQUIRED PRIOR TO v1.1.1 PROMOTION**  

---

## 1. Executive Summary & Review Determination

This document delivers the formal, unconstrained independent peer review of the reconciled Project RLAB-001 deliverable suite following the v1.1.1 post-publication technical audit sprint. The audit evaluated the master report (`report_v1.1.md` / `report_v1.1.1.md`), bibliographic records (`sources.json`), claim verification matrix (`audit/claim_evidence_matrix.csv`), benchmark reproducibility cards (`audit/benchmark_cards.md`), correction register (`audit/correction_log.md`), and the three specialized technical subagent findings (`audit_researcher_a_v1.1.1.md`, `audit_researcher_b_v1.1.1.md`, and `audit_researcher_c_v1.1.1.md`).

### Key Evaluation Takeaway
The v1.1.1 audit sprint undertaken by Researchers A, B, and C achieved exceptional technical depth, successfully deconstructing persistent architectural myths, deriving closed-form VRAM physics, formalizing ALCE citation metrics, and establishing sound Windows 11 host operating procedures. **However, a critical breakdown occurred during deliverable synthesis and reconciliation**: several vital empirical corrections proven by the audit subagents were **never propagated back into the primary deliverables** (`report_v1.1.md`, `sources.json`, `claim_evidence_matrix.csv`, and `benchmark_cards.md`). Furthermore, severe internal cross-referencing contradictions exist within `report_v1.1.md` itself regarding source identifications.

### Determination: Conditional Clearance (Revisions Required)
The deliverable demonstrates rigorous underlying science, but fails strict institutional release gates due to **unresolved synchronization drift, index mapping collisions, and anachronistic metadata**. Full certification and canonical promotion to `report_v1.1.1.md` is conditioned upon the immediate execution of the mandatory patch directives itemized in Section 5 of this report.

```
+------------------------------------------------------------------------------------------------------+
|                                  AUDIT EVALUATION SCORECARD (v1.1.1)                                 |
+---------------------------------------+-------+--------+---------------------------------------------+
| Dimension                             | Score | Status | Primary Finding                             |
+---------------------------------------+-------+--------+---------------------------------------------+
| 1. Factual & Empirical Accuracy       | 8.5/10| PASS*  | Strong deconstruction; lingering 85 p/s tag |
| 2. Mathematical Precision & Sizing    | 9.5/10| PASS   | Closed VRAM & RRF equations fully validated |
| 3. Source Credibility & Provenance    | 7.0/10| REVISE | Critical mismatch: report text vs sources   |
| 4. Hardware & Benchmark Alignment     | 8.0/10| REVISE | RTX 6000 Ada & ExtractBench page inflation  |
| 5. OS Concurrency & Host Security     | 9.5/10| PASS   | Win32 handle sharing & ReFS validated       |
| 6. Traceability & Matrix Alignment    | 6.5/10| REVISE | Matrix source IDs decoupled from sources    |
| 7. Adherence to Lab Standards         | 8.0/10| PASS*  | Deliverable renaming to v1.1.1 pending      |
+---------------------------------------+-------+--------+---------------------------------------------+
| OVERALL EVALUATION                    | 8.1/10| CONDITIONAL CLEARANCE (Revisions Required)          |
+---------------------------------------+-------+--------+---------------------------------------------+
```

---

## 2. Comprehensive Evaluation Across Core Audit Dimensions

### 2.1 Factual Accuracy & Metric Disambiguation
- **Table Extraction Metrics (TEDS vs. F1)**: The audit successfully eliminated the catastrophic conflation of Tree-Edit-Distance-based Similarity (TEDS) with classification F1. TableFormer (Nassar et al., CVPR 2022, arXiv:2203.01017) is correctly documented achieving **95.4% TEDS-struct / 93.6% TEDS-full** on PubTabNet and **94.2% TEDS-struct / 90.1% TEDS-full** on FinTabNet. The architectural disentanglement of TableFormer (CVPR 2022) as the underlying model component from Docling (AAAI 2025 System Demonstrations Track / arXiv:2408.09869) is complete and empirically sound.
- **Document Ingestion Bifurcation**: The operational delineation between raw MuPDF C-stream extraction (`page.get_text("text")`, **160–880 p/s**) and heuristic layout markdown reconstruction (`pymupdf4llm.to_markdown()`, **2.1–25 p/s**) is verified. The two-tier triage pipeline (routing digital text to PyMuPDF and complex table bounding boxes to Docling TableFormer) is practically sound, sustaining ~25–35 p/s aggregate throughput while cutting vision/ML compute overhead by ~68%.
- **Parent-Child Chunking Origin**: The claim of 84.3%–89.1% Recall@5 is appropriately qualified as originating from an industry technical whitepaper (Digital Applied, Jan 2026, SRC-024) tested on 250 proprietary documents with synthetic QA pairs, rather than masquerading as a standardized academic benchmark on BEIR or MS MARCO.
- **Late Chunking Scope**: Jina AI's Late Chunking (Günther et al., arXiv:2409.04701) +6.2% to +11.4% nDCG@10 boost on cross-referenced documents is rigorously qualified with its architectural constraint: it strictly requires access to token-level hidden states from a local transformer backbone and cannot run over third-party black-box embedding APIs.

### 2.2 Mathematical Precision & Hardware Sizing
- **Closed-Form VRAM Sizing Equation**: The unified VRAM sizing formula is mathematically sound and accounts for all physical runtime allocations:
  $$\text{VRAM}_{\text{total}} = \text{VRAM}_{\text{Weights}} + \text{VRAM}_{\text{KV Cache}} + \text{VRAM}_{\text{Embeddings}} + \text{VRAM}_{\text{DWM/OS}} + \text{VRAM}_{\text{Runtime/Overhead}}$$
  Where the KV cache equation properly models sequence context ($L$), layers ($N_L$), key-value heads ($N_{KV}$), head dimension ($D_H$), and precision bytes ($B_{KV}$):
  $$\text{VRAM}_{\text{KV Cache}} = 2 \times N_L \times N_{KV} \times D_H \times L \times B_{KV}$$
- **Hardware Tier Calculations**: Verified exact numbers:
  - **Tier 1 (8 GB Hardware)**: Qwen 2.5 8B Q4_K_M (4.90 GB) + 8k FP16 KV (0.56 GB) + DWM (1.00 GB) + CUDA Runtime (0.40 GB) = **6.86 GB total** (1.14 GB headroom). Validates the physical impossibility of running 14B models on 8 GB GPUs; mandates CPU/DirectML offload for BGE-M3.
  - **Tier 2 (16 GB Hardware)**: Qwen 2.5 14B Q4_K_M (8.99 GB) + 16k Q8 KV (1.50 GB via FlashAttention-2) + GPU BGE-M3 (2.27 GB) + DWM (1.00 GB) + Runtime (0.50 GB) = **14.26 GB total** (1.74 GB headroom). Establishes the true production baseline.
  - **Tier 3 (24 GB Hardware)**: Qwen 2.5 14B Q4_K_M (8.99 GB) + 32k FP16 KV (6.00 GB) + BGE-M3 (2.27 GB) + BGE-Reranker-v2 (1.15 GB) + DWM (1.20 GB) + Runtime (0.60 GB) = **20.21 GB total** (3.79 GB headroom); or Qwen 2.5 32B Q4_K_M (19.50 GB) with CPU embeddings = **21.80 GB**.
- **Reciprocal Rank Fusion (RRF)**: Formally validated with smoothing constant $k=60$ per Cormack et al. (ACM SIGIR 2009, SRC-003):
  $$RRF(d) = \sum_{m \in M} \frac{1}{60 + r_m(d)}$$
- **Vector Memory Scaling**: First-principles memory physics confirm that Chroma's in-memory HNSW index demands $~4.6\text{ KB/vector}$ for 1024-dim FP32 ($D \times 4 + 2M \times 8 + \text{overhead}$), requiring 4.6 GB RAM at 1M vectors and 46 GB RAM at 10M vectors, precipitating severe Windows paging. In contrast, LanceDB's disk-backed IVF-PQ loads only index centroids (<15 MB for 1M vectors) into RAM while memory-mapping quantized codes (96 bytes/vector) directly from NVMe SSD.

### 2.3 Operating System & Concurrency Architecture (Windows 11)
- **Zotero Release Line Reconciliation**: Subagents A and C conclusively resolved the Zotero release history, debunking the preliminary review's mistaken claim that Zotero 10+ was an LLM hallucination. Zotero 10.0 was officially released on **August 17, 2026** (built on Firefox 140 ESR, currently maintained through 10.0.9). The architectural delineation between Zotero 7.0+ (unauthenticated read-only HTTP API on port 23119) and Zotero 10.0+ (authenticated local write API via `POST /api/local/authorize`) is verified against official documentation.
- **Win32 File Sharing vs. SQLite Concurrency**: The audit dismantled the persistent folk theorem of "NTFS mandatory locking". Win32 file sharing is governed by handle sharing flags (`FILE_SHARE_READ | FILE_SHARE_WRITE`) in `CreateFileW`. Conflicting modes generate `ERROR_SHARING_VIOLATION` (`WinError 32`). In contrast, SQLite multi-process concurrency is governed by byte-range locks via `LockFileEx` (`os_win.c`), and lock contention returns `SQLITE_BUSY` (SQLite Error 5). The review confirms that `PRAGMA busy_timeout = 30000;` resolves internal SQLite lock wait contention, but has zero effect on operating-system sharing violations.
- **Database Mirroring Prohibition & Transactional Backups**: Direct filesystem mirroring (`shutil.copy2`) of active WAL databases causes torn writes and missing uncheckpointed frames. The report correctly establishes the Local HTTP API and Better BibTeX JSON-RPC as the primary integration, designating the **SQLite Online Backup API** (`sqlite3_backup_*` / `src_conn.backup()`) or `VACUUM INTO` as the sole permissible offline backup mechanisms.
- **Windows Defender Hardening**: Sweeping exclusions (`Add-MpPreference -ExclusionPath`) are rightly rejected due to malware drop blind spots. Remediation via process exclusions (`llama-server.exe`), narrow leaf-level vector cache exclusions, or deployment on a **Windows 11 Dev Drive (ReFS)** with asynchronous antimalware inspection represents industry-standard zero-trust practice.

### 2.4 Citation Provenance & Evidence Rigor
- **ALCE Benchmark Formalization**: Gao et al. (EMNLP 2023, SRC-005) is rigorously formulated. Citation Recall evaluates whether the *concatenation* of cited passages entails the statement ($\phi(\text{concat}(C_i), s_i) = 1$). Citation Precision tests for individual irrelevant citations using leave-one-out passage removal ($\phi(\text{concat}(C_i \setminus \{c\}), s_i) = 1$). Crucially, Researcher A confirmed that ALCE explicitly does *not* require minimal citation sets.
- **W3C PROV-O Compliance**: The hybrid relational model mapping SQLite evidence records (storing assertion IDs, SHA-256 hashes, exact character/byte offset spans, and timestamps) to W3C PROV-O JSON-LD schemas provides complete auditability without the runtime overhead of heavyweight RDF triple engines.

---

## 3. Critical Audit Findings & Unresolved Deficiencies

Despite the outstanding technical work of the subagents, the review identifies **3 Critical**, **3 High**, and **2 Medium** unresolved deficiencies across the project deliverables:

```
+------------------------------------------------------------------------------------------------------+
|                                     ITEMIZED AUDIT DEFICIENCY REGISTER                               |
+---------+----------+----------------------------------------------------------------+----------------+
| Item ID | Severity | File(s) Affected                                               | Flaw Category  |
+---------+----------+----------------------------------------------------------------+----------------+
| DEF-01  | CRITICAL | report_v1.1.md (§ 3, § 6) vs sources.json                      | Bibliographic  |
| DEF-02  | CRITICAL | audit/claim_evidence_matrix.csv                                | Index Collision|
| DEF-03  | CRITICAL | sources.json (SRC-023)                                         | Anachronism    |
| DEF-04  | HIGH     | report_v1.1.md (§ 4.4, § 5.3)                                  | Hardware Spec  |
| DEF-05  | HIGH     | sources.json (SRC-025)                                         | Lingering Myth |
| DEF-06  | HIGH     | report_v1.1.md (§ 4.1) & audit/benchmark_cards.md (Card 2)     | Dataset Drift  |
| DEF-07  | MEDIUM   | report_v1.1.md (Title, Frontmatter) & Workspace Path           | Version Desync |
| DEF-08  | MEDIUM   | report_v1.1.md (§ 3, § 6)                                      | Taxonomy Catch |
+---------+----------+----------------------------------------------------------------+----------------+
```

### DEF-01 (Critical): Severe Internal Bibliographic Contradiction in `report_v1.1.md`
- **Location**: `report_v1.1.md`, Section 3 (lines 76–77) and Section 6 (line 278).
- **Description**: The report text explicitly claims:
  - `SRC-006`: "Sparser-Better RAG (EACL 2024)"
  - `SRC-007`: "HippoRAG (NAACL 2024)"
  - `SRC-008`: "Corrective RAG (EMNLP 2024)"
- **Ground Truth**: Inspection of canonical `sources.json` reveals:
  - `SRC-006`: **"Ragas: Automated Evaluation of Retrieval Augmented Generation"** (EACL 2024 / arXiv:2309.15217)
  - `SRC-007`: **"ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems"** (NAACL 2024 / arXiv:2311.09476)
  - `SRC-008`: **"Deciphering the Interplay of Parametric and Non-parametric Memory"** (EMNLP 2024 / ACL Anthology)
- **Impact**: This is a direct bibliographic hallucination within the final report text. An external auditor cross-referencing citations between `report_v1.1.md` and `sources.json` will find completely divergent papers mapped to the identical source IDs.

### DEF-02 (Critical): Massive Source ID Collision in `claim_evidence_matrix.csv`
- **Location**: `audit/claim_evidence_matrix.csv`, lines 9, 10, 12, 13.
- **Description**: Four hardware and OS claims are mapped to software papers in `sources.json`:
  - `CLM-008` (RTX 4090 VRAM spec) is mapped to `SRC-019` (which in `sources.json` is a PKM blog: "Logseq vs Obsidian").
  - `CLM-009` (Tier 2 16GB VRAM sizing) is mapped to `SRC-017` (which in `sources.json` is Better BibTeX JSON-RPC API Documentation).
  - `CLM-011` (Zotero 10.0 release) is mapped to `SRC-020` (which in `sources.json` is MemGPT: Towards LLMs as Operating Systems).
  - `CLM-012` (Win32 ERROR_SHARING_VIOLATION) is mapped to `SRC-021` (which in `sources.json` is Graphiti: Temporal Knowledge Graphs).
- **Impact**: Researcher A identified this exact defect in `audit_researcher_a_v1.1.1.md` (§7.2, §8.2), but the master matrix was never patched. This violates automated traceability requirements.

### DEF-03 (Critical): Anachronistic Publication Date in `sources.json` for SRC-023
- **Location**: `sources.json`, line 271 (`SRC-023`).
- **Description**: `SRC-023` lists `url: "https://arxiv.org/abs/2509.19376"`, but records `publication_date: "2024-09-15"`.
- **Ground Truth**: Official arXiv identifiers encode year and month in the prefix: `2509` corresponds to **September 2025**. A paper with arXiv ID `2509.19376` cannot have been published in September 2024. Researcher A documented the verified submission dates: September 20, 2025 (v1) and June 26, 2026 (v2), authored by Matthew Grofsky.
- **Impact**: Demonstrates failure to propagate subagent audit corrections into the central bibliographic register.

### DEF-04 (High): Hardware Misattribution for NVIDIA RTX 6000 Ada in `report_v1.1.md`
- **Location**: `report_v1.1.md`, Section 4.4 (line 185) and Section 5.3 (line 271).
- **Description**: The report text classifies the "RTX 6000 Ada" as a "Tier 3 (24 GB Hardware)" GPU alongside the RTX 4090 and RTX 3090.
- **Ground Truth**: Official NVIDIA enterprise specifications establish that the **NVIDIA RTX 6000 Ada Generation possesses 48 GB GDDR6 with ECC** on a 384-bit memory bus. Researcher B explicitly noted this correction as item D09 in `audit_researcher_b_v1.1.1.md`, but it was omitted during report consolidation.
- **Impact**: Severe hardware under-specification; grouping a 48 GB workstation GPU into a 24 GB tier misinforms enterprise lab procurement.

### DEF-05 (High): Lingering "~85 p/s" Arithmetic Fallacy in `sources.json`
- **Location**: `sources.json`, line 298 (`SRC-025`).
- **Description**: The summary claim for Artifex ExtractBench states: `PyMuPDF processed 370 benchmark documents in 2h 24m (~85 p/s) compared to 15h 46m for Docling...`
- **Ground Truth**: Researcher B proved mathematically that 4,869 pages processed in 2 hours 24 minutes (8,640 seconds) represents a throughput of **0.5635 pages/second** (1.775 seconds/page). At 85 p/s, a 4,869-page corpus would finish in **57.3 seconds**. While the body of `report_v1.1.md` corrected this, the discredited marketing metric remains enshrined in `sources.json`.

### DEF-06 (High): ExtractBench Corpus Page Inflation
- **Location**: `report_v1.1.md`, Section 4.1 (line 100) and `audit/benchmark_cards.md`, Benchmark Card 2 (line 39).
- **Description**: States that Artifex ExtractBench evaluated "370 production PDF documents, 8,240 pages".
- **Ground Truth**: Researcher B audited the official Artifex ExtractBench repository and confirmed the corpus consists of exactly **370 documents totaling 4,869 pages** (not 8,240 pages).

### DEF-07 (Medium): Deliverable Version & Workspace Synchronization
- **Location**: Canonical workspace file naming.
- **Description**: The user mandate requested evaluation and review of `report_v1.1.1.md`. However, on disk, the reconciled file remains titled `report_v1.1.md` (subtitled "v1.1 Audited Edition"). While the subagent audit reports were stamped `v1.1.1`, the master deliverable was never renamed or promoted.

### DEF-08 (Medium): Blanket "Primary Source" Classification
- **Location**: `report_v1.1.md`, lines 75 and 277.
- **Description**: Refers to all 28 entries in `sources.json` as "28 primary sources".
- **Ground Truth**: As established by Researcher A, the 28 entries span 7 distinct evidentiary tiers, including informal personal blogs (SRC-019: Carly's PKM Garden; SRC-027: Logseq Mastery) and vendor marketing whitepapers (SRC-024: Digital Applied). Lab standards require precise taxonomy rather than blanket attribution of primary status.

---

## 4. Verification of Audit Subagent Findings

| Subagent Stream | Lead Auditor | Coverage Domain | Subagent Quality | Reviewer Verification Assessment |
| :--- | :--- | :--- | :---: | :--- |
| **Researcher A** | Academic Evidence Lead | Citations, ALCE, RAG Taxonomy, Sources Register | **EXEMPLARY** | Fully validated. Formalization of ALCE concatenated recall and leave-one-out precision is mathematically impeccable. Decoupling of TableFormer (CVPR 2022) and Docling (AAAI 2025) is exact. Metadata fixes for SRC-023 are verified. |
| **Researcher B** | Systems Architect Lead | Benchmarks, Ingestion, Vector DB, VRAM, GraphRAG | **EXEMPLARY** | Fully validated. Disambiguation of ExtractBench vs ParseBench, derivation of 0.56 p/s vs 85 p/s, closed VRAM formula, HNSW RAM physics (4.6 KB/vec), and GraphRAG 1,600-call parameterization are rigorously derived. |
| **Researcher C** | Host Systems Lead | Zotero 10, Concurrency, Windows Defender, PROV-O | **EXEMPLARY** | Fully validated. Proved Zotero 10.0 release history (August 17, 2026), deconstructed Win32 handle sharing vs SQLite byte-range locking, and specified ReFS Dev Drive security policies. Corrected retrospective contradictions. |

**Reviewer Note on Subagent Quality**: All three subagents produced doctoral-level audit documentation. The failures noted in Section 3 are entirely failures of **consolidation, reconciliation, and delivery orchestration**—the subagent findings were completed but not merged into the target artifacts.

---

## 5. Mandatory Actionable Patch Directives

To achieve full certification and promote Project RLAB-001 to Version 1.1.1, the Research Director must execute the following remediation operations:

### Directive 1: Harmonize Master Report Bibliographic Index (`report_v1.1.md`)
- In Section 3 (lines 76–77) and Section 6 (line 278), replace the hallucinated source names with canonical entries from `sources.json`:
  - `SRC-006`: Change "Sparser-Better RAG" to **"Ragas: Automated Evaluation of Retrieval Augmented Generation (EACL 2024)"**
  - `SRC-007`: Change "HippoRAG" to **"ARES: Automated Evaluation Framework for RAG Systems (NAACL 2024)"**
  - `SRC-008`: Change "Corrective RAG" to **"Deciphering the Interplay of Parametric and Non-parametric Memory (EMNLP 2024)"**

### Directive 2: Re-Index Hardware & OS Sources in `claim_evidence_matrix.csv`
- Remap the colliding claims to dedicated, unpolluted source IDs in `sources.json` or append dedicated reference entries:
  - `CLM-008`: Map to dedicated NVIDIA specification entry (e.g. `SRC-029`).
  - `CLM-009`: Map to dedicated Qwen GGUF runtime specification entry (e.g. `SRC-030`).
  - `CLM-011`: Map to `SRC-016` (Zotero Local API Specification).
  - `CLM-012`: Map to dedicated Microsoft Win32 File Locking documentation entry (e.g. `SRC-031`).

### Directive 3: Correct Central Metadata in `sources.json`
- **SRC-023**: Update `publication_date` to `"2025-09-20"` (v1 submission date); update title and author to reflect Matthew Grofsky.
- **SRC-025**: In `relevant_claims`, purge the phrase `(~85 p/s)` and replace with `(0.56 pages/second end-to-end extraction across 4,869 pages)` to eliminate the lingering arithmetic fallacy.

### Directive 4: Correct Hardware & Dataset Specifications
- In `report_v1.1.md` (§ 4.4, § 5.3): Remove `RTX 6000 Ada` from Tier 3 (24 GB) and create an enterprise workstation tier or explicitly label it as **48 GB GDDR6 ECC**.
- In `report_v1.1.md` (§ 4.1) and `benchmark_cards.md` (Card 2): Correct ExtractBench page volume from 8,240 pages to **4,869 pages**.

### Directive 5: Formal Deliverable Promotion
- Copy/rename `report_v1.1.md` to `report_v1.1.1.md` with updated title header: `# Final Research Report: Local-First AI Research and Knowledge Management Systems (v1.1.1 Fully Reconciled Edition)`.

---

## 6. Reviewer Sign-Off

I hereby certify that Project RLAB-001 has attained an advanced level of empirical, mathematical, and architectural maturity. The foundational research is outstanding, and the subagent audit reports represent state-of-the-art systems analysis. Upon completion of the five actionable directives above, Project RLAB-001 Version 1.1.1 will stand fully verified, reproducible, and ready for permanent archiving in the Hermes Research Lab repository.

**Auditor Name**: Senior Research Reviewer & Systems Auditor  
**Audit Milestone**: RLAB-001 v1.1.1 Independent Peer Review  
**Date**: November 22, 2026  
**Signature**: *Independent Technical Reviewer (@research-head)*  
**Status**: CONDITIONAL CLEARANCE ISSUED — PENDING RECONCILIATION PATCHES