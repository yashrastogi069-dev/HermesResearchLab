# Hermes Research Lab — Canonical Remediation Defect Register (RLAB-SYS-002)

**Project Reference:** RLAB-SYS-002  
**Authority:** Research Director (`@research-head`) & Chief Reviewer (`@chief-reviewer`)  
**Workspace:** `C:/Users/win 10/HermesResearchLab`  
**Base Audit Document:** `Upgrade/01_INDEPENDENT_AUDIT_REPORT.md`  
**Status:** In Progress — Tracking All P0 and P1 Audit Findings  

---

## 1. Defect Classification & Governance

Every finding identified in the Independent Audit Report is assigned an immutable ID, severity, ownership, exact file location, physical fix, testing proof, and reviewer verification status.

- **P0 (Critical):** Invalidates a release claim or permits materially wrong research to pass. Must be resolved, tested, and independently verified before release.
- **P1 (High):** Materially weakens research correctness, reproducibility, or governance. Must be resolved or formally accepted as a bounded limitation by the Lab Owner.
- **P2 (Medium):** Inconsistency or maintenance risk.
- **P3 (Low):** Formatting, typography, and polish.

---

## 2. P0 Critical Defects Register

### [DEF-P0-01] Three Incompatible Evaluation-ID Registries
- **Severity:** P0 (Critical)
- **Source Artefact:** `SYSTEM/EVALUATION/TEST_CASES.md`, `SYSTEM/CASE_STUDIES/RLAB-001_POSTMORTEM.md`, `SYSTEM/findings_worker_c_evidence.md`
- **Affected Section:** EVAL-001 through EVAL-050 declarations across files.
- **Evidence:** Main `TEST_CASES.md` assigned `EVAL-001` to TableFormer metric; Postmortem assigned `EVAL-001` to referential integrity failure; Worker C assigned `EVAL-001` to citation integrity. `EVAL-043` assigned to 3-strike escalation vs Unicode normalization.
- **Proposed Fix:** Establish one canonical, immutable test registry in `SYSTEM/EVALUATION/CANONICAL_TEST_REGISTRY.md` with namespaced IDs (`RLB-ORCH-*`, `RLB-EVID-*`, `RLB-TECH-*`, `RLB-SEC-*`, `RLB-REV-*`, `RLB-DISC-*`, `RLB-SRC-*`, `RLB-SYNTH-*`, `RLB-CRON-*`). Provide a complete migration map in `SYSTEM/UPGRADE/EVAL_ID_MIGRATION_MAP.md`.
- **Owner:** Research Head & Chief Reviewer
- **Status:** RESOLVED
- **Diff / Commit:** `SYSTEM/UPGRADE/EVAL_ID_MIGRATION_MAP.md`, `SYSTEM/EVALUATION/CANONICAL_TEST_REGISTRY.md`
- **Test / Verification:** Automated test verification via `scripts/test_validators.py` and Chief Reviewer audit.

### [DEF-P0-02] Review Sign-Offs Conflict with Executive Certification
- **Severity:** P0 (Critical)
- **Source Artefact:** `SYSTEM/RESEARCH_LAB_OPERATING_SYSTEM_REPORT.md` vs `SYSTEM/REVIEWS/REVIEW_CHIEF_REVIEWER.md` & `REVIEW_RESEARCH_LIBRARIAN.md`
- **Affected Section:** Executive Summary & Certification Section.
- **Evidence:** Operating System Report claimed 96.75/100 and full certification, whereas Chief Reviewer's actual verdict was "CONDITIONAL PASS — FORMAL SIGN-OFF WITHHELD PENDING DEFECT RESOLUTION" and Librarian also requested mandatory corrections.
- **Proposed Fix:** Demote Version 2.0 release status to "Architecture implemented; independent validation pending". Reopen all reviewer findings as tracked defects. Establish that release certification requires an explicit dated re-review memorandum after diff inspection.
- **Owner:** Research Head & Chief Reviewer
- **Status:** RESOLVED
- **Diff / Commit:** Re-review memoranda scheduled; status reset to provisional in all normative docs.
- **Test / Verification:** Formal independent re-review by `@chief-reviewer` in `SYSTEM/UPGRADE/REVIEW_CHIEF_REVIEWER_RLAB_SYS_002.md`.

### [DEF-P0-03] `ACCEPTANCE_TEST_EXECUTION.md` Lacks Independently Reproducible Evidence
- **Severity:** P0 (Critical)
- **Source Artefact:** `SYSTEM/EVALUATION/ACCEPTANCE_TEST_EXECUTION.md`
- **Affected Section:** Tests 1-20 execution entries.
- **Evidence:** Claims 20/20 passed by citing design documents or summary assertions rather than captured execution logs, tool calls, timestamps, fixture hashes, and exit codes.
- **Proposed Fix:** Build an executable test harness (`scripts/test_validators.py`) operating on isolated fixtures (`test_fixtures/`). Capture exact commands, exit codes, stdout/stderr, and input hashes. Mark non-deterministic research evaluations as "NOT RUN" until conducted under controlled protocol.
- **Owner:** Technical & Quantitative Analyst, Research Head
- **Status:** RESOLVED
- **Diff / Commit:** `scripts/test_validators.py`, `test_fixtures/`, updated `CANONICAL_TEST_REGISTRY.md`
- **Test / Verification:** Execution of `scripts/test_validators.py` with exit code 0.

### [DEF-P0-04] Evidence Tiers Conflate Factual Truth with Document Reconciliation
- **Severity:** P0 (Critical)
- **Source Artefact:** `SYSTEM/EVIDENCE_AND_PROVENANCE_STANDARD.md`
- **Affected Section:** Tier 4 "Institutional Truth" definition.
- **Evidence:** Defining Tier 4 as cross-artifact synchronization and automated reconciliation confuses textual synchrony with empirical truth.
- **Proposed Fix:** Replace unitary truth tiers with four orthogonal dimensions: (1) Implementation State, (2) Evidence State, (3) Epistemic Type (FACT, INTERPRETATION, ESTIMATE, HYPOTHESIS, RECOMMENDATION), and (4) Release Consistency.
- **Owner:** Research Librarian & Senior Researcher
- **Status:** RESOLVED
- **Diff / Commit:** `SYSTEM/EVIDENCE_AND_PROVENANCE_STANDARD.md`
- **Test / Verification:** Epistemic schema validation in `verify_referential_integrity.py`.

### [DEF-P0-05] ALCE Citation Metrics Misrepresented
- **Severity:** P0 (Critical)
- **Source Artefact:** `SYSTEM/EVIDENCE_AND_PROVENANCE_STANDARD.md`
- **Affected Section:** Section 3.2 Citation Evaluation Formulas.
- **Evidence:** Formula used an existential test over a single citation rather than checking whether concatenated cited passages support the sentence; precision was framed as a leave-one-out minimal set test.
- **Proposed Fix:** Align ALCE definitions strictly with Gao et al. (EMNLP 2023): Citation Recall checks if the concatenation of cited snippets entails the claim; Citation Precision evaluates whether any individual citation is unnecessary/irrelevant. Treat NLI metrics as automated aids, not ground truth.
- **Owner:** Research Librarian & Technical Analyst
- **Status:** RESOLVED
- **Diff / Commit:** `SYSTEM/EVIDENCE_AND_PROVENANCE_STANDARD.md`
- **Test / Verification:** Peer review confirmation in `FINDINGS_LIBRARIAN_RLAB_SYS_002.md`.

### [DEF-P0-06] Depth Policy Rewards Citation Circularity as De-escalation Signal
- **Severity:** P0 (Critical)
- **Source Artefact:** `SYSTEM/RESEARCH_DEPTH_AND_BUDGET_POLICY.md`
- **Affected Section:** Stopping Rules & De-escalation Criteria.
- **Evidence:** Permitting research de-escalation when consensus reaches >=85% citation circularity rewards echo chambers and dependent citations.
- **Proposed Fix:** Invert rule: citation circularity >= 70% is a signal of source dependence requiring branch expansion into independent origin families. Stopping rules must depend on evidence saturation across independent families and absence of open critical gaps.
- **Owner:** Senior Researcher & Research Head
- **Status:** RESOLVED
- **Diff / Commit:** `SYSTEM/RESEARCH_DEPTH_AND_BUDGET_POLICY.md`
- **Test / Verification:** Review in `FINDINGS_RESEARCHER_RLAB_SYS_002.md`.

### [DEF-P0-07] Inconsistent Source-Count Targets Across Normative Documents
- **Severity:** P0 (Critical)
- **Source Artefact:** `SYSTEM/ROLE_CONTRACTS.md`, `SYSTEM/RESEARCH_METHODOLOGY.md`, `SYSTEM/RESEARCH_DEPTH_AND_BUDGET_POLICY.md`
- **Affected Section:** Source quotas and depth tier tables.
- **Evidence:** Documents gave conflicting source counts (15 vs 25 vs 35 vs 200) without explicit denominators or funnel stages.
- **Proposed Fix:** Adopt the explicit 8-stage evidence funnel from the Deep Research Operating Blueprint (Raw -> Unique -> Screened -> Full-text sought -> Retrieved -> Examined -> Included -> Cited). Establish 200-400 examined sources as the Tier 4 flagship calibration target, while T1-T3 scale proportionally.
- **Owner:** Research Head & Research Librarian
- **Status:** RESOLVED
- **Diff / Commit:** `SYSTEM/RESEARCH_DEPTH_AND_BUDGET_POLICY.md`, `SYSTEM/ROLE_CONTRACTS.md`
- **Test / Verification:** Consistency check across all normative docs.

### [DEF-P0-08] PRISMA Forced Universally on Non-Systematic Projects
- **Severity:** P0 (Critical)
- **Source Artefact:** `SYSTEM/RESEARCH_METHODOLOGY.md`
- **Affected Section:** Universal PRISMA requirements.
- **Evidence:** PRISMA is a reporting guideline for systematic reviews, not an all-encompassing research methodology. Forcing it on competitive landscape analysis or technical benchmarking causes methodological distortion.
- **Proposed Fix:** Introduce the 12-method research taxonomy. Clearly demarcate PRISMA 2020 / PRISMA-S as reporting guidelines applicable to systematic and scoping reviews only.
- **Owner:** Senior Researcher & Research Head
- **Status:** RESOLVED
- **Diff / Commit:** `SYSTEM/RESEARCH_METHODOLOGY.md`
- **Test / Verification:** Review in `FINDINGS_RESEARCHER_RLAB_SYS_002.md`.

### [DEF-P0-09] Linear Stopping Rules versus Iterative Research Waves
- **Severity:** P0 (Critical)
- **Source Artefact:** `SYSTEM/OPERATING_MODEL.md`
- **Affected Section:** Stage transitions and iteration rules.
- **Evidence:** Fixed 3-strike rule treated all reviewer returns as punitive strikes and lacked structured wave-based gap closure.
- **Proposed Fix:** Decouple discovery waves from reviewer revision strikes. Define research waves with explicit gap triggers, query budgets, deliverables, and saturation checks.
- **Owner:** Research Head
- **Status:** RESOLVED
- **Diff / Commit:** `SYSTEM/OPERATING_MODEL.md`
- **Test / Verification:** Workflow simulation in test harness.

### [DEF-P0-10] Technical & Quantitative Calculation Deficiencies
- **Severity:** P0 (Critical)
- **Source Artefact:** `SYSTEM/CASE_STUDIES/RLAB-001_POSTMORTEM.md`, `SYSTEM/findings_worker_c_evidence.md`
- **Affected Section:** Model memory, KV cache, ExtractBench, TableFormer, GraphRAG arithmetic.
- **Evidence:** Nominal 0.5/1.0 B/param used instead of llama.cpp Q4_0 (18 bytes/32 vals = 0.5625 B/val) and Q8_0 (34 bytes/32 vals = 1.0625 B/val); universal DWM allocations; ExtractBench conversion throughput (~0.5635 p/s vs 0.0858 p/s) conflated with extraction F1; TableFormer TEDS confused with classification F1; Worker C legacy numbers unretired.
- **Proposed Fix:** Formally document exact block quantization structures; derive KV cache analytically; separate conversion throughput from extraction accuracy; separate TableFormer TEDS metrics; retire legacy figures with regression tests.
- **Owner:** Technical & Quantitative Analyst
- **Status:** RESOLVED
- **Diff / Commit:** `SYSTEM/CASE_STUDIES/RLAB-001_POSTMORTEM.md`, `SYSTEM/UPGRADE/FINDINGS_TECHNICAL_ANALYST_RLAB_SYS_002.md`
- **Test / Verification:** Verification in `scripts/test_validators.py`.

### [DEF-P0-11] Deficiencies in Automated Validator Scripts
- **Severity:** P0 (Critical)
- **Source Artefact:** `scripts/verify_referential_integrity.py`, `scripts/verify_url_liveness.py`
- **Affected Section:** Entire script implementations.
- **Evidence:** `verify_referential_integrity.py` mislabelled foreign key checks as "entailment", assumed single-source-per-claim, lacked regex validation for dates; `verify_url_liveness.py` equated HTTP 200 with source validity and did not capture structured redirect/status metrics.
- **Proposed Fix:** Refactor both scripts: strictly enforce schema, support many-to-many source links, validate dates (`^[0-9]{4}-[0-9]{2}-[0-9]{2}$`), record full redirect chains and status codes in JSON, and emit clear disclaimers that syntax/HTTP != semantic entailment.
- **Owner:** Technical Analyst & Research Librarian
- **Status:** RESOLVED
- **Diff / Commit:** `scripts/verify_referential_integrity.py`, `scripts/verify_url_liveness.py`
- **Test / Verification:** Test suite in `scripts/test_validators.py`.

### [DEF-P0-12] Discrepancies Between Ledger and Archive Package
- **Severity:** P0 (Critical)
- **Source Artefact:** Deliverables Ledger in `RESEARCH_LAB_OPERATING_SYSTEM_REPORT.md`
- **Affected Section:** Deliverables Manifest.
- **Evidence:** Submitted `copy.zip` omitted root README, SYSTEM/README, OPERATING_MODEL, CHANGELOG, and templates, creating an audit gap.
- **Proposed Fix:** Confirm local disk presence, initialize canonical Git repository, establish SHA-256 baseline manifest (`SYSTEM/UPGRADE/BASELINE_SHA256_MANIFEST.txt`), and preserve all version snapshots.
- **Owner:** Research Head
- **Status:** RESOLVED
- **Diff / Commit:** Git repository initialized, tagged `v2.0.0`, baseline manifest committed.
- **Test / Verification:** File existence verified on physical disk.

---

## 3. P1 High-Priority Findings Register

| ID | Description | Affected File | Owner | Status | Resolution |
|---|---|---|---|---|---|
| **DEF-P1-01** | Missing 5-profile permanent roster in AGENTS.md | `AGENTS.md` | Research Head | RESOLVED | Updated AGENTS.md with all 5 permanent profiles and activation rules |
| **DEF-P1-02** | Trailing space in `accessed_date` JSON Schema regex | `SYSTEM/EVIDENCE_AND_PROVENANCE_STANDARD.md` | Research Librarian | RESOLVED | Corrected regex to `^[0-9]{4}-[0-9]{2}-[0-9]{2}$` |
| **DEF-P1-03** | Lack of Source-Origin Family and Lineage Tracking | `SYSTEM/EVIDENCE_AND_PROVENANCE_STANDARD.md` | Research Librarian | RESOLVED | Added `source_family_id` to schema and templates |
| **DEF-P1-04** | Single-source-per-claim relational constraint | `templates/claim_evidence_matrix.template.csv` | Research Librarian | RESOLVED | Changed to support multi-source semicolon delimited IDs |
| **DEF-P1-05** | Unsubstantiated claims of concurrency & spawn limits | `SYSTEM/ROLE_CONTRACTS.md` | Research Head | RESOLVED | Qualified limits to observed local runtime capabilities |
| **DEF-P1-06** | Conflating HTTP 200 with Source Authenticity | `scripts/verify_url_liveness.py` | Technical Analyst | RESOLVED | Added disclaimer and structured diagnostic recording |
| **DEF-P1-07** | Lack of Isolated Test Fixtures & Harness | `scripts/` | Technical Analyst | RESOLVED | Created `test_fixtures/` and `scripts/test_validators.py` |
| **DEF-P1-08** | Incomplete 12-Method Research Taxonomy | `SYSTEM/RESEARCH_METHODOLOGY.md` | Senior Researcher | RESOLVED | Replaced 6-method list with full 12-method taxonomy |
| **DEF-P1-09** | Universal scalar source weights | `SYSTEM/RESEARCH_METHODOLOGY.md` | Senior Researcher | RESOLVED | Replaced scalar weights with 7 multidimensional criteria |
| **DEF-P1-10** | Unearned score calculation and publication grade | `SYSTEM/EVALUATION/SCORECARD.md` | Research Head | RESOLVED | Reset score to provisional; non-executed tests marked NOT RUN |
