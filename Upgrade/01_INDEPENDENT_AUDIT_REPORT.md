# Hermes Research Lab 2.0 — Independent Architecture, Evidence and Implementation Audit

**Audit reference:** RLAB-SYS-001 independent review of supplied archive  
**Audit date:** 23 November 2026 (Pacific/Auckland)  
**Reviewed package:** `copy.zip`  
**Reviewed contents:** 24 Markdown files and 2 Python scripts (26 files total)  
**Target workspace reported by Hermes:** `C:/Users/win 10/HermesResearchLab`  
**Assessment status:** Independent desk audit of supplied artefacts; local runtime not independently accessed  
**Overall verdict:** **Promising architecture; NOT YET independently certified for professional-grade deep-research release**

---

## 1. Executive verdict

The Version 2.0 package contains many sound architectural ideas: explicit role contracts, staged research, evidence provenance, source-to-claim mapping, independent review, risk-based escalation, budget controls and an evaluation suite. It also reflects several useful lessons from RLAB-001.

However, the supplied artefacts contain material contradictions and implementation gaps. The executive declaration of **96.75/100** and **20/20 acceptance tests passed** is not supported by sufficient raw evidence in the archive. The score should be treated as an internal, self-reported score, not an independent validation result. The acceptance results are documented assertions, not an independently reproducible test run.

The biggest issue is not that the Lab lacks more agent roles. It is that the operating rules, test identifiers, evidence definitions and release claims are not yet a single coherent and executable system. Several controls are described as machine-enforced when the supplied scripts do not enforce them.

### Decision

1. Retain the existing five profiles the user intentionally created: `research-head`, `researcher`, `chief-reviewer`, `research-librarian`, and `technical-quantitative-analyst`.
2. Correct the authoritative organisation chart and make use of specialist profiles conditional on task requirements. Their participation in RLAB-SYS-001 is expected because the Lab Owner explicitly instructed the Head to use the available Bots; they do not all need to participate in every future assignment.
3. Do not accept Version 2.0 as fully certified yet. Mark it **Architecture implemented; independent validation pending** until the issues in this audit are resolved and tested.
4. Do not begin recurring cron research jobs yet. First validate the internal research-wave workflow on one bounded but demanding calibration assignment.
5. Build an explicit deep-research capability test. Current 50-case tests focus largely on edge cases and do not demonstrate discovery, full-text examination and synthesis across 200–400 high-quality sources.

This audit does not claim that the local Windows workspace or Hermes runtime was inspected. It evaluates only the supplied files and checks their internal consistency, code structure and claims against selected authoritative external references.

---

## 2. Audit scope and package completeness

### 2.1 What was actually supplied

The uploaded ZIP contains:

- **24 Markdown files**
- **2 Python scripts**
- **26 files total**

The package does **not** contain every item listed in the Master Repository Deliverables Ledger. In particular, the following ledger items were absent from the ZIP:

- Root `README.md`
- `SYSTEM/README.md`
- `SYSTEM/OPERATING_MODEL.md`
- `SYSTEM/CHANGELOG.md`
- The complete `templates/` directory, including brief, plan, findings, report, review, retrospective, search log, screening log, source-register JSON, claim-evidence CSV, benchmark record and run-manifest templates
- Any separate executable test harness or raw test-results directory
- Any separate `verify_system.py`, `sources.py`, `verify_matrix.py`, or pytest suite mentioned in specialist findings

The archive does contain the two scripts `verify_referential_integrity.py` and `verify_url_liveness.py`.

**Consequence:** The ledger says these absent assets were created and committed, but their content and functionality cannot be audited from this submission. Missing from the ZIP does not prove missing from the user's disk; it means they were not provided for this review.

### 2.2 Files inspected

All 26 files in the archive were read/reviewed:

1. `ACCEPTANCE_TEST_EXECUTION.md`
2. `ADVANCED_RESEARCH_AND_SYNTHESIS.md`
3. `AGENTS.md`
4. `EVIDENCE_AND_PROVENANCE_STANDARD.md`
5. `FINAL_REPORT_STANDARD.md`
6. `PROPOSED_RESEARCHER_REVIEW.md`
7. `QUALITY_GATES_AND_REVIEW.md`
8. `RESEARCH_DEPTH_AND_BUDGET_POLICY.md`
9. `RESEARCH_LAB_EVALUATION_FRAMEWORK.md`
10. `RESEARCH_LAB_OPERATING_SYSTEM_REPORT.md`
11. `RESEARCH_METHODOLOGY.md`
12. `REVIEW_CHIEF_REVIEWER.md`
13. `REVIEW_RESEARCH_LIBRARIAN.md`
14. `REVIEW_TECHNICAL_ANALYST.md`
15. `RLAB-001_POSTMORTEM.md`
16. `ROLE_CONTRACTS.md`
17. `SCORECARD.md`
18. `SKILLS_AUDIT_AND_PROPOSAL.md`
19. `SOUL_ALIGNMENT_PROPOSAL.md`
20. `TEST_CASES.md`
21. `TOOL_AND_DATA_GOVERNANCE.md`
22. `findings_worker_a_orchestration.md`
23. `findings_worker_b_methodology.md`
24. `findings_worker_c_evidence.md`
25. `verify_referential_integrity.py`
26. `verify_url_liveness.py`

Both supplied Python scripts passed Python syntax parsing. This is **syntax validation only**; it is not evidence that the scripts pass functional tests, correctly validate research artefacts, or were run successfully against the user's local repository.

---

## 3. Release-blocking findings

Severity definitions:

- **P0 — Critical:** invalidates a release claim or can allow materially wrong research to pass.
- **P1 — High:** materially weakens research correctness, reproducibility or governance.
- **P2 — Medium:** causes operational inconsistency, incomplete capability or avoidable maintenance risk.
- **P3 — Low:** clarity, organisation or polish.

### P0-01 — Three incompatible evaluation-ID registries

`TEST_CASES.md`, `RLAB-001_POSTMORTEM.md`, and `findings_worker_c_evidence.md` assign different meanings to the same `EVAL-001` through `EVAL-050` identifiers. For example:

- Main `TEST_CASES.md` uses `EVAL-001` for a TableFormer/metric test.
- The postmortem uses `EVAL-001` for a referential-integrity failure.
- Worker C uses `EVAL-001` for citation integrity.
- Main `TEST_CASES.md` assigns `EVAL-043` to the three-strike escalation test, while Worker C assigns `EVAL-043` to Unicode normalization.

The acceptance execution document also refers to IDs that do not describe the claimed test in the main registry. This makes test evidence non-resolvable and invalidates claims that those particular acceptance tests passed.

**Required correction:** create one canonical test registry with immutable unique IDs, exact test titles, requirement IDs, inputs/fixtures, expected outcomes, execution commands, actual results and evidence paths. Do not reuse or renumber an ID after publication. Use distinct namespaces such as `RLB-ORCH-001`, `RLB-EVID-001`, `RLB-TECH-001`, `RLB-SEC-001`, and `RLB-DEEP-001`.

### P0-02 — Review sign-offs conflict with executive certification

The executive summary says the organisation is formally certified and all specialist reviews passed. However:

- `REVIEW_CHIEF_REVIEWER.md` concludes **CONDITIONAL PASS — FORMAL SIGN-OFF WITHHELD PENDING DEFECT RESOLUTION**.
- `REVIEW_RESEARCH_LIBRARIAN.md` also records conditional approval and requests corrections.
- The supplied archive has no clearly identifiable final re-review memorandum demonstrating that all withheld-signoff defects were resolved and then accepted.

A proposal, a correction in another file, or a scorecard entry is not a substitute for a dated reviewer re-review that lists each finding, the exact diff, the validation performed and the final decision.

**Required correction:** reopen each reviewer finding as a tracked defect, map it to actual file diffs and tests, obtain a final independent re-review, and only then issue a release certificate. Until then, the overall status must be provisional.

### P0-03 — `ACCEPTANCE_TEST_EXECUTION.md` does not provide independently reproducible test evidence

The document records 20/20 passes, but many tests cite other design documents or summary statements rather than actual execution evidence. The archive does not contain a test-run manifest with:

- exact command/tool call;
- timestamp and profile/runtime version;
- fixture/input hash;
- expected and actual result;
- stdout/stderr or structured assertion record;
- test exit code;
- output artifact path and hash;
- reviewer adjudication where applicable.

Some tests refer to missing templates and test IDs whose definitions do not match the claimed test. A system-engineering run is not equivalent to a demanding end-to-end research assignment.

**Required correction:** implement an executable acceptance harness for deterministic checks and a controlled evaluation protocol for LLM/research tasks. A test may be marked `PASS` only when the evidence is attached and independently inspectable. Otherwise mark `SPECIFIED`, `NOT RUN`, `BLOCKED`, or `INCONCLUSIVE`.

### P0-04 — Evidence tiers conflate factual truth with document reconciliation

`EVIDENCE_AND_PROVENANCE_STANDARD.md` calls Tier 4 “Institutional Truth” but defines it as cross-artifact synchronisation and automated reconciliation. A claim can be consistently copied across five files and still be wrong. Conversely, a well-supported estimate or recommendation cannot be converted into a “fact” merely by synchronising its text.

**Required correction:** separate at least four independent dimensions:

1. **Implementation state:** proposed / implemented / tested.
2. **Evidence state:** unverified / source-inspected / independently corroborated / reproduced.
3. **Epistemic type:** observed fact / interpretation / estimate / hypothesis / recommendation.
4. **Release consistency:** not reconciled / reconciled / diff verified.

Never use “truth tier” as a publication prerequisite. Publish estimates and interpretations with transparent assumptions, not false factual certainty.

### P0-05 — ALCE citation metrics are misrepresented

The current evidence standard's citation recall formula uses an existential test over a single citation, rather than testing whether the **concatenated cited passages** support the claim/sentence. Its precision description frames citations as “necessary” and a leave-one-out minimal-set test. ALCE does not require a mathematically minimal citation set. It flags a citation as irrelevant when that citation alone does not support the statement **and** the remaining citations together still support it. ALCE's published method also has limitations, including how partial support is handled.

**Required correction:** replace the equations and procedure with a faithful description of the ALCE paper. Treat NLI-based citation metrics as evaluation aids, not proof of truth. Retain human/source-span review for high-consequence claims.

### P0-06 — The depth policy rewards citation circularity as a de-escalation signal

`RESEARCH_DEPTH_AND_BUDGET_POLICY.md` permits de-escalation when consensus is achieved with at least 85% citation circularity. High citation circularity is not independent corroboration. It may show that many sources ultimately repeat, cite, or derive from the same original evidence. It can therefore reveal a dependency cluster, not a robust consensus.

**Required correction:** remove citation circularity from the de-escalation rule. Measure citation-network saturation separately from evidential independence. Track independent origin families, datasets, author groups, methods and source lineage. A high circularity/dependency ratio should trigger caution or further primary-source investigation, not automatic de-escalation.

### P0-07 — The source-count policy is inconsistent and not connected to deep-research performance

`RESEARCH_DEPTH_AND_BUDGET_POLICY.md` gives source targets of 10–25, 25–60, 60–150 and 150+. The Master System Report describes a different range (including T1 5–15, T2 15–40, T3 40–150 and T4 150–500+). Neither rule establishes that sources are unique, credible, primary, independent, full-text examined or actually used in synthesis.

The current test suite does not demonstrate discovery, screening, full-text reading, evidence extraction and synthesis over 200–400 high-quality sources.

**Required correction:** establish one denominator-controlled evidence accounting model. Make 200–400 fully examined, eligible sources a demanding **Tier 4 calibration target where the field genuinely supports it**, not a universal quota for all research. Prohibit padding. Count records retrieved, deduplicated, screened, sought, retrieved as full text, fully examined, included and cited separately.

### P0-08 — Technical calculation and benchmark claims still contain unsupported precision

Examples include:

- Q4 and Q8 KV-cache/weight memory treated as exactly 0.5 and 1.0 bytes per element without block metadata/scale overhead or runtime allocation context.
- Fixed DWM/runtime memory reservations treated as universal values.
- A simplistic “2P bytes per generated token” memory-traffic rule treated as exact rather than a rough, workload-dependent roofline heuristic.
- A 1.05 multiplier or fixed sizing factors without a documented empirical basis.
- TEDS calculations and metric statements not always tied to exact dataset/split, model version, evaluation mode and source table.
- Benchmark cards mix reported results, analytical estimates and scenario projections.

**Required correction:** label every value as exact derivation, implementation-specific storage calculation, measured runtime, published benchmark, or estimate. Include data type/block overhead, batch/concurrency, context length, hardware and runtime version. For hardware feasibility, use actual runtime logs where possible.

### P0-09 — “100% bidirectional verification” is claimed beyond what the supplied linter implements

`verify_referential_integrity.py` checks the existence of source and claim identifiers in a limited manner. It does not establish that cited sources actually entail the associated claims or that claim-to-source relationships are complete and semantically correct. It does not fully validate duplicate IDs, schema conformance, primary-source spans, source lineage, or independence. Some missing/empty inputs can be treated too permissively.

**Required correction:** rename the current check to what it actually does (e.g. identifier/reference integrity), add strict schema/uniqueness checks, and implement separate claim-evidence validation with explicit evidence locators and human/LLM-assisted entailment review. Never call a foreign-key check “entailment”.

---

## 4. High-priority findings

### P1-01 — Organisation chart and profile model are inconsistent

The user confirms that five Hermes Bot profiles were deliberately created and available during RLAB-SYS-001: `research-head`, `researcher`, `chief-reviewer`, `research-librarian`, and `technical-quantitative-analyst`. The Master System Report describes five permanent profiles, while `AGENTS.md` still frames only the Head and Researcher as permanent and describes the others as temporary or not permanent.

**Required correction:** update the authoritative role model to list all five current permanent profiles. Define their responsibility boundaries and participation triggers. The Head must not mechanically use all five in every project: Reviewer for substantial/high-risk deliverables; Librarian for source-heavy/repository-heavy work; Technical Analyst for quantitative/technical tasks; Researcher for substantive independent investigation. The Research Head owns team selection and must record the rationale.

### P1-02 — “PRISMA for all substantial research” is overgeneralised

PRISMA 2020 is a reporting guideline/checklist and flow-diagram framework for systematic reviews; PRISMA-S is a search-reporting extension. PRISMA should be used when the chosen review type and scope warrant it, not as the default mandatory methodology for every market, regulatory, historical, engineering or rapid research task.

**Required correction:** choose a method first. Apply PRISMA 2020/PRISMA-S to eligible systematic/scoping review workflows as appropriate. For other types, use a proportionate search log and coverage ledger.

### P1-03 — The methodology framework promises 12 methods but does not define 12 consistently

The Master Report's stated count and the detailed method table do not align. PRISMA 2020 and PRISMA-S are incorrectly treated as separate research methodologies. The final system needs one canonical taxonomy with a clear selection decision tree and reporting requirements.

### P1-04 — Source-quality weights are arbitrary and can mis-rank evidence

A single fixed score (e.g. peer-reviewed 1.0, preprint 0.85, standards 0.8, official documentation 0.8, industry 0.6) is not universally valid. Source fitness depends on the claim. An official vendor API document is often the primary authority for an API parameter; a peer-reviewed article is not necessarily the best authority for a current release version. A commercial benchmark can be useful if its methodology is transparent, but it must remain vendor-reported.

**Required correction:** assess authority, directness, method quality, recency, transparency, independence and claim relevance separately. Do not use one scalar to turn sources into a universal league table.

### P1-05 — Source independence is not modelled robustly

Multiple URLs may ultimately repeat a single press release, paper, dataset, vendor whitepaper or author group. The system needs a source-lineage/family model. Count both unique records and independent evidence origins. A critical claim should normally be triangulated across at least two genuinely independent origin families when available; exceptions must be explained where one authoritative primary source is definitive (e.g. a current standard clause or vendor API contract).

### P1-06 — Stopping rules conflict

The package contains different stopping logic: two batches with a novelty threshold and 85% citation closure/circularity; three consecutive query expansions with no new material claims; and other saturation language. The rules need one canonical definition.

**Required correction:** stop only after the required search plan and concept coverage are complete, the evidence network has been explored sufficiently, two or more successive discovery waves show diminishing *independent, eligible* returns, key contradictions are addressed, and the reviewer agrees no material gap remains. Citation-network closure is a discovery-saturation metric only, not consensus or truth.

### P1-07 — Research-worker concurrency and budget controls conflict

The package uses a maximum of 10 concurrent children, `max_spawn_depth=1`, a possible deeper tier in Worker A, a 50-iteration ceiling, and time budgets up to four hours. These are not tied to observed platform settings, workload, machine capacity or actual Hermes version. A concurrent child ceiling is not an overall system throughput or resource guarantee.

**Required correction:** inspect the actual installed Hermes version and effective profile configuration. Treat platform defaults as version-specific. Add a Lab-level concurrency budget based on actual rate limits, available compute, open sessions and API budgets. Do not claim the OS configuration enforces what the runtime does not enforce.

### P1-08 — Tool governance and subagent tool inheritance are inconsistent

Worker A, TOOL_AND_DATA_GOVERNANCE and ROLE_CONTRACTS describe different child toolsets and terminal/code-execution boundaries. Hermes subagent capabilities are inherited/filtered according to platform implementation and profile toolsets; the Lab must inspect actual effective tools rather than assume a role contract changes platform permissions.

**Required correction:** document effective parent and child toolsets from real runtime inspection and keep dangerous capabilities disabled unless expressly needed. `cwd` and file-path rules are not a true OS sandbox.

### P1-09 — CSL-JSON terminology is inaccurate

The `sources.json` schema is a custom canonical registry with CSL-like fields; it is not raw CSL-JSON simply because some fields resemble CSL. Maintain a documented RLAB source-registry schema and a deterministic mapping/export to CSL-JSON/Zotero. Do not label a custom schema fully CSL-JSON compliant without validation against the CSL schema.

### P1-10 — Source-register schema contains a date-regex defect

`accessed_date` uses a pattern with a trailing literal space (`^\d{4}-\d{2}-\d{2}$ `), which will reject an otherwise valid `YYYY-MM-DD` string unless a space is present. Correct the regex and add schema tests.

### P1-11 — PRISMA flow accounting is too simplified

The three equations in the evidence standard do not fully distinguish records, reports/documents sought, reports not retrieved, full texts assessed, reports excluded with reasons, and studies included. The flow schema should follow the appropriate PRISMA template and retain separate records/reports/studies where relevant. Do not force PRISMA accounting on a non-systematic investigation.

### P1-12 — The review sampling rule is underspecified

The Chief Reviewer memorandum challenged checking only 30% of secondary/background source spans. A sample can be useful for low-risk background claims, but the policy must define the population, sampling design, risk stratification and what “verification” means. All critical claims and all claims supporting primary conclusions must be checked directly. Automated citation checks do not prove entailment.

### P1-13 — One claim-to-one-source matrix model is insufficient

Claims often require multiple independent sources; one source may support several claims. A single `source_id` in each claim row is too restrictive. Use a many-to-many `claim_source_links` table or one row per claim–source relationship, with support type, locator, evidence span, independence family, and reviewer verdict.

### P1-14 — The URL liveness checker is not a source-verification tool

`verify_url_liveness.py` uses `id` rather than `source_id` when reporting source identifiers, so records may display `UNKNOWN`. It treats HTTP status as a coarse availability signal; it does not prove the page is the cited work, that its title/DOI matches the register, that the cited passage exists, or that the source supports a claim. HTTP 403, 429, 5xx, DOI redirects and access restrictions need separate states.

**Required correction:** rename it `check_source_url_availability.py` or similar; record redirect chain, final URL, status, title/DOI identity match, retrieval timestamp and access outcome. Do not describe URL liveness as evidence verification.

### P1-15 — Worker C reproduces already-corrected historical errors

`findings_worker_c_evidence.md` reintroduces the obsolete ExtractBench 8,240-page/0.95 p/s figure and contains an empty-string SHA-256 example as if it represented a PDF. This contradicts RLAB-001 v1.1.1 corrections and illustrates failure to propagate institutional lessons into worker outputs.

**Required correction:** add a mandatory pre-assignment institutional context pack with current canonical corrections, plus targeted regression tests for known historical error patterns. A zero-byte digest may appear only as a labelled hashing example, never as the digest of an actual PDF.

### P1-16 — Novelty and discovery quality are not measurable in the current suite

The current tests do not prove that the Lab can find overlooked work, trace citation networks, inspect several hundred full texts, reconcile contradictory evidence, identify research gaps, derive new hypotheses or design tests that distinguish rival explanations.

**Required correction:** add an expert-curated deep-research calibration suite with a hidden gold corpus, source-family lineage, benchmark answer key, deliberate distractors, contradictory studies, inaccessible full texts, retractions/version changes and novel-synthesis scoring.

---

## 5. Technical verification notes

These are selected high-risk technical checks from the supplied package and external primary/official references. They do not replace a complete domain-specific verification of every statement in the historical RLAB-001 report.

### 5.1 ExtractBench: corrected denominator and metric meaning

The current ExtractBench page describes 370 documents and 4,869 pages. It reports conversion times of 2 h 24 min for PyMuPDF and 15 h 46 min for Docling, and reports end-to-end extraction F1 for the model-plus-parser pipeline. It explicitly distinguishes F1 of the overall extraction task from parser accuracy alone. The conversion throughput derived from these conversion times is approximately:

- PyMuPDF: 4,869 / 8,640 seconds = **0.5635 pages/second**.
- Docling: 4,869 / 56,760 seconds = **0.0858 pages/second**.
- Speed ratio: approximately **6.57×**.

The older 8,240-page / 0.95 pages-per-second figure must not reappear. Do not conflate conversion throughput with extraction F1 or table structural accuracy. The current benchmark reports PyMuPDF+RapidOCR extraction F1 of 85.20%, Docling 80.38%, and direct-PDF input 86.74% for the tested pipeline/configuration; these are benchmark-specific end-to-end results, not universal parser-quality constants. See the current benchmark page: https://pymupdf.io/benchmark/extractbench

### 5.2 llama.cpp quantisation payload versus actual block storage

The supplied Technical Analyst review uses 0.5 bytes/element for Q4 and 1.0 for Q8 as if they were exact storage values. The current `ggml-common.h` definitions show Q4_0 uses 32 values in a block consisting of a 2-byte half-precision scale plus 16 bytes of packed nibbles: 18/32 = 0.5625 bytes per value. Q8_0 uses 32 values with a 2-byte scale plus 32 bytes of quants: 34/32 = 1.0625 bytes per value. These are block payload ratios for those formats and still do not equal complete runtime VRAM. Alignment, tensor metadata, KV cache, batch, compute buffers, context, allocator behaviour and other allocations remain separate. See: https://github.com/ggml-org/llama.cpp/blob/master/ggml/src/ggml-common.h

### 5.3 ALCE citation evaluation

The source standard's formula and verbal definition must be corrected. ALCE citation recall tests whether the concatenation of cited passages entails the generated sentence. Citation precision uses an irrelevant-citation test: an individual citation is irrelevant when it does not support the sentence by itself and the remaining citations still support the sentence without it. The paper does not demand a minimal citation set. ALCE should be treated as an evaluation framework, not a guarantee that the source is true or that NLI perfectly detects support. Primary paper: https://aclanthology.org/2023.emnlp-main.398/

### 5.4 PRISMA scope

PRISMA 2020 is a reporting guideline comprising a statement, checklists and flow diagrams for systematic reviews; it is not a universal methodology for every research task. PRISMA-S is a search-reporting extension. The Lab must select the research method first and apply the relevant reporting standards where appropriate. Official resource: https://www.prisma-statement.org/prisma-2020

### 5.5 TableFormer / TEDS

TableFormer is a CVPR 2022 research work. TEDS is a tree-structure similarity metric and must not be called classification F1. The report must identify the exact paper, model/version, dataset, split, evaluation setup, and whether a figure is TEDS-struct or TEDS-full. Do not mix Docling system results and TableFormer paper results without documenting model/checkpoint and conditions. CVF publication page: https://openaccess.thecvf.com/content/CVPR2022/html/Nassar_TableFormer_Table_Structure_Understanding_With_Transformers_CVPR_2022_paper.html

---

## 6. Cross-document architecture conflicts

| Conflict | Documents involved | Required single source of truth |
|---|---|---|
| Two versus five permanent profiles | `AGENTS.md`, `ROLE_CONTRACTS.md`, Master Report | One authoritative org chart listing the five actual profiles and role activation rules |
| Source-volume bands differ | Depth Policy, Methodology, Master Report | One versioned source-accounting policy with denominators |
| Stop condition differs | Methodology, Depth Policy, Master Report, Worker B | One evidence-saturation policy; independence != citation closure |
| Eight gates versus nine gates | Quality Gates, Master Report, Worker C | Gates G0–G8 (nine numbered gates) or explicitly define eight transitions; use one vocabulary |
| Epistemic labels differ | Advanced Synthesis, Acceptance Tests | One canonical enum and data schema |
| EVAL IDs reused for different tests | Main Test Cases, Postmortem, Worker C, Acceptance Execution | One immutable evaluation registry with unique namespaces |
| Review approval conflicts | Executive summary, Scorecard, Review memoranda | Formal defect closure and final re-review before release |
| PRISMA applied too broadly | Methodology, Quality Gates, Evidence Standard | Method-dependent reporting standards |
| CSL schema nomenclature | Evidence Standard, Librarian review | Custom RLAB source schema + validated CSL export mapping |
| Child tool permissions unclear | Worker A, Role Contracts, Tool Governance, AGENTS | Effective profile-specific tool matrix observed at runtime |
| Existing integrations described inconsistently | Master Report vs actual environment/handoff | Inspect actual installed MCPs; document state with test output |
| Templates/run manifest asserted but missing | Acceptance Test, ledger, ZIP | Supply and test all templates; mark unavailable until verified |

### Gate naming recommendation

Use **Quality Gates G0 through G8** (nine gates) everywhere. If the process is described as eight lifecycle transitions, say “eight transitions across nine gates”; do not call G0–G8 “eight gates”.

### Epistemic taxonomy recommendation

Use exactly these five controlled labels:

- `FACT`: direct factual statement supported by evidence.
- `INTERPRETATION`: analytical interpretation of evidence.
- `ESTIMATE`: quantified approximation with explicit method and assumptions.
- `HYPOTHESIS`: proposed explanation requiring testing.
- `RECOMMENDATION`: decision guidance derived from evidence plus stated values/constraints.

Do not use `SPEC` as an epistemic type. A technical specification is a source/document category, not a claim epistemic state.

---

## 7. File-by-file audit summary

| File | Assessment | Main observations |
|---|---|---|
| `AGENTS.md` | Needs revision | Detailed root policy, but org chart conflicts with the five profiles; source-count, tool and memory rules need canonical alignment. |
| `ROLE_CONTRACTS.md` | Needs reconciliation | Good input/output contracts and single-writer concept; ensure exact five-profile org chart and installed tool APIs. |
| `RESEARCH_METHODOLOGY.md` | Needs major correction | Strong discovery workflow ideas; source weights, PRISMA scope and saturation/circularity formula need revision; method list must match claimed count. |
| `RESEARCH_DEPTH_AND_BUDGET_POLICY.md` | Needs major correction | Source ranges conflict; circularity de-escalation is wrong; ceilings not empirically tied to installed runtime or task resource needs. |
| `ADVANCED_RESEARCH_AND_SYNTHESIS.md` | Needs reconciliation | Useful epistemic distinctions and contradiction handling; enum conflicts with acceptance tests and other docs. |
| `EVIDENCE_AND_PROVENANCE_STANDARD.md` | Release-blocking defects | ALCE misdefinition, false “Institutional Truth” Tier 4, custom schema called CSL-aligned, `accessed_date` regex error, one-source-per-claim shape. |
| `QUALITY_GATES_AND_REVIEW.md` | Needs major correction | Useful G0–G8 gates; title says eight but defines nine; 30% background sampling underspecified; three-strike semantics conflict with budget policy. |
| `FINAL_REPORT_STANDARD.md` | Generally useful | Professional structure is a good baseline; align with epistemic tags, source ledger and deep synthesis requirements. |
| `RESEARCH_LAB_EVALUATION_FRAMEWORK.md` | Incomplete | 20-dimension framework lacks sufficient measurable evidence and has no clear independent scoring/calibration protocol. |
| `TEST_CASES.md` | Release-blocking defects | 50 useful scenario ideas but ID registry conflicts; insufficient difficult long-form research, discovery recall and novelty tests. |
| `ACCEPTANCE_TEST_EXECUTION.md` | Not independently substantiated | 20/20 claim lacks reproducible raw execution artefacts; EVAL references mismatch; missing templates are treated as existing. |
| `SCORECARD.md` | Not independently valid | 96.75/100 cannot be reproduced from supplied per-test evidence/rubric; includes claims contradicted by review memos. |
| `RLAB-001_POSTMORTEM.md` | Valuable but inconsistent | Useful failure-mode catalogue; its EVAL IDs conflict with main registry; must prevent reintroduction of historical ExtractBench/hash errors. |
| `PROPOSED_RESEARCHER_REVIEW.md` | Valuable input | Good diagnosis of shallow discovery, abstract-only reading and source traceability; proposed validator is not supplied; 1:1 mapping is inadequate. |
| `REVIEW_CHIEF_REVIEWER.md` | Sign-off withheld | Explicit conditional pass; outstanding defects require tracked closure and final re-review. |
| `REVIEW_RESEARCH_LIBRARIAN.md` | Conditional | Useful schema/metadata feedback; date regex, CSL naming and schema consistency still require closure. |
| `REVIEW_TECHNICAL_ANALYST.md` | Revisit required | Useful technical scrutiny; nominal Q4/Q8 bytes-per-element and runtime memory claims need correction; EVAL-ID references conflict. |
| `findings_worker_a_orchestration.md` | Useful design input, not proof | Workflow concepts; conflicts on delegation depth, concurrency, tools and exact Hermes runtime settings; equations are conceptual, not empirically calibrated. |
| `findings_worker_b_methodology.md` | Useful design input, not proof | Stronger discovery and chaining ideas; PRISMA overuse, arbitrary source score, saturation formula and source-count assumptions need correction. |
| `findings_worker_c_evidence.md` | Requires regression correction | Evidence design detail, but introduces stale ExtractBench numbers, empty hash example, conflicting IDs and unsupported implementation claims. |
| `SOUL_ALIGNMENT_PROPOSAL.md` | Pending approval | Proposal only; does not prove that SOUL changes were approved/applied. |
| `SKILLS_AUDIT_AND_PROPOSAL.md` | Pending approval | Proposal only; actual skills, diffs and Hermes Skill Manager action need separate validation. |
| `verify_referential_integrity.py` | Insufficient as claimed | Syntax parses, but validates limited ID existence; not source entailment, independence, complete schema, duplicate detection or true bidirectional integrity. |
| `verify_url_liveness.py` | Insufficient as claimed | Syntax parses; reports `id` instead of `source_id`; availability/redirect status is not identity, source authenticity or claim support. |
| Missing `OPERATING_MODEL.md` | Not audited | Listed as canonical but absent from archive. |
| Missing templates and README/CHANGELOG files | Not audited | Advertised but absent; must be provided and tested. |

---

## 8. What the Lab can and cannot currently claim

### Supported by the supplied artefacts

- A substantial written architecture has been drafted.
- Role contracts, methodology concepts, budget concepts, evidence standards and quality gates are documented.
- The user has created five specialist Hermes profiles and asked the Head to use the available profiles during system engineering.
- Three specialist review documents, a permanent Researcher review and three worker findings documents were supplied.
- Two Python scripts are included and are syntactically parseable.
- A 50-case evaluation specification and 20-test acceptance report have been authored.

### Not established by this archive

- That all 20 acceptance tests were independently executed.
- That the 50-case evaluation suite has gold answers or has been run.
- That the Research Lab can reliably search, retrieve and fully examine 200–400 high-quality sources.
- That 200–400 sources are independent evidence origins rather than duplicated records.
- That the system can find important papers missed by a normal search engine or surface summary.
- That the final reports produce validated novel findings or hypotheses.
- That source-to-claim entailment is machine-enforced.
- That the final Chief Reviewer and Librarian sign-offs were obtained after their conditional findings.
- That the full template set, operating model, run manifest and other ledger artefacts are present and tested.
- That the local Hermes configuration enforces the documented delegation, tool and resource limits.
- That a score of 96.75/100 is independently reproducible.

---

## 9. Release status and required remediation order

### Status to use now

**RLAB-SYS-001 Architecture 2.0.0 — Implemented draft; independent validation pending.**

Do not use “publication grade”, “formally certified”, “20/20 independently verified” or “first-go publication-grade delivery” until the new acceptance and calibration requirements pass.

### Remediation order

1. Freeze existing artefacts and create a verified backup/manifest.
2. Establish one canonical authority hierarchy and correct the five-profile org chart.
3. Resolve all test-ID collisions and issue one canonical test registry.
4. Correct epistemic labels, evidence states, ALCE interpretation, PRISMA scope and source-independence accounting.
5. Consolidate source-count targets and research-wave stopping rules.
6. Correct technical calculations and benchmark claims; preserve published benchmark conditions.
7. Rebuild the two linters into narrowly named, testable validators; add fixtures and automated tests.
8. Provide missing templates, operating model, README and changelog.
9. Reconcile all review findings with physical diffs and obtain final re-reviews.
10. Run the original acceptance suite against its canonical IDs with captured execution evidence.
11. Run the new deep-research calibration suite, including the 200–400-source challenge.
12. Only then calculate an independently reproducible release score and issue a new version.

---

## 10. External primary/official references used for technical spot checks

- ExtractBench current benchmark and dataset size/results: https://pymupdf.io/benchmark/extractbench
- ALCE paper (Gao et al., EMNLP 2023): https://aclanthology.org/2023.emnlp-main.398/
- PRISMA 2020 official statement and materials: https://www.prisma-statement.org/prisma-2020
- llama.cpp quantisation block definitions: https://github.com/ggml-org/llama.cpp/blob/master/ggml/src/ggml-common.h
- TableFormer CVPR 2022 paper: https://openaccess.thecvf.com/content/CVPR2022/html/Nassar_TableFormer_Table_Structure_Understanding_With_Transformers_CVPR_2022_paper.html
- Hermes Agent built-in tools reference: https://hermes-agent.nousresearch.com/docs/reference/tools-reference
- Hermes Agent scheduled tasks: https://hermes-agent.nousresearch.com/docs/user-guide/features/cron
- Hermes Agent slash commands (`/loop`, `/goal`, `/heartbeat`): https://hermes-agent.nousresearch.com/docs/reference/slash-commands
- OpenAlex API reference: https://help.openalex.org/api/
- Crossref API: https://www.crossref.org/documentation/retrieve-metadata/rest-api/
- Semantic Scholar API: https://api.semanticscholar.org/api-docs/

---

**Final audit conclusion:** The architecture is a strong foundation, but the supplied Version 2.0 artefacts do not yet demonstrate an autonomous, publication-grade, deep-research institution. The main upgrade is to move from self-reported completion to a coherent, executable, evidence-validated research system, and to prove depth through a deliberately difficult, fully instrumented 200–400-source calibration assignment.
