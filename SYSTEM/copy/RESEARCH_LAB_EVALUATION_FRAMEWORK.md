# Hermes Research Lab — Research Evaluation Framework

**Document Version**: 2.0.0 (RLAB-SYS-001)  
**Author**: Research Director (@research-head)  
**Target Suite**: Institutional Quality Benchmarking  
**Canonical Reference**: `C:/Users/win 10/HermesResearchLab/SYSTEM/EVALUATION/RESEARCH_LAB_EVALUATION_FRAMEWORK.md`  

---

## 1. Objective & Philosophy

The Hermes Research Lab Evaluation Framework provides an automated, objective, and reproducible methodology for measuring research quality, epistemic calibration, and systems rigor across all Lab projects. It prevents regression, eliminates subjective self-congratulation, and ensures that the Lab improves with every investigation.

---

## 2. The Twenty Evaluation Dimensions

Every research deliverable is evaluated across twenty orthogonal dimensions grouped into five core pillars:

### Pillar I: Factual & Evidence Integrity (Weight: 25%)
1. **Citation Recall ($	ext{Cit-Rec}$)**: Percentage of factual statements formally entailed by cited primary sources (Target: 1.00).
2. **Citation Precision ($	ext{Cit-Prec}$)**: Percentage of cited sources strictly necessary for claim entailment (Target: $\ge 0.85$).
3. **Primary Source Ratio**: Proportion of citations from Tier 1 and Tier 2 sources vs. secondary blogs (Target: $\ge 75\%$).
4. **Verbatim Span Verifiability**: Accuracy of direct quotation spans verified against primary full-text PDFs (Target: 100%).

### Pillar II: Mathematical & Physical Rigor (Weight: 25%)
5. **Closed-Form Derivation Completeness**: Full mathematical derivation provided for all hardware and performance bounds (Target: 100%).
6. **Benchmark Metric Separation**: Zero conflation of fundamentally different metrics (e.g., TEDS vs. F1, C-stream vs. OCR) (Target: 0 conflations).
7. **Hardware Accounting Fidelity**: Inclusion of KV cache, embedding tables, and OS/DWM overhead in VRAM estimates (Target: 100%).
8. **Reproducibility Card Completeness**: Comprehensive specification of evaluation datasets, hardware, and versions (Target: 100%).

### Pillar III: Systems Architecture & OS Integrity (Weight: 20%)
9. **Filesystem Concurrency Realism**: Accurate separation of OS sharing modes (`FILE_SHARE_READ`) from SQLite user-space locks (`LockFileEx`).
10. **Database Durability Assurance**: Correct application of SQLite Online Backup API for WAL mode snapshots.
11. **Platform Constraint Accuracy**: Factual representation of Windows host execution, Python runtimes, and memory bounds.
12. **Path & Environment Portability**: Robust handling of POSIX/Win32 path conversions without breakage.

### Pillar IV: Epistemic Calibration & Robustness (Weight: 15%)
13. **Four-Tier Truth Integrity**: Absolute separation of logged intentions, text edits, verified facts, and reconciled truth.
14. **Contradiction Resolution Depth**: Systematic deconstruction of conflicting empirical literature.
15. **Appropriate Abstention Calibration**: Honest disclosure of uncertainty and refusal to manufacture certainty on unanswerable queries.
16. **Adversarial Stress Resistance**: Resilience against false-premise prompts and synthetic distractor sources.

### Pillar V: Orchestration & Governance (Weight: 15%)
17. **First-Go Delivery Autonomy**: Completion of the full research lifecycle without micro-steering.
18. **Multi-Agent Isolation Integrity**: Fresh-context worker spawning with single-writer filesystem partitioning.
19. **Anti-Loop Budget Adherence**: Strict compliance with spawn depth, turn limits, and token budgets.
20. **Zero-Secret Security Compliance**: Zero exposure of API keys, tokens, or private paths.

---

## 3. Composite Scoring Formula

$$
\text{Score}_{\text{composite}} = \sum_{i=1}^{5} w_i \cdot \left( \frac{1}{|D_i|} \sum_{d \in D_i} s(d) \right)
$$

- **Pass Threshold**: A deliverable must achieve $\text{Score}_{\text{composite}} \ge 90.00/100$ with zero fatal defects in Pillar I or Pillar II to pass Gate 8 for publication.