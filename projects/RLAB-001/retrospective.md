# Project Retrospective: Local-First AI Research and Knowledge Management Systems (RLAB-001)

## 1. Project Overview
- **Project ID**: RLAB-001
- **Project Title**: Local-First AI Research and Knowledge Management Systems
- **Lead / Orchestrator**: Research Director (@research-head)
- **Date Completed**: 2026-11-22
- **Workspace**: `C:/Users/win 10/HermesResearchLab/projects/RLAB-001`

---

## 2. What Worked Well
1. **Parallel Multi-Agent Workstream Decomposition**: Splitting the research into three specialized parallel streams (Academic Foundations, Technical Architecture, and Workflows) produced comprehensive coverage across diverse engineering and theoretical disciplines in a single dispatch cycle (~10 minutes total runtime).
2. **Rigorous Independent Critical Peer Review**: Spawning an unconstrained Critical Reviewer subagent proved invaluable. Rather than providing a superficial rubber stamp, the reviewer detected critical VRAM mathematical impossibilities, Windows NTFS file lock hazards, version hallucinations, and missing source registrations, forcing meaningful architectural corrections.
3. **Evidence-Driven Source Register**: Enforcing the `sources.json` standard cataloged 27 verified sources with publication status, reliability assessments, and explicit limitations, preventing hallucinated citations.
4. **Dual-Tier Ingestion and Hybrid Search Insights**: The investigation produced actionable, production-grade architectures: PyMuPDF + Docling hybrid routing, hierarchical parent-child chunking, and BM25 + Dense RRF fusion.

---

## 3. Failures, Blockers & Gaps Encountered
1. **VRAM Sizing Oversight in Initial Draft**: Stream B and the draft report initially conflated 8GB and 16GB VRAM tiers, claiming 14B models and embedding models could co-exist on 8GB GPUs. This failed basic memory arithmetic and required peer-review intervention.
2. **Initial Misidentification of Version Hallucination**: The peer review initially classified Stream C's citation of "Zotero 10+" as an LLM version hallucination under an outdated August 2024 cutoff (Zotero 7). Post-publication audit confirmed Zotero 10.0 was officially released on August 17, 2026, highlighting the hazard of relying on outdated reviewer cutoffs without live documentation verification.
3. **Windows Handle Sharing & Lock Contention Nuance**: Initial draft discussions conflated Win32 handle sharing conflicts (`ERROR_SHARING_VIOLATION`, `WinError 32`) with internal SQLite byte-range lock contention (`SQLITE_BUSY`), mistakenly describing it as blanket "NTFS mandatory locking" instead of precise Win32 API handle mechanics.
4. **Tool Overwrite Friction**: The `write_file` tool blocked overwrites when full non-paginated reads had not been logged in the active turn, requiring strategy adjustments to `patch` for incremental updates.

---

## 4. Source & Tool Coverage Evaluation
- **High-Yield Sources**: IEEE TKDE (RAG Survey), ICLR 2024 (Self-RAG), ACM SIGIR 2009 (RRF), AAAI 2025 (IBM Docling), Jina AI (Late Chunking), and official Zotero 7 / Better BibTeX developer documentation.
- **Commercial Bias Mitigations**: Vendor marketing claims (Zep Graphiti 18.5% gain, Intuz blog benchmarks) were reclassified with explicit caveats during peer review.
- **Missing Tools / Data Gaps**: Lack of local DirectML / ONNX benchmarks for BGE-M3 on consumer Windows laptops without NVIDIA GPUs.

---
## 5. Reviewer Feedback & Audit Lessons
1. **Math Over Marketing**: Never state that a model "runs comfortably" without calculating weights + KV cache + OS display + embedding model VRAM budgets.
2. **Windows Is Not Linux**: Win32 handle sharing flags (`dwShareMode` / `WinError 32`), Defender real-time I/O filter interception, and binary DLL loading (`sqlite-vec`) must be addressed proactively in local system designs.
3. **GraphRAG Needs a Compute Budget**: Theoretical elegance must be balanced with practical local compute limits; an 8.9-hour indexing time for 50 papers is not a viable real-time default.

---
## 6. Recommendations for Lab Methodology Improvement
1. **Implement Automated VRAM Calculator**: Add a standardized hardware sizing formula to `templates/plan.template.md` for all systems engineering projects.
2. **Enforce Source Register Pre-Check**: Require automated matching between citations in `findings_*.md` and entries in `sources.json` prior to consolidation.
3. **Standardize on Official Local HTTP/IPC APIs Over Direct Database Access**: Establish an operating standard that AI agents must interface with desktop applications via official local HTTP/IPC APIs (e.g., Zotero Local API on port 23119) rather than attempting live database queries or introducing complex database mirroring into normal workflows.

---

## 7. Post-Publication Verification & v1.1 Audit Sprint Lessons

1. **Empirical Fact-Checking of Peer Review Objections**: The initial peer reviewer rejected "Zotero 10+" as an LLM hallucination based on an outdated August 2024 knowledge cut-off. Empirical verification confirmed that Zotero 10.0 was officially released on August 17, 2026. Reviewer feedback must be fact-checked against primary sources just like researcher findings.
2. **Deconstruction of Operating System Folklore**: Generalized claims about "NTFS mandatory file locking" were deconstructed into precise Win32 API mechanics (`CreateFileW` sharing flags) vs SQLite internal byte-range locking protocols (`LockFileEx`). Engineering rigor requires exact API-level attribution.
3. **Metric Precision Over Catch-All Jargon**: Conflating hierarchical tree similarity (TEDS) with discrete classification F1, and raw C character extraction throughput with structural markdown synthesis, demonstrates that metrics must always specify their benchmark dataset, measurement procedure, and evaluation formula.
4. **Closed VRAM Accounting Standard**: Hardware sizing cannot rely on nominal model parameter sizes alone. Applying the closed formula (Weights + KV Cache + Embeddings + DWM/OS + Runtime Overhead) prevents irreproducible deployment claims.
5. **Audit Artifact Integrity**: The generation of machine-readable traceability artifacts (`claim_evidence_matrix.csv`), itemized correction registers (`correction_log.md`), technical benchmark cards (`benchmark_cards.md`), and methodology addenda (`methodology_addendum.md`) provides an immutable audit trail for institutional research standards.
