# Adversarial Peer Review: [Project ID] — [Project Title]

**Project ID**: [PROJECT_ID]  
**Reviewer**: [Chief Reviewer (@chief-reviewer) / Independent Review Subagent]  
**Target Deliverable**: `projects/PROJECT_ID/report.md` (Version [X.X])  
**Date**: YYYY-MM-DD  
**Audit Status**: [PASSED GATE 7 | REVISION REQUIRED | CONDITIONAL APPROVAL]  

---

## 1. Review Executive Summary & Gate Verdict
- **Overall Verdict**: [PASS / FAIL]
- **Summary of Audit**: [Concise assessment of factual accuracy, mathematical rigor, and completeness]
- **Source Audit Coverage**: [Number of primary sources directly re-verified] / [Total sources cited] ([Percentage, min 30%])

---

## 2. Gate Verification Checklist
- [ ] **Gate 4 Check (Evidence)**: All empirical claims backed by primary sources. Zero reliance on unverified secondary blogs.
- [ ] **Gate 5 Check (Math & Physics)**: All VRAM, latency, and throughput numbers derived via closed-form formulas. Zero metric conflations (e.g. TEDS vs. F1).
- [ ] **Gate 6 Check (Referential Integrity)**: 100% bidirectional mapping between in-text citations, `sources.json`, and `claim_evidence_matrix.csv`. Zero dangling pointers.
- [ ] **Gate 7 Check (Independent Scrutiny)**: Verification that conclusions logically follow from evidence without overstatement.

---

## 3. Itemized Audit Findings & Required Corrections

### Critical Defects (Mandatory Blockers — Gate 7 Halted)
1. **[DEF-01: Brief Title]**
   - **Location**: Section X.X, Paragraph Y
   - **Claimed Statement**: "..."
   - **Reviewer Audit**: [Primary evidence refuting or showing lack of support]
   - **Required Remediation**: [Exact correction required before approval]

### Major Defects (Substantive Revisions Required)
1. **[DEF-02: Brief Title]**
   - **Location**: Section X.X
   - **Problem**: Missing baseline or incomplete benchmark card.
   - **Required Remediation**: Add complete evaluation conditions.

### Minor Defects (Non-blocking improvements)
1. **[DEF-03: Brief Title]**
   - **Location**: ...

---

## 4. Re-Derivation of Quantitative Claims
[Reviewer's independent mathematical re-computation of key equations, memory bounds, or benchmarks]

---

## 5. Formal Certification
- **Reviewer Signature**: `@reviewer_handle`
- **Timestamp**: YYYY-MM-DD HH:MM UTC
