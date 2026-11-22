RLAB-SYS-002 — Independent Audit Remediation, Deep-Research Pipeline and Calibration Engineering
To: @research-head in the existing canonical Research Head Bot Chat
Project ID: RLAB-SYS-002
Target workspace: C:/Users/win 10/HermesResearchLab
Authority: Research Lab Owner
Execution mode: One user-level assignment with multiple internal workstreams, evidence checks and review stages
Status: Implementation directive; no release certification may be assumed
0. Non-negotiable instruction
This is not a request to write a polished completion report claiming the Lab is now perfect. It is an engineering and verification assignment.

The supplied RLAB-SYS-001 Version 2.0 archive has been independently audited. A detailed audit is available at:

C:/Users/win 10/HermesResearchLab/UPGRADE/01_INDEPENDENT_AUDIT_REPORT.md

The corrected operating blueprint is:

C:/Users/win 10/HermesResearchLab/UPGRADE/02_DEEP_RESEARCH_OPERATING_BLUEPRINT.md

The deep-research calibration suite is:

C:/Users/win 10/HermesResearchLab/UPGRADE/03_DEEP_RESEARCH_CALIBRATION_SUITE.md

Read these complete documents before changing the repository. If these files have not yet been copied into the workspace, ask the Lab Owner to place the supplied upgrade pack in UPGRADE/. Do not invent or reconstruct the missing documents from their filenames.

The independent audit found critical conflicts in test IDs, evidence standards, reviewer sign-offs, source-count targets, stopping rules, technical memory accounting and the supplied validators. The current 96.75/100 score and 20/20 acceptance claim are not independently substantiated by the supplied artefacts. The correct starting status is:

RLAB-SYS-001 Architecture 2.0.0 — Implemented draft; independent validation pending.

Do not claim a new score, “publication grade”, complete certification or 100% acceptance until the required evidence exists and is independently reviewed.
1. Organisation and profile instructions
The Lab Owner deliberately created and maintains these five permanent Hermes profiles:
1. research-head — Research Director.
2. researcher — Senior Research Analyst.
3. chief-reviewer — Chief Reviewer.
4. research-librarian — Research Librarian / Knowledge Curator.
5. technical-quantitative-analyst — Technical & Quantitative Analyst.
Do not delete, hide, rename, recreate or demote any of these profiles. Do not treat them as temporary subagents. They are permanent profiles in the current Lab organisation.

For this RLAB-SYS-002 engineering assignment, involve all five profiles because the Lab Owner explicitly expects specialist use:
- researcher: independently analyse the earlier RLAB-001 failures and check whether proposed corrections cover the empirical failure modes.
- chief-reviewer: independently audit the proposed remediation, challenge the evidence standard and test registry, and retain authority to reject.
- research-librarian: inspect source-registry fields, source identity, source-family lineage, deduplication, provenance and review/search logs.
- technical-quantitative-analyst: recalculate technical equations, unit conversions, quantisation block costs, benchmark arithmetic, statistics and resource models.
- research-head: owns implementation, orchestration, synthesis, change control and final report.
Do not ask all five profiles to do overlapping work. Give each a self-contained bounded assignment and unique output path. Capture the real message_agent task and actual delivered response for each permanent profile. A queued acknowledgement is not completion.

Use temporary delegate_task workers only for distinct ephemeral tasks that require additional capacity. Do not rely on fixed three-worker staffing. Use as many as justified by independent workstreams, subject to the actual installed Hermes limits and resource budget.
2. Verify the local Hermes runtime before making platform-specific changes
The installed Hermes version and effective runtime configuration must be discovered, not inferred from online documentation or another machine.

Record:
- exact Hermes version/build;
- operating system and Python/runtime version where relevant;
- active profile names and their profile paths;
- effective model/provider identifiers, where visible;
- enabled toolsets and actual tool availability for each profile;
- delegation defaults and effective limits;
- messaging protocol and actual message_agent behaviour;
- whether the gateway/backend is running;
- whether cron functionality is enabled (inspection only; do not create jobs);
- shared workspace and current working directory as confirmed by runtime output;
- current MCP/skills connection state, including existing Consensus and Zotero setup if still configured.
Use the correct location for every command. PowerShell commands belong in Windows PowerShell. Slash commands belong only in a Hermes interface that supports them. Normal Bot assignments should be sent as normal messages to the canonical Bot Chats. Do not tell the Lab Owner to type unsupported slash commands into the Desktop Bot Chat composer.

Do not print or request secrets, tokens, API keys, .env files or unrelated personal documents. Do not claim a filesystem sandbox merely because terminal.cwd is configured.
3. Establish a safe change-control baseline
Before editing:
1. Inspect the complete current repository tree.
2. Record exactly which files and directories exist.
3. Record missing ledger assets as missing; do not fabricate placeholders.
4. Create a dated backup or version-control branch using the approved local workflow.
5. Capture the baseline file manifest and SHA-256 hashes of the files to be changed.
6. Preserve all RLAB-001 v1.0, v1.1 and v1.1.1 historical artefacts unchanged.
7. Preserve the RLAB-SYS-001 Version 2.0 artifacts as historical snapshots or tagged version.
8. Do not overwrite SOUL.md files without explicit Lab Owner approval.
9. Do not edit the historical correction logs to make old status statements appear correct. Record remediation in a new changelog/defect register.
Create an upgrade area or approved branch for RLAB-SYS-002. Single-writer rule: one designated owner writes each mutable target file; workers write separate findings files; Research Head merges through explicit diffs.
4. Canonical issue register and authority hierarchy
Create a stable defect/decision register with immutable IDs, severity, source artefact, exact affected section/line, evidence, proposed fix, owner, status, physical diff path and re-test result.

At minimum, create tracked issues for all P0 and P1 findings in the Independent Audit Report. Do not close a finding because a worker says it is fixed. Closure requires:
1. the actual edit;
2. diff evidence;
3. the test that proves the fix;
4. reviewer verification;
5. cross-document impact check.
Establish an authoritative document hierarchy, for example:
1. AGENTS.md — short root policy and pointers only;
2. SYSTEM/OPERATING_MODEL.md — lifecycle and state transitions;
3. SYSTEM/ROLE_CONTRACTS.md — authority, responsibilities, input/output contracts;
4. specific normative standards for method, depth, evidence, quality, governance and reporting;
5. schemas/scripts/tests implementing the normative controls;
6. case studies, findings and historical records as non-normative evidence.
Where documents conflict, do not silently choose one. Record the conflict, recommend the authoritative rule, obtain any needed owner approval, and propagate the correction.
5. Mandatory remediation workstreams
Workstream A — Organisational model and delegation
Owner: Research Head, with Senior Researcher and Chief Reviewer review.
- Reconcile AGENTS.md, ROLE_CONTRACTS.md, Master Report and the actual five-profile roster.
- Define the permanent mandate and activation triggers for all five profiles.
- Define when profiles are omitted and how the Head justifies staffing.
- Distinguish permanent message_agent work from ephemeral delegate_task assignments.
- Define task payloads for fresh-context children, including role-specific instructions, scope, sources, expected outputs, paths, constraints and success conditions.
- Verify actual tool inheritance/permissions in the installed runtime.
- Distinguish queue/accepted/started/completed/failed states; a queued message is not a delivered result.
- Preserve unique worker output files and single-writer merge control.
- Remove any claim that concurrency or spawn-depth limits are enforced unless verified in the live installation.
Workstream B — Methodology, source discovery and depth
Owner: Senior Researcher, with Research Librarian.
- Replace inconsistent methodology counts with the 12-method taxonomy in the Deep Research Operating Blueprint.
- Distinguish research method from reporting guideline. PRISMA 2020/PRISMA-S apply where the chosen review type warrants them; do not force them on all projects.
- Replace arbitrary universal source-quality scalar weights with separate claim-specific dimensions: authority, directness, method quality, transparency, recency, independence and relevance.
- Define query logs and six-channel discovery expectations for T4 tasks where appropriate.
- Add backward/forward citation chasing and search for negative, null, contradictory and replication evidence.
- Add a full evidence funnel: raw records → unique records → screened → full text sought → retrieved → examined → included → cited.
- Ensure abstract-only sources are never represented as full-text examined.
- Replace the 85% citation-circularity de-escalation rule. High circularity is a source-dependence signal, not consensus.
- Adopt the proposed saturation logic as an internal heuristic that must be calibrated, not as universal mathematical truth.
- Document how the Lab can pursue a 100–300 fully examined source Tier 4 challenge without padding the corpus.
Workstream C — Evidence schema, provenance and source independence
Owner: Research Librarian, with Senior Researcher and Chief Reviewer.
- Replace the current false “Tier 4 Institutional Truth” model with orthogonal implementation, evidence, reconciliation and epistemic states.
- Use the canonical epistemic types: FACT, INTERPRETATION, ESTIMATE, HYPOTHESIS, RECOMMENDATION.
- Fix the accessed_date JSON Schema regex trailing-space defect.
- Do not label a custom registry as raw CSL-JSON. Name it RLAB Source Registry and implement a documented, tested CSL-JSON export mapping if required.
- Implement many-to-many claim-source links rather than a one-source-per-claim field.
- Add source-family/lineage IDs so dependent sources are not counted as independent corroboration.
- Correct the ALCE metric description using the original Gao et al. EMNLP 2023 paper: citation recall checks the concatenated cited passages; citation precision's irrelevant-citation criterion does not require a minimal citation set.
- Treat ALCE/NLI as aids, not ground truth.
- Implement full-text examination records with page/section/table/figure/paragraph locators and extraction status.
- Fix PRISMA flow accounting to use the appropriate record/report/study stages and only apply it where relevant.
Workstream D — Quantitative and technical correctness
Owner: Technical & Quantitative Analyst; independent recalculation by Chief Reviewer.
- Correct Q4/Q8 block storage arithmetic: nominal 0.5/1.0 bytes per parameter is not the exact Q4_0/Q8_0 block payload. For llama.cpp Q4_0 the current block structure is 18 bytes for 32 values (0.5625 bytes/value); Q8_0 is 34 bytes for 32 values (1.0625 bytes/value). Distinguish those format-specific block sizes from full model-file and runtime memory.
- Re-derive KV cache using model architecture, layer count, KV heads, head dimension, context length, cache data type/block layout and concurrent slots/batch. Preserve exact assumptions.
- Do not use universal fixed DWM/runtime memory allocations without measurement or a labelled scenario estimate.
- Remove or clearly qualify unsupported exact performance rules such as universal “2P bytes/token” and undocumented 1.05 multipliers.
- Correct ExtractBench: current page shows 370 docs / 4,869 pages, conversion time 2 h 24 min vs 15 h 46 min. Derived conversion throughput is approximately 0.5635 p/s vs 0.0858 p/s. This is conversion throughput, not extraction F1 or parser accuracy. The current page reports end-to-end extraction F1 under its tested pipeline; label conditions explicitly.
- Retire Worker C's old 8,240-page/0.95 p/s figure and empty-string PDF hash example; add regression tests to prevent recurrence.
- Separate TableFormer TEDS-struct/TEDS-full from classification F1 and tie every result to the paper/system, dataset, split and table.
- Reconcile GraphRAG chunk/call arithmetic from declared tokens, chunk size, overlap, concurrency and call types. Do not describe a scenario as universal.
- Make any benchmark record distinguish: published benchmark, independently reproduced result, analytical estimate, scenario projection and unverified claim.
Workstream E — Quality gates, test registry, acceptance and score
Owner: Research Head; Chief Reviewer owns independent adversarial evaluation.
- Use one canonical gate list G0–G8 (nine numbered gates) everywhere, with the eight-transitions wording only if clearly defined.
- Resolve all existing EVAL ID collisions. Do not reuse original IDs. Create a canonical migration map from old IDs to new namespaced IDs.
- For each test, define a fixture, preconditions, expected result, execution method, actual output, evidence path, pass/fail and reviewer.
- Separate deterministic automated tests from human-scored research evaluations.
- Do not use another system document as sole evidence that a test passed.
- Fix Acceptance Test references whose IDs do not match their claimed semantics.
- Retain the original 50 cases as historical requirements, but map each into one canonical registry.
- Add the RLB-DEEP-CAL-001 benchmark tasks and thresholds from the Calibration Suite.
- Recalculate the institutional score only from recorded results and a pre-registered rubric. If data is absent, mark N/A/not run; do not award assumed points.
- A high composite score cannot override a critical hard-stop.
Workstream F — Automated validators and reproducibility harness
Owner: Technical Analyst with Research Librarian; Chief Reviewer tests the tests.

Inspect and correct the supplied scripts:
1. verify_referential_integrity.py: keep it narrowly named and make it strictly validate IDs, schema, duplicates, missing files, and both sides of defined relationships. Do not call ID existence “entailment”.
2. verify_url_liveness.py: use source_id, record final URL/redirect chain/status/retrieval time and distinguish available, blocked, rate-limited, not found, timeout and DOI resolution states. URL availability is not source identity or claim support.
Create an executable test suite and safe fixtures. At minimum, tests must cover:
- valid source records;
- invalid/missing dates;
- duplicate source IDs and claim IDs;
- unresolved source/claim links;
- links to nonexistent sources;
- malformed DOI and URL;
- multiple sources per claim;
- source family dependence;
- a URL that redirects to the wrong title;
- 403/404/429/5xx/timeouts;
- full-text not retrieved but mistakenly marked examined;
- malformed screening totals;
- missing required files;
- report references to absent IDs;
- correction diff not propagated;
- injected untrusted instructions in source text.
Run the tests in an isolated temporary test fixture directory, not against the canonical project data. Preserve captured command, exit code, stdout/stderr, test report, tool/runtime versions and fixture hashes. Do not run broad crawls or network validation against all sources without resource approval.
Workstream G — Missing deliverables and document reconciliation
Owner: Research Head; Librarian validates the tree.

Inspect whether the user's actual workspace contains all ledger items absent from the submitted audit ZIP:
- root README.md;
- SYSTEM/README.md;
- SYSTEM/OPERATING_MODEL.md;
- SYSTEM/CHANGELOG.md;
- all twelve templates;
- any scripts/tests claimed by Worker C but missing from the archive.
If they exist locally, inspect and include them in the audit. If they do not exist, create them from approved canonical standards. Never create empty placeholders and mark them complete.

Align all normative documents to the Deep Research Operating Blueprint. Keep AGENTS.md short and non-duplicative. Add a versioned change log with migration notes from 2.0.0 to the proposed next version.

Do not silently apply the pending SOUL_ALIGNMENT_PROPOSAL.md or SKILLS_AUDIT_AND_PROPOSAL.md. Inspect and present diffs for Lab Owner approval. Do not make skill-management calls with unverified API syntax.
6. Deep-research capability requirements
The Lab Owner's most important requirement is not bulk scraping; it is deep research and credible new synthesis.

Implement a Tier 4 benchmark that targets 100–300 eligible high-quality sources actually examined in full text, when the topic and lawful access genuinely support this. The policy must require the full funnel and must never count raw search hits, abstracts or duplicated versions as full-text examination.

The deep-research test must include:
- at least six appropriate discovery channels where the field supports them;
- scholarly discovery plus primary standards, official documentation, source code, datasets and regulatory sources as appropriate;
- forward/backward citation chaining;
- author, group, dataset and terminology tracking;
- deliberate search for null, negative, critical and failed-replication evidence;
- source-origin family and dependency analysis;
- 100–300 full-text examination records where feasible;
- at least two independent evidence-origin families for major claims where available, with documented single-source exceptions for authoritative technical/legal facts;
- a hidden reference corpus and expert-set expected claims;
- full text locators and extraction evidence;
- source/claim many-to-many graph;
- contradiction and uncertainty register;
- quantitative reproduction and code/logs for benchmark claims where feasible;
- cross-source mechanism synthesis and falsifiable hypotheses;
- independent reviewer evaluation;
- no unsupported first-ever/world-first claims.
Do not force 100–300 sources on every project. It is a flagship T4 calibration challenge, not a generic quota. If the evidence universe is too small, show the census/saturation proof; if access prevents full text, disclose the limitation.
7. Research loops and cron policy
Implement bounded internal research waves, not unbounded self-repetition.

A wave must state its gap, predicted value, owner, queries/sources to avoid repeating, budget, deliverable and stopping condition. The loop is:

Findings → gap/contradiction map → targeted search → new evidence → updated claim graph → independent challenge → continue/stop decision.

Separate discovery waves from review/revision strikes. A reviewer-directed research wave is not automatically a strike against an author.

Do not create any new cron jobs during this implementation assignment. Do not enable a permanent /loop or /goal for research without explicit Lab Owner approval. First implement and validate on-demand single-assignment waves.

Document the correct future use:
- delegate_task for parallel project-specific researchers;
- /loop for bounded repeat checks in a live session;
- /goal for objective-driven continuation with a strict budget/exit criteria;
- cron for durable scheduled new-paper surveillance, source freshness checks or benchmark updates, only after validated source registry and a real recurring requirement; cron needs the local Hermes scheduler/gateway running.
A recurring literature cron must be idempotent, deduplicate, track new/changed/retracted/superseded material, produce a delta report, respect budgets/rate limits, never silently rewrite a published report, and support pause/remove. The scheduled task runs in a fresh session; its prompt must be self-contained.
8. Validation plan and acceptance sequence
Phase 1 — Remediation validation
- All P0 defects closed with diffs and tests.
- P1 issues either closed or formally accepted as limitations by the Lab Owner.
- Single source of truth for profiles, gate IDs, EVAL IDs, epistemic types, source schema and stopping rules.
- Scripts pass isolated test fixtures and fail correctly on bad data.
- Missing templates/docs either verified or created and tested.
- Final independent Chief Reviewer re-review explicitly resolves previous conditional findings.
Phase 2 — Bounded deep-research pilot
Run a controlled pilot with 30–60 full-text sources from more than one evidence-origin family. This is a pipeline test, not proof of Tier 4 capability. Validate search logs, full-text evidence spans, source family links, claims matrix, calculation checking, Researcher contribution, reviewer veto and correction propagation.
Phase 3 — Tier 4 flagship calibration
Run the 100–300-source challenge from the approved benchmark suite on a fresh Research Head assignment. Use hidden gold sources and expert scoring. Capture all worker outputs, source accounting, queries, tool/version records, full-text examinations, claim graph, reviews, corrections and raw scores.

Do not call the Lab professionally calibrated until the Tier 4 challenge and hard gates pass. If it fails, publish a gap report and remediation plan, not a false certificate.
9. Release and report requirements
Create:
- SYSTEM/UPGRADE/REMEDIATION_REGISTER.md
- SYSTEM/UPGRADE/VERSION_2_1_CHANGELOG.md
- SYSTEM/UPGRADE/EVAL_ID_MIGRATION_MAP.md
- SYSTEM/EVALUATION/CANONICAL_TEST_REGISTRY.md
- SYSTEM/EVALUATION/DEEP_RESEARCH_CALIBRATION_RESULTS.md (mark NOT RUN until run)
- updated authoritative operating documents and missing templates;
- validator scripts and tests;
- final review memoranda after actual re-review;
- SYSTEM/RESEARCH_LAB_V2_1_REMEDIATION_REPORT.md.
The final report must state:
1. each defect and its status;
2. every file changed and why;
3. baseline and final hashes or commit diff;
4. which tests were actually run, with output/evidence;
5. what was not run;
6. local Hermes version and observed capabilities;
7. actual profile participation evidence;
8. source counts by every funnel stage for any research pilot;
9. review verdict and remaining blockers;
10. whether 100–300-source deep research has actually been tested or only specified;
11. whether cron is enabled or merely documented;
12. a revised score only if independently reproducible.
10. Prohibitions
- Do not fabricate tool calls, worker participation, test runs, source reads, full-text coverage, reviewer approvals or score values.
- Do not state all 25 RLAB-001 failures are eliminated without a test tied to each failure and actual evidence.
- Do not use one source family as multiple independent confirmations.
- Do not confuse HTTP 200 with source authenticity or claim entailment.
- Do not mark a claim true because source IDs resolve.
- Do not force every project to 100–300 sources.
- Do not run unlimited loops, unbounded recursive delegation or uncontrolled paid searches.
- Do not create cron jobs or recurring background work in this phase.
- Do not alter RLAB-001 historical reports or overwrite existing SOUL/skill files without approval.
- Do not close a failed review merely because the author says it was fixed.
11. Final instruction
Execute the remediation in dependency order. Use the five permanent profiles substantively and non-duplicatively for this assignment. Make actual changes only after preserving a baseline and maintaining an auditable diff. If a task cannot be performed with the tools or permissions available in the installed Hermes version, report the precise blocker and a safe alternative. Do not pretend that a proposed control is implemented.

The objective is to make Hermes Research Lab capable of professional deep research: broad and systematic discovery, real full-text examination, independent multi-source corroboration, mathematically correct technical analysis, explanation of mechanisms and contradictions, defensible new hypotheses, and independent adversarial quality assurance.

The Lab is finished only when it demonstrates those capabilities in controlled execution, not when it produces another “completed” overview.