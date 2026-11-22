# Hermes Research Lab — Deep Research Operating Blueprint (Target Architecture 2.1)

**Purpose:** Correct and extend RLAB-SYS-001 into an operating system that can perform genuinely deep, source-rich, independently checked research.  
**Status:** Proposed normative blueprint for implementation and owner approval.  
**Supersedes:** Conflicting source-count, saturation, epistemic-tag, evidence-tier and workflow fragments in the supplied Version 2.0 package only after explicit approval and implementation.  
**Authority:** Research Lab Owner; Research Head operates the system under this policy.

---

## 1. Design principle: research is not scraping

The Lab is not successful because it returns hundreds of URLs, downloads papers, produces a long report or creates a polished source register.

The Lab is successful when it can:

1. define a meaningful and answerable research problem;
2. discover the relevant evidence, including primary work and important material missed by obvious searches;
3. identify, deduplicate and classify records without losing provenance;
4. retrieve and actually examine the relevant full text or primary technical artefacts;
5. extract exact evidence with locators and limitations;
6. distinguish independent evidence origins from repeated/circular citations;
7. compare methods, populations, datasets, assumptions, results and boundary conditions;
8. detect contradictions, null results, failed replications and negative evidence;
9. synthesise mechanisms and relationships that are not visible from individual summaries;
10. develop testable new hypotheses or research opportunities without falsely claiming novelty;
11. reproduce calculations and benchmarks where feasible;
12. submit the findings to independent adversarial review;
13. disclose what was not found, not accessed, not examined, not reproducible or remains uncertain.

A large bibliography is an input to research, not the research result.

## 2. Permanent organisation and activation rules

The current user-created permanent profiles are:

| Profile | Permanent mandate | Activate when |
|---|---|---|
| `research-head` | Director, intake, strategy, orchestration, synthesis and publication | Every project; owns the final decision |
| `researcher` | Senior independent investigator | Every substantial research project; substantive work order, not ceremonial participation |
| `chief-reviewer` | Independent quality assurance and publication challenge | All deep/exhaustive projects; all high-consequence or technically complex reports; sample on routine work |
| `research-librarian` | Bibliography, provenance, deduplication, source archive and knowledge freshness | Large corpora, systematic reviews, repeat projects, evidence repositories or metadata-intensive projects |
| `technical-quantitative-analyst` | Calculations, statistics, technical benchmarks, performance/resource modelling and reproducibility | Quantitative, technical, statistical, benchmarking or capacity claims; otherwise not needed |

The Research Head decides staffing. The five profiles are not required on every assignment. Every profile used must receive a substantive, bounded assignment and must return identifiable work. The Head records why each profile was activated or omitted.

### 2.1 Permanent profiles versus temporary subagents

Permanent profiles retain their identity, configuration and long-term role. Temporary `delegate_task` children are fresh-context workers commissioned for one scoped workstream or wave. They are not interchangeable:

- Use permanent `message_agent` for recurring Bot-to-Bot assignments to a named profile.
- Use `delegate_task` for ephemeral, task-specific specialists and parallel research.
- Use Kanban only when durable task tracking, handoffs or restart recovery are needed and the installed Hermes version supports it.
- Do not claim work was done by a profile unless the actual message/task result and artefact are inspectable.

The prompt given to each fresh-context worker must contain its role instructions, research question, scope, definitions, assigned sources/workstream, evidence requirements, exclusions, output schema, output path, constraints and return conditions. Do not assume that a child can read the parent's chat history or load the parent's SOUL file.

## 3. Research assignment classification

Classify the research question using multiple axes, not only one tier label:

- decision/consequence risk;
- breadth and interdisciplinarity;
- rate of change/temporal sensitivity;
- disagreement or controversy;
- evidence volume and expected retrieval difficulty;
- quantitative/technical complexity;
- novelty expectations;
- access constraints and available tools;
- privacy/security constraints;
- time and monetary budget.

The Head records the selected depth tier, methodology, expected source coverage, staffing, review level, constraints and reasons.

### 3.1 Depth tiers

| Tier | Purpose | Typical execution |
|---|---|---|
| T1 Focused | Narrow factual/technical question | One investigator or Head, primary verification, concise synthesis |
| T2 Standard | Multi-part question with several evidence types | Researcher plus 1–3 relevant specialists, source register, reviewer as appropriate |
| T3 Deep | Interdisciplinary, contested, consequential or technical investigation | Multi-wave discovery, systematic full-text extraction where justified, permanent specialists activated, independent reviewer |
| T4 Exhaustive calibration/systematic | Broad field mapping, formal evidence synthesis, comparative bake-off, major decision or explicit deep-research benchmark | Multi-index search, citation chasing, large-scale screening, full-text examination, multiple independent evidence streams, quantitative synthesis where possible, independent review and reproducibility package |

No elapsed-time ceiling may silently truncate a tier. Resource ceilings are approval and escalation boundaries, not permission to publish incomplete work. If a cap is reached, the Head must state the incomplete scope and request approval or publish a bounded partial result clearly labelled as such.

## 4. Methodology selection — use the correct method, not PRISMA everywhere

Select and document the method before search begins. The following are research methods; PRISMA is a reporting guideline used when applicable, not a separate research method.

1. **Systematic literature review:** predefined question, protocol, databases, inclusion/exclusion rules, reproducible search and screening, quality appraisal and synthesis.
2. **Scoping review:** maps concepts, evidence types, breadth, terminology and research gaps; not designed to make every kind of comparative effectiveness claim.
3. **Rapid evidence assessment:** constrained, transparent evidence review with explicit shortcuts and limitations.
4. **Umbrella review / review of reviews:** synthesises existing systematic reviews; checks overlap and quality of source reviews.
5. **Meta-analysis / quantitative evidence synthesis:** combines compatible quantitative estimates with heterogeneity and bias assessment; only when measures and populations support pooling.
6. **Primary empirical investigation:** collects or analyses original observations, interviews, surveys, experiments or field evidence under an appropriate protocol.
7. **Technical benchmark / reproduction study:** compares systems under controlled, documented hardware, software, datasets and metrics; captures raw logs and repeated runs.
8. **Statistical / secondary-data analysis:** analyses existing datasets; documents cleaning, missingness, model assumptions, sensitivity and reproducible code.
9. **Technology / architecture assessment:** compares designs, failure modes, interfaces, costs, operational requirements and workload fit.
10. **Market / competitive landscape analysis:** combines company filings, product documentation, pricing, customer evidence, market datasets and clearly labelled estimates.
11. **Regulatory / standards analysis:** identifies jurisdiction, effective date, authoritative instruments, obligations, interpretations and unresolved legal questions; requires jurisdiction-specific expertise where high consequence.
12. **Historical / archival investigation:** traces primary records, chronology, provenance, source context, conflicting accounts and historiographic uncertainty.

The methodology file must contain a decision tree, not just a list. Multiple methods may be combined, but each must have a named role and distinct outputs.

### 4.1 Reporting standards

- Use PRISMA 2020 when reporting an eligible systematic review.
- Use PRISMA-S for transparent search reporting where relevant.
- Use the relevant extension or established reporting checklist for specialised review types when appropriate.
- For non-systematic investigations, use a proportionate search protocol and coverage ledger rather than forcing a PRISMA flow.
- A reporting checklist documents what was done; it does not itself prove methodological quality.

## 5. Deep research pipeline — one user assignment, multiple internal waves

The Head orchestrates the following lifecycle. Each stage has an input, output and exit condition.

### Stage 0 — Intake and decision framing

**Input:** user assignment.  
**Actions:** resolve scope, decision context, audience, jurisdiction, temporal horizon, key terms, deliverable, risk, access, constraints and what would change the user's decision. Identify false premises. Ask a concise clarification only when essential; otherwise state assumptions and proceed.  
**Output:** `brief.md`, question tree, inclusion/exclusion criteria, assumptions and initial risk register.  
**Exit:** research questions are bounded and answerable, or limitations are recorded.

### Stage 1 — Protocol and preregistration

Before results are known, record:

- research questions and subquestions;
- method and rationale;
- data/source types and relevant indexes;
- exact planned query strings or query-generation rules;
- publication/date/language/jurisdiction bounds;
- inclusion/exclusion criteria;
- quality appraisal criteria;
- primary outcomes and measures;
- planned analysis and synthesis;
- likely biases and access limitations;
- source/corpus goals and resource budget;
- stopping and escalation rules;
- roles and independent workstream boundaries.

**Output:** `plan.md` and a versioned protocol record. Do not retrospectively invent a protocol and claim it was preregistered.

### Stage 2 — Evidence discovery

Use several complementary discovery routes appropriate to the topic:

1. specialist scholarly indexes (e.g. OpenAlex, Semantic Scholar, Consensus where connected and relevant);
2. Crossref/DOI metadata and publisher platforms;
3. field-specific repositories (e.g. PubMed/Europe PMC, arXiv, SSRN, IEEE/ACM, clinical trial registries, standards repositories, government portals);
4. primary official documentation, source code, standards, regulatory instruments and product/version histories;
5. backward citation chasing from seminal and high-quality included sources;
6. forward citation chasing to discover later replications, critiques and extensions;
7. author/research-group and dataset tracking;
8. targeted search for contradictory, null, negative and failed-replication evidence;
9. grey literature only when relevant, classified by origin and quality.

Use at least six meaningfully different discovery channels in a T4 calibration assignment when the topic supports them. Six commercial web search engines that index the same content do not count as six independent scholarly channels. Search systems find records; they do not validate claims.

Store exact query text, platform, date/time, filters, result counts, pagination/cursors, errors, API limits, export files and retrieval identifiers. Do not recreate missing historical logs.

### Stage 3 — Deduplication, screening and coverage accounting

Maintain separate counts for:

1. records returned by each search;
2. raw records exported;
3. duplicates removed (with duplicate rules);
4. unique records remaining;
5. title/metadata screened;
6. abstract/summary screened;
7. full texts sought;
8. full texts not retrieved and reasons;
9. full texts retrieved;
10. full texts actually examined;
11. records excluded after full text and reason codes;
12. sources included in synthesis;
13. sources cited in the final report.

Do not label a source “reviewed” because a search snippet, title or abstract was seen. Distinguish full text available from full text actually examined. Report inaccessible sources explicitly.

Use two independent screeners for formal systematic reviews when the method/protocol calls for it, with an adjudication process for disagreements. For other projects, use risk-based dual screening for critical inclusion decisions.

### Stage 4 — Full-text acquisition and examination

For each included source, record the actual document/URL/version, retrieval time, format, full-text status, extraction tool/version, examined page/section/table/figure, and any extraction quality issue.

Workers must inspect the original paper, official documentation, standard, repository commit/release, dataset or regulatory text as relevant. An abstract-only record may be used for discovery context but cannot support a detailed claim that requires full-text methods/results.

For difficult PDFs, inspect tables, figures, appendices, supplementary materials, methods, limitations and references. Preserve a locator that another researcher can use to find the evidence.

### Stage 5 — Evidence extraction and source appraisal

For each material source, capture:

- full bibliographic/technical identity;
- source type and authority for the particular claim;
- author/institution and conflict-of-interest context;
- study/system design and method;
- sample/population/dataset and exclusions;
- intervention/comparator/baseline where applicable;
- outcome/metric and exact definition;
- reported estimate/result with units and uncertainty;
- version, jurisdiction and time period;
- limitations, bias and known failure modes;
- exact evidence location and verbatim excerpt or structured data extraction;
- extraction/reviewer identity;
- source-family/lineage identifier;
- relevance to each claim and whether it supports, contradicts, contextualises or fails to support it.

Appraise sources with domain-appropriate tools/checklists. Do not use one universal numerical quality score for every source class. Record separate dimensions (authority, directness, method quality, transparency, recency, independence, relevance, reproducibility). A journal status alone does not make a source high quality; vendor docs may be primary for vendor API facts, and official standards may be primary for normative requirements.

### Stage 6 — Claim graph, independence and triangulation

Build a many-to-many relation between claims and sources. A claim may require several source relationships; one source may support several claims. Each relationship records:

- source ID;
- exact locator and evidence span;
- support type: supports / partially supports / contradicts / contextualises / does not support;
- source origin family;
- verification method;
- reviewer judgement;
- limitations.

Group sources into **evidence-origin families** where they share original data, report, press release, authorship, underlying study, dataset, vendor benchmark or copied content. Ten articles repeating one press release count as one origin family for corroboration purposes.

For material claims, seek independent evidence from different origin families where feasible. A critical claim should normally have at least two independent evidence-origin families when the field provides them. A single authoritative primary source may be sufficient for a narrowly defined normative/API/version statement; record why no independent second source is appropriate. Do not invent independence.

Track separately:

- bibliographic uniqueness;
- evidence-origin independence;
- citation-network relationships;
- method/data independence;
- agreement/contradiction.

High citation-network overlap is not consensus. It can indicate source dependence and should trigger lineage analysis.

### Stage 7 — Quantitative and technical verification

For material numbers:

- reconstruct calculations from raw inputs;
- check units and conversion factors;
- verify model/version/dataset/split/method;
- distinguish published results from independent reproduction and analytical estimates;
- preserve code, configuration, raw logs and repeated measurements where feasible;
- report uncertainty, sensitivity and excluded assumptions;
- have a second analyst verify critical calculations.

For computational claims, account for hardware, runtime, data type/quantisation blocks, batch size, context length, concurrency, host memory, OS use, storage and runtime overhead. Never report a theoretical payload ratio as measured peak memory.

### Stage 8 — Deep synthesis and new findings

The synthesis must go beyond source-by-source summaries. It must:

1. construct a concept and evidence map;
2. compare methods, datasets, populations, assumptions and boundary conditions;
3. identify robust agreement and where agreement is merely repeated citation;
4. explain contradictions and possible mechanisms behind differences;
5. locate negative results, null effects and failed replications;
6. identify missing populations, methods, time periods, datasets and explanatory mechanisms;
7. derive cross-source patterns or mechanisms;
8. develop competing hypotheses;
9. state discriminating predictions and tests;
10. conduct sensitivity/counterfactual analysis where possible;
11. identify what would falsify the leading synthesis;
12. state which findings are established, which are new synthesis, and which are hypotheses.

Every claimed novel insight must include: prior evidence, synthesis step, reason it was not explicit in a single source, alternative explanation, confidence, and a proposed test. Do not claim “first ever”, “world-first” or “new discovery” without a documented prior-art search and independent expert assessment.

### Stage 9 — Independent review and targeted research loops

The Chief Reviewer (or independent fresh-context reviewer when the profile is unavailable) receives the complete review package, not just the final prose. It should challenge scope, evidence, sources, lineage, full-text coverage, calculations, contradictory evidence, novelty claims, uncertainty and conclusions.

Reviewer findings are converted to issues with stable IDs and evidence. The Head routes targeted follow-up research to the relevant researcher/analyst, not a blind full rerun. The reviewer checks the actual diff and the supporting evidence after correction.

### Stage 10 — Release, archive and retrospective

Release only when all required quality gates pass. Archive a manifest containing versions, files, hashes, sources, queries, search times, screening totals, actual worker assignments, tool/runtime versions, test results, reviewer report, correction log and unresolved limitations.

Retrospective lessons become proposed improvements. Do not silently modify core policies or SOUL files.

---

## 6. Source-volume policy: quantity is a challenge dimension, not a quality substitute

### 6.1 Source-count denominators

The Lab must never present “300 sources” without saying which count it means. Every run reports the full funnel: retrieved, deduplicated, screened, full texts sought, retrieved, examined, eligible/included and cited.

### 6.2 Tier 4 deep-research calibration target

For the dedicated RLAB-DEEP-001 calibration challenge, set the following target **when the field and access conditions genuinely support it**:

- **200–400 eligible, high-quality source documents/items fully examined**;
- coverage of at least six relevant scholarly/primary discovery channels;
- backward and forward citation chasing from key included sources;
- inclusion of relevant official standards, datasets, source code, negative results, replications and critiques, not just academic papers;
- a separately counted core evidence set that directly supports or challenges the research questions;
- explicit source-family/lineage mapping;
- a substantial share of primary evidence where the field supports it (the proportion must be domain-justified, not an arbitrary universal percentage).

The 200–400 target is a **hard calibration challenge goal**, not a universal research quota. If the evidence universe is smaller, the system must demonstrate that through a documented census/saturation method, not pad the bibliography. If full text is inaccessible, it must not count as fully examined.

Suggested discovery funnel for planning, not a guaranteed quota:

| Funnel stage | Planning range for a large T4 challenge | Meaning |
|---|---:|---|
| Raw records retrieved/exported | 800–2,000+ | Search results, not unique papers |
| Unique after deduplication | 500–1,000+ | Distinct bibliographic/technical items |
| Screened | 500–1,000+ | Title/abstract/metadata review |
| Full text sought | 250–500 | Eligible/possibly eligible items |
| Full text retrieved and examined | 200–400 | The calibration target |
| Included in synthesis | 150–350 | Items materially relevant to synthesis; may be fewer if exclusions are justified |
| Cited in final report | No quota | Cite what actually supports the reported claims |

A larger result count is not automatically better. A source must be relevant, traceable and useful. The system is rewarded for identifying important evidence and excluding irrelevant or low-quality records correctly.

### 6.3 Independence requirements

Report at least:

- number of distinct source records;
- number of independent evidence-origin families;
- number of distinct datasets/experiments/populations;
- number of independent author/research groups where identifiable;
- number of independent replication/critique sources;
- number of sources derived from the same originating document/data.

For the major claims in the T4 challenge, require at least two genuinely independent evidence-origin families where available, with stronger triangulation for critical claims. Single-source exceptions need a reason code and reviewer approval.

---

## 7. Stopping, escalation and research loops

### 7.1 Evidence saturation — do not use citation circularity as consensus

The current `M_u` formula and “85% citation circularity means consensus” rule should be retired. A single novelty rate cannot determine when a review is complete.

A run may stop discovery only when all applicable conditions are met:

1. all planned databases/channels and query families have been executed or documented as unavailable;
2. major concepts, populations, methods, time periods and counterevidence dimensions are covered;
3. forward/backward citation chasing has been performed for key sources when appropriate;
4. additional waves show diminishing **new eligible independent evidence**, not merely repeated URLs;
5. no unresolved high-priority gap or contradiction can materially change the answer;
6. the reviewer agrees further search is unlikely to change the conclusion within the declared scope;
7. coverage and access limitations are transparently reported.

A practical initial heuristic for calibration: after the required search channels and citation-chasing steps are completed, consider saturation only after **two successive discovery waves** each add fewer than 5% new eligible independent-origin sources to the cumulative eligible set **and** no new major concept, contradiction or critical evidence gap is discovered. This is a proposed internal heuristic, not a universal published threshold. Tune it from calibration data. It cannot override an unresolved critical question.

### 7.2 Research loop versus infinite repetition

A **research loop** is a bounded, evidence-driven wave:

`Findings → Gap/contradiction map → Targeted search brief → New evidence → Updated claim graph → Reviewer challenge → Stop/continue decision`

Each wave must state:

- exact gap to resolve;
- why the gap matters;
- predicted evidence gain;
- named owner(s);
- new queries/sources to avoid duplicate work;
- budget/time/tool allowance;
- success condition;
- stopping condition.

Use 2–4 planned waves for a typical T3/T4 project as an initial operating pattern, but do not hard-cap a valid systematic review at four. The Lab Owner must approve additional resource waves beyond the approved project budget. No wave may repeat identical searches without a reason.

### 7.3 Review/revision loops

Keep research expansion waves separate from publication revision cycles. A new discovery wave is not automatically a failed review strike. Define a strike only when an author has failed to correct a specific reviewer finding after a clear, bounded revision request.

Suggested rule:

1. Strike 1: author responds to itemised findings with evidence and exact changes.
2. Strike 2: targeted re-review; Head helps narrow the defect and work order.
3. Strike 3: stop recycling the same author/workstream; reassign or escalate to Lab Owner.

Critical safety, fabricated-source or repeated integrity violations may trigger immediate escalation rather than waiting for three strikes.

### 7.4 Loops, `/goal`, `/loop`, heartbeat and cron

Use the correct Hermes mechanism for the purpose:

- **Research waves:** orchestrated inside the project by Research Head; generally use `delegate_task` and explicit project state files. This is the default for deep research.
- **`/loop`:** repeats prompts in the current session at an interval or until a condition. Useful for bounded checks in a live session, not the durable backbone of a multi-week research programme.
- **`/goal`:** maintains an objective and continues based on a judge until completion, pause or turn budget. Use only for bounded autonomous objectives with explicit exit criteria and spending limits; the judge is not proof of correctness.
- **Heartbeat:** periodically re-enters an idle session; suitable for reminders/light recurring checks, not ideal for heavy research processing.
- **Cron:** persistent scheduled jobs in fresh sessions, suitable for recurring literature surveillance (e.g. weekly new-paper alerts), scheduled source freshness checks, periodic benchmark refresh or report reminders. It requires the Hermes gateway/scheduler to be running and its installed-version behaviour to be verified.

Do **not** use cron to turn every research project into an unattended infinite loop. First validate the single-assignment multi-wave workflow. Add cron only after a clear recurring use case exists.

For recurring literature monitoring, cron must be idempotent, use a saved query/version baseline, deduplicate against existing source IDs/DOIs, record new vs changed vs superseded evidence, alert rather than silently rewrite published reports, have a defined time/cost ceiling, and support pause/remove. A cron job should create a delta report, not automatically publish new conclusions.

---

## 8. Corrected evidence and validation data model

Use separate, linked records rather than forcing all fields into one flat source row.

### 8.1 `sources.json` / source registry

Store bibliographic/technical identity, source type, DOI/URL, authors/publisher, publication/version date, accessed date, source origin family, status, access level, file/hash, extraction status and provenance. Define a JSON Schema and test every required field, date format, enum, duplicate identifier, DOI normalisation and URL format.

Do not label a custom schema “CSL-JSON” unless it validates as CSL-JSON. Call it the **RLAB source registry** and provide an explicit converter/export mapping to CSL-JSON/Zotero.

### 8.2 Claims registry

One record per unique claim:

- `claim_id`;
- exact claim/proposition;
- report locations;
- epistemic type (`FACT`, `INTERPRETATION`, `ESTIMATE`, `HYPOTHESIS`, `RECOMMENDATION`);
- materiality/risk;
- date/version/jurisdiction scope;
- status and confidence rationale.

### 8.3 Claim-source link registry

One record per claim–source relationship:

- `claim_id`, `source_id`;
- exact page/section/table/figure/line/commit/paragraph locator;
- verbatim span or structured data field;
- relationship (`supports`, `partial_support`, `contradicts`, `contextualises`, `not_supporting`);
- source-origin family ID;
- verification method and verifier;
- full-text examined status;
- limitations and notes.

This is many-to-many. Never force a one-to-one mapping.

### 8.4 Evidence and implementation states

Use orthogonal fields:

- `implementation_status`: proposed / implemented / tested;
- `evidence_status`: unverified / primary_source_checked / independently_triangulated / reproduced;
- `reconciliation_status`: unaligned / aligned / diff_verified;
- `epistemic_type`: the five controlled tags above.

Cross-file reconciliation is not “truth”.

### 8.5 Research run manifest

Record project ID, run ID, timestamp, timezone, operator/profile, actual Hermes version, model/provider identifier when available, prompt/protocol version, enabled toolsets, delegated workers, query logs, source corpus snapshots, hashes, screening counts, extraction tool versions, raw experiment results, review and revision records, final outputs and unresolved issues. Never store secrets or API tokens.

---

## 9. Role-specific handoff and ownership

| Stage | Accountable | Contributing roles |
|---|---|---|
| Intake, brief, method and scope | Research Head | Researcher, relevant specialist |
| Primary discovery and full-text analysis | Research Head | Researcher; temporary domain specialists; Librarian when corpus-heavy |
| Source metadata and deduplication | Research Head | Research Librarian |
| Quantitative/technical derivations | Research Head | Technical & Quantitative Analyst |
| Evidence synthesis and conclusions | Research Head | Researcher and domain specialists |
| Independent adversarial review | Chief Reviewer | Fresh-context reviewer if additional independent review needed |
| Corrections and release | Research Head | Original authors; reviewer verifies closure |
| Institutional policy changes | Lab Owner approval | Research Head prepares proposal; specialists advise |

No profile should silently own both authoring and final independent approval of the same work.

---

## 10. Release gate acceptance rules

Use one canonical gate list, named **G0–G8** (nine numbered gates):

- **G0 Intake:** scope, risks, questions, constraints.
- **G1 Protocol:** method, queries, eligibility, outcomes, stopping and budget.
- **G2 Team/work plan:** roles and orthogonal assignments.
- **G3 Discovery/screening:** exact search logs, dedup, screening, coverage funnel.
- **G4 Full-text/evidence extraction:** examined texts, evidence spans, source appraisal and lineage.
- **G5 Analysis:** quantitative derivation, contradiction resolution, synthesis and hypotheses.
- **G6 Referential/reproducibility integrity:** schemas, IDs, links, hashes, code and benchmark records.
- **G7 Independent review:** critical claims and conclusions independently challenged; findings closed with diffs.
- **G8 Publication/archive:** final report, uncertainty register, manifest, run logs, version and approved release status.

Every gate has `PASS`, `FAIL`, `BLOCKED`, or `NOT APPLICABLE` plus evidence. No self-certified pass without artefact evidence. G8 may not pass while a critical issue is unresolved.

---

## 11. Security, cost and operational boundaries

- Inspect actual local Hermes version and effective profile toolsets. Do not copy version-specific config assumptions from a different release.
- `terminal.cwd` is a working-directory default, not filesystem isolation.
- Do not give all subagents broad terminal, network or write access by default.
- Each worker should have a unique output path. One writer per mutable file; the Head performs controlled merges.
- Do not expose `.env`, credentials, personal files or unrelated memories in prompts or artefacts.
- No paid API usage, subscription, cloud upload of private data, bulk crawl with terms restrictions, or expensive experiments without the appropriate approval.
- Rate limit, retry with backoff, respect robots/terms/rights, and record inaccessible or blocked content.
- Avoid indiscriminate scraping. Prefer official APIs, scholarly metadata services, open-access repositories and lawful full-text routes. Do not bypass paywalls or access controls.
- Record actual spend/usage if available; label estimates as estimates.

---

## 12. Minimum final research deliverables

For a substantial T3/T4 investigation:

1. `brief.md`
2. `protocol.md` or `plan.md`
3. `search_log.md` with exact queries, source channels, date/time and counts
4. `screening_log.csv` or equivalent with reasons
5. `sources.json` using validated RLAB source-registry schema
6. `claims.json` or claim register
7. `claim_source_links.csv` / relational equivalent
8. `findings_*.md` with original evidence locators
9. `benchmark_records/` for measured/estimated technical results
10. `contradiction_and_uncertainty_register.md`
11. `synthesis.md` explaining mechanisms, alternative hypotheses and novel insights
12. `review.md` with independent findings and final re-review
13. `correction_log.md` with actual diff references
14. `run_manifest.json` with provenance and execution evidence
15. `report.md` following `FINAL_REPORT_STANDARD.md`
16. `retrospective.md` with tested process improvements

For simpler projects, the Head may use a reduced set but must record why. Do not create empty placeholders merely to satisfy a checklist.

---

## 13. Definition of professional-grade deep research

A report qualifies as professional-grade only when:

- the question and method are appropriate;
- search coverage is reproducible and sufficiently broad;
- source counts have explicit denominators;
- important primary texts and evidence are actually examined;
- major claims are directly traceable to exact supporting or contradictory evidence;
- independence and shared evidence lineage are assessed;
- calculations and technical claims are verified at the right level;
- contradictory, negative and null findings are considered;
- the synthesis explains patterns and mechanisms, not just summaries;
- new insights are distinguished from established findings and hypotheses;
- uncertainty and access limitations are honestly disclosed;
- an independent reviewer can reject the work and has demonstrably challenged it;
- the final artefacts and execution evidence can be audited and reproduced.

No fixed source count, token count, report length or multi-agent count can substitute for these requirements.
