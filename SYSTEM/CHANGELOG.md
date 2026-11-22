# Hermes Research Lab System Changelog

All notable changes to the Hermes Research Lab operating system, role contracts, evidence standards, skills, and templates are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/), and this project adheres to Semantic Versioning.

---

## [2.0.0] - 2026-11-23

### Added
- **RLAB-SYS-001 Master Operating System Engineering Initiative**: Comprehensive transition from pilot ad-hoc multi-agent research to an enterprise-grade, evidence-driven autonomous research organisation.
- **SYSTEM Architecture Directory (`SYSTEM/`)**: Dedicated structural hierarchy separating institutional operating rules, evidence standards, methodology frameworks, and evaluation suites from individual project directories.
- **Institutional Postmortem (`SYSTEM/CASE_STUDIES/RLAB-001_POSTMORTEM.md`)**: Rigorous 25-point root-cause analysis deconstructing metric conflations (TEDS vs F1), hardware miscalculations (VRAM headroom), OS misconceptions (Win32 handle sharing vs SQLite byte-range locks), and source register desynchronization in Project RLAB-001.
- **Four-Tier Truth Classification**: Strict distinction established between (1) Claimed Log Corrections, (2) Implemented Text Edits, (3) Evidence-Verified Findings, and (4) Cross-Document Reconciled Deliverables.
- **Dynamic Team Sizing & 4-Tier Complexity Architecture**: Formal classification spanning Focused (1–2 workers), Standard (3–4 workers), Deep (5–8 workers in staged waves), and Exhaustive/Systematic (up to platform cap).
- **Bot Mode Inter-Agent Messaging Integration**: Direct protocol for dispatching substantive research workstreams to the permanent Senior Research Analyst (`@researcher`) via `message_agent` with delivery verification.
- **PRISMA 2020 / PRISMA-S Search Accounting Standard**: Multi-stage screening pipeline documenting raw retrieval, deduplication, abstract screening, full-text examination, and study inclusion/exclusion.
- **Closed-Form Hardware & VRAM Accounting Formula**: Elimination of nominal model size conflation via mandatory derivation: $\text{VRAM}_{\text{total}} = \text{VRAM}_{\text{weights}} + \text{VRAM}_{\text{KV}} + \text{VRAM}_{\text{embeddings}} + \text{VRAM}_{\text{DWM}} + \text{VRAM}_{\text{overhead}}$.
- **8-Stage Zero-Tolerance Quality Gates**: Strict verification gates from Gate 0 (Intake) through Gate 8 (Publication) prohibiting artificial 100% completion claims when unresolved discrepancies exist.
- **30-Case Evaluation Test Suite (`SYSTEM/EVALUATION/`)**: Regression testing framework validating factual accuracy, mathematical reproducibility, citation integrity, and appropriate abstention.

### Changed
- **AGENTS.md Overhaul**: Streamlined shared protocol to serve as a high-signal entry point pointing directly to authoritative `SYSTEM/` documentation, preventing instructional bloat while maintaining strict guardrails.
- **Template Modernization**: Updated all six project templates (`brief`, `plan`, `findings`, `review`, `report`, `retrospective`) to enforce claim IDs (`CLM-XXX`), source IDs (`SRC-XXX`), and reproducible benchmark cards.
- **Reviewer Independence Contract**: Enforced rule that peer reviewers must ground objections in primary documentation and can never dismiss claims based on internal cutoff dates alone.

### Deprecated
- Ad-hoc three-worker default allocation regardless of project scope.
- Direct filesystem copying (`shutil.copy2`) of active WAL-mode SQLite databases.
- Sweeping Windows Defender folder exclusions (`Add-MpPreference -ExclusionPath`).

### Removed
- Bare percentage citations lacking explicit benchmark metrics (e.g., bare "94% accuracy").
- Unqualified general claims regarding proprietary or synthetic retrieval benchmarks.

---

## [1.1.1] - 2026-11-22

### Added
- Reconciled deliverable suite for Project RLAB-001 (`report_v1.1.1.md`).
- Dedicated benchmark cards (`audit/benchmark_cards.md`) detailing TEDS extraction, LanceDB memory scaling, and GraphRAG call arithmetic.
- Cross-document automated reconciliation script (`audit/reconcile_v1.1.1_final.py`).

### Fixed
- Conflation of TableFormer CVPR 2022 with Docling AAAI 2025.
- PyMuPDF 85 p/s raw C-stream conflation with ExtractBench end-to-end markdown extraction (0.56 p/s).
- Reclassification of NVIDIA RTX 4090 to 24 GB GDDR6X and RTX 6000 Ada to 48 GB GDDR6 ECC.

---

## [1.0.0] - 2026-11-21

### Added
- Initial multi-agent research workflow for Project RLAB-001.
- Baseline shared protocol in `AGENTS.md` and initial project folder structure.