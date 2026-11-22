# Hermes Research Lab — Improvement Proposals

This document tracks formal proposals to refine the research methodology, operating protocols, and agent workflows.

## Proposal Register
| Proposal ID | Date | Proposer | Topic | Status | Target Deliverable |
|---|---|---|---|---|---|
| **PROP-001** | 2026-11-22 | Research Director (@research-head) | Implementation of Adaptive Team Sizing and Staged Wave Orchestration Protocol | **ADOPTED** | `AGENTS.md` § 3.1 |

---

## PROP-001: Adaptive Team Sizing & Staged Wave Protocol

### 1. Context & Motivation
An institutional audit of previous research operations revealed a persistent heuristic bias: the Research Head consistently staffed projects with exactly three temporary subagents (Stream A, B, and C). Technical audits confirmed that this was neither an architectural ceiling nor a configuration constraint (`delegation.max_concurrent_children` defaults to 10 in Hermes runtime). Defaulting to exactly three agents represented an uncalibrated orchestration habit.

### 2. Core Protocol Changes
1. **Deconstruction of 3-Agent Ceiling**: Formally established that team size is variable and governed strictly by task scope, domain orthogonality, and evidence volume.
2. **4-Tier Staffing Framework**: Defined explicit allocation bands ranging from Tier 1 (1–2 workers for focused investigations) through Tier 4 (up to 10 concurrent workers for enterprise benchmarks).
3. **Staged Wave Orchestration**: For complex multi-domain projects (Tier 3+), mandated deployment in sequential waves (Intake $\rightarrow$ Specialist Deep Dives $\rightarrow$ Synthesis/Stress-Testing) with dependency gating rather than uncoordinated flat fan-outs.
4. **Concurrency Guardrails**: Enforced anti-inflation rules to prevent token burn, communication noise, and loss of evidence traceability.

### 3. Implementation Status
- Integrated into canonical `AGENTS.md` (§ 3.1).
- Permanent Senior Research Analyst (@researcher) assigned substantive investigation to evaluate multi-agent coordination metrics and inflection points.
