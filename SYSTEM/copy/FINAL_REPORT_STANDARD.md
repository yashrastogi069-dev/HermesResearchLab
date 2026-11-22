# Hermes Research Lab — Final Report Standard

**Document Version**: 2.0.0 (RLAB-SYS-001)  
**Author**: Research Director (@research-head)  
**Canonical Reference**: `C:/Users/win 10/HermesResearchLab/SYSTEM/FINAL_REPORT_STANDARD.md`  

---

## 1. Specification Overview

Every substantial research project published by the Hermes Research Lab must produce a single, authoritative, publication-grade markdown deliverable (`projects/PROJECT_ID/report.md`).

The report must adhere strictly to the standardized 11-section structure. Sections may not be omitted. If a section is not applicable, it must state an explicit justification.

---

## 2. Canonical 11-Section Structure

### Section 1: Executive Summary & Decision Dashboard
- High-impact synthesis of core findings (max 400 words).
- Key quantitative metrics table (benchmarks, memory footprints, throughput, cost).
- High-level decision recommendation.

### Section 2: Research Objective, Problem Formulation & Scope Boundaries
- Formal problem statement and research questions ($RQ_1, RQ_2, \dots$).
- Explicit inclusion and exclusion boundaries (geography, platform, models, date cutoffs).
- Stakeholder requirements and operational constraints.

### Section 3: Methodology, Screening Protocol & PRISMA Flow
- Literature search engines utilized (Consensus, arXiv, Zotero, Web).
- Full PRISMA 2020 flow accounting: Records identified, deduplicated, screened, excluded (with `EXC-XX` codes), and included.
- Research saturation criteria verification ($M_u < 0.10$, concept closure).

### Section 4: Empirical Findings & Architectural Evaluation
- Deep, detailed technical analysis of evaluated systems, algorithms, or libraries.
- Architecture breakdowns, data flow diagrams, and component interactions.
- Empirical evidence grounded in primary citations (`[SRC-XXX]`).

### Section 5: Quantitative Derivations, Benchmark Cards & Closed-Form Physics
- First-principles mathematical derivations (e.g., VRAM scaling, computational complexity).
- Reproducible Benchmark Cards detailing evaluation datasets, hardware specs, batch sizes, and exact metric definitions (e.g., TEDS vs. F1).

### Section 6: Comparative Trade-Off Analysis & Pareto Frontiers
- Multi-dimensional comparative tables evaluating competing systems.
- Pareto efficiency analysis across throughput, accuracy, resource consumption, and deployment complexity.

### Section 7: Contradictions, Empirical Divergences & Resolution
- Transparent deconstruction of conflicting claims found across literature.
- Root-cause analysis of discrepancies (hardware differences, metric conflation, transcription errors).
- Reconciled operational boundaries.

### Section 8: Epistemic Uncertainty, Limitations & Failure Modes
- Clear separation of empirical facts (`FACT`), interpretations (`INTP`), estimates (`ESTM`), and recommendations (`RECM`).
- Known architectural edge cases, platform bottlenecks, and failure modes.
- Explicit disclosure of unexamined areas or inaccessible data.

### Section 9: Strategic Recommendations & Decision Frameworks
- Concrete, actionable guidance tailored to specific deployment tiers.
- Decision flowcharts or scoring rubrics for technology adoption.

### Section 10: Open Research Questions & Future Investigation Roadmap
- Unresolved scientific questions identified during synthesis.
- Proposed experimental methodologies for future Lab projects.

### Section 11: Complete Evidence Register & Claim-Evidence Matrix
- Summary of `claim_evidence_matrix.csv` with total claim counts by truth tier.
- Full bibliographic register of all cited sources (`SRC-XXX`) with DOIs, URLs, and BibTeX handles.

---

## 3. Formatting & Scientific Rigor Rules

1. **No Bare Percentages**: Never write "improved accuracy by 15%" without stating the baseline, test set, and exact metric (e.g., "improved DocVQA Top-1 accuracy from 72.4% to 83.3% on the test split").
2. **Closed Mathematical Derivations**: Show equations with all variable definitions and units.
3. **Bidirectional Citation Hyperlinks**: All in-text citations must reference valid source keys (`[SRC-XXX]`) defined in Section 11 and `sources.json`.
4. **Truth Tier Labeling**: Key claims in Section 1 and Section 5 must indicate their verification tier (Tier 3 or Tier 4).