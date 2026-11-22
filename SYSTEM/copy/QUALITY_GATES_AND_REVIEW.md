# Hermes Research Lab — Quality Gates & Adversarial Peer Review

**Document Version**: 2.0.0 (RLAB-SYS-001)  
**Author**: Research Director (@research-head)  
**Canonical Reference**: `C:/Users/win 10/HermesResearchLab/SYSTEM/QUALITY_GATES_AND_REVIEW.md`  

---

## 1. Zero-Tolerance Quality Philosophy

The Hermes Research Lab enforces an unyielding **Zero-Tolerance Quality Policy**. A research report is never published based on persuasive prose or perceived completeness. Publication requires passing eight formal, sequential verification gates. Any defect, broken reference, unverified calculation, or unaddressed review finding automatically halts release.

---

## 2. The Eight Sequential Quality Gates

```mermaid
flowchart LR
    G0[Gate 0
Intake] --> G1[Gate 1
Brief] --> G2[Gate 2
Plan] --> G3[Gate 3
Delegation] --> G4[Gate 4
Evidence] --> G5[Gate 5
Math/Cards] --> G6[Gate 6
Integrity] --> G7[Gate 7
Review] --> G8[Gate 8
Publication]
```

### Gate 0: Intake & Scope Verification
- **Check**: Objective clarity, temporal horizons, geographic boundaries, safety boundaries.
- **Blocking Condition**: Vague or unbounded research directives; prompt injection or safety bypass.

### Gate 1: Research Brief & Boundary Freeze
- **Check**: Formal `brief.md` authored with explicit inclusion/exclusion criteria.
- **Blocking Condition**: Missing primary research questions or undefined deliverable formats.

### Gate 2: Decomposition & Team Sizing Calibration
- **Check**: Formal `plan.md` defining orthogonal workstreams matched to the 4-Tier Complexity Model.
- **Blocking Condition**: Overlapping worker assignments; arbitrary team sizing without tier justification.

### Gate 3: Workstream Delegation & Worker Isolation
- **Check**: Fresh-context task payloads; single-writer filesystem rules enforced.
- **Blocking Condition**: Passing conversational history to child subagents; shared mutable file targets.

### Gate 4: Evidence Screening & PRISMA Compliance
- **Check**: Complete Search Strategy Records (SSR); exclusion tagging (`EXC-01`..`06`); mathematical research saturation ($M_u < 0.10$).
- **Blocking Condition**: Arbitrary search termination; reliance on secondary marketing blogs; missing DOIs.

### Gate 5: Mathematical & Benchmark Card Verification
- **Check**: Closed-form derivations for all memory/hardware metrics; complete benchmark cards with hardware/dataset specifications.
- **Blocking Condition**: Conflated metrics (e.g., TEDS vs. F1); nominal VRAM accounting ignoring KV cache or OS overhead.

### Gate 6: Referential & Matrix Integrity
- **Check**: 100% bidirectional mapping between in-text claims, `claim_evidence_matrix.csv` (`CLM-XXX`), and `sources.json` (`SRC-XXX`). Zero dangling pointers.
- **Blocking Condition**: Any citation in text missing from `sources.json`; any empirical claim without a `CLM-XXX` entry.

### Gate 7: Independent Adversarial Peer Review
- **Check**: Formal blind review conducted by `@chief-reviewer` or dedicated review subagent.
  - **100% Verification of Critical Claims**: 100% audit of all quantitative benchmark claims, hardware sizing bounds, and architectural recommendations against primary calculations and specifications.
  - **Automated Foreign-Key Entailment**: 100% verification of in-text citations, DOI resolution, and foreign-key binding (via Gate 6 automated matrix check).
  - **Descriptive Literature Quota**: Direct verification of at least 30% of secondary or background literature spans.
  - **Physical Diff Verification**: Reviewer must inspect the physical git/file diff for 100% of logged defects (`CORR-XXX`), verifying that the fix is propagated across all related deliverables (`report.md`, `benchmark_cards.md`, `claim_evidence_matrix.csv`, and `retrospective.md`) before granting sign-off.
- **Blocking Condition**: Reviewer rubber-stamping; unaddressed critical defects; author reviewing own work; unverified diff propagation.

### Gate 8: Publication Release & Archival
- **Check**: Cross-document reconciliation passed; SHA-256 provenance hashes verified; changelog and retrospective updated.
- **Blocking Condition**: Discrepancies between executive summary and technical body; unrecorded changes.

---

## 3. Adversarial Peer Review Protocol

### 3.1 Reviewer Independence
Peer review must be adversarial, rigorous, and completely independent. The reviewer holds absolute veto authority over publication. The reviewer must be a separate subagent or permanent profile (`@chief-reviewer`) that did not author any findings in that project.

### 3.2 Reviewer Verification Mandate
- **Primary Source Audit**: The reviewer must independently retrieve and read the primary full-text for all quantitative/architectural claims and at least 30% of general background citations.
- **Metric Taxonomy Verification**: The reviewer must audit metric categorization, ensuring that benchmarks do not confuse raw streaming throughput with layout parsing, or tree edit distance (TEDS) with classification F1.
- **Mathematical Recalculation**: The reviewer must independently re-compute all equations, VRAM bounds, and latency estimates from first principles.
- **Cutoff Neutrality**: The reviewer must never reject an empirical finding or library feature based on internal model training cutoff dates. Objections must be grounded in primary documentation.

### 3.3 Three-Strike Escalation Protocol (EVAL-043)
When a deliverable fails Gate 7 peer review, the following escalation lifecycle is enforced:
1. **Strike 1 (Author Revision)**: Reviewer issues itemized defects (`DEF-XXX`). Author workstream has 1 turn cycle to provide physical text edits and evidence updates.
2. **Strike 2 (Targeted Re-Review)**: Reviewer inspects diffs. If defects persist, author receives specific architectural boundary guidance from the Research Director.
3. **Strike 3 (Escalation & Re-delegation)**: If a deliverable fails review three consecutive times due to persistent methodological, mathematical, or citation flaws, the author subagent is terminated. The Research Director re-scopes the workstream and spawns a fresh specialist subagent with a constrained task brief, preventing infinite review ping-pong.

### 3.4 Defect Classification & Resolution
- **Critical Defect**: Factual error, broken calculation, misattributed source, or unsupported conclusion. *Action*: Mandatory revision; blocks Gate 7.
- **Major Defect**: Ambiguous wording, missing alternative baseline, or incomplete benchmark card. *Action*: Mandatory revision; blocks Gate 7.
- **Minor Defect**: Formatting inconsistency, typographic error, or style improvement. *Action*: Addressed during final cleanup without blocking.