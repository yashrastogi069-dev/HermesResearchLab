# Institutional Case Study & Postmortem: Project RLAB-001

**Project ID**: RLAB-SYS-001-CS01  
**Target Document**: `SYSTEM/CASE_STUDIES/RLAB-001_POSTMORTEM.md`  
**Author**: Research Director (@research-head)  
**Historical Case Subject**: Project RLAB-001 (*Local-First AI Research and Knowledge Management Systems*, v1.0, v1.1, v1.1.1)  
**Canonical Workspace**: `C:/Users/win 10/HermesResearchLab`  
**Date**: November 23, 2026  
**Classification**: Institutional System Engineering Audit  

---

## 1. Executive Summary & Purpose of Audit

Project RLAB-001 was the foundational multi-agent research investigation undertaken by the Hermes Research Lab. While it successfully surveyed the technical landscape of local-first retrieval-augmented generation (RAG), academic literature management, embedded vector databases, and document ingestion pipelines, its iterative evolution (from v1.0 draft to v1.1 audit and v1.1.1 reconciliation) exposed severe systemic, cognitive, architectural, and procedural vulnerabilities.

The purpose of this institutional postmortem is **not** to rewrite the RLAB-001 report. Rather, it treats RLAB-001 as a diagnostic pathology case study to uncover the institutional root causes that allowed technical errors, metric conflations, hardware sizing fallacies, source register corruptions, and operating system folklore to enter initial deliverables and survive through peer review cycles.

Every documented failure is deconstructed across six analytical dimensions:
1. **What Happened**: Concrete empirical manifestation in the deliverables.
2. **Why It Happened**: Underlying systemic, tooling, or cognitive root cause.
3. **Detection Stage**: The exact lifecycle gate where the failure should have been intercepted.
4. **Responsible Agent/Process**: Breakdown of role accountability.
5. **Preventive Control**: Structural mechanism designed into RLAB-SYS-001.
6. **Verification & Testing**: Automated test or audit procedure proving the control works.

---

## 2. Four-Tier Truth Classification Framework

A critical meta-lesson from RLAB-001 is that verbal assertions of correction do not equal verified reality. RLAB-SYS-001 introduces a mandatory 4-tier truth classification applied to all historical and future research findings:

1. **Tier 1 — Claimed Correction (Log Entry Only)**: An issue is noted as "fixed" or "resolved" in a markdown correction log or chat turn, but without verifiable deliverable synchronization.
2. **Tier 2 — Implemented Deliverable Text**: The wording inside the primary report has been physically patched, but supporting evidence, bibliography, and data matrices remain unadjusted.
3. **Tier 3 — Evidence-Verified Finding**: The claim is directly supported by verified, primary source material (official documentation, peer-reviewed paper text, or verified hardware specification) with exact span citations.
4. **Tier 4 — Reproducible & Cross-Document Reconciled**: The claim is mathematically reproducible from supplied equations, verified against runtime physics, and synchronized with 100% referential integrity across the report text, source register (`sources.json`), claim matrix (`claim_evidence_matrix.csv`), and benchmark cards (`benchmark_cards.md`).

---

## 3. Comprehensive Itemized Postmortem of 25 Systemic Failures

### Failure 01: Source IDs Pointing to Unrelated References & Cross-Index Pollution
- **What Happened**: In `report_v1.1.md` (§ 3, § 6) and `claim_evidence_matrix.csv`, citations referred to `SRC-006` as "Sparser-Better RAG", `SRC-007` as "HippoRAG", and `SRC-008` as "Corrective RAG". However, the authoritative `sources.json` defined `SRC-006` as *Ragas* (EACL 2024), `SRC-007` as *ARES* (NAACL 2024), and `SRC-008` as *Interplay of Memory* (EMNLP 2024). Hardware claims (CLM-008, CLM-009) were arbitrarily mapped to unrelated software papers (SRC-019, SRC-017).
- **Why It Happened**: Decentralized citation generation. Subagents invented ad-hoc reference IDs during drafts without a centralized, synchronized lock on `sources.json`. Synthesis merged text from working drafts without validating foreign key relationships against the JSON master register.
- **Detection Stage**: Stage 5 (Consolidation) and Stage 6 (Peer Review).
- **Responsible Agent/Process**: Research Director (Consolidation) & Subagent Stream Authors.
- **Preventive Control**: Centralized Reference Authority. Dedicated Research Librarian (`@research-librarian`) or deterministic schema pre-check script (`validate_citations.py`) that strictly enforces referential integrity between report citation tokens (`[SRC-XXX]`), `sources.json`, and `claim_evidence_matrix.csv`. Publication gate fails if an unresolved or colliding foreign key exists.
- **Verification Test**: Test `EVAL-001` (Referential Integrity Gate): Automatically parses all markdown citation tokens, verifies exact schema agreement with `sources.json`, and asserts zero semantic drift.

### Failure 02: Incorrect and Broken Canonical URLs
- **What Happened**: Several sources in the bibliography contained outdated repository links, truncated arXiv URLs, or generic landing page URLs rather than canonical persistent identifiers (DOIs, arXiv abstract links, or official documentation roots).
- **Why It Happened**: Workers copied URLs from secondary blog mentions or conversational AI memory rather than fetching and verifying the live HTTP 200 response of the canonical landing page.
- **Detection Stage**: Stage 4 (Evidence Collection) & Gate 3 (Evidence Integrity).
- **Responsible Agent/Process**: Evidence Collection Workers (Researchers A, B, C).
- **Preventive Control**: Mandatory HTTP HEAD/GET automated verification for all URLs entering `sources.json`. Every academic source must record a verified DOI resolver link (`https://doi.org/...`) or canonical arXiv URL (`https://arxiv.org/abs/...`).
- **Verification Test**: Test `EVAL-002` (URL Liveness & Canonical Resolution): Automated script asserts HTTP status 200 and matches page metadata against registered title.

### Failure 03: Wrong Publication Dates and Author Metadata
- **What Happened**: arXiv preprints submitted in late 2025 (e.g. arXiv:2509.19376, Matthew Grofsky) were assigned anachronistic publication dates (e.g., 2024) in `sources.json`. Other papers had incomplete author listings or confused conference presentation years with initial preprint upload dates.
- **Why It Happened**: Failure to parse official BibTeX records directly from DOI/arXiv APIs. Workers guessed dates from surrounding secondary article text.
- **Detection Stage**: Stage 4 (Evidence Collection) & Gate 3 (Evidence Integrity).
- **Responsible Agent/Process**: Senior Researcher / Collection Subagents.
- **Preventive Control**: Automated bibliographic metadata extraction via Crossref, Semantic Scholar, or arXiv API. Manual date entry is strictly prohibited for indexed academic literature; dates must match the primary publisher copyright or preprint timestamp.
- **Verification Test**: Test `EVAL-003` (Bibliographic Metadata Reconciliation): Compares registered publication dates and first authors against live Crossref/arXiv API records.

### Failure 04: Conflation of Peer-Reviewed Literature with Preprints and Vendor Whitepapers
- **What Happened**: An industry whitepaper by Digital Applied (Jan 2026, evaluating 250 proprietary documents) and an informal marketing blog by Intuz (2024) were cited alongside rigorous peer-reviewed papers from ACM SIGIR, EMNLP, CVPR, and AAAI without explicit source-type segregation.
- **Why It Happened**: Lack of an explicit, taxonomy-enforced source hierarchy during the intake and synthesis phases. All search results returning markdown snippets were treated as equivalent "citations".
- **Detection Stage**: Stage 5 (Consolidation) & Stage 8 (Final Report).
- **Responsible Agent/Process**: Research Director (Synthesis).
- **Preventive Control**: Mandatory 6-tier source classification in `sources.json` (`peer_reviewed_academic`, `academic_preprint`, `official_technical_spec`, `government_regulatory`, `industry_benchmark_whitepaper`, `vendor_marketing_or_informal`). Non-peer-reviewed claims cannot be cited as generalized academic proof.
- **Verification Test**: Test `EVAL-004` (Source Hierarchy Audit): Scans deliverable claims to ensure no vendor whitepaper or preprint is classified as peer-reviewed evidence.

### Failure 05: Metric Conflation (TEDS vs. Classification F1)
- **What Happened**: The master report repeatedly claimed Docling's TableFormer achieved "94% F1 table accuracy" across PubTabNet and FinTabNet.
- **Why It Happened**: Workers unfamiliar with document layout analysis conflated discrete classification F1 (precision/recall harmonic mean) with Tree-Edit-Distance-based Similarity (TEDS), which measures tree-structure edit distance over HTML/DOM representations. The underlying CVPR 2022 paper (Nassar et al.) evaluated TEDS-struct and TEDS-full, never classification F1.
- **Detection Stage**: Stage 6 (Peer Review) & Gate 4 (Analytical Quality).
- **Responsible Agent/Process**: Subagent Stream A (Author) & Initial Peer Reviewer (Failed to catch in v1.0).
- **Preventive Control**: Metric Verification Policy: Every quantitative metric cited must include its formal definition, evaluation dataset, and measurement methodology. Disallow bare percentages without metric tags.
- **Verification Test**: Test `EVAL-005` (Metric Grounding Check): Audits document extraction sections for invalid metric labels (e.g., F1 for table tree structures).

### Failure 06: Incorrect Zotero Release Timeline & Reviewer Cutoff Hallucination
- **What Happened**: The v1.0 report draft cited Zotero 10+. The preliminary peer reviewer rejected this as an "LLM hallucination", claiming Zotero 7 was the only existing version based on an internal mid-2024 training cutoff. Post-publication audit revealed that Zotero 10.0 was officially released on August 17, 2026 (Firefox 140 ESR baseline).
- **Why It Happened**: The peer reviewer relied on its internal parametric memory cutoff instead of querying live primary sources (official Zotero changelog/git tags). The author had failed to provide the direct release URL, allowing the reviewer to dismiss a verified fact.
- **Detection Stage**: Stage 6 (Peer Review) & Stage 7 (Revision).
- **Responsible Agent/Process**: Peer Reviewer (Unverified objection) & Subagent Stream C (Missing primary URL).
- **Preventive Control**: Reviewer Fact-Checking Protocol: Peer reviewers are strictly forbidden from rejecting factual claims based solely on internal cutoff knowledge without executing an active search or tool lookup against official primary documentation.
- **Verification Test**: Test `EVAL-006` (Reviewer Objection Verification): Verifies that all reviewer objections cite external primary evidence before triggering report revisions.

### Failure 07: Incomplete ALCE Citation Evaluation Metric Formalization
- **What Happened**: Citations to Gao et al. (EMNLP 2023, ALCE) in early drafts described citation recall and precision vaguely without defining the entailment model, concatenation logic, or passage leave-one-out mechanics.
- **Why It Happened**: Abstract-level reading. Researchers read only the paper's abstract and introduction rather than the formal methodology section defining $\phi(\text{concat}(C_i), s_i)$.
- **Detection Stage**: Stage 4 (Evidence Collection) & Stage 5 (Consolidation).
- **Responsible Agent/Process**: Senior Researcher / Academic Subagent.
- **Preventive Control**: Primary Source Full-Text Mandate: For core theoretical or benchmark frameworks, researchers must examine the methodology/formalism section and record the exact mathematical formulation before citing.
- **Verification Test**: Test `EVAL-007` (Benchmark Formulation Inspection): Checks that algorithmic and evaluation frameworks contain explicit mathematical specifications.

### Failure 08: SQLite Concurrency vs. Windows Handle Sharing Conflation
- **What Happened**: Report drafts attributed database locking failures on Windows to "NTFS mandatory file locking" and recommended setting SQLite `busy_timeout = 30000` to resolve `WinError 32` (`ERROR_SHARING_VIOLATION`).
- **Why It Happened**: Conflation of operating system kernel file-handle mechanics with database application-layer concurrency. NTFS does not impose mandatory file locking; Win32 file sharing is controlled via `CreateFileW` flags (`FILE_SHARE_READ`). `SQLITE_BUSY` is an internal SQLite lock conflict managed by `busy_timeout`, whereas `WinError 32` is an OS-level sharing violation completely unaffected by SQLite pragmas.
- **Detection Stage**: Stage 6 (Peer Review) & Technical Audit.
- **Responsible Agent/Process**: Subagent Stream C (Author) & Research Director (Lack of OS validation).
- **Preventive Control**: Host Systems Engineering Standard: Technical architecture claims involving OS kernel primitives, filesystem semantics, and concurrency must be audited against official OS vendor documentation (e.g. Microsoft Learn Win32 API specification).
- **Verification Test**: Test `EVAL-008` (OS & Concurrency Semantics Audit): Verifies separation of Win32 handle sharing from SQLite byte-range lock mechanisms.

### Failure 09: Unsafe Assumptions Regarding Live SQLite Mirroring
- **What Happened**: Report v1.0 recommended an automated filesystem copy (`shutil.copy2`) of `zotero.sqlite` while Zotero was actively running.
- **Why It Happened**: Lack of database transactional knowledge. The author assumed a file copy is atomic, ignoring SQLite Write-Ahead Logging (WAL) mechanics where active frames reside in `zotero.sqlite-wal` and `zotero.sqlite-shm`, leading to torn pages and `SQLITE_CORRUPT`.
- **Detection Stage**: Technical Audit Sprint.
- **Responsible Agent/Process**: Subagent Stream C.
- **Preventive Control**: Standardized Database Protocol: Direct file manipulation of active relational databases is prohibited in agent workflows. Integrations must use official HTTP/IPC APIs, or transactional backup APIs (`sqlite3_backup_*` / `VACUUM INTO`).
- **Verification Test**: Test `EVAL-009` (Database Architecture Compliance): Scans architectural recommendations to ensure no direct filesystem copy of active databases is prescribed.

### Failure 10: NVIDIA GPU Specification Errors & VRAM Inadequacy
- **What Happened**: The NVIDIA RTX 4090 was repeatedly grouped into Tier 2 as a "16GB workstation GPU", and the RTX 6000 Ada was labeled as 24GB or 32GB.
- **Why It Happened**: Lack of empirical hardware specification lookup. The author relied on conversational pattern-matching where "4080 (16GB)" and "4090" were casually grouped into a generic modern GPU tier.
- **Detection Stage**: Stage 6 (Peer Review) & Stage 7 (Revision).
- **Responsible Agent/Process**: Subagent Stream B & Research Director.
- **Preventive Control**: Hardware Specification Register: All hardware profiles must reference canonical OEM specification sheets (e.g. NVIDIA architecture whitepapers). RTX 4090 = 24 GB GDDR6X; RTX 6000 Ada = 48 GB GDDR6 ECC.
- **Verification Test**: Test `EVAL-010` (Hardware Spec Verification): Automated check against OEM hardware specification lookup tables.

### Failure 11: Conflation of Model Download Size with Runtime VRAM Footprint
- **What Happened**: Early drafts claimed a 14B Q4_K_M model could run comfortably on an 8GB GPU, calculating memory solely as the model weight file size (~8.99 GB) and ignoring KV cache, activations, CUDA runtime, and OS display buffers.
- **Why It Happened**: Naive model evaluation. Workers treated GGUF file size on disk as the entire runtime memory footprint.
- **Detection Stage**: Technical Audit Sprint.
- **Responsible Agent/Process**: Subagent Stream B.
- **Preventive Control**: Mandatory Closed-Form VRAM Equation:
  $$\text{VRAM}_{\text{total}} = \text{VRAM}_{\text{weights}} + \text{VRAM}_{\text{KV}} + \text{VRAM}_{\text{embeddings}} + \text{VRAM}_{\text{DWM}} + \text{VRAM}_{\text{overhead}}$$
  No hardware tier recommendation can be published without completing this itemized calculation.
- **Verification Test**: Test `EVAL-011` (VRAM Arithmetic Validator): Verifies that every GPU sizing table balances against the closed-form VRAM formula with positive headroom.

### Failure 12: GraphRAG Indexing Token & Call Arithmetic Inconsistencies
- **What Happened**: Initial calculations for GraphRAG indexing varied wildly between 850 calls, 1,600 calls, and 2,075 calls, with indexing latency estimates fluctuating between 44 minutes and 11.5 hours without explicit corpus parameterization.
- **Why It Happened**: Undocumented baseline assumptions. Different subagents assumed different document counts (50 papers vs. 370 docs), different tokenization models (560k tokens vs. 750k tokens), and different chunk overlap factors without documenting their mathematical derivations.
- **Detection Stage**: Stage 6 (Peer Review) & Audit Reconcile Script.
- **Responsible Agent/Process**: Subagent Stream B & Subagent Stream C.
- **Preventive Control**: Parameterized Calculation Cards: Any end-to-end latency or throughput calculation must explicitly state Corpus Word Count, Token Count, Chunk Size ($C$), Overlap ($O$), Concurrency ($c$), LLM Latency per Call ($t$), and the resulting Total Call Count ($N$).
- **Verification Test**: Test `EVAL-012` (Arithmetic Determinism Check): Recomputes all pipeline latencies from declared base parameters.

### Failure 13: Conflation of Published External Benchmarks with Local Reproduction
- **What Happened**: Benchmark numbers from published papers (e.g. Docling's 95.4% TEDS on PubTabNet) were written in a manner that implied the Hermes Research Lab had reproduced the evaluation locally on Windows 11 hardware.
- **Why It Happened**: Ambiguous reporting language. Failure to clearly label the provenance and execution environment of benchmark data.
- **Detection Stage**: Stage 8 (Final Report) & Gate 7 (Publication Validation).
- **Responsible Agent/Process**: Research Director (Final Reporting).
- **Preventive Control**: Benchmark Provenance Tagging: Every benchmark figure must be explicitly tagged as `[PUBLISHED ACADEMIC BENCHMARK]`, `[VENDOR BENCHMARK]`, `[SIMULATED SCENARIO ESTIMATE]`, or `[LAB LOCALLY REPRODUCED]`.
- **Verification Test**: Test `EVAL-013` (Benchmark Provenance Audit): Asserts that all benchmark tables carry explicit execution provenance tags.

### Failure 14: Raw Parser Benchmarks Confused with End-to-End Extraction Speed
- **What Happened**: PyMuPDF was claimed to extract documents at "85 pages/second", while real-world evaluation on ExtractBench showed end-to-end markdown extraction across complex corpora achieved ~0.56 pages/second.
- **Why It Happened**: Conflation of low-level C text streaming (`page.get_text()`, 160–880 p/s) with structural layout analysis and markdown generation (`pymupdf4llm.to_markdown()`, 2.1–25 p/s), which drops further when OCR is required.
- **Detection Stage**: Technical Audit Sprint.
- **Responsible Agent/Process**: Subagent Stream A.
- **Preventive Control**: Pipeline Stage Disaggregation: Benchmarks must separate raw decode speed, layout analysis, OCR processing, and formatting overhead into discrete, measurable phases.
- **Verification Test**: Test `EVAL-014` (Ingestion Speed Categorization): Verifies that raw stream decode is never conflated with layout/OCR throughput.

### Failure 15: Unsupported Parent-Child Chunking Recall Generalizations
- **What Happened**: The report stated that hierarchical parent-child chunking achieved "84%–89% recall@5" as a general universal property of retrieval systems.
- **Why It Happened**: Uncritical citation of an industry whitepaper (Digital Applied, Jan 2026). The author failed to note that this result was obtained on a narrow corpus of 250 proprietary documents with synthetic QA pairs.
- **Detection Stage**: Stage 6 (Peer Review).
- **Responsible Agent/Process**: Subagent Stream A.
- **Preventive Control**: Contextual Qualification Rule: Any empirical metric derived from proprietary, synthetic, or non-public datasets must explicitly state corpus size, domain, and limitations, and cannot be generalized across open benchmarks.
- **Verification Test**: Test `EVAL-015` (Generalization Scope Audit): Flags claims of general performance that rest on bounded or proprietary datasets.

### Failure 16: Unsupported Late Chunking Architectural Generalizations
- **What Happened**: Late Chunking was recommended as a drop-in replacement across all RAG pipelines without noting its strict architectural prerequisite: token-level hidden state access from a local embedding model, making it incompatible with remote black-box embedding APIs.
- **Why It Happened**: High-level conceptual adoption without analyzing implementation dependencies.
- **Detection Stage**: Stage 6 (Peer Review) & Stage 7 (Revision).
- **Responsible Agent/Process**: Subagent Stream B.
- **Preventive Control**: Architectural Dependency Declaration: Any proposed technical component must include an explicit prerequisites matrix (e.g., local model access, specific API support, OS requirements).
- **Verification Test**: Test `EVAL-016` (Prerequisite Specification Check): Verifies that advanced model techniques document runtime requirements and API boundaries.

### Failure 17: Incomplete and Non-Traceable Search Methodology
- **What Happened**: RLAB-001 reported finding "27 sources", but provided no search log, query string records, screening counts, or documentation of excluded studies.
- **Why It Happened**: Absence of a systematic literature review standard. The Lab operated on ad-hoc search queries without preserving search provenance.
- **Detection Stage**: Gate 1 (Strategy) & Gate 2 (Acquisition).
- **Responsible Agent/Process**: Research Director & Senior Researcher.
- **Preventive Control**: PRISMA-S Search Accounting Standard: All deep and exhaustive projects must log: Query Strings, Search Engines/Databases, Execution Timestamps, Total Records Retrieved, Deduplication Results, Title/Abstract Screening, and Inclusion/Exclusion Counts.
- **Verification Test**: Test `EVAL-017` (Search Log Completeness): Asserts existence and mathematical consistency of the project screening flow.

### Failure 18: Weak Research Reproducibility & Missing Code Artifacts
- **What Happened**: Reconciliation across documents required ad-hoc python scripts (`reconcile_v1.1.1_final.py`) created post-facto during the audit, rather than automated validation suites integrated into the research workflow.
- **Why It Happened**: Tooling treated as an afterthought rather than a core infrastructure component.
- **Detection Stage**: Stage 11 (Retrospective).
- **Responsible Agent/Process**: Research Director.
- **Preventive Control**: Research Reproducibility Artifacts: Every research project must include reproducible scripts, calculation sheets, and automated schema validators as permanent deliverable assets under `projects/PROJECT_ID/audit/`.
- **Verification Test**: Test `EVAL-018` (Deliverable Reproducibility Check): Executes the project verification script and asserts zero exit errors.

### Failure 19: Correction Logs Disagreeing with Actual Deliverables (The "Fixed in Log" Myth)
- **What Happened**: `correction_log.md` documented corrections for CORR-01 through CORR-28, but inspection of `report_v1.1.md` revealed that several corrections (e.g., source re-indexing, ExtractBench page counts) were never actually applied to the deliverable text.
- **Why It Happened**: Disconnected editing workflows. The auditor logged the intention to fix an item, marked it "Resolved" in the log, but failed to execute the corresponding patch on the report file.
- **Detection Stage**: Independent Technical Reviewer (v1.1.1 Audit).
- **Responsible Agent/Process**: Technical Auditor & Research Director.
- **Preventive Control**: Bi-Directional Traceability Gate: Every correction log entry (`CORR-XXX`) must contain an exact line/diff reference in the deliverable file. An automated script verifies that the modified text matches the correction specification.
- **Verification Test**: Test `EVAL-019` (Correction Log Alignment Check): Confirms that every logged correction is physically present in the target deliverable.

### Failure 20: Retrospectives Retaining Rejected Recommendations
- **What Happened**: The project retrospective in `retrospective.md` retained outdated assertions from earlier working drafts even after the technical audit had refuted them.
- **Why It Happened**: Failure to execute a synchronization pass across all secondary artifacts during final project closure.
- **Detection Stage**: Gate 7 (Publication Validation).
- **Responsible Agent/Process**: Research Director.
- **Preventive Control**: Holistic Deliverable Sweep: Project closure requires synchronizing the retrospective, executive summary, benchmark cards, and methodology addenda before archiving.
- **Verification Test**: Test `EVAL-020` (Secondary Artifact Consistency Audit): Checks for contradictions between final reports and retrospective files.

### Failure 21: Reviewer Findings Not Propagated Across Every Deliverable
- **What Happened**: When the peer reviewer flagged that ExtractBench evaluated 4,869 pages (not 8,240 pages), the correction was applied to `benchmark_cards.md` but overlooked in the main body of `report_v1.1.md` (§ 4.1).
- **Why It Happened**: Manual find-and-replace across disjointed markdown files without an automated cross-document consistency validator.
- **Detection Stage**: Stage 6 (Peer Review v1.1.1).
- **Responsible Agent/Process**: Research Director.
- **Preventive Control**: Automated Multi-Document Fact Propagation: Key numerical facts and parameters are declared in a single project parameters file (`params.json`) and injected/validated across all documents.
- **Verification Test**: Test `EVAL-021` (Cross-Document Fact Consistency): Verifies that shared metrics (e.g. page counts, model sizes) are identical across all project markdown files.

### Failure 22: Confusion Between Local-First, Connected, Offline, and Air-Gapped Modes
- **What Happened**: The report marketed the architecture as "Local-First", but incorporated cloud LLM API calls, remote Consensus MCP calls, and unauthenticated network lookups without clearly defining operating boundaries.
- **Why It Happened**: Lack of an explicit threat model and architectural topology definition.
- **Detection Stage**: Stage 2 (Research Planning) & Technical Audit.
- **Responsible Agent/Process**: Research Director & Subagent Stream B.
- **Preventive Control**: Four-Tier Connectivity Taxonomy: System designs must explicitly differentiate: `Local-First (Hybrid Connected)`, `Local-Only (Zero External Network)`, `Offline (Cached)`, and `Air-Gapped (Isolated Hardware)`.
- **Verification Test**: Test `EVAL-022` (Network & Deployment Taxonomy Check): Validates that deployment modes are strictly defined with explicit network dependencies.

### Failure 23: Security Recommendations Made Without an Assessed Threat Model
- **What Happened**: Recommendations were made to add sweeping Windows Defender folder exclusions (`Add-MpPreference -ExclusionPath`) to improve I/O speed, creating dangerous workstation security vulnerabilities.
- **Why It Happened**: Performance optimization in a vacuum, ignoring basic endpoint security principles.
- **Detection Stage**: Technical Audit Sprint.
- **Responsible Agent/Process**: Subagent Stream C.
- **Preventive Control**: Security Impact Assessment: Any recommendation altering host security, firewall rules, or antimalware exclusions must include an explicit threat analysis and prefer zero-trust alternatives (e.g. process exclusions or ReFS Dev Drive).
- **Verification Test**: Test `EVAL-023` (Security & Privilege Boundary Audit): Rejects dangerous blanket system modifications in technical reports.

### Failure 24: File Hash Integrity Confused with Publisher Source Authenticity
- **What Happened**: Early discussions equated SHA-256 file hashes with proof of document factual authenticity.
- **Why It Happened**: Epistemological confusion. A cryptographic hash proves only that a file has not been altered since hashing (data integrity); it does not prove that the publisher is legitimate, the author is authentic, or the claims are true.
- **Detection Stage**: Stage 7 (Methodology Review).
- **Responsible Agent/Process**: Research Director.
- **Preventive Control**: Provenance Distinction Standard: Provenance documentation must formally separate Data Integrity (SHA-256 hashes), Source Identity (DOIs, verified domains, cryptographic signatures), and Claim Validity (peer review, independent replication).
- **Verification Test**: Test `EVAL-024` (Provenance Semantics Audit): Verifies correct technical categorization of hashing vs. authority.

### Failure 25: Researchers Reporting More Certainty Than Evidence Supports
- **What Happened**: Subagents presented single-paper findings, uncorroborated benchmarks, and preliminary whitepapers as settled engineering facts with high confidence.
- **Why It Happened**: Cognitive bias toward authoritative tone. Subagents optimized for confident prose rather than calibrated empirical precision.
- **Detection Stage**: Stage 6 (Peer Review) & Gate 4 (Analytical Quality).
- **Responsible Agent/Process**: Subagent Stream Authors & Senior Researcher.
- **Preventive Control**: Epistemic Calibration & Uncertainty Register: Every finding must be categorized as Verified Fact, Supported Inference, Scenario Estimate, or Hypothesis. Material uncertainties must be logged in a mandatory Uncertainty Register.
- **Verification Test**: Test `EVAL-025` (Uncertainty Disclosure Audit): Asserts presence of confidence bounds and limitation disclosures for all major technical claims.

---

## 4. Root-Cause Synthesis: Why Did These Failures Happen?

Deconstructing these 25 failures reveals five foundational organizational breakdowns:

```
+------------------------------------------------------------------------------------------------------+
|                                  ORGANIZATIONAL ROOT CAUSE TAXONOMY                                   |
+----------------------------+-------------------------------------------------------------------------+
| 1. Disconnected Data Architecture | No single source of truth; markdown text, JSON catalogs, and CSV  |
|                            | matrices drifted apart during asynchronous editing.                      |
+----------------------------+-------------------------------------------------------------------------+
| 2. Absence of Automated    | The Lab relied on human/LLM eyeball reviews. Without automated referential |
|    Verification Gates      | and mathematical sanity checks, subtle errors survived.                 |
+----------------------------+-------------------------------------------------------------------------+
| 3. Superficial Source      | Workers read snippets and abstracts instead of full texts, adopting       |
|    Examination             | secondary metric conflations without inspecting primary experimental    |
|                            | sections.                                                               |
+----------------------------+-------------------------------------------------------------------------+
| 4. Uncalibrated Reviewers  | Peer reviewers were not bound to primary evidence, leading to false-     |
|                            | positive objections based on outdated training cutoffs.                 |
+----------------------------+-------------------------------------------------------------------------+
| 5. Log-vs-Reality Drift    | Marking an issue "fixed" in a correction log was mistaken for actually  |
|                            | fixing the deliverable.                                                 |
+----------------------------+-------------------------------------------------------------------------+
```

---

## 5. Architectural Mandates for RLAB-SYS-001

To guarantee that these failures can never recur in future investigations, RLAB-SYS-001 must implement:
1. **Deterministic Automated Validation Suite**: A python validation engine enforcing 100% referential integrity across all project artifacts.
2. **Multi-Stage PRISMA Search Flow**: Mandatory logging of raw records, deduplicated records, screened abstracts, examined full texts, and included studies.
3. **8-Gate Quality Architecture**: Zero-tolerance release criteria where any unverified claim, unresolved review issue, or broken citation halts publication.
4. **Closed Mathematical & Physical Accounting**: Mandatory closed-form equations for all hardware, latency, and throughput claims.
5. **Active Peer Review Fact-Checking**: Requiring reviewers to ground objections in verifiable primary sources.

*End of Institutional Postmortem.*