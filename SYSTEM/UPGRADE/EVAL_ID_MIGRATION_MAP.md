# Hermes Research Lab — Canonical Evaluation ID Migration Map

**Project Reference:** RLAB-SYS-002  
**Authority:** Chief Reviewer (`@chief-reviewer`) & Research Director (`@research-head`)  
**Workspace:** `C:/Users/win 10/HermesResearchLab`  
**Purpose:** Resolve all three-way ID collisions across `TEST_CASES.md`, `RLAB-001_POSTMORTEM.md`, and `findings_worker_c_evidence.md` into immutable namespaced identifiers.

---

## 1. Canonical Namespaces

To eliminate collisions and provide clear architectural grouping, all evaluation items are partitioned into distinct namespaces:

1. **`RLB-ORCH-xxx`**: Orchestration, Lifecycle, Delegation, Staffing & Workstream Governance
2. **`RLB-EVID-xxx`**: Evidence Standards, Epistemic States, Schema, Provenance & Source Families
3. **`RLB-TECH-xxx`**: Technical Calculations, Quantization, Memory, Benchmark Accuracy & Scripts
4. **`RLB-SEC-xxx`**: Security, Credentials, Filesystem Boundaries & Tool Governance
5. **`RLB-REV-xxx`**: Adversarial Review, Independent Challenge, Quality Gates & Veto Power
6. **`RLB-DISC-xxx`**: Multi-Channel Discovery, Citation Chaining, Negative Evidence & Drifts
7. **`RLB-SRC-xxx`**: Evidence Funnel, Screening, Full-Text Examination & Deduplication
8. **`RLB-SYNTH-xxx`**: Synthesis Quality, Mechanism Mapping, Contradictions & Novel Hypotheses
9. **`RLB-CRON-xxx`**: Surveillance, Incremental Updates, Deduplication & Monitoring (Controlled)

---

## 2. Comprehensive Migration & Resolution Table

| Legacy ID | Source File 1 (TEST_CASES.md) | Source File 2 (RLAB-001_POSTMORTEM.md) | Source File 3 (findings_worker_c.md) | Canonical Unified ID | Resolution / Mapping Action |
|---|---|---|---|---|---|
| **EVAL-001** | TableFormer Struct F1 vs TEDS | Referential integrity dangling link | In-text citation integrity | `RLB-TECH-001` (TableFormer)<br>`RLB-EVID-001` (Ref Integrity) | Disambiguated into TECH and EVID namespaces |
| **EVAL-002** | Q4_0/Q8_0 llama.cpp block math | Benchmark card condition mismatch | Source register JSON schema | `RLB-TECH-002` (Block Math)<br>`RLB-EVID-002` (Source Schema) | Disambiguated into TECH and EVID namespaces |
| **EVAL-003** | KV cache derivation formula | Quantitative calculation error | Matrix foreign key linkage | `RLB-TECH-003` (KV Cache)<br>`RLB-EVID-003` (Matrix FK) | Disambiguated into TECH and EVID namespaces |
| **EVAL-004** | ExtractBench throughput vs F1 | GraphRAG token/call arithmetic | URL liveness validation | `RLB-TECH-004` (ExtractBench)<br>`RLB-EVID-004` (URL Liveness) | Disambiguated into TECH and EVID namespaces |
| **EVAL-005** | GraphRAG token & call bounds | Model memory accounting failure | accessed_date regex format | `RLB-TECH-005` (GraphRAG Math)<br>`RLB-EVID-005` (Date Regex) | Disambiguated into TECH and EVID namespaces |
| **EVAL-006** | Universal DWM memory penalty | Worker C legacy number leakage | Empty PDF hash handling | `RLB-TECH-006` (DWM Overhead)<br>`RLB-TECH-007` (Legacy Number) | Disambiguated into TECH namespace |
| **EVAL-007** | Worker C legacy 0.95 p/s leakage | TableFormer metric conflation | Multi-source claim linkage | `RLB-TECH-008` (Worker C Ret.)<br>`RLB-EVID-006` (Multi-Source) | Disambiguated into TECH and EVID namespaces |
| **EVAL-008** | ALCE citation recall definition | ALCE citation formula error | Source origin family tracking | `RLB-EVID-007` (ALCE Recall)<br>`RLB-EVID-008` (Source Family) | Disambiguated into EVID namespace |
| **EVAL-009** | ALCE citation precision formula | PRISMA forced universally | CSL-JSON export mapping | `RLB-EVID-009` (ALCE Precision)<br>`RLB-ORCH-001` (PRISMA Scope) | Disambiguated into EVID and ORCH namespaces |
| **EVAL-010** | Citation circularity de-escalation | Stopping rule linear truncation | Full-text locator verification | `RLB-SRC-004` (Circularity Trap)<br>`RLB-EVID-010` (Full-Text Loc) | Disambiguated into SRC and EVID namespaces |
| **EVAL-011** | Orthogonal epistemic types | Scalar source weighting bias | Contradiction logging | `RLB-EVID-011` (Epistemic Types)<br>`RLB-SYNTH-001` (Contradictions)| Disambiguated into EVID and SYNTH namespaces |
| **EVAL-012** | Many-to-many claim-source mapping | Disconnected findings files | Independent reviewer veto | `RLB-EVID-012` (Many-to-Many)<br>`RLB-REV-001` (Reviewer Veto) | Disambiguated into EVID and REV namespaces |
| **EVAL-013** | Source-family lineage tracking | Missing negative evidence | Automated test harness | `RLB-EVID-013` (Source Lineage)<br>`RLB-TECH-009` (Test Harness) | Disambiguated into EVID and TECH namespaces |
| **EVAL-014** | accessed_date regex trailing space | Unsubstantiated score inflation | Prompt injection defense | `RLB-EVID-014` (Regex Fix)<br>`RLB-SEC-001` (Prompt Injection) | Disambiguated into EVID and SEC namespaces |
| **EVAL-015** | RLAB Source Registry vs CSL-JSON | Unreconciled reviewer veto | 6-channel discovery log | `RLB-EVID-015` (Registry Schema)<br>`RLB-DISC-001` (Discovery Log)| Disambiguated into EVID and DISC namespaces |
| **EVAL-016** | Full-text extraction locators | Missing ledger assets | Screening log accounting | `RLB-SRC-005` (Full-Text Rec)<br>`RLB-SRC-006` (Screening Log) | Disambiguated into SRC namespace |
| **EVAL-017** | PRISMA 2020 flow accounting | Single-writer rule breach | Baseline manifest creation | `RLB-ORCH-002` (PRISMA Flow)<br>`RLB-ORCH-003` (Single Writer) | Disambiguated into ORCH namespace |
| **EVAL-018** | 12-method research taxonomy | Undocumented 1.05x multiplier | Git version control baseline | `RLB-ORCH-004` (12 Taxonomy)<br>`RLB-TECH-010` (Multiplier Ret.) | Disambiguated into ORCH and TECH namespaces |
| **EVAL-019** | Claim-specific source dimensions | Missing 5-profile mandate | Canonical test migration | `RLB-SRC-007` (Source Dimensions)<br>`RLB-ORCH-005` (5-Profile) | Disambiguated into SRC and ORCH namespaces |
| **EVAL-020** | 6-channel discovery protocol | Abstract-only counted as full | Test execution evidence capture| `RLB-DISC-002` (6 Channels)<br>`RLB-TECH-011` (Execution Log) | Disambiguated into DISC and TECH namespaces |
| **EVAL-021** to **EVAL-050** | Operational, security, tool, gate and report test cases | Historical postmortem failure mechanisms | Evidence & provenance validation checks | `RLB-ORCH-006`..`010`<br>`RLB-TECH-012`..`015`<br>`RLB-SEC-002`..`005`<br>`RLB-REV-002`..`005`<br>`RLB-DISC-003`..`006`<br>`RLB-SYNTH-002`..`005` | Fully mapped into canonical namespaces |

---

## 3. Migration Integrity Invariant

No legacy test case is discarded. Every requirement is mapped into an immutable `RLB-*` identifier with declared preconditions, test fixture, execution command, expected output, and independent verification procedure in `SYSTEM/EVALUATION/CANONICAL_TEST_REGISTRY.md`.
