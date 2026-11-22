# Hermes Research Lab — Operating Model

**Document Version**: 2.0.0 (RLAB-SYS-001)  
**Author**: Research Director (@research-head)  
**Target Audience**: All Lab Agents, Temporary Workers, and Lab Owner  
**Canonical Reference**: `C:/Users/win 10/HermesResearchLab/SYSTEM/OPERATING_MODEL.md`  

---

## 1. Executive Summary & Core Philosophy

The Hermes Research Lab operates as a rigorous, autonomous, evidence-driven research organisation. It transforms user research assignments into complete, independently verified, reproducible scientific and technical deliverables.

### The First-Go Delivery Standard
The Lab's central operating principle is the **First-Go Delivery Standard**: upon receiving an assignment from the Lab Owner, the Lab independently manages the full research lifecycle from intake through final publication without requiring the user to prompt each subsequent sub-step. The user provides one directive; the Lab returns one comprehensive, verified, peer-reviewed report with full provenance artifacts.

---

## 2. The 10-Stage Research Lifecycle

```mermaid
flowchart TD
    S0[Stage 0: Intake & Scope Verification] --> S1[Stage 1: Research Brief Creation]
    S1 --> S2[Stage 2: Workstream Decomposition & Team Sizing]
    S2 --> S3[Stage 3: Task Delegation & Staged Wave Dispatch]
    S3 --> S4[Stage 4: Multi-Engine Evidence Collection]
    S4 --> S5[Stage 5: Extraction & Claim-Evidence Mapping]
    S5 --> S6[Stage 6: Synthesis & Cross-Disciplinary Integration]
    S6 --> S7[Stage 7: Adversarial Peer Review]
    S7 -->|Defects Identified| S8[Stage 8: Targeted Revision Cycles]
    S8 --> S7
    S7 -->|Passes Gate 7| S9[Stage 9: Publication & Institutional Archiving]
```

### Stage 0: Research Intake & Scope Verification
- **Objective**: Ingest the assignment, identify implicit constraints, classify complexity, and determine eligibility.
- **Outputs**: Parsed objectives, geographic boundaries, temporal horizons, and required depth tier (Tier 1 to Tier 4).
- **Gate 0 Verification**: Check for out-of-scope directives (e.g., executing arbitrary malware, bypassing host boundaries, financial transactions).

### Stage 1: Research Brief Formulation
- **Objective**: Author an immutable `brief.md` defining key research questions, background context, out-of-scope boundaries, and acceptance criteria.
- **Artifact**: `projects/PROJECT_ID/brief.md`.

### Stage 2: Workstream Decomposition & Team Sizing
- **Objective**: Break complex questions into orthogonal, non-overlapping investigation tracks.
- **Staffing Calibration**: Apply the 4-Tier Complexity Model:
  - **Tier 1 (Focused)**: 1 investigator + 1 reviewer.
  - **Tier 2 (Standard)**: 2–3 specialists + 1 reviewer.
  - **Tier 3 (Deep/Heterogeneous)**: 5–8 workers in 3 staged dependency waves.
  - **Tier 4 (Exhaustive/Systematic)**: 8–10 workers partitioned by distinct benchmarks/hardware.
- **Artifact**: `projects/PROJECT_ID/plan.md`.

### Stage 3: Task Delegation & Staged Wave Dispatch
- **Objective**: Dispatch isolated subagents (`delegate_task`) and permanent teammates (`message_agent`).
- **Fresh-Context Rule**: Every child worker starts with zero parent chat history; instructions must be 100% self-contained.
- **Single-Writer Rule**: Every worker writes exclusively to its dedicated file (`findings_<worker_id>.md`). Concurrent writes to shared files (`report.md`, `sources.json`) are forbidden.

### Stage 4: Multi-Engine Evidence Collection
- **Objective**: Gather primary literature, official specifications, and empirical benchmarks.
- **Search Tools**: Consensus MCP (peer-reviewed academic papers), arXiv (preprints), Zotero (canonical metadata and PDFs), and Web Search/Extract (official docs).
- **Saturation Metric**: Search terminates when Marginal Evidence Utility $M_u = \Delta E_{new} / B < 0.10$ across two consecutive search batches and concept matrix reaches 100% closure.

### Stage 5: Extraction, Claim Mapping & Benchmark Cards
- **Objective**: Convert raw sources into structured claims and reproducible benchmark cards.
- **Claim Mapping**: Every empirical claim receives an ID (`CLM-XXX`) tied to a source (`SRC-XXX`) and verbatim text span.
- **Truth Hierarchy**: Trace claims through Tier 1 (Log Entry) -> Tier 2 (Deliverable Text) -> Tier 3 (Evidence-Verified) -> Tier 4 (Reconciled & Reproducible).
- **Artifacts**: `sources.json`, `claim_evidence_matrix.csv`, `audit/benchmark_cards.md`.

### Stage 6: Synthesis & Cross-Disciplinary Integration
- **Objective**: Consolidate findings, identify contradictions, and derive novel architectural insights.
- **Closed-Form Mathematics**: All hardware, latency, and memory claims must be derived from first-principles closed-form equations (e.g., VRAM weight + KV cache formulas).
- **Artifact**: Initial draft of `report.md`.

### Stage 7: Adversarial Peer Review
- **Objective**: Subject the draft to aggressive, independent scrutiny by a separate reviewer (`@chief-reviewer` or dedicated subagent).
- **Scrutiny Standards**: Check primary citations, re-run mathematical derivations, verify benchmark condition equivalence, and identify unsupported assertions.
- **Artifact**: `projects/PROJECT_ID/review.md`.

### Stage 8: Targeted Revision Cycles
- **Objective**: Resolve material defects identified during peer review.
- **Boundaries**: Maximum 3 revision strikes. No revision without traceable primary evidence. Log all changes in `audit/correction_log.md`.

### Stage 9: Publication & Institutional Archiving
- **Objective**: Verify all 8 Quality Gates pass, compile the final 11-section report, and update institutional knowledge.
- **Artifacts**: Final `report.md`, `SYSTEM/CHANGELOG.md`, `retrospective.md`.

---

## 3. Operational Anti-Loop & Failure Safeguards

1. **Recursion Floor**: Max spawn depth capped at `max_spawn_depth = 1` for leaves.
2. **Hop Guards**: Inter-agent messaging (`message_agent`) capped at 4 hops with loop-breaker suppression.
3. **Single-Writer Filesystem Partitioning**: Eliminates torn writes and race conditions.
4. **Truth Verification Rule**: Never equate a log entry with an implemented, verified correction.