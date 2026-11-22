# Comprehensive Bibliographic Architecture, Source Registry Specification, and Evidence Provenance Standards

**Document Reference**: `SYSTEM/UPGRADE/FINDINGS_LIBRARIAN_RLAB_SYS_002.md`  
**Project Reference**: RLAB-SYS-002 (Hermes Research Lab Operating System Upgrade) — Workstream C  
**Author**: Research Librarian & Knowledge Curator (`@research-librarian`)  
**Target Recipient**: Research Director (`@research-head`)  
**Collaborators**: Chief Reviewer (`@chief-reviewer`), Senior Research Analyst (`@researcher`), Technical & Quantitative Analyst (`@technical-quantitative-analyst`)  
**Canonical Workspace**: `C:/Users/win 10/HermesResearchLab`  
**Date**: 2026-11-23  
**Classification**: Normative Metadata Specification & Bibliographic Integrity Standard  

---

## 1. Executive Summary & Librarian Mandate

In accordance with Project **RLAB-SYS-002 (Workstream C)** and the core responsibilities governing the Research Librarian and Knowledge Curator under `AGENTS.md`, this document delivers the normative architectural specifications for the Research Lab's source registry, evidence provenance engine, bibliographic metadata standards, and literature discovery protocols.

An empirical audit of historical research operations across Project RLAB-001 (versions 1.0 through 1.1.1) revealed profound vulnerabilities stemming from bibliographic informality. Specifically, research workflows suffered from:
1. **Syntactic and Schema Defects**: Invalid regular expressions (such as trailing spaces in date validators) that silently broke automated schema validation;
2. **Relational Inflexibility**: Rigid single-source-per-claim flat architectures that prevented proper evidence triangulation, synthesis of multi-study consensus, and explicit recording of contradictory findings;
3. **Derivative Source Inflation (Pseudo-Corroboration)**: The absence of source-origin family and lineage tracking, allowing multiple secondary summaries, blogs, and press releases of a single underlying benchmark or study to be falsely counted as independent corroborating evidence;
4. **Bibliographic Label Conflation**: Custom JSON structures being inaccurately labelled as "CSL-JSON" without conforming to the Citation Style Language schema specification, preventing reliable interoperability with reference managers (e.g., Zotero, CiteProc);
5. **Superficial Citation and Extraction**: Abstract-only or search-snippet discoveries masquerading as full-text verified facts without verifiable locators (exact page, section, table, or code line numbers);
6. **Methodological Conflation**: Misapplying PRISMA 2020 systematic review screening requirements to non-systematic inquiry while lacking structured multi-channel search logging and screening logs.

This report establishes the definitive technical remediation for these vulnerabilities, aligning the Lab with **Target Architecture 2.1** (`Upgrade/02_DEEP_RESEARCH_OPERATING_BLUEPRINT.md`), resolving P0/P1 defects registered in `SYSTEM/UPGRADE/REMEDIATION_REGISTER.md` (specifically **DEF-P1-02**, **DEF-P1-03**, **DEF-P1-04**, and **DEF-P0-11**), and codifying automated referential integrity standards for the Lab's future research outputs.

---

## 2. Defect Remediation: Correction of `accessed_date` JSON Schema Regex (DEF-P1-02)

### 2.1 Historical Defect Analysis
In `RLAB-SYS-001` (`SYSTEM/EVIDENCE_AND_PROVENANCE_STANDARD.md`, Section 5.1), the JSON schema specification for `sources.json` defined the validation pattern for `accessed_date` as:
```json
"accessed_date": { "type": "string", "pattern": "^\\d{4}-\\d{2}-\\d{2}$ " }
```

#### Root Cause & Operational Impact
- **Trailing Literal Whitespace**: The regular expression contained an unescaped trailing space (`$ `) immediately following the end-of-string anchor `$`.
- **Validation Pathology**: Under standard ECMAScript / Draft 7 JSON Schema evaluators (e.g., Python `jsonschema`), the regex failed every strictly formatted ISO 8601 date string (e.g., `"2026-11-22"`). Valid ISO dates were rejected, while strings containing a spurious trailing space (`"2026-11-22 "`) passed validation. When automated linters (`verify_referential_integrity.py`) checked `sources.json` against this schema, either schema validation had to be bypassed entirely or data fields had to be corrupted with trailing whitespace.

### 2.2 Canonical Regular Expression Specification
The date pattern across all RLAB schemas (`sources.json`, `claim_source_links.json`, `search_log`, and `manifest.json`) is hereby standardized to the POSIX-compatible ISO 8601 Extended Format calendar date specification:

```regex
^[0-9]{4}-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])$
```

For standard JSON Schema Draft 7/2020-12 representations, the field is defined with both the built-in format specifier and the explicit pattern:

```json
"accessed_date": {
  "type": "string",
  "format": "date",
  "pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}$",
  "description": "ISO 8601 calendar date (YYYY-MM-DD) when the source was accessed, retrieved, or verified by the researcher."
}
```

### 2.3 Test Vectors for Automated Linting
Automated regression suites (`scripts/test_validators.py`) must evaluate the following test fixtures:

| Test Input | Expected Result | Reason |
|---|---|---|
| `"2026-11-23"` | **PASS** | Valid ISO 8601 calendar date |
| `"2026-11-23 "` | **FAIL** | Reject trailing whitespace (regression test for DEF-P1-02) |
| `" 2026-11-23"` | **FAIL** | Reject leading whitespace |
| `"2026-1-5"` | **FAIL** | Reject unpadded month and day |
| `"2026/11/23"` | **FAIL** | Reject non-hyphen delimiters |
| `"2026-13-01"` | **FAIL** | Reject invalid month (>12) |
| `"2026-02-31"` | **FAIL** | Reject invalid day of month |
| `"Nov 23, 2026"` | **FAIL** | Reject non-ISO textual representations |

---

## 3. Relational Architecture: Multi-Source-to-Claim Mapping (DEF-P1-04)

### 3.1 Failure of the Single-Source Flat Model
In `RLAB-001`, claim tracking was structured as a flat table (`claim_evidence_matrix.csv`) where each row coupled a single `claim_id` to a single `source_id`. This created severe epistemic and structural pathologies:
1. **Triangulation Collapse**: A material claim corroborated by three distinct primary studies required either duplicating the claim row three times (causing primary key collisions on `claim_id`) or cramming concatenated identifiers into a single cell, which broke automated referential integrity checks.
2. **Contradiction Erasure**: Divergent findings could not be explicitly linked. A benchmark claim indicating high accuracy could not structurally reference an opposing benchmark demonstrating significant failure without generating disjoint claims.
3. **Granular Verification Blindness**: Different sources provide different types of support (e.g., Source A provides the theoretical algorithm definition; Source B provides the empirical hardware benchmark; Source C provides contradictory throughput measurements). A flat single-source model cannot capture relationship-specific locators and verification statuses.

### 3.2 Relational Model Specification
Under Target Architecture 2.1, the evidence architecture decouples **Claims** from **Sources** via a normalized, relational join entity: `claim_source_links`.

```text
+-------------------+          +---------------------------+          +---------------------+
|    CLAIMS (PK)    | 1      * |  CLAIM_SOURCE_LINKS (FK)  | *      1 |    SOURCES (PK)     |
|-------------------|----------|---------------------------|----------|---------------------|
| claim_id          |          | link_id                   |          | source_id           |
| claim_text        |          | claim_id (FK)             |          | citekey             |
| epistemic_type    |          | source_id (FK)            |          | source_family_id    |
| report_section    |          | relationship              |          | title               |
| confidence        |          | exact_locator             |          | authors             |
| status            |          | verbatim_quote            |          | publication_date    |
+-------------------+          | source_family_id (FK)     |          | full_text_status    |
                               | verifier                  |          +---------------------+
                               | verification_status       |
                               +---------------------------+
```

### 3.3 Relational Schema: `claim_source_links.csv` / `claim_source_links.json`
The schema for the link table is strictly defined with the following 12 attributes:

| Column Name | Type | Constraints / Enum | Definition & Standard |
|---|---|---|---|
| `link_id` | String | PK, Pattern: `^LNK-[0-9]{3,}$` | Unique identifier for the specific evidentiary link. |
| `claim_id` | String | FK, Pattern: `^CLM-[0-9]{3,}$` | Reference to the canonical claim identifier in `claims.csv`. |
| `source_id` | String | FK, Pattern: `^SRC-[0-9]{3,}$` | Reference to the registered source in `sources.json`. |
| `source_family_id` | String | FK, Pattern: `^FAM-[A-Z0-9\-_]{3,}$` | Provenance family identifier matching the source record. |
| `relationship` | String | Enum: `supports`, `partial_support`, `contradicts`, `contextualises`, `not_supporting` | Exact epistemic relationship between this source and the claim. |
| `exact_locator` | String | Required, Non-empty | Exact page, section, paragraph, table, figure, or code line. |
| `verbatim_quote` | String | Required for text; Data point for quantitative | Verbatim excerpt or structured data point extracted from full text. |
| `authority_for_claim` | String | Enum: `definitive_primary`, `peer_reviewed_empirical`, `official_technical`, `secondary_analysis`, `contextual` | Specific competence of this source for this precise assertion. |
| `full_text_examined` | Boolean | `true` or `false` | Must be `true` if cited for empirical/benchmark data. |
| `verification_status`| String | Enum: `verified_fact`, `conditionally_verified`, `disputed`, `unsupported` | Outcome of the verification audit. |
| `verifier` | String | Enum: `@researcher`, `@technical-quantitative-analyst`, `@chief-reviewer` | Profile handle of the agent conducting the check. |
| `limitations` | String | Text | Documented boundaries, scope constraints, or caveats. |

### 3.4 Controlled Relationship Vocabulary
To prevent semantic drift, the `relationship` attribute is restricted to five mutually exclusive states:
1. `supports`: The source directly provides explicit, unambiguous primary evidence confirming the claim within the stated scope and parameters.
2. `partial_support`: The source corroborates aspects of the claim (e.g., direction of effect, general trend) but differs on exact numerical magnitude, operating conditions, or scope.
3. `contradicts`: The source presents empirical findings, theoretical proofs, or authoritative documentation directly refuting or invalidating the claim.
4. `contextualises`: The source provides necessary background, definitions, historical context, or architectural framing without acting as direct empirical proof of the claim.
5. `not_supporting`: The source was cited or examined in connection with the claim but does not substantiate it upon full-text review (mandatory for tracking rejected citations).

---

## 4. Epistemic Independence: Source-Origin Family & Lineage Tracking (DEF-P1-03 & DEF-P0-06)

### 4.1 The Pseudo-Consensus Pathology
A critical failure mode identified in RLAB-001 was the conflation of **bibliographic multiplicity** with **epistemic corroboration**. In multiple instances, an assertion was deemed "independently corroborated" because three distinct URLs/articles were cited. However, investigation revealed that all three articles derived entirely from a single corporate press release or a single underlying arXiv preprint.

In academic and technical intelligence, **ten secondary summaries repeating one press release constitute exactly one origin family of evidence**, not ten corroborating sources.

### 4.2 Source-Origin Family (`source_family_id`) Architecture
Every registered source in the RLAB Source Registry must belong to an explicitly declared **Source-Origin Family** (`source_family_id`).

#### Definition
A **Source-Origin Family** is a cluster of documents that share:
- The identical primary experimental dataset, benchmark run, or empirical trial;
- The identical underlying corporate press release, marketing announcement, or product brief;
- Common authorship and research group provenance presenting the same underlying study across conferences, preprints, and workshop papers;
- Direct verbatim reprinting, aggregation, or secondary restatement without independent verification.

#### Canonical Identifier Syntax
```text
FAM-[ORGANISATION/AUTHOR]-[PROJECT/TOPIC]-[YEAR]
```
*Examples*:
- `FAM-IBM-DOCLING-2024`: Encompasses the Docling technical report, arXiv preprint, GitHub repository, and secondary blog summaries describing TableFormer benchmarks.
- `FAM-ARXIV-RAGSURVEY-2023`: Encompasses Gao et al. (2023) survey, revisions, and downstream commentary citing its taxonomy.
- `FAM-W3C-PROVO-2013`: Encompasses the W3C PROV-O recommendation specification, primer, and ontology OWL files.

### 4.3 Lineage and Derivation Graph
To model relationships within and across families, `sources.json` incorporates structural lineage tracking attributes:

```json
"lineage": {
  "source_family_id": "FAM-IBM-DOCLING-2024",
  "is_family_canonical_primary": true,
  "parent_source_ids": [],
  "derivation_type": "original_empirical_study",
  "replication_status": "unreplicated"
}
```

Controlled `derivation_type` vocabulary:
- `original_empirical_study`: Primary experimental, clinical, or algorithmic study generating original data.
- `official_normative_specification`: Formal technical standard, RFC, or official vendor API specification.
- `author_revision_or_preprint`: Earlier or later version by the same authors (e.g., arXiv v1 vs v3 vs journal).
- `secondary_systematic_review`: Formal systematic synthesis incorporating multiple primary families.
- `secondary_narrative_summary`: Literature survey, textbook chapter, or conceptual overview.
- `commercial_rehash_or_press`: Industry blog post, commercial news article, or press release.
- `independent_direct_replication`: Independent research group reproducing the exact empirical trial.
- `independent_conceptual_critique`: Independent research group evaluating or challenging the methodology.

### 4.4 Algorithmic Inversion of Citation Circularity (DEF-P0-06)
Under earlier protocols, a stopping rule permitted research de-escalation when citation circularity reached $\ge 85\%$. As established by Senior Research Analyst (`@researcher`) and Chief Reviewer (`@chief-reviewer`), this heuristic is epistemically backwards: **high circularity within a closed citation graph is a prime indicator of an echo chamber and source dependence**.

#### New Normative Rule
1. **Circularity Alert Threshold**: When citation network overlap within a retrieved cluster exceeds **70%**, the automated linter and researcher must flag a `HIGH_SOURCE_DEPENDENCE` warning.
2. **Mandatory Lineage Branching**: A `HIGH_SOURCE_DEPENDENCE` flag mandates active query expansion into independent discovery channels specifically targeting:
   - Independent research groups examining the same problem;
   - Methodological critiques and failed replications;
   - Alternative benchmarking suites.
3. **Triangulation Quota**: For any finding categorized as `FACT` or `ESTIMATE` with high materiality, the claim must be corroborated by at least **two distinct `source_family_id`s**. Multiple citations from the same `source_family_id` count as single corroboration with high internal validity, not independent triangulation.

---

## 5. Canonical RLAB Source Registry Specification & CSL-JSON Interoperability

### 5.1 Distinguishing Internal RLAB Registry from CSL-JSON
In accordance with Target Architecture 2.1 (Section 8.1), custom internal schemas must **never** be misrepresented as CSL-JSON. The Citation Style Language JSON schema (`csl-data.json`) is an international standard governed by strict attribute naming conventions optimized for citation formatting engines (CiteProc-JS, Pandoc, Zotero). It does not natively support intelligence lab provenance constructs such as SHA-256 file hashes, source-origin families, extraction tools, and access levels.

Therefore, the Lab establishes:
1. **RLAB Source Registry (`rlab_source_registry.json` / `sources.json`)**: The authoritative, canonical, lossless internal schema containing full provenance, file integrity, lineage, and extraction metadata.
2. **RLAB-to-CSL Export Engine**: A deterministic mapping pipeline that transforms internal registry records into fully compliant CSL-JSON for downstream bibliographic rendering, LaTeX/BibTeX compilation, and Zotero synchronization.

### 5.2 Canonical JSON Schema: `rlab_source_registry.schema.json`

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "RLABSourceRegistry",
  "description": "Hermes Research Lab Canonical Source Registry Schema (RLAB-SYS-002)",
  "type": "array",
  "items": {
    "type": "object",
    "required": [
      "source_id",
      "citekey",
      "source_family_id",
      "title",
      "source_type",
      "authors",
      "publication_date",
      "accessed_date",
      "url",
      "full_text_status",
      "lineage"
    ],
    "additionalProperties": false,
    "properties": {
      "source_id": {
        "type": "string",
        "pattern": "^SRC-[0-9]{3,}$",
        "description": "Unique, persistent internal identifier (e.g. SRC-001). Stable across revisions."
      },
      "citekey": {
        "type": "string",
        "pattern": "^[a-z0-9_-]+[0-9]{4}[a-z0-9_-]+$",
        "description": "Standard BibTeX/CSL citation key (e.g. gao2023ragsurvey). Lowercase alphanumeric."
      },
      "source_family_id": {
        "type": "string",
        "pattern": "^FAM-[A-Z0-9\-_]{3,}$",
        "description": "Evidence-origin family identifier grouping non-independent derivative sources."
      },
      "title": {
        "type": "string",
        "minLength": 3,
        "description": "Canonical, unabbreviated title of the document."
      },
      "source_type": {
        "type": "string",
        "enum": [
          "peer_reviewed_journal",
          "peer_reviewed_conference",
          "academic_preprint",
          "official_technical_standard",
          "official_vendor_documentation",
          "source_code_repository",
          "benchmark_dataset",
          "industry_whitepaper",
          "expert_commentary",
          "unreviewed_web_content"
        ]
      },
      "authors": {
        "type": "array",
        "minItems": 1,
        "items": {
          "type": "object",
          "required": [
            "family"
          ],
          "properties": {
            "family": { "type": "string", "minLength": 1 },
            "given": { "type": "string" },
            "affiliation": { "type": "string" },
            "orcid": { "type": "string", "pattern": "^https://orcid.org/[0-9]{4}-[0-9]{4}-[0-9]{4}-[0-9]{3}[0-9X]$" }
          }
        }
      },
      "publisher": {
        "type": "string",
        "description": "Academic press, standards organisation, corporate entity, or repository host."
      },
      "publication_date": {
        "type": "string",
        "pattern": "^[0-9]{4}(-[0-9]{2}(-[0-9]{2})?)?$",
        "description": "Publication date formatted as YYYY, YYYY-MM, or YYYY-MM-DD."
      },
      "accessed_date": {
        "type": "string",
        "pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}$",
        "description": "ISO 8601 calendar date (YYYY-MM-DD) when accessed/examined. Strict, no trailing spaces."
      },
      "doi": {
        "type": "string",
        "pattern": "^10\.[0-9]{4,9}/[-._;()/:A-Za-z0-9]+$",
        "description": "Normalized Digital Object Identifier (omitting https://doi.org/ prefix in storage)."
      },
      "url": {
        "type": "string",
        "format": "uri",
        "description": "Canonical, persistent HTTP(S) URL."
      },
      "full_text_status": {
        "type": "string",
        "enum": [
          "not_sought",
          "sought_unretrieved",
          "retrieved_unexamined",
          "full_text_examined"
        ],
        "description": "Actual stage in the full-text acquisition and examination lifecycle."
      },
      "document_integrity": {
        "type": "object",
        "properties": {
          "local_rel_path": { "type": "string" },
          "sha256_hash": { "type": "string", "pattern": "^[a-f0-9]{64}$" },
          "byte_size": { "type": "integer", "minimum": 0 },
          "mime_type": { "type": "string" },
          "extraction_tool": { "type": "string" },
          "extraction_version": { "type": "string" }
        }
      },
      "lineage": {
        "type": "object",
        "required": [
          "source_family_id",
          "is_family_canonical_primary",
          "derivation_type"
        ],
        "properties": {
          "source_family_id": { "type": "string" },
          "is_family_canonical_primary": { "type": "boolean" },
          "parent_source_ids": {
            "type": "array",
            "items": { "type": "string", "pattern": "^SRC-[0-9]{3,}$" }
          },
          "derivation_type": {
            "type": "string",
            "enum": [
              "original_empirical_study",
              "official_normative_specification",
              "author_revision_or_preprint",
              "secondary_systematic_review",
              "secondary_narrative_summary",
              "commercial_rehash_or_press",
              "independent_direct_replication",
              "independent_conceptual_critique"
            ]
          },
          "replication_status": {
            "type": "string",
            "enum": [
              "unreplicated",
              "successfully_replicated",
              "failed_replication",
              "contested"
            ]
          }
        }
      },
      "epistemic_appraisal": {
        "type": "object",
        "properties": {
          "authority_score": { "type": "string", "enum": ["definitive", "high", "moderate", "low", "unsubstantiated"] },
          "directness": { "type": "string", "enum": ["direct_observation", "secondary_aggregation", "indirect_analogy"] },
          "transparency": { "type": "string", "enum": ["open_data_open_code", "open_code_only", "reproducible_method_only", "closed_proprietary"] },
          "conflict_of_interest": { "type": "string" }
        }
      }
    }
  }
}
```

### 5.3 CSL-JSON Mapping Engine
To export canonical RLAB records to standard CSL-JSON (Citation Style Language v1.0.2), the following unambiguous field transformation matrix is enforced:

| RLAB Source Registry Attribute | Target CSL-JSON Field | Transformation & Normalization Rules |
|---|---|---|
| `source_id` | `id` | Copied directly (e.g. `"SRC-001"`). In BibTeX export, mapped to citation key. |
| `citekey` | `citation-key` | Injected into CSL `citation-key` field. |
| `title` | `title` | Copied directly; title casing preserved. |
| `source_type` | `type` | Controlled mapping table:
- `peer_reviewed_journal` $\rightarrow$ `"article-journal"`
- `peer_reviewed_conference` $\rightarrow$ `"paper-conference"`
- `academic_preprint` $\rightarrow$ `"article"`
- `official_technical_standard` $\rightarrow$ `"standard"`
- `official_vendor_documentation` $\rightarrow$ `"webpage"`
- `source_code_repository` $\rightarrow$ `"software"`
- `benchmark_dataset` $\rightarrow$ `"dataset"`
- `industry_whitepaper` $\rightarrow$ `"report"`
- `expert_commentary` $\rightarrow$ `"post-weblog"`
- `unreviewed_web_content` $\rightarrow$ `"webpage"` |
| `authors` | `author` | Array of objects transformed to CSL name objects: `{"family": a.family, "given": a.given}`. Institutional authors formatted as `{"literal": a.family}`. |
| `publisher` | `publisher` | Copied directly. For conferences, mapped additionally to `event-place` or `publisher`. |
| `publication_date` | `issued` | Parsed into CSL structured date-parts: `{"date-parts": [[YYYY, MM, DD]]}`. Omitted segments represented as partial arrays (`[[YYYY, MM]]` or `[[YYYY]]`). |
| `accessed_date` | `accessed` | Parsed into CSL structured date-parts: `{"date-parts": [[YYYY, MM, DD]]}`. |
| `doi` | `DOI` | Normalized: `10.xxxx/...` (lowercase, URL prefixes stripped). |
| `url` | `URL` | Canonical URL string. |
| `lineage.source_family_id` | `custom.source_family_id` | Placed inside the CSL-JSON `custom` container object to preserve provenance. |
| `document_integrity.sha256_hash` | `custom.sha256` | Placed inside the CSL-JSON `custom` container object. |

---

## 6. Evidence Verifiability: Full-Text Examination Standards & Locators

### 6.1 Strict Prohibition on Abstract-Only Evidence Citations
A major integrity flaw identified in RLAB-001 was citing empirical numbers (e.g., TableFormer F1 vs. TEDS accuracy scores) when the researcher had only examined an abstract or high-level markdown summary. Summaries frequently mischaracterize or omit critical caveats, baseline configurations, test set splits, and metric definitions.

#### Normative Protocol
1. **Epistemic Boundary**: Abstract-only records, search snippets, and metadata stubs are strictly restricted to **Discovery Context**. They may appear in search logs and screening funnels to justify why full text was or was not sought.
2. **Empirical Citation Ban**: Under no circumstances may an abstract-only record be cited as empirical evidence for a quantitative estimate, benchmark metric, architectural limitation, or factual claim in the final report.
3. **Full-Text Lifecycle Verification**: A source cited as evidence must have its status recorded as `full_text_examined` in both `sources.json` and `claim_source_links.csv`.

### 6.2 Standardized Hierarchical Evidence Locator Grammar
To ensure that every claim is immediately reproducible and auditable by peer reviewers and the Chief Reviewer, fuzzy citations (e.g., "see paper" or "in Section 3") are strictly prohibited. Every evidentiary link must provide an exact, unambiguous **Hierarchical Locator**.

#### Canonical Grammar Specification
```text
[Document Container] > [Top-Level Structural Anchor] > [Sub-Level / Page] > [Atomic Focal Element] : [Coordinates / Scope]
```

#### Standard Formats by Source Class:
1. **Paginated Academic PDF (arXiv, Journals)**:
   - `p. 8, Section 4.2, Paragraph 3, Lines 12-16`
   - `p. 14, Table 3, Row "PubTabNet", Column "TEDS-struct"`
   - `p. 6, Figure 2 caption and associated text`
2. **Official Technical Documentation & Web Standards (W3C, IETF, RFC)**:
   - `Section 3.2.1, "Qualified Relations", Paragraph 2, Anchor #sec-qualified-forms`
   - `RFC 9110, Section 8.8.1, "304 Not Modified", Paragraphs 1-3`
3. **Software Repositories & Source Code (GitHub, GitLab)**:
   - `docling/core/table.py @ commit a1b2c3d, Lines 45-62`
   - `Makefile @ v2.1.0 release tag, L110-L125`
4. **Structured Benchmark Datasets**:
   - `test-split-v1.parquet, Record ID #84920, Field 'error_rate'`

---

## 7. Comprehensive Discovery & Screening Protocols

### 7.1 Multi-Channel Scholarly Search Methodology (6-Channel Architecture)
Under Target Architecture 2.1 (Stage 2), flagship deep research assignments (Tier 4 / T4 Calibration) must systematically query at least **six meaningfully different discovery channels**. Querying six commercial web engines (e.g., Google, Bing, Yahoo, DuckDuckGo) indexing the same open web content does **not** constitute independent scholarly discovery.

The six orthogonal discovery channels established for Hermes Research Lab are:

```text
+--------------------------------------------------------------------------------------------------+
|                                6-CHANNEL SCHOLARLY DISCOVERY TAXONOMY                            |
+---+---------------------------+------------------------------------+-----------------------------+
| # | Discovery Channel Archetype   | Core Target Repositories           | Epistemic Purpose           |
+---+---------------------------+------------------------------------+-----------------------------+
| 1 | Scholarly Preprints &         | arXiv, bioRxiv, IACR Cryptology,   | Cutting-edge, pre-peer-     |
|   | Open E-Prints                 | OpenReview, Zenodo                 | review technical advances   |
+---+---------------------------+------------------------------------+-----------------------------+
| 2 | Peer-Reviewed Scholarly       | IEEE Xplore, ACM Digital Library,  | Rigorous, peer-reviewed     |
|   | Databases & Indices           | PubMed/MEDLINE, Crossref, OpenAlex | historical & current science|
+---+---------------------------+------------------------------------+-----------------------------+
| 3 | Official Technical Standards  | W3C, IETF RFCs, ISO/IEC, NIST,     | Normative, definitive       |
|   | & Regulatory Instruments      | ECMA, Legal/Regulatory Acts        | specifications & parameters |
+---+---------------------------+------------------------------------+-----------------------------+
| 4 | Primary Technical Artifacts   | GitHub, GitLab, PyPI, HuggingFace, | Ground-truth code, models,  |
|   | & Source Code Repositories    | Package documentation              | releases, and commit logs   |
+---+---------------------------+------------------------------------+-----------------------------+
| 5 | Bidirectional Citation        | OpenAlex, Semantic Scholar Graph,  | Forward replications and    |
|   | Networks (Chasing)            | Connected Papers                   | backward foundational trees |
+---+---------------------------+------------------------------------+-----------------------------+
| 6 | Targeted Adversarial &        | Specialized queries, Retraction    | Uncovering contradictions,  |
|   | Negative Evidence Channel     | Watch, Replication Markets         | null results, failure modes |
+---+---------------------------+------------------------------------+-----------------------------+
```

### 7.2 Canonical Search Log Template (`search_log.template.md`)
Every research project must record every query execution within `projects/[PROJECT_ID]/search_log.md` conforming to the following structure:

```markdown
# Search Log: [PROJECT_ID] — [PROJECT_TITLE]

**Project ID**: [PROJECT_ID]  
**Date**: YYYY-MM-DD  
**Research Operator**: [@researcher / @research-librarian]  
**Target Depth Tier**: [T1 Scoping | T2 Standard | T3 Advanced | T4 Flagship Calibration]  

---

## 1. Search Strategy Summary

- **Primary Research Question**: [Exact question]
- **Date Range Filters Applied**: [e.g. 2023-01-01 to 2026-11-23]
- **Language Filters**: [e.g. English]
- **Target Channels Executed**: [List of 1-6 channels queried]

---

## 2. Channel Execution Register

| Search ID | Channel Archetype | Target Platform / API | Exact Query Syntax & Boolean Operators | Filters & Scope | Total Hits | Exported Records | Export Artifact Reference |
|---|---|---|---|---|---|---|---|
| SCH-001 | 1. Scholarly Preprints | arXiv API / Search | `("retrieval-augmented generation" OR "RAG") AND ("table parsing" OR "document layout")` | 2024-01 to 2026-11 | 42 | 18 | `cache/exports/sch001_arxiv.json` |
| SCH-002 | 2. Peer-Reviewed Index | Crossref / OpenAlex API | `"TableFormer" AND "PubTabNet"` | Peer-reviewed only | 12 | 8 | `cache/exports/sch002_crossref.json` |
| SCH-003 | 3. Technical Standards | W3C Specifications | `"PROV-O" site:w3.org/TR/` | Final Recs | 4 | 2 | `cache/exports/sch003_w3c.json` |
| SCH-004 | 4. Source Repositories | GitHub Search API | `repo:DS4SD/docling path:docling/core` | Default branch | 15 | 6 | `cache/exports/sch004_github.json` |
| SCH-005 | 5. Citation Chasing | Semantic Scholar Graph | Forward chasing from DOI:10.1145/3576840 | Citations > 2024 | 55 | 14 | `cache/exports/sch005_citations.json` |
| SCH-006 | 6. Adversarial Search | Google Scholar / arXiv | `("RAG" OR "retrieval-augmented") AND ("failure mode" OR "hallucination benchmark" OR "negative result")` | All | 38 | 11 | `cache/exports/sch006_adversarial.json` |

---

## 3. Execution Notes & API Boundary Diagnostics
- Record any rate limits, truncated result sets, or platform downtime encountered.
```

### 7.3 PRISMA 2020 Literature Screening Log Template (`screening_log.template.md`)
For systematic literature reviews, scoping syntheses, and T4 deep research assignments, the evidence funnel must be accounted for across **13 explicit stages** conforming to PRISMA 2020 requirements:

```markdown
# PRISMA 2020 Literature Screening & Evidence Funnel Log

**Project ID**: [PROJECT_ID]  
**Date**: YYYY-MM-DD  
**Screener Profile**: [@researcher]  
**Adjudicator / Reviewer**: [@chief-reviewer]  
**Methodology**: PRISMA 2020 / PRISMA-S Compliant Evidence Accounting  

---

## 1. 13-Stage Evidence Funnel Accounting

```text
[1. Total Records Identified Across 6 Channels: N = 166]
                     |
                     v
[2. Raw Records Exported: N = 59]
                     |
                     v
[3. Duplicate Records Removed: N = 14] ---> (Exact DOI: 9, Fuzzy Title Match: 5)
                     |
                     v
[4. Unique Records Retained: N = 45]
                     |
                     v
[5. Title & Metadata Screened: N = 45]
                     |
                     v  (Excluded: N = 10; Out of topical scope)
[6. Abstract & Summary Screened: N = 35]
                     |
                     v  (Excluded: N = 11; Non-empirical opinion or no primary data)
[7. Full-Texts Sought for Retrieval: N = 24]
                     |
                     +---> [8. Full-Texts Not Retrievable: N = 2] (Paywall / Broken URI)
                     |
                     v
[9. Full-Texts Successfully Retrieved: N = 22]
                     |
                     v
[10. Full-Texts Actually Examined: N = 22]
                     |
                     v  (Excluded: N = 7; See Exclusion Register with reason codes)
[11. Records Excluded After Full-Text Review: N = 7]
                     |
                     v
[12. Sources Included in Synthesis Corpus: N = 15]
                     |
                     v
[13. Final Sources Cited in Approved Report: N = 12]
```

---

## 2. Standardized Full-Text Exclusion Register

Every record excluded during Stage 11 (Full-Text Examination) must be recorded with its specific standardized exclusion reason code:

| Record ID | Title | Screener | Exclusion Code | Explicit Grounding / Methodological Reason |
|---|---|---|---|---|
| REC-014 | An Overview of Table Extraction | @researcher | `EXCL-METHOD` | Lacks experimental baseline or formal benchmark evaluation methodology. |
| REC-022 | Enterprise Search Optimization | @researcher | `EXCL-DATA` | Pure marketing whitepaper; benchmark data omitted proprietary test set. |
| REC-031 | Comparative OCR Performance | @researcher | `EXCL-OUTDATED` | Evaluates legacy 2018 engines superseded by deep layout architectures. |
| REC-038 | High-Speed PDF Parsing | @researcher | `EXCL-UNVERIFIABLE` | Code repository deleted; claims cannot be verified or reproduced. |

#### Standardized Exclusion Code Registry:
- `EXCL-METHOD`: Incompatible or invalid study design / lack of empirical controls.
- `EXCL-POPULATION`: Inapplicable domain, language, or system architecture.
- `EXCL-DATA`: Insufficient data reporting, missing metrics, or hidden test set.
- `EXCL-OUTDATED`: Superseded technical version or obsolete library baseline.
- `EXCL-UNVERIFIABLE`: Primary data or repository inaccessible; non-reproducible.
- `EXCL-DERIVATIVE`: Direct duplicate / unoriginal rehash of an already included source family.

---

## 8. Linter Integration Requirements & Gate 6 Enforcement

### 8.1 Required Functional Patches for `verify_referential_integrity.py`
To enforce the normative standards detailed in this document, the automated referential integrity script (`scripts/verify_referential_integrity.py`) must be updated with the following deterministic checks:

1. **Relational Table Inspection**:
   - Read and parse both `projects/[ID]/claims.csv` (or `claims.json`) and `projects/[ID]/claim_source_links.csv` (or `.json`).
   - Validate that every `claim_id` in `claim_source_links` exists in the claims table.
   - Validate that every `source_id` in `claim_source_links` exists in `sources.json`.
2. **Regex Date Validation**:
   - Evaluate `accessed_date` and `publication_date` against `^[0-9]{4}-[0-9]{2}-[0-9]{2}$`. Strictly reject trailing or leading whitespace.
3. **Source-Family Lineage Validation**:
   - Assert that every source in `sources.json` contains a valid, non-empty `source_family_id`.
   - Assert that `claim_source_links` records consistent `source_family_id`s matching the parent source registry.
   - Compute family-level corroboration counts. Emit a blocking error if a critical claim asserts independent triangulation while relying on a single `source_family_id`.
4. **Abstract-Only Citation Barrier**:
   - Check that any source linked to a claim with `verification_status == "verified_fact"` has `full_text_status == "full_text_examined"` and `full_text_examined == true`. Emit a fatal lint error if an abstract-only source is cited as empirical evidence.
5. **Locator Completeness**:
   - Check that `exact_locator` is non-empty and contains at least one recognized hierarchical locator token (`p.`, `Section`, `Table`, `Figure`, `commit`, `line`, `RFC`).

### 8.2 Gate Enforcement Directives
- **Gate 4 (Full-Text & Evidence Extraction Gate)**: Administered by `@research-head` and `@research-librarian`. Requires 100% full-text status verification in `sources.json` and zero unexamined stubs for included evidence.
- **Gate 6 (Referential Integrity & Final Audit Gate)**: Administered by `@chief-reviewer` and `@research-librarian`. Automated execution of `verify_referential_integrity.py` must return zero exit errors. Any foreign key mismatch, invalid date regex, or derivative echo-chamber pseudo-corroboration halts the publication workflow.

---

## 9. Conclusion & Workstream Sign-Off

The bibliographic architecture, schemas, and templates established herein provide an airtight, traceable, and empirically sound foundation for Hermes Research Lab. By moving to relational many-to-many claim-source mapping, enforcing source-origin family lineage, eliminating regex defects, and mandating 6-channel discovery and 13-stage PRISMA screening funnels, Workstream C establishes complete operational traceability from raw query to verified publication.

*Submitted with full Librarian sign-off for implementation in Project RLAB-SYS-002.*
