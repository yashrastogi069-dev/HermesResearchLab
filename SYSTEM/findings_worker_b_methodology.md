# Academic Literature Search, Evidence Screening, and Multi-Source Synthesis Standards

**Document ID**: RLAB-SYS-001-SPEC-MET02  
**Author**: Worker B (Academic Methodology Specialist, `@research-methodologist`)  
**Target Workspace**: `C:/Users/win 10/HermesResearchLab/SYSTEM/findings_worker_b_methodology.md`  
**Classification**: Institutional System Engineering Specification  
**Reference System**: RLAB-SYS-001 (Hermes Research Lab Next-Generation Operating Architecture)  
**Historical Audit Context**: Directly remediates Systemic Failures 01, 02, 03, 04, 05, 06, 07, 13, 20, 24, and 25 from `SYSTEM/CASE_STUDIES/RLAB-001_POSTMORTEM.md`  
**Date**: November 23, 2026  

---

## 1. Executive Summary & Purpose of Specification

The Hermes Research Lab is an evidence-driven, autonomous multi-agent research organisation whose primary mission is to produce authoritative, technically flawless, independently reviewed, and mathematically grounded research deliverables. A comprehensive postmortem of the lab's foundational project (RLAB-001) revealed severe vulnerabilities in literature discovery, source provenance, metric verification, and evidence synthesis:

1. **Superficial Source Examination**: Subagents frequently relied on abstract-level reading or conversational parametric memory, misrepresenting core methodologies (e.g. failing to inspect formal ALCE citation metrics or misidentifying TableFormer evaluation metrics as classification F1 rather than Tree-Edit-Distance-based Similarity [TEDS]).
2. **Citation Drift and Referential Corruption**: Ad-hoc citation token assignment resulted in foreign key collisions across deliverables, where identical citation tags (`SRC-006`, `SRC-007`) referenced conflicting papers across draft text, source registers, and claim matrices.
3. **Source Hierarchy Conflation**: Non-peer-reviewed vendor marketing whitepapers and informal blogs were cited with the same evidential weight as peer-reviewed double-blind proceedings from ACM SIGIR, EMNLP, CVPR, and AAAI.
4. **Uncalibrated Reviewers**: Reviewers rejected factual technical realities (e.g. Zotero 10.0 release timelines) due to static parametric training cutoffs, having failed to execute active primary verification lookups.

This specification formally defines the **Academic Research Methodology and Evidence Synthesis Architecture for RLAB-SYS-001**. Adhering strictly to international **PRISMA 2020** (Preferred Reporting Items for Systematic Reviews and Meta-Analyses) and **PRISMA-S** (Reporting Literature Searches) reporting standards, it introduces a deterministic multi-stage screening pipeline, formal mathematical research saturation criteria, expansion search algorithms, comprehensive Model Context Protocol (MCP) tool integration protocols (Consensus MCP, Zotero MCP, Web Extraction), and multi-source epistemic synthesis standards.

---

## 2. PRISMA 2020 & PRISMA-S Methodological Foundation

To guarantee reproducibility, auditability, and academic rigor, all substantial investigations in RLAB-SYS-001 must operate under an adapted multi-agent formulation of the PRISMA 2020 framework (Page et al., *BMJ* 2021) and PRISMA-S extension (Rethlefsen et al., *Systematic Reviews* 2021).

### 2.1 The PRISMA Search Strategy Record (SSR)
Under PRISMA-S, every search action executed by any research agent must be immutably recorded in a structured Search Strategy Record. Searching is treated as an empirical data-collection experiment rather than an informal lookup. The record requires:

```json
{
  "search_id": "SRCH-RLAB-001-014",
  "timestamp_utc": "2026-11-23T04:15:00Z",
  "agent_id": "Worker_B_Methodologist",
  "workstream_id": "WS-02-Document-Ingestion",
  "target_system": "Consensus_MCP",
  "query_string": "\"TableFormer\" CVPR 2022 PubTabNet FinTabNet TEDS table structure recognition",
  "parameters": {
    "study_types": ["bench experiment", "theoretical, modeling, or simulation study"],
    "domain": "cs",
    "exclude_preprints": false,
    "page_size": 50,
    "sjr_max": 1
  },
  "records_returned": 12,
  "records_file": "projects/RLAB-001/evidence/raw_searches/SRCH-014.jsonl",
  "search_rationale": "Resolve metric ground truth for TableFormer layout analysis benchmark"
}
```

### 2.2 Core PRISMA Methodological Mandates for Autonomous Agents
1. **Pre-Specified Eligibility Criteria**: Inclusion and exclusion criteria must be explicitly defined in `plan.md` prior to executing broad evidence retrieval. Agents are barred from dynamically narrowing criteria post-hoc to justify preconceived conclusions.
2. **Multi-Database Execution**: Systematic surveys must query at least two independent primary indexes (e.g. Consensus / Semantic Scholar / OpenAlex alongside arXiv API or IEEE / ACM repositories).
3. **Complete Search Reproducibility**: All search strings, API parameters, filter flags, and database access dates must be recorded such that a third-party audit agent can execute the identical calls and retrieve the identical candidate set.
4. **Explicit Flow Tracking**: Every literature candidate must be accounted for across all pipeline transitions, recording exact counts of identified, deduplicated, screened, excluded, retrieved, examined, and included records.

---

## 3. The 6-Stage Deterministic Literature Screening Pipeline

Every research stream must process academic and technical evidence through an immutable six-stage state machine. Transition between stages is governed by strict programmatic gates. Bypassing stages (e.g. moving directly from search snippet to report citation) is strictly prohibited.

```
+-----------------------------------------------------------------------------------------+
|                        RLAB-SYS-001 6-STAGE SCREENING PIPELINE                         |
+-----------------------------------------------------------------------------------------+
| [Stage 1: Records Retrieved]                                                            |
|  - Raw multi-source ingestion (Consensus, arXiv, Zotero, Crossref, Web)                 |
|  - Ingestion into evidence/records_raw.jsonl                                            |
+-------------------------------------------+---------------------------------------------+
                                            |
                                            v
+-------------------------------------------+---------------------------------------------+
| [Stage 2: Records Deduplicated]                                                         |
|  - Deterministic deduplication (Canonical DOI, arXiv ID, Normalized Title Levenshtein)   |
|  - Duplicate clustering & parent record resolution -> evidence/records_dedup.jsonl     |
+-------------------------------------------+---------------------------------------------+
                                            |
                                            v
+-------------------------------------------+---------------------------------------------+
| [Stage 3: Title & Abstract Screened]                                                    |
|  - Rapid eligibility filtering against pre-specified PICO/SPICE inclusion criteria       |
|  - Explicit exclusion logging with standardized reason code -> records_screened.jsonl   |
+-------------------------------------------+---------------------------------------------+
                                            |
                                            v
+-------------------------------------------+---------------------------------------------+
| [Stage 4: Full-Text Retrieved]                                                          |
|  - Canonical artifact acquisition (Open-Access PDF, arXiv LaTeX, publisher HTML)        |
|  - Inaccessible / paywalled sources logged to Unretrieved Register; no proxy claims     |
+-------------------------------------------+---------------------------------------------+
                                            |
                                            v
+-------------------------------------------+---------------------------------------------+
| [Stage 5: Full-Text Examined]                                                           |
|  - Deep section analysis: Methodology, Equations, Experimental Baseline, Hardware Spec  |
|  - Extraction of primary data points, verbatim quotes, and metric definitions           |
+-------------------------------------------+---------------------------------------------+
                                            |
                                            v
+-------------------------------------------+---------------------------------------------+
| [Stage 6: Included in Evidence Register]                                                |
|  - Assignment of locked SRC-XXX identifier in sources.json                              |
|  - Bidirectional foreign-key mapping to claim_evidence_matrix.csv                       |
|  - Tier 3/4 evidence validation complete                                                |
+-----------------------------------------------------------------------------------------+
```

### 3.1 Stage-by-Stage Specification & Rules

#### Stage 1: Records Retrieved (Identification)
- **Input**: Raw results from Consensus MCP (`mcp__consensus__search`), Zotero local database (`mcp__zotero__*`), arXiv API, Semantic Scholar API, and authenticated web extractions.
- **Requirement**: Records are appended to `projects/<PROJECT_ID>/evidence/records_raw.jsonl`. Each record must capture: raw title, all authors, publication date, container/venue, persistent identifier (DOI, arXiv ID, PubMed ID), source engine, and retrieval timestamp.

#### Stage 2: Records Deduplicated
- **Deduplication Algorithm**:
  1. *Exact Identifier Match*: Records sharing an identical normalized DOI (`https://doi.org/10.xxxx/...` stripped of case and URL prefixes) or identical arXiv identifier (`arXiv:YYMM.NNNNN`) are merged instantly.
  2. *Fuzzy Title & Author Matching*: For records lacking DOIs, compute normalized Levenshtein similarity on lowercased alphanumeric title strings. If normalized edit distance similarity $> 0.96$ and first author surname matches, records are clustered.
  3. *Parent Resolution*: The record with the richest metadata (giving priority to official publisher DOI over preprint) becomes the parent; secondary records are appended to an `aliases` array.
- **Output**: Cleaned records written to `records_dedup.jsonl`.

#### Stage 3: Title & Abstract Screened
- **Screening Protocol**: The research agent inspects the title and abstract against the workstream's pre-registered Inclusion/Exclusion (I/E) matrix.
- **Standardized Exclusion Reason Taxonomy**: Every excluded paper must be tagged with a controlled vocabulary reason code:
  - `EXC-01`: Out of domain / Irrelevant subject scope.
  - `EXC-02`: Incompatible hardware / environment (e.g. requires distributed 8xH100 cluster when scope is consumer local workstation).
  - `EXC-03`: Purely conceptual / Non-empirical opinion or marketing blog without reproducible benchmark methodology.
  - `EXC-04`: Obsolete baseline (superseded by modern standard, e.g. pre-transformer document parsing with unviable error rates).
  - `EXC-05`: Proprietary closed-source architecture with irreproducible evaluations.
  - `EXC-06`: Insufficient technical reporting (lacks hardware specs, batch sizes, or dataset provenance).
- **Output**: Appended to `records_screened.jsonl` with status `PASSED_TO_FULLTEXT` or `EXCLUDED_STAGE_3`.

#### Stage 4: Full-Text Retrieved (Availability Audit)
- **Retrieval Protocol**: Agents must obtain the complete primary text via:
  1. Direct Open-Access PDF / HTML resolution via DOI / unpaywall / arXiv.
  2. Zotero attachment extraction (`mcp__zotero__get_item_fulltext`).
  3. Web extraction of official technical documentation (`web_extract`).
- **Paywall & Failure Protocol**: If a full text is behind an insurmountable paywall and no author-archived preprint exists, the agent must log the record to `unretrieved_sources.json` with reason `PAYWALL_NO_PREPRINT`. **Strict Injunction**: It is strictly forbidden to cite paywalled papers for specific numerical metrics, benchmark tables, or hardware parameters when only the abstract was read.

#### Stage 5: Full-Text Examined (Deep Methodological Inspection)
- **Inspection Mandate**: Remediating Failure 07 and Failure 05 of RLAB-001, agents must read beyond the introduction and abstract. The agent must inspect:
  1. *Methodology / Formalism Section*: Extract exact mathematical definitions of metrics, equations, and algorithms (e.g. ALCE citation recall/precision formulas, RRF rank fusion constants).
  2. *Experimental Setup*: Verify dataset splits (PubTabNet, FinTabNet, MMLU, etc.), baseline comparisons, hardware configurations, and evaluation tool versions.
  3. *Limitation Disclosures*: Identify author-acknowledged failure modes, edge cases, and hardware bottlenecks.
- **Quality Scoring**: Full text is scored across four quality vectors: Methodological Rigor (1–5), Metric Reproducibility (1–5), Source Independence (1–5), and Relevance (1–5). Minimum total score of 14/20 required for inclusion.

#### Stage 6: Included & Registered in Master Source Register
- **Registration Execution**: The paper is formally admitted into `projects/<PROJECT_ID>/sources.json` and assigned the next immutable reference token (`SRC-XXX`).
- **Referential Lock**: The source ID is broadcast to all active stream workers. All subsequent references in worker findings, claim matrices, and consolidated reports must use this exact token.

---

## 4. Formal Research Saturation Criteria & Stopping Rules

Autonomous research agents frequently suffer from two opposing operational failures: **premature termination** (stopping after reading 2–3 superficial blog posts) or **unbounded sprawl** (continuously searching and accumulating hundreds of marginal papers without synthesizing). RLAB-SYS-001 establishes deterministic mathematical and qualitative stopping rules.

### 4.1 The Marginal Evidence Utility Metric ($M_u$)
For each active search stream $S_i$, the agent computes the marginal evidence utility across screening batches of size $B = 10$ records:

$$M_u = \frac{\Delta E_{new}}{B}$$

Where:
- $\Delta E_{new}$ is the number of newly discovered, previously unrecorded primary claims, empirical benchmark metrics, architectural patterns, or verified failure modes introduced by the batch.
- An evidence item is considered "new" only if it modifies a claim, resolves an uncertainty, introduces a competing hypothesis, or provides independent validation of a disputed assertion.

### 4.2 Tripartite Saturation Criteria
A research stream achieves **Formal Academic Saturation** if and only if all three of the following conditions are simultaneously met:

1. **Marginal Utility Threshold**: $M_u < 0.10$ across two consecutive screening batches (i.e. fewer than 1 new evidence item discovered per 10 screened candidates).
2. **Taxonomic Completeness (Concept Matrix Closure)**: 100% of the technical sub-dimensions identified in the project brief have at least two independent Tier-3 primary sources supporting them, with zero unresolved contradictions.
3. **Citation Network Closure**: Forward and backward citation chaining across the top 5 seminal papers in the workstream yields a citation graph where $\ge 85\%$ of referenced works have already been screened or evaluated in the lab's register.

### 4.3 Mandatory Stopping Documentation
When saturation is declared, the researcher must record a Saturation Audit Entry in their findings document:

```markdown
### Saturation Declaration: Workstream 02 (Document Ingestion)
- **Total Records Screened**: 64
- **Total Included Sources**: 11 (SRC-004 through SRC-014)
- **Terminal Marginal Utility ($M_u$)**: 0.05 (1 new datum across last 20 screened papers)
- **Concept Coverage**: 4/4 sub-dimensions verified (Layout Analysis, OCR Throughput, Table Structure, Memory Scaling)
- **Citation Network Overlap**: 88.4% circularity observed in backward chaining from Docling (CVPR 2022 / arXiv:2408.09869)
- **Stopping Decision**: Saturation Achieved. Transitioning to synthesis.
```

---

## 5. Systematic Search Expansion & Chaining Strategies

To ensure literature surveys do not suffer from search engine ranking bias or keyword blind spots, researchers must execute structured expansion protocols.

```
                     +--------------------------+
                     |   Seed Seminal Papers    |
                     | (Identified in Stage 1)  |
                     +------------+-------------+
                                  |
          +-----------------------+-----------------------+
          |                                               |
          v                                               v
+-------------------+                           +-------------------+
| Backward Chaining |                           | Forward Chaining  |
| (Ancestry Search) |                           | (Descendant Search)|
+---------+---------+                           +---------+---------+
          |                                               |
          | * Inspect reference list                      | * Query Semantic Scholar/OpenAlex
          | * Locate foundational theories                 | * Locate follow-up replications
          | * Trace historical equations                  | * Discover benchmark rebuttals
          |                                               |
          +-----------------------+-----------------------+
                                  |
                                  v
                     +--------------------------+
                     | Semantic Concept Chaining |
                     |  & Author/Lab Tracking   |
                     +--------------------------+
```

### 5.1 Backward Citation Chaining (Ancestry Search)
- **Protocol**: Take the top 3 most authoritative papers included in Stage 5. Inspect their bibliography and related work sections.
- **Objective**: Identify the foundational mathematical formulations, initial dataset definitions, and primary algorithms that modern systems build upon (e.g. tracing RRF back to Cormack et al., SIGIR 2009; tracing TableFormer back to Nassar et al., CVPR 2022).
- **Execution**: Retrieve candidate titles and DOIs from the reference list and feed them into the Stage 1 intake queue.

### 5.2 Forward Citation Chaining (Descendant Search)
- **Protocol**: For seminal papers published 1–3 years prior, query citation indices to discover all recent papers that have cited them.
- **Objective**: Discover modern replications, performance rebuttals, edge-case disclosures, and advanced successor architectures (e.g. querying works citing Karpukhin et al. DPR to find modern hybrid late-interaction or ColBERT-v2 developments).
- **Tool Implementation**: Execute Consensus MCP or Semantic Scholar API queries with `citation_min` and targeted year filters ($Year \ge Year_{seed}$).

### 5.3 Semantic Concept & Terminology Chaining
- **Protocol**: Academic disciplines often describe identical computer engineering phenomena using disparate vocabularies. Agents must systematically map and execute query variants across lexical boundaries:
  - *Example Boundary*: Computer Vision ("Document Layout Analysis", "Visual Information Extraction") vs. NLP ("Multimodal RAG Ingestion", "Document Question Answering").
  - *Execution*: Formulate cross-disciplinary Boolean search strings combining synonyms with strict logical grouping:
    `("table recognition" OR "table structure extraction" OR "TEDS") AND ("PDF parsing" OR "layout transformer")`

### 5.4 Author, Laboratory, and Registry Tracking
- **Protocol**: Track authoritative academic research groups, foundational software maintainers, and institutional industry labs known for reproducible research in the target domain.
- **Mandatory Tracking Targets**:
  - *Corporate Research Labs*: IBM Research (Docling), Meta FAIR, Google Research, Microsoft Research.
  - *Academic Groups*: Stanford CRFM, CMU LTI, BAAI (Beijing Academy of Artificial Intelligence - BGE models).
  - *Open Source Project Registries*: Canonical GitHub releases, official developer changelogs (e.g. Zotero Core Git tags on GitHub, SQLite official changelog, NVIDIA CUDA Toolkit release notes).

---

## 6. Model Context Protocol (MCP) & Discovery Tool Guidelines

RLAB-SYS-001 researchers possess three primary categories of discovery tools. Each tool has strict operational parameters, advantages, and boundaries.

### 6.1 Consensus MCP (`mcp__consensus__search`)
- **Role**: Primary academic discovery engine accessing 400M+ peer-reviewed papers, Semantic Scholar, OpenAlex, and PubMed.
- **Best Practices & Operational Directives**:
  1. *Academic Terminology*: Formulate queries using formal academic terminology rather than conversational language. Use specific terms like `"tree edit distance"`, `"reciprocal rank fusion"`, `"kv cache memory allocation"`.
  2. *Query Breadth Optimization*: To avoid token waste and rate limits from dozens of tiny queries, set `page_size=50` to `page_size=100` for scoping reviews rather than multiple successive requests of 10.
  3. *Filtering Directives*:
     - When establishing theoretical foundations: set `exclude_preprints=true`, `sjr_max=1` (Q1 top journals) or `sjr_max=2`.
     - When investigating cutting-edge AI breakthroughs (which often circulate on arXiv months before formal conference proceedings): set `exclude_preprints=false`, `domain="cs"`.
     - When evaluating study methodology: set `study_types=["bench experiment", "meta-analysis", "systematic review"]`.
  4. *Full-Text Chunk Utilization*: When `include_full_text_chunks=true` returns open-access excerpts, inspect the chunk text directly for exact parameter values, but verify the paper's overarching methodology before citing broader claims.

### 6.2 Zotero MCP (`mcp__zotero__*`)
- **Role**: Institutional Reference Authority, local bibliography repository, and full-text document inspection.
- **Operational Procedures**:
  1. *Metadata Reconciliation (`mcp__zotero__get_item_metadata`)*: Call before adding or verifying any source in `sources.json`. Extract canonical BibTeX, DOI, verified publication year, and exact author list. Eliminates Failure 03 (wrong publication dates/authors).
  2. *Deep Full-Text PDF Inspection (`mcp__zotero__get_item_fulltext`)*: Mandatory tool for Stage 5 examination. For any paper indexed in the lab's Zotero library, read the experimental and methodology pages directly from the attached PDF. Use `zotero_read_pdf_pages` to navigate specifically to the "Experiments", "Results", and "Limitations" sections.
  3. *Automated CSL Bibliography Generation (`mcp__zotero__export_bibliography`)*: Use Zotero's CSL engine (`style="apa"` or `"ieee"`) to produce reference lists for final deliverables, ensuring zero typographical syntax errors in bibliography sections.
  4. *Structured Field Queries (`mcp__zotero__zotero_advanced_search`)*: Search across collection keys, publication tags (e.g. `tag="peer-reviewed"`), and dateAdded timestamps.

### 6.3 Web Search & Extraction (`web_search`, `web_extract`, `browser_exec`)
- **Role**: Canonical URL resolution, live technical specification verification, official software changelog auditing, and hardware vendor whitepaper retrieval.
- **Operational Directives**:
  1. *HTTP 200 & Canonical URL Resolution*: Never guess a URL or copy a broken link from secondary blog references. Every URL entered into `sources.json` must be resolved and confirmed live. For academic papers, prefer the persistent DOI resolver URL (`https://doi.org/...`) or canonical arXiv abstract link (`https://arxiv.org/abs/...`).
  2. *Official Documentation over Secondhand Blogs*: When researching software behavior (e.g. Win32 file sharing, SQLite WAL concurrency, Zotero local HTTP endpoints), query official documentation roots (`learn.microsoft.com`, `sqlite.org`, `zotero.org/support/dev/`) rather than Medium, Dev.to, or StackOverflow snippets.
  3. *Web Extraction Budgeting*: `web_extract` returns clean markdown with a default 15,000 character budget. For large technical manuals, paginate systematically using `read_file` on the saved full text path rather than repeatedly re-fetching the URL.

---

## 7. Multi-Source Evidence Synthesis & Epistemic Calibration

Gathering sources is merely the foundation; the core scientific deliverable is the rigorous synthesis of findings. RLAB-SYS-001 establishes an epistemic hierarchy and triangulation protocol to eliminate bias, hallucination, and metric conflation.

### 7.1 The 6-Tier Source Credibility Hierarchy
Every source admitted into `sources.json` must be assigned a strict `source_type` attribute. Claims in research reports are bound by the authority ceiling of their source tier:

```
+-----------------------------------------------------------------------------------------+
|                        RLAB-SYS-001 SOURCE CREDIBILITY TIERS                           |
+------+-----------------------------------+----------------------------------------------+
| Tier | Source Category                   | Evidential Authority & Admissibility Scope   |
+------+-----------------------------------+----------------------------------------------+
| T-1  | Peer-Reviewed Academic Literature | Gold standard for algorithms, theoretical    |
|      | (Conferences: SIGIR, EMNLP, CVPR, | bounds, comparative accuracy, and formal     |
|      | ICLR, AAAI; Q1/Q2 Journals)       | evaluation metrics (TEDS, nDCG, F1).         |
+------+-----------------------------------+----------------------------------------------+
| T-2  | Academic Preprints with Verified  | Admissible for cutting-edge developments     |
|      | Open-Source Code (arXiv 2024-2026)| (< 12 months); must be explicitly marked as  |
|      |                                   | preprint; code must be publicly verified.    |
+------+-----------------------------------+----------------------------------------------+
| T-3  | Official Technical Specifications | Authoritative for system architecture, APIs, |
|      | & Primary Maintainer Docs (NVIDIA,| kernel behavior, hardware registers, and     |
|      | Microsoft, SQLite, Zotero Core)   | official library version releases.           |
+------+-----------------------------------+----------------------------------------------+
| T-4  | Government & Regulatory Standards | Authoritative for legal compliance, data     |
|      | (NIST, W3C, ISO, EU AI Act)       | provenance ontologies (PROV-O), and safety.  |
+------+-----------------------------------+----------------------------------------------+
| T-5  | Independent Benchmark Whitepapers | Admissible only for empirical pipeline data; |
|      | & Reproducible Industrial Reports | must disclose commercial affiliation; cannot |
|      |                                   | be cited as universal theoretical proof.     |
+------+-----------------------------------+----------------------------------------------+
| T-6  | Vendor Marketing, Blogs, and User | Strictly anecdotal. Admissible only as      |
|      | Discussions (Reddit, Medium)      | qualitative user experience; forbidden from  |
|      |                                   | supporting core technical performance claims.|
+------+-----------------------------------+----------------------------------------------+
```

### 7.2 Evidence Triangulation Protocol
No critical technical recommendation or architecture sizing parameter may rest upon a single source. Triangulation across three orthogonal viewpoints is mandatory:

1. **Theoretical / Academic Grounding (Tier 1/2)**: Proven algorithmic correctness and peer-reviewed baseline comparisons.
2. **Official Engineering Specifications (Tier 3)**: Documented hardware memory bandwidth, API constraints, and OS kernel behaviors.
3. **Empirical Benchmarks & Execution Physics**: Reproducible latency, throughput, and memory consumption measured under explicit operational conditions.

*Example of Proper Triangulation (remediating RLAB-001 Hardware Sizing)*:
- *Tier 1*: Paper establishing model parameter footprint and KV cache memory scaling equation (e.g. Qwen 2.5 architecture paper).
- *Tier 3*: Official NVIDIA technical specification establishing RTX 4090 memory capacity (24 GB GDDR6X) and PCIe bandwidth.
- *Empirical Math*: Explicit calculation of Windows DWM VRAM reservation (0.8–1.5 GB), context token buffer, and quantization multiplier proving fit or spillover.

### 7.3 Contradiction Handling & Discrepancy Deconstruction
When two credible sources disagree (e.g. Source A claims PyMuPDF achieves 25 pages/sec; Source B claims 2.1 pages/sec on ExtractBench):
1. **Do Not Conceal or Average**: It is an institutional violation to silently split the difference or ignore a contradiction.
2. **Deconstruct Methodological Differences**: The researcher must inspect the experimental parameters of both studies:
   - What document types were evaluated? (Simple digital text vs. scanned dual-column financial tables with vector paths).
   - What hardware was used? (Server Xeon CPU vs. laptop Core i7).
   - What conversion pipeline was invoked? (Raw text extraction vs. full visual layout reconstruction with PyMuPDF4LLM).
3. **Document in the Contradictions Register**: The findings document must present both metrics, explain the root cause of the divergence, and state the exact operational conditions under which each metric holds true.

### 7.4 Epistemic Calibration & The Four-Tier Truth Classification
To ensure that claims in deliverables match verified reality, every assertion in findings and reports must be tagged with its epistemic classification:

- **Verified Fact (Tier 3/4)**: Directly backed by primary empirical data or official specification with exact span citations and closed-form mathematical reproduction.
- **Supported Inference**: A logical conclusion derived from multiple verified facts, where the deduction is explicitly detailed.
- **Scenario Estimate**: A calculated projection based on stated assumptions, parameterized formulas, and clear boundary conditions.
- **Hypothesis**: An unverified proposition or potential architectural optimization requiring future empirical validation.

---

## 8. Data Structures, Schemas, and Automated Verification Gates

To guarantee 100% referential integrity across the Lab's deliverables, RLAB-SYS-001 replaces loose markdown citations with machine-enforceable data schemas and deterministic validation scripts.

### 8.1 Master Source Register Schema (`sources.json`)
Every project must maintain a single, synchronized `sources.json` file. Subagents must never invent ad-hoc source IDs in private files.

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "project_id": "RLAB-001",
  "version": "1.2.0",
  "last_updated_utc": "2026-11-23T04:30:00Z",
  "sources": [
    {
      "source_id": "SRC-004",
      "citekey": "nassar2022tableformer",
      "title": "TableFormer: Table Structure Understanding with Transformers",
      "authors": ["Ahmed Nassar", "Nikolaos Livathinos", "Maksym Lysak", "Peter Staar"],
      "publication_date": "2022-06-19",
      "container_title": "Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)",
      "source_type": "peer_reviewed_academic",
      "doi": "10.1109/CVPR52688.2022.00165",
      "url": "https://doi.org/10.1109/CVPR52688.2022.00165",
      "open_access_pdf_url": "https://openaccess.thecvf.com/content/CVPR2022/papers/Nassar_TableFormer_Table_Structure_Understanding_With_Transformers_CVPR_2022_paper.pdf",
      "peer_reviewed": true,
      "quality_score": 19,
      "verified_metrics": [
        {
          "metric_name": "TEDS-struct",
          "dataset": "PubTabNet",
          "value": "0.952",
          "methodology_note": "Tree-Edit-Distance-based Similarity evaluating HTML structural tree tokens"
        }
      ],
      "relevant_claims": ["CLM-004", "CLM-012"],
      "limitations": "High computational overhead during autoregressive bounding box regression."
    }
  ]
}
```

### 8.2 Claim-Evidence Cross-Verification Matrix (`claim_evidence_matrix.csv`)
Every factual claim in the consolidated report must trace bidirectionally to `claim_evidence_matrix.csv`. Mandatory column format:

```csv
claim_id,report_section,claim_text,claim_type,source_ids,exact_verbatim_quote_or_spec,verification_tier,audit_status
CLM-004,Section 3.2,"Docling leverages TableFormer which achieved 0.952 TEDS-struct on PubTabNet",Verified Fact,SRC-004,"TableFormer achieves 95.2 TEDS-struct score on PubTabNet test set",Tier 3,VERIFIED_PASSED
CLM-008,Section 4.1,"Win32 ERROR_SHARING_VIOLATION occurs when CreateFileW dwShareMode excludes concurrent readers",Verified Fact,SRC-022,"If this parameter is zero and CreateFile succeeds, the file or device cannot be shared...",Tier 4,VERIFIED_PASSED
```

### 8.3 PRISMA Flow Tracking Data Structure (`prisma_flow.json`)
To generate verifiable PRISMA flow diagrams, the research environment must maintain the state metrics:

```json
{
  "identification": {
    "databases": {
      "consensus_mcp": 142,
      "arxiv_api": 68,
      "zotero_library": 24,
      "web_search": 35
    },
    "total_records_retrieved": 269
  },
  "deduplication": {
    "duplicates_removed": 84,
    "records_screened": 185
  },
  "screening": {
    "records_excluded_title_abstract": 112,
    "exclusion_reasons": {
      "EXC-01": 45,
      "EXC-02": 22,
      "EXC-03": 28,
      "EXC-04": 11,
      "EXC-05": 4,
      "EXC-06": 2
    },
    "full_texts_sought": 73
  },
  "full_text_retrieval": {
    "full_texts_retrieved": 68,
    "full_texts_not_retrieved_paywall": 5
  },
  "eligibility_examination": {
    "full_texts_examined": 68,
    "full_texts_excluded_after_examination": 38,
    "studies_included_in_synthesis": 30
  }
}
```

### 8.4 Automated Referential Integrity Test Suite (`validate_methodology.py`)
The lab's CI/CD gating pipeline must automatically execute pre-publication validation testing:
- **Test `EVAL-MET-01` (Referential Integrity Gate)**: Parses all markdown report files for citation tokens matching `\[SRC-[0-9]{3}\]`. Asserts that every token exists in `sources.json`. Fails if any orphan or mismatched ID exists.
- **Test `EVAL-MET-02` (URL Liveness & DOI Resolver Test)**: Issues automated asynchronous HTTP HEAD requests to all registered URLs and DOIs. Flags any non-200 response or infinite redirect loop.
- **Test `EVAL-MET-03` (Metric Integrity Check)**: Regular expression scan searching for banned metric conflations (e.g. `TableFormer.*F1` or `PubTabNet.*F1`) and asserts that table structure models use TEDS.
- **Test `EVAL-MET-04` (Claim Matrix Alignment)**: Verifies that 100% of claims listed in `claim_evidence_matrix.csv` match text spans in `report.md` and correspond to valid source records.

---

## 9. Actionable Guidelines for Stream Researchers and Reviewers

### 9.1 Rules for Temporary & Specialist Researchers
1. **Own Your Assigned Document**: Write strictly to your assigned findings artifact (`findings_<worker_name>.md`). Never attempt to edit another worker's document or prematurely write to `report.md`.
2. **Log Search Queries Immediately**: Whenever you execute a query via Consensus MCP or Web Search, append the search parameters, rationale, and yield to your search log.
3. **Do Not Synthesize from Abstracts**: When citing benchmark results or architectural trade-offs, read the experimental setup in full text. If full text is unavailable, document the paper as an exploratory reference and do not make definitive empirical claims.
4. **Respect the Metric Lexicon**: Never substitute an intuitive metric label for a formal domain metric (e.g. do not label normalized Discounted Cumulative Gain [nDCG] or TEDS as "accuracy" or "F1").

### 9.2 Rules for Independent Peer Reviewers
1. **Active Fact-Checking Mandate**: Remediating Failure 06, reviewers are strictly forbidden from rejecting claims based on internal parametric memory cutoffs. Every factual objection must cite a live primary URL, official documentation page, or peer-reviewed publication.
2. **Audit Primary Full Texts**: The reviewer must randomly sample $\ge 25\%$ of cited sources and independently inspect the underlying PDF/spec to confirm that the text in the report accurately represents the primary author's experimental findings.
3. **Enforce Severity Taxonomy**: Classify all critique items strictly as CRITICAL, HIGH, MEDIUM, or LOW per `AGENTS.md` § 8, providing an actionable remediation path for each item.

---

## 10. Conclusion and Implementation Roadmap for RLAB-SYS-001

The implementation of this academic methodology standard transforms the Hermes Research Lab from a collection of ad-hoc conversational agents into an elite, institutional-grade scientific research engine. By enforcing PRISMA-compliant search logs, multi-stage screening state machines, formal saturation thresholds, tool-specific operational guidelines, and automated referential validation gates, future lab deliverables will achieve complete factual grounding, zero citation drift, and unassailable academic credibility.

*End of Specification RLAB-SYS-001-SPEC-MET02.*
