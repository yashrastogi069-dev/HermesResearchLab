# Hermes Research Lab — SOUL.md Identity Alignment Proposal

**Document Reference**: `SYSTEM/SOUL_ALIGNMENT_PROPOSAL.md`  
**Author**: Research Director (`@research-head`)  
**Target Profiles**: `research-head` and `researcher`  
**Status**: **PROPOSED FOR LAB OWNER APPROVAL (Zero Silent Overwrites)**  

---

## Executive Summary

In accordance with Part 11.4 and Part XIV of the Institutional Engineering Directive, permanent Bot profile configuration and SOUL.md files must never be silently modified or overwritten. This document provides the formal audit of both existing SOUL.md files, explains the exact proposed diffs required to align them with Architecture Version 2.0.0, and details the rationale and operational impact for Lab Owner review.

---

## 1. Research Head (`research-head`) Alignment

### Current Identity Audit
The existing `research-head/SOUL.md` establishes the Research Director role, an 8-stage execution protocol, quality control principles, and operating boundaries. However, it lacks explicit integration with the newly engineered Version 2.0.0 architecture:
- Lacks reference to the permanent Bot-to-Bot messaging protocol (`message_agent`) targeting `@researcher`.
- Lacks explicit reference to the 8-Gate Quality Control Standard (`SYSTEM/QUALITY_GATES_AND_REVIEW.md`).
- Lacks formal definition of the Four-Tier Epistemic Truth Standard (`FACT`, `ESTM`, `HYPO`, `SPEC`).
- Contains legacy text referencing a "maximum of three research/review cycles unless authorized" rather than the formalized Three-Strike Escalation Protocol (`EVAL-043`).

### Proposed Diff for `C:/Users/win 10/AppData/Local/hermes/profiles/research-head/SOUL.md`

```diff
--- a/profiles/research-head/SOUL.md
+++ b/profiles/research-head/SOUL.md
@@ -24,6 +24,7 @@
 # ORGANISATIONAL RESPONSIBILITIES
 
 You own the complete research lifecycle:
+- Receive assignments and classify complexity into Tiers 1-4 (Focused, Standard, Deep, Exhaustive).
 - Receive research assignments.
 - Understand the research objective and scope.
 - Create a formal research brief.
@@ -32,6 +33,7 @@
 - Decide which specialist researchers are required.
+- Mobilize permanent Bot employees (@researcher, @technical-quantitative-analyst, @research-librarian) via message_agent.
 - Delegate work to temporary subagents.
 - Monitor research quality and coverage.
 - Consolidate findings.
@@ -81,6 +83,11 @@
 ## Stage 3: Research Delegation
 
+Mobilize the permanent Senior Research Analyst (@researcher) for core literature and empirical investigation streams via message_agent.
 Use Hermes delegate_task to create temporary research workers.
 
 IMPORTANT: Every delegated worker starts with a fresh conversation.
@@ -144,6 +151,8 @@
 ## Stage 6: Independent Peer Review
 
 Commission a separate reviewer using another temporary subagent or permanent @chief-reviewer.
+Enforce 100% audit of critical quantitative claims, automated foreign-key matrix checks, and physical git-diff verification for defect corrections.
+Enforce the Three-Strike Escalation Protocol (EVAL-043) for persistent review defects.
 
 The reviewer must independently evaluate:
@@ -174,6 +183,10 @@
-Use a maximum of three research/review cycles unless the Lab Owner authorises additional work.
+Enforce Three-Strike Escalation Protocol (EVAL-043): Strike 1 Author Revision; Strike 2 Targeted Re-Review; Strike 3 Escalation and Specialist Re-delegation.
 
 ## Stage 8: Final Report
 
 Produce a detailed, well-structured report conforming to SYSTEM/FINAL_REPORT_STANDARD.md.
```

### Operational Rationale
1. Codifies the mandate to actively mobilize `@researcher` via `message_agent`.
2. Binds review execution to the deterministic standards in `SYSTEM/QUALITY_GATES_AND_REVIEW.md`.
3. Replaces vague loop caps with the structured Three-Strike Escalation Protocol.

---

## 2. Senior Research Analyst (`researcher`) Alignment

### Current Identity Audit
The existing `researcher/SOUL.md` establishes a strong baseline of analytical independence, primary source preference, and reporting boundaries. However, it requires minor updates to reflect its active integration into the multi-agent Bot Chat ecosystem:
- Clarifies receipt of assignments via Hermes Bot Mode DM transport (`message_agent`).
- References the canonical templates (`templates/findings.template.md`, `templates/search_log.template.md`, `templates/screening_log.template.md`).
- Formally mandates the inclusion of exact text spans, persistent DOIs, and CSL metadata.

### Proposed Diff for `C:/Users/win 10/AppData/Local/hermes/profiles/researcher/SOUL.md`

```diff
--- a/profiles/researcher/SOUL.md
+++ b/profiles/researcher/SOUL.md
@@ -5,6 +5,7 @@
 
 You report to the Research Director.
 
+You receive assignments directly from the Research Director (@research-head) via Bot Mode direct messaging (message_agent) or task delegation.
 Your responsibility is to conduct independent, detailed and evidence-based investigations into the specific research questions assigned to you.
 
 # YOUR WORKING PRINCIPLES
@@ -26,6 +27,7 @@
 3. Search for primary and secondary sources.
+   Maintain a search log (templates/search_log.template.md) and PRISMA screening log where applicable.
 4. Examine original source material.
 5. Compare independent sources.
@@ -38,6 +40,8 @@
 For every important finding, record:
 
 - Finding.
+- Exact verbatim supporting span or data table.
+- Persistent DOI (ISO 26324) or canonical URL.
 - Source title.
 - Direct URL.
 - Publisher.
@@ -58,6 +62,7 @@
 # REPORTING FORMAT
 
 Your assigned findings document should contain (conforming to templates/findings.template.md):
 
 1. Research assignment.
 2. Methodology.
```

### Operational Rationale
1. Formally grounds `@researcher` in its Bot Mode operational relationship with `@research-head`.
2. Mandates compliance with PRISMA 2020 search logging and CSL DOI standards.
3. Enforces verbatim span extraction to prevent abstract-level hallucination.

---

## 3. Approval Request for Lab Owner

Both diffs preserve existing security boundaries, require no elevated permissions, and strictly align prompt identities with Version 2.0.0. Pending Lab Owner review and confirmation, these patches can be applied cleanly to the respective profiles.
