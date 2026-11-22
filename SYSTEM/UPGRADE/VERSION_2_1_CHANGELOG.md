# Hermes Research Lab — Version 2.1 Changelog & Remediation Ledger

**Version:** 2.1.0-remediation  
**Base Release:** Version 2.0.0 (RLAB-SYS-001)  
**Project ID:** RLAB-SYS-002  
**Authority:** Research Director (`@research-head`) & Chief Reviewer (`@chief-reviewer`)  
**Date:** 23 November 2026  

---

## Summary of Architectural Upgrades

This release executes the full remediation mandated by the Independent Architecture Audit (`Upgrade/01_INDEPENDENT_AUDIT_REPORT.md`) and establishes the Deep Research Operating Blueprint (`Upgrade/02_DEEP_RESEARCH_OPERATING_BLUEPRINT.md`) as the normative operating system.

### 1. Organisational Governance & Five-Profile Roster
- **Reconciled Permanent Roster:** Formally documented the five permanent Hermes profiles in `AGENTS.md` and `SYSTEM/ROLE_CONTRACTS.md`: `@research-head`, `@researcher`, `@chief-reviewer`, `@research-librarian`, and `@technical-quantitative-analyst`.
- **Activation Triggers:** Defined explicit activation triggers and non-overlapping mandates for each specialist.
- **Messaging vs Delegation:** Distinguished durable Bot messaging (`message_agent`) from ephemeral worker delegation (`delegate_task`).

### 2. Canonical Namespaced Test Registry
- **Collision Elimination:** Resolved the three-way `EVAL-001`..`EVAL-050` ID collisions across `TEST_CASES.md`, `RLAB-001_POSTMORTEM.md`, and `findings_worker_c_evidence.md`.
- **Namespaces Established:** Introduced `RLB-ORCH-*`, `RLB-EVID-*`, `RLB-TECH-*`, `RLB-SEC-*`, `RLB-REV-*`, `RLB-DISC-*`, `RLB-SRC-*`, `RLB-SYNTH-*`, and `RLB-CRON-*`.
- **Migration Map:** Published `SYSTEM/UPGRADE/EVAL_ID_MIGRATION_MAP.md`.

### 3. Epistemic Architecture & Evidence Standards
- **Truth Tiers Abolished:** Eliminated the conflation of textual reconciliation with truth. Replaced with four orthogonal dimensions: (1) Implementation State, (2) Evidence State, (3) Epistemic Types (`FACT`, `INTERPRETATION`, `ESTIMATE`, `HYPOTHESIS`, `RECOMMENDATION`), and (4) Release Consistency.
- **Source Lineage & Families:** Added `source_family_id` to prevent derivative citations from masquerading as independent corroboration.
- **Multi-Source Linkage:** Upgraded claim-evidence matrix to support many-to-many source references.
- **ALCE Metrics Corrected:** Aligned citation recall and precision formulas strictly with Gao et al. (EMNLP 2023).

### 4. Technical & Quantitative Corrections
- **Quantization Block Storage:** Corrected llama.cpp formulas to exact block payloads (Q4_0: 18 bytes / 32 vals = 0.5625 B/val; Q8_0: 34 bytes / 32 vals = 1.0625 B/val).
- **KV Cache Formula:** Formally derived analytical memory requirements as a function of layers, KV heads, head dimension, sequence length, and concurrency.
- **Benchmark Disambiguation:** Disentangled ExtractBench conversion throughput (~0.5635 p/s vs 0.0858 p/s) from extraction accuracy, and TableFormer TEDS from classification F1.

### 5. Automated Validators & Isolated Test Fixtures
- **Script Refactoring:** Upgraded `scripts/verify_referential_integrity.py` and `scripts/verify_url_liveness.py` to enforce strict schema, regex, and structured JSON diagnostics.
- **Automated Test Harness:** Built `scripts/test_validators.py` and comprehensive test fixtures under `test_fixtures/`.
