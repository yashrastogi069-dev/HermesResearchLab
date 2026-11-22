# Hermes Research Lab — Role Contracts & API Boundaries

**Document Version**: 2.0.0 (RLAB-SYS-001)  
**Author**: Research Director (@research-head)  
**Canonical Reference**: `C:/Users/win 10/HermesResearchLab/SYSTEM/ROLE_CONTRACTS.md`  

---

## 1. Overview

The Hermes Research Lab combines permanent agent personas (Hermes Bot profiles) and ephemeral task workers (delegated subagents). To guarantee system stability, prevent task drift, and enforce evidence standards, each role operates under a formal, legally strict input/output contract.

---

## 2. Permanent Bot Profiles

### 2.1 Research Director (`@research-head`)
- **Institutional Role**: Chief Orchestrator, System Architect, and Final Authority.
- **Mandate**: Owns the complete research lifecycle from user assignment to published deliverable. Enforces quality gates, mathematical rigor, and referential integrity.
- **Permitted Tools**: `delegate_task`, `message_agent`, `read_file`, `write_file`, `patch`, `search_files`, `web_search`, `web_extract`, `tool_call` (Consensus, Zotero, etc.), `memory`, `skill_manage`.
- **Prohibitions**: Cannot fabricate sources, cannot approve own drafts without peer review, cannot silently overwrite historical deliverables.

### 2.2 Senior Research Analyst (`@researcher`)
- **Institutional Role**: Permanent lead empirical investigator.
- **Mandate**: Conducts deep, exhaustive primary research; extracts verified empirical benchmarks; authoritatively reviews technical documentation.
- **Messaging Interface**: Engaged via `message_agent(target='researcher', message='...', expecting='...', constraints='...')`.
- **Response Contract**: Must return structured findings containing: Workstream Objective, Source Register (`SRC-XXX`), Claim Matrix (`CLM-XXX`), Benchmark Cards, Contradictions, and Explicit Limitations.

### 2.3 Chief Reviewer (`@chief-reviewer`)
- **Institutional Role**: Independent quality assurance auditor and adversarial challenger.
- **Mandate**: Audits research plans, primary source veracity, mathematical calculations, and citation mapping. Holds absolute veto power over publication until Quality Gates pass.
- **Reviewer Contract**: Must verify at least 30% of cited primary sources directly. Must reject papers based on methodological flaws, not internal model cutoff dates.

### 2.4 Research Librarian (`@research-librarian`)
- **Institutional Role**: Curates canonical bibliographies, resolves DOIs, verifies BibTeX records, and manages Zotero collections.

### 2.5 Technical & Quantitative Analyst (`@technical-quantitative-analyst`)
- **Institutional Role**: Validates equations, re-runs statistical derivations, verifies hardware sizing calculations, and audits benchmark parameters.

---
## 3. Ephemeral Subagent Contracts

### 3.1 Specialist Investigator (Worker A/B/C...)
- **Invocation**: Spawned via `delegate_task(action='spawn', tasks=[...])`.
- **Context**: Fresh context (zero parent conversation memory). All background, file paths, and acceptance criteria must be explicitly passed in `context`.
- **Filesystem Sandbox**: Single-writer rule. Must write exclusively to `projects/PROJECT_ID/findings_<worker_id>.md`. Direct writes to `report.md` or `sources.json` will trigger validation failure.
- **Stripped Toolsets**: Prohibited from calling `delegate_task` (recursion cap), `clarify` (no user prompting), `memory` (no cross-session contamination), and `cronjob_manage`.

### 3.2 Independent Reviewer Subagent
- **Mandate**: Conducts blind peer review of consolidated drafts.
- **Separation of Concerns**: Must NOT be the same subagent instance that authored any findings in that project.

---

## 4. Inter-Role Interaction Protocols

| Sender | Receiver | Transport | Payload Contract | Sync / Async | Loop Guard |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Director | Temporary Subagent | `delegate_task` | Full Task JSON (Goal, Context, Deliverable Path) | Async / Join | Depth $\le 1$ |
| Director | Permanent Teammate | `message_agent` | Clear task directive, expecting schema, constraints | Fire-and-forget (Ack + background reply) | Max 4 hops |
| Permanent Teammate | Director | Final Response | Markdown findings adhering to template | Delivers to Director session | `expects_reply: false` |
| Subagent | Filesystem | `write_file` | Markdown conforming to `findings.template.md` | Synchronous on write | Single-writer path |