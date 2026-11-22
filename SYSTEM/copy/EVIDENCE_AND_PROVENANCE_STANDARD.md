# Hermes Research Lab — Evidence Integrity & Provenance Standard

**Document Version**: 2.0.0 (RLAB-SYS-001)  
**Author**: Research Director (@research-head)  
**Governing Standards**: W3C PROV-O, ALCE Benchmark, NIST SP 800-53  
**Canonical Reference**: `C:/Users/win 10/HermesResearchLab/SYSTEM/EVIDENCE_AND_PROVENANCE_STANDARD.md`  

---

## 1. The Four-Tier Truth Classification

To eliminate the institutional failure mode where recorded corrections were mistakenly assumed to be verified facts, the Lab enforces an unambiguous 4-tier truth classification:

```mermaid
flowchart LR
    T1[Tier 1: Claimed Correction
Log Entry] --> T2[Tier 2: Implemented Text
Report Edit]
    T2 --> T3[Tier 3: Evidence-Verified
Primary Proof]
    T3 --> T4[Tier 4: Reconciled & Reproducible
Cross-Artifact Sync]
```

- **Tier 1 (Claimed Correction)**: A modification or bug recorded in an audit log, issue tracker, or memo. *Status*: Pure intention; zero proof of implementation.
- **Tier 2 (Implemented Text)**: Text edited in a markdown deliverable. *Status*: Document edit completed; unverified against primary sources.
- **Tier 3 (Evidence-Verified)**: A claim backed by a verified primary source span (`SRC-XXX`) and passed independent peer review. *Status*: Empirically grounded.
- **Tier 4 (Reconciled & Reproducible)**: Verified claim synchronized across ALL project deliverables (`report.md`, `sources.json`, `claim_evidence_matrix.csv`, `benchmark_cards.md`) and verified via automated reconciliation scripts. *Status*: Institutional Truth.

---

## 2. Claim-to-Evidence Matrix (`CLM-XXX`) Standard

Every factual claim in a Lab report must be mapped in `claim_evidence_matrix.csv` following this 15-column schema:

| Column | Header | Type | Description |
| :--- | :--- | :--- | :--- |
| 1 | `claim_id` | String | Unique identifier (`CLM-001`, `CLM-002`, ...). |
| 2 | `claim_text` | String | Verbatim sentence or proposition from the deliverable. |
| 3 | `report_section` | String | Section number and header where the claim appears. |
| 4 | `epistemic_tier` | Enum | `FACT`, `INTP`, `ESTM`, or `RECM`. |
| 5 | `source_id` | String | Primary source key matching `sources.json` (`SRC-XXX`). |
| 6 | `source_citation` | String | Formal author, title, and publication year. |
| 7 | `source_locator` | String | Page number, section, table, or equation number. |
| 8 | `verbatim_source_span` | String | Exact quotation or numerical value extracted from the primary source. |
| 9 | `verification_method` | Enum | `PRIMARY_TEXT`, `REPRODUCED_MATH`, `SOURCE_CODE`, or `CONSENSUS`. |
| 10 | `verifier_agent` | String | Agent or subagent ID that independently verified the claim. |
| 11 | `truth_tier` | Integer | Current truth tier (1, 2, 3, or 4). Must be 4 for publication. |
| 12 | `contradictions_found` | Boolean | True if conflicting data exists in other sources. |
| 13 | `confidence_score` | Float | Calibrated confidence from 0.00 to 1.00. |
| 14 | `limitations` | String | Operational conditions under which the claim holds. |
| 15 | `prov_sha256` | String | Cryptographic SHA-256 hash of the extracted source snippet. |

---

## 3. ALCE Citation Evaluation Metrics

Deliverables are evaluated against the Stanford ALCE (Automatic Language model Citation Evaluation) criteria:

### Citation Recall ($	ext{Cit-Rec}$)
$$
\text{Cit-Rec} = \frac{|\{s_i \in S \mid \exists c \in C_i : \text{Entails}(c, s_i)\}|}{|S|}
$$
A report must achieve $\text{Cit-Rec} = 1.00$ for all empirical, technical, and benchmark statements. Every factual sentence $s_i$ must be formally entailed by its associated citations $C_i$.

### Citation Precision ($	ext{Cit-Prec}$)
$$
\text{Cit-Prec} = \frac{|\{c \in C \mid \text{IsNecessary}(c, S)\}|}{|C|}
$$
Citation precision penalizes "citation stuffing" (citing papers that do not support the claim). Evaluated via leave-one-out necessity testing; must exceed 0.85.

---

## 4. W3C PROV-O Semantic Provenance Model

All research artifacts maintain a traceable cryptographic chain of custody adhering to the W3C PROV-O specification:
- **`prov:Entity`**: Research artifacts (`brief.md`, `findings_*.md`, `sources.json`, `report.md`). Each entity has an immutable content SHA-256 hash.
- **`prov:Activity`**: Lifecycle stages (Literature Search, Data Extraction, Mathematical Derivation, Peer Review, Revision).
- **`prov:Agent`**: Permanent bots (`@research-head`, `@researcher`, `@chief-reviewer`) and temporary subagents.
- **Relations**: Every final report section is explicitly linked via `prov:wasDerivedFrom` to specific findings files and `prov:wasGeneratedBy` specific activities.

---

## 5. Canonical CSL-Aligned `sources.json` Schema (Normative)

All canonical bibliography registries must conform to the following schema, ensuring full interoperability with Citation Style Language (CSL-JSON) and Zotero / Better BibTeX endpoints:

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "HermesCanonicalSourceRegistry",
  "type": "array",
  "items": {
    "type": "object",
    "required": [
      "source_id",
      "citekey",
      "title",
      "source_type",
      "publication_date",
      "publisher",
      "url"
    ],
    "properties": {
      "source_id": {
        "type": "string",
        "pattern": "^SRC-\\d{3,}$"
      },
      "citekey": {
        "type": "string",
        "description": "Deterministic Better BibTeX citekey [auth:lower][year][title:slug]"
      },
      "title": { "type": "string" },
      "authors": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "family": { "type": "string" },
            "given": { "type": "string" }
          },
          "required": ["family"]
        }
      },
      "doi": {
        "type": "string",
        "pattern": "^10\\.\\d{4,9}/[-._;()/:A-Za-z0-9]+$",
        "description": "Normalized un-prefixed DOI (ISO 26324)"
      },
      "url": { "type": "string", "format": "uri" },
      "publisher": { "type": "string" },
      "publication_date": { "type": "string", "pattern": "^\\d{4}(-\\d{2}-\\d{2})?$" },
      "accessed_date": { "type": "string", "pattern": "^\\d{4}-\\d{2}-\\d{2}$ " },
      "source_type": {
        "type": "string",
        "enum": [
          "peer_reviewed_original_study",
          "peer_reviewed_survey",
          "academic_preprint",
          "official_technical_spec",
          "technical_standard",
          "commercial_benchmark_report",
          "industry_report"
        ]
      },
      "relevant_claims": {
        "type": "array",
        "items": { "type": "string" }
      },
      "reliability_assessment": { "type": "string" },
      "limitations": { "type": "string" }
    }
  }
}
```

---

## 6. PRISMA 2020 Flow Accounting Schema (`prisma_flow.json`)

To satisfy PRISMA 2020 and PRISMA-S indexing standards, systematic literature screening records must be mathematically closed under three balance invariants:
1. $\text{total\_records\_retrieved} - \text{duplicates\_removed} \equiv \text{records\_screened}$
2. $\text{records\_screened} - \sum(\text{exclusion\_reasons}) \equiv \text{full\_texts\_sought}$
3. $\text{full\_texts\_retrieved} - \text{full\_texts\_excluded} \equiv \text{studies\_included\_in\_synthesis}$