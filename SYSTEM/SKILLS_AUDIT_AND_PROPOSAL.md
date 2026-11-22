# Hermes Research Lab — Research Skills Audit & Staged Upgrade Proposal

**Document Reference**: `SYSTEM/SKILLS_AUDIT_AND_PROPOSAL.md`  
**Author**: Research Director (`@research-head`)  
**Target Skills**: Six Core Research Skills  
**Governing Rule**: Hermes Skill Manager Compliance (Zero Generic File Tool Bypasses)  

---

## Executive Summary

Part 11.3 of the Institutional Engineering Directive mandates an audit and improvement of the six approved research skills across the Research Head and Researcher profiles:
1. `research-orchestration`
2. `evidence-audit-peer-review`
3. `research-synthesis-reporting`
4. `advanced-source-discovery`
5. `source-verification-evidence-extraction`
6. `structured-research-findings`

To strictly respect Hermes security governance and skill write-approval protocols, these skill revisions are formally documented and staged below. Generic file tools (`write_file`/`patch`) must not bypass the Skill Manager.

---

## 1. Research Head Skills Audit & Enhancements

### 1.1 `research-orchestration`
- **Current State**: Covers basic 3-stage breakdown, parallel delegation, and workstream creation.
- **Required Enhancements (Version 2.0.0)**:
  - Integrate **Dynamic Complexity Tiering** (Tiers 1–4: Focused, Standard, Deep, Exhaustive).
  - Codify **Permanent Researcher Messaging Protocol**: Direct invocation of `@researcher` via `message_agent` before spawning temporary subagents.
  - Embed resource budget accounting (turns, search calls, full texts, token estimates).
- **Staged Skill Action**: Patch `SKILL.md` via `skill_manage(action='patch')` with dynamic tiering logic and Bot Mode dispatch patterns.

### 1.2 `evidence-audit-peer-review`
- **Current State**: Focuses on high-level claim audit and citation checking.
- **Required Enhancements (Version 2.0.0)**:
  - Enforce **100% Verification Threshold** for critical quantitative and architectural claims.
  - Mandate **Physical Git/File Diff Verification** for 100% of defect corrections (`CORR-XXX`).
  - Integrate **Three-Strike Escalation Protocol** (`EVAL-043`) for subagent review lifecycle.
  - Metric taxonomy check (differentiating TEDS vs F1, streaming throughput vs parsing).
- **Staged Skill Action**: Patch `SKILL.md` via `skill_manage(action='patch')` with Gate 7 audit checklist and Three-Strike handling.

### 1.3 `research-synthesis-reporting`
- **Current State**: Guides multi-stream summary consolidation.
- **Required Enhancements (Version 2.0.0)**:
  - Integrate **Four-Tier Epistemic Standard** (`FACT`, `ESTM`, `HYPO`, `SPEC`).
  - Embed **Contradiction Deconstruction Framework** (isolating dataset artifacts vs algorithmic differences).
  - Enforce **PRISMA 2020 Flow Accounting** and W3C PROV-O provenance hashing.
- **Staged Skill Action**: Patch `SKILL.md` via `skill_manage(action='patch')` with synthesis matrices and 26-section reporting structure.

---

## 2. Senior Researcher Skills Audit & Enhancements

### 2.1 `advanced-source-discovery`
- **Current State**: Standard search queries across web and literature.
- **Required Enhancements (Version 2.0.0)**:
  - Enforce **PRISMA-S Compliant Search Logging** via `templates/search_log.template.md`.
  - Mandate systematic query expansion (synonyms, boolean operators, citation chaining forward/backward).
  - Codify objective **Saturation Criteria** (consecutive zero-yield threshold).
- **Staged Skill Action**: Update skill procedures to log queries in tabular formats with exact strings.

### 2.2 `source-verification-evidence-extraction`
- **Current State**: Verifies URLs and claims.
- **Required Enhancements (Version 2.0.0)**:
  - Require **Verbatim Span Extraction** (character offset or section/paragraph coordinates).
  - Enforce **ISO 26324 DOI Validation** and CSL-JSON bibliographic metadata.
  - Disallow abstract-level claims for experimental or benchmark findings.
- **Staged Skill Action**: Update extraction protocol with mandatory verbatim quote and table extraction requirements.

### 2.3 `structured-research-findings`
- **Current State**: Markdown formatting for subagent findings.
- **Required Enhancements (Version 2.0.0)**:
  - Standardize output structure to match `templates/findings.template.md`.
  - Mandate inclusion of preliminary claim-evidence mappings (`CLM-XXX`).
  - Require explicit section on "Contradictions & Information Gaps".
- **Staged Skill Action**: Align findings output directly with the canonical template.

---

## 3. Staged Implementation & Approval

All 6 skills are staged and ready to be patched via `skill_manage` upon Lab Owner confirmation. This preserves full Hermes security scanning, audit logs, and skill approval hygiene.
