# Comprehensive Institutional Review and Operating Architecture Proposal

**Document Reference**: `SYSTEM/PROPOSED_RESEARCHER_REVIEW.md`  
**Project ID**: RLAB-SYS-001 (Hermes Research Lab Operating System Engineering)  
**Author**: Senior Research Analyst (`@researcher`)  
**Target Recipient**: Research Director (`@research-head`)  
**Canonical Workspace**: `C:/Users/win 10/HermesResearchLab`  
**Date**: 2026-11-23  
**Status**: Authoritative Independent Critique and System Architecture Specification  

---

## 1. Executive Summary and Independent Stance

In accordance with the authoritative system-engineering assignment issued by the Research Director for Project RLAB-SYS-001, this report delivers an independent, objective evaluation of the Hermes Research Lab operating methodology, multi-agent coordination protocols, researcher tooling, and quality assurance frameworks.

As the permanent Senior Research Analyst (`@researcher`), my core mandate under `AGENTS.md` is to preserve empirical objectivity, challenge institutional assumptions, maintain strict evidentiary standards, and resist rubber-stamping proposals. A foundational meta-finding of this investigation is that the Lab has historically suffered from a significant divergence between **declared policy** (recorded in retrospectives, correction logs, and markdown guidelines) and **deterministic execution** (verified by automated runtime gates). While Project RLAB-001 (*Local-First AI Research and Knowledge Management Systems*) produced a valuable broad-brush survey, its development cycle revealed severe operational failure modes: decentralized identifier collision, metric conflation, ungrounded hardware sizing, operating system folklore, and uncalibrated peer reviews.

This document establishes a concrete architectural blueprint to eliminate these vulnerabilities permanently. Verbal declarations of rigorous research do not protect a multi-agent system from cognitive drift. Only closed-form mathematical equations, automated referential integrity gates, multi-stage PRISMA screening flows, and adversarial fact-checking protocols can ensure institutional trustworthiness.

---

## 2. Comprehensive Audit of Current Lab Methodology and AGENTS.md

### 2.1 Evaluated Strengths
1. **Clear Division of Architectural Roles**: `AGENTS.md` establishes a coherent conceptual separation of responsibilities among the Research Director (`@research-head`), Senior Research Analyst (`@researcher`), Librarian (`@research-librarian`), Reviewer (`@chief-reviewer`), and Technical Analyst (`@technical-quantitative-analyst`).
2. **Artifact Centricity**: By requiring deliverables to be grounded in isolated workstreams, shared source catalogs (`sources.json`), claim-evidence matrices (`claim_evidence_matrix.csv`), and structured markdown reports, the Lab prevents context-window saturation and ephemeral hallucination.
3. **Deconstruction of the 3-Agent Fallacy (PROP-001)**: The formal transition from an arbitrary 3-subagent habit to an adaptive 4-tier sizing framework represents a vital step toward matching agent resources to domain complexity.

### 2.2 Blind Spots and Operational Vulnerabilities
1. **Decoupled Data Architecture and Lack of Machine Enforcement**: `AGENTS.md` mandates that citations match `sources.json`, but provides no automated linter, pre-commit hook, or CI script to enforce referential integrity. As a result, subagents frequently generate synthetic identifiers (`SRC-XXX`) in draft text that collide with the canonical registry.
2. **Abstract-Level Reading and Snippet Summarization**: Current protocols permit workers to extract evidence from search engine snippets or paper abstracts. This directly caused the RLAB-001 TableFormer metric failure, where workers cited classification F1 instead of Tree-Edit-Distance-based Similarity (TEDS) because they never read the primary evaluation equations in Nassar et al. (CVPR 2022).
3. **Absence of a Machine-Enforced PRISMA Ingestion Flow**: While `methodology_addendum.md` retroactively drafted a PRISMA framework, the live workflow in `AGENTS.md` does not require subagents to maintain search transaction logs (raw query hits, deduplication counts, full-text screening records). Literature discovery remains ad-hoc and unrepeatable.
4. **Parametric Bias in Peer Review**: Reviewers frequently reject factual empirical developments because they rely on stale pre-training cutoff memory rather than querying live primary documentation. In RLAB-001, an initial reviewer rejected Zotero 10.0 write API endpoints as an LLM hallucination, failing to recognize that Zotero 10.0 had officially been released in August 2026.
5. **Concurrent Workspace Clashes**: When multiple workers edit shared directories without deterministic branch or file-naming contracts, uncoordinated merges overwrite data matrices and produce silent regression.

---

## 3. Permanent Researcher Role and Participation Protocols

### 3.1 The Hybrid Workforce: Permanent Analyst vs. Temporary Workers
The Hermes Research Lab operates as a hybrid multi-agent team. To maximize research throughput without sacrificing institutional memory, the role of the permanent Senior Research Analyst (`@researcher`) must be strictly defined across the three lifecycle phases:

```text
+-----------------------------------------------------------------------------------------+
|                               RESEARCH LIFECYCLE PHASES                                 |
+----------------------------+----------------------------+-------------------------------+
| 1. INTAKE & FEASIBILITY    | 2. DISTRIBUTED EXECUTION   | 3. VERIFICATION & SYNTHESIS   |
+----------------------------+----------------------------+-------------------------------+
| - Feasibility Audit        | - Technical Anchor         | - Cross-Document Linter       |
| - PRISMA Protocol Init     | - Parallel Deep Dives      | - Claim Matrix Verification   |
| - Identifier Allocation    | - Workstream Isolation     | - Adversarial Stress-Testing  |
+----------------------------+----------------------------+-------------------------------+
```

### 3.2 Phase 1: Intake and Protocol Initialization
- **Pre-Dispatch Feasibility Audit**: Prior to spawning temporary subagents, `@researcher` independently audits the Research Director research plan for domain orthogonality, search string viability, and hardware reality.
- **Canonical Identifier Locking**: `@researcher` (or `@research-librarian`) initializes the project master `sources.json` and reserves blocks of deterministic source keys (e.g., `SRC-001` to `SRC-050` for Stream A; `SRC-051` to `SRC-100` for Stream B) to prevent ad-hoc numbering collisions.

### 3.3 Phase 2: Execution and Workstream Independence
- **Strict Boundary Isolation**: Temporary workers must operate in isolated scratch directories (`scratch/stream_a/`, `scratch/stream_b/`). They are granted read-only access to root reference files and write access ONLY to their assigned workstream document.
- **Verbatim Anchor Requirement**: When subagents extract evidence, they must provide the exact line/byte offsets, section numbers, and verbatim quotes. Secondary summarization without source anchoring is rejected immediately.
- **Lead Specialist Role**: On Tier 1 and Tier 2 projects, `@researcher` executes the technical core directly. On Tier 3 and Tier 4 projects, `@researcher` supervises the technical consistency of temporary workers, stepping in to conduct deep-dive audits on contested or mathematically complex claims.

### 3.4 Phase 3: Verification, Synthesis, and Peer Audit
- **Automated Referential Integrity Checks**: Prior to merging draft sections into the master deliverable, `@researcher` runs validation tooling to ensure 100% agreement between markdown citations (`[SRC-XXX]`), `sources.json`, and `claim_evidence_matrix.csv`.
- **Unconstrained Adversarial Review**: `@researcher` conducts independent counter-investigations on all hardware calculations and controversial findings, refusing to accept consensus without verified proof.

### 3.5 Inter-Agent Communication and Bot Mode Protocols
- **Zero Chat Noise**: Agents must communicate via structured Bot Mode messages (`message_agent`) containing explicit payloads (Assignment, Constraints, Expecting). Ephemeral conversational banter is prohibited.
- **Atomic Handoffs**: When a subagent completes a workstream, it must return a structured completion manifest listing: (1) generated files, (2) registered source IDs, (3) identified evidence gaps, and (4) unresolved contradictions.

---

## 4. Critical Review and Enhancement of Researcher Skills

### 4.1 `advanced-source-discovery`
- **Current Limitation**: Focuses heavily on generic search keywords without enforcing multi-database federation or formal query syntax. Does not mandate recording total hits, deduplication counts, or screening criteria.
- **Required Enhancements**:
  1. **PRISMA-S Query Formulator**: Implement structured query blocks combining Boolean operators, exact title phrases, and publication date bounds across arXiv, ACM DL, IEEE Xplore, and official documentation.
  2. **Automated API Integration**: Incorporate programmatic resolvers for Crossref, Semantic Scholar, and arXiv APIs to pull official BibTeX metadata and persistent DOIs rather than relying on search engine scrapers.
  3. **Backward and Forward Citation Snowballing**: Codify procedural steps for tracing seminal papers (e.g., Cormack et al., SIGIR 2009 for RRF; Nassar et al., CVPR 2022 for TableFormer) forward to identify recent benchmark revisions.

### 4.2 `source-verification-evidence-extraction`
- **Current Limitation**: Advises workers to record verbatim quotes, but provides no verification mechanism against paywall truncations, LLM hallucinations, or out-of-context misattributions.
- **Required Enhancements**:
  1. **Automated URL Liveness and Canonical Resolution**: Require every URL to pass an automated HTTP 200 verification check. Flag truncated links, redirect loops, or non-persistent repository URLs.
  2. **Verbatim Span Anchor Verification**: Enforce that any extracted quotation exists verbatim within the primary source document. Disallow paraphrased claims masquerading as source quotes.
  3. **ALCE Citation Metric Compliance**: Formalize the Gao et al. (EMNLP 2023) citation precision and recall definitions. Require that every empirical claim be mapped to a minimal sufficient premise set.

### 4.3 `structured-research-findings`
- **Current Limitation**: Provides a static markdown outline that subagents often treat as decorative. Allows free-text citation strings that bypass the master JSON register.
- **Required Enhancements**:
  1. **Schema-Enforced Frontmatter**: Require every workstream document to contain structured YAML frontmatter detailing registered sources, claimed findings, and open technical debts.
  2. **Machine-Readable Claim Linking**: Embed formal claim tokens (`CLM-XXX`) directly into markdown headers and tables, creating a 1:1 foreign key relation with `claim_evidence_matrix.csv`.
  3. **Standardized Uncertainty Ledger**: Mandate an explicit section grading confidence across four formal levels (Empirical Fact, High Confidence Technical Consensus, Divergent Benchmark Claim, Unverified Speculation).

---

## 5. In-Depth Root Cause Analysis of RLAB-001 Institutional Failures

The 25 systemic failures documented in `SYSTEM/CASE_STUDIES/RLAB-001_POSTMORTEM.md` stem from five foundational root causes:

### 5.1 Failure Mode 1: Source Collisions and Referential Integrity Drift
- **Root Cause**: Decentralized, ad-hoc ID allocation. Temporary subagents created arbitrary `SRC-XXX` identifiers in local draft files without a synchronized reservation lock on `sources.json`. During synthesis, the Director merged text without foreign-key validation, resulting in severe cross-index pollution (e.g., `SRC-006` pointing to Sparser-Better RAG in text but Ragas in `sources.json`).
- **Preventive Control**: Implement a deterministic Python validation script (`validate_citations.py`) that fails build/publication gates if an orphaned token, colliding identifier, or title mismatch is detected.

### 5.2 Failure Mode 2: Metric Conflation (TEDS vs. Classification F1)
- **Root Cause**: Superficial source examination and cognitive substitution. Subagents evaluated TableFormer via secondary blog summaries that loosely referenced accuracy as F1. The workers failed to inspect the primary CVPR 2022 paper, which defined Tree-Edit-Distance-based Similarity (TEDS) over HTML DOM trees ($1 - \text{TED}(T_a, T_b)/\max(|T_a|, |T_b|)$). Classification F1 (harmonic mean of precision and recall over discrete sets) is mathematically inapplicable to tree-structure edit operations.
- **Preventive Control**: Zero-tolerance policy for bare metric labels. Every reported metric must specify: (1) formal equation, (2) benchmark dataset (e.g. PubTabNet), (3) evaluation script/tool, and (4) baseline comparison.

### 5.3 Failure Mode 3: Hardware Miscalculations and VRAM Headroom Fallacies
- **Root Cause**: Static parameter math ignoring runtime physical overhead. Early drafts claimed a 14B model (Qwen 2.5) could run with full 32K context on a 16 GB GPU. The calculation multiplied parameter weights by precision ($14 \times 0.55 \approx 7.7\text{ GB}$ at Q4_K_M) but completely omitted:
  * Operating system and Desktop Window Manager (DWM) allocation (~1.2–1.8 GB VRAM).
  * 32K KV cache allocation ($2 \times n_{\text{layers}} \times n_{\text{heads}} \times d_{\text{head}} \times \text{ctx} \times \text{bytes}$), consuming 4–8 GB without FP8/Q4 cache compression.
  * Compute buffer and CUDA graph allocation (~1.0 GB).
- **Preventive Control**: Mandatory closed-form VRAM derivation equation:
  $$\text{VRAM}_{\text{total}} = \text{VRAM}_{\text{weights}} + \text{VRAM}_{\text{KV-Cache}}(\text{ctx}, \text{precision}) + \text{VRAM}_{\text{CUDA-Buf}} + \text{VRAM}_{\text{DWM/OS}} + \text{VRAM}_{\text{Margin}}$$
  Deliverables must provide explicit spreadsheets proving budget headroom across all supported context lengths.

### 5.4 Failure Mode 4: Operating System Concurrency Misconceptions
- **Root Cause**: Confusing database-level transactions with host operating system file-system locking. Authors claimed `PRAGMA busy_timeout = 5000` would resolve multi-process file contention on Windows 11. In reality, Windows `ERROR_SHARING_VIOLATION` (0x00000020) occurs at the Win32 kernel level during `CreateFileW` execution when another process holds conflicting `dwShareMode` flags. SQLite busy handler is an internal synchronization mechanism between SQLite connections; it cannot intercept or retry an OS-level sharing violation caused by external file locks or aggressive background indexers.
- **Preventive Control**: Mandatory host architecture reviews. Any technical assertion regarding OS file locking, process scheduling, or hardware bus bandwidth must be verified against official system documentation (Microsoft Learn Win32 API, Linux kernel docs).

### 5.5 Failure Mode 5: Citation Drift and Pre-Training Cutoff Reviewer Bias
- **Root Cause**: Asymmetric verification standards. Authors accepted search snippets without verifying canonical landing pages, leading to anachronistic dates (arXiv:2509.19376 misdated). Concurrently, peer reviewers rejected legitimate 2026 developments because their static pre-training cutoffs ended in 2024.
- **Preventive Control**: Bi-directional verification rule: Authors must supply live canonical URLs with persistent HTTP 200 proof; Reviewers are strictly forbidden from lodging objections based on training memory without conducting an active lookup against primary documentation.

---

## 6. Proposed Operating Controls and Quality Architecture

To guarantee that future research projects achieve publication-grade reliability, the Hermes Research Lab must adopt an 8-gate zero-tolerance quality architecture:

```text
+------------------------------------------------------------------------------------------+
|                        8-GATE RESEARCH QUALITY ASSURANCE PIPELINE                        |
+------------------------------------------------------------------------------------------+
| Gate 1: Research Plan & Intake Review (Orthogonality & Sizing Audit)                     |
| Gate 2: PRISMA-S Literature Screening (Identification, Screening, Eligibility, Inclusion)|
| Gate 3: Verbatim Source Extraction & Canonical URL Resolution (HTTP 200 + Offset)        |
| Gate 4: Quantitative Closed-Form Audit (VRAM, Latency & Benchmark Math)                 |
| Gate 5: Cross-Document Referential Integrity (100% Foreign Key Synchronization)          |
| Gate 6: Adversarial Fact-Checked Peer Review (Evidence-Grounded Objections)              |
| Gate 7: Reconciliation & Delta Verification (Tier 4 Truth Ledger Audit)                  |
| Gate 8: Final Publication & Master Report Signing                                        |
+------------------------------------------------------------------------------------------+
```

### 6.1 Multi-Stage PRISMA Search Pipeline
Every project must execute and archive a PRISMA-compliant search log in `audit/literature_screening_log.md`:
1. **Identification**: Complete record of search queries, target databases, timestamps, and total hit counts.
2. **Screening**: Programmatic deduplication (URL normalization and DOI matching) followed by title/abstract filtering with logged exclusion reasons.
3. **Eligibility**: Full-text inspection of candidate literature to confirm experimental rigor and methodology validity.
4. **Inclusion**: Final set of studies registered into `sources.json`.

### 6.2 Deterministic Claim-to-Evidence Matrix
The `claim_evidence_matrix.csv` must serve as the single source of truth for all project conclusions:
- Columns: `claim_id`, `statement`, `source_id`, `verbatim_source_span`, `confidence_tier`, `verification_agent`, `verification_status`.
- Every row must represent an atomic, falsifiable assertion.
- No claim may be marked Verified unless a reviewer has checked the verbatim source span against the primary document.

### 6.3 First-Principles Quantitative Auditing
All empirical calculations must be verified by `@technical-quantitative-analyst` using automated scripts:
- **Memory Footprint**: Accounting for model parameters, KV cache scaling, context windows, activation buffers, and host OS overhead.
- **Throughput Bounds**: Disambiguating token-generation latency, prefill latency, and raw ingestion speeds (e.g. distinguishing raw text extraction from layout-aware OCR/markdown parsing).
- **Benchmarking Standards**: Ensuring that baseline comparisons evaluate identical test sets, context lengths, and hardware environments.

---

## 7. Actionable Implementation Roadmap for RLAB-SYS-001

To institutionalize these controls across the Hermes Research Lab, the following immediate implementation steps are recommended:

1. **Adopt Master System Documents**:
   - Promulgate `SYSTEM/ROLE_CONTRACTS.md` incorporating the permanent researcher intake and review protocols.
   - Adopt `SYSTEM/QUALITY_GATES_AND_REVIEW.md` formalizing the 8-gate release criteria.
   - Codify `SYSTEM/EVIDENCE_AND_PROVENANCE_STANDARD.md` defining the 4-tier truth classification and PRISMA workflow.

2. **Deploy Automated Validation Scripts**:
   - Develop `scripts/verify_referential_integrity.py` to parse markdown deliverables and assert 100% foreign-key consistency with `sources.json` and `claim_evidence_matrix.csv`.
   - Develop `scripts/verify_url_liveness.py` to assert HTTP 200 status for all registered canonical links.

3. **Update Core Lab Skills**:
   - Patch `advanced-source-discovery` with PRISMA-S query logging templates.
   - Patch `source-verification-evidence-extraction` with ALCE metric compliance rules.
   - Patch `structured-research-findings` with mandatory schema-enforced frontmatter.

---

## 8. Conclusion

The systemic vulnerabilities uncovered in Project RLAB-001 were not incidental errors; they were structural consequences of an unconstrained multi-agent architecture lacking automated verification gates. By establishing strict role contracts, machine-enforced referential integrity, closed mathematical accounting, and adversarial peer review, Project RLAB-SYS-001 transforms the Hermes Research Lab into an authoritative, world-class research engine.

*Submitted independently by Senior Research Analyst (`@researcher`) for review and adoption by Research Director (`@research-head`).*