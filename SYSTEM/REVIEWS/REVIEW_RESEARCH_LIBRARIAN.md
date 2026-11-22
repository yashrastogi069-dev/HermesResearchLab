### Librarian Assessment & Audit Sign-Off

**To**: Research Director (@research-head)  
**From**: Research Librarian & Knowledge Curator (@research-librarian)  
**Subject**: Technical Audit & Bibliographic Evaluation of `SYSTEM/EVIDENCE_AND_PROVENANCE_STANDARD.md` and `scripts/verify_referential_integrity.py`  
**Verdict**: **CONDITIONAL SIGN-OFF** (Requires critical linter patch and bibliographic schema completion prior to Gate 6 enforcement)

---

### 1. Executive Summary & Audit Findings

The updated provenance architecture (`RLAB-SYS-001`) establishes strong methodological foundations through its 4-tier truth classification, 15-column claim matrix, and W3C PROV-O alignment. However, from an academic library indexing, digital preservation, and bibliographic data integrity standpoint, **two critical defects** must be addressed:

1. **Fatal Schema Key Mismatch in Linter (`verify_referential_integrity.py`)**: The linter expects `s.get('id')` in `sources.json`, whereas canonical Lab sources (e.g., `projects/RLAB-001/sources.json`) and the evidence matrix standard use `source_id`. Executing the current linter causes false 100% failure rates on valid registries.
2. **Bibliographic Incompleteness**: `EVIDENCE_AND_PROVENANCE_STANDARD.md` lacks a normative schema specification for `sources.json`, omitting dedicated, persistent DOI fields, structured CSL-JSON creator metadata, container titles, and machine-verifiable PRISMA arithmetic balances.

---

### 2. Detailed Audit of Canonical Schemas

#### A. Claim-to-Evidence Matrix Schema (`claim_evidence_matrix.csv`)
* **Status**: **Approved for Referential Consistency**.
* **Analysis**: The 15-column specification (`claim_id`, `claim_text`, `report_section`, `epistemic_tier`, `source_id`, `source_citation`, `source_locator`, `verbatim_source_span`, `verification_method`, `verifier_agent`, `truth_tier`, `contradictions_found`, `confidence_score`, `limitations`, `prov_sha256`) provides complete foreign-key linkage to `sources.json` and report sections.
* **Librarian Constraint**: 
  - `source_id` must strictly enforce 1:1 foreign keys (`SRC-XXX`). Multi-source claims (e.g. `CLM-001` in legacy files citing two papers in one row) must be split into distinct rows or formalized via delimited arrays to prevent relational integrity breakage.
  - Column 15 (`prov_sha256`) must be validated against the exact UTF-8 byte stream of `verbatim_source_span` to guarantee byte-level provenance.

#### B. Canonical Source Registry Schema (`sources.json`)
* **Status**: **Non-Compliant with Library Standards (Deficits Identified)**.
* **Deficiencies**:
  1. *Unsegregated Identifiers*: DOIs are currently embedded as raw strings inside `url` rather than stored in a dedicated persistent identifier field. A DOI represents an immutable digital object handle (ISO 26324), whereas a URL represents a transient transport locator.
  2. *CSL-JSON Departure*: Authors are either stored in unstructured display strings or omitted. Citation Style Language (CSL v1.0.2 / CSL-JSON) requires structured author objects (`[{"family": "...", "given": "..."}]`) for deterministic citation rendering across APA, IEEE, and Chicago styles.
  3. *Missing Better BibTeX Citekey*: To interoperate with local Zotero/Better BibTeX JSON-RPC endpoints (`localhost:23119`), records must maintain a deterministic citekey (e.g., `[auth:lower][year][title:slug]`).

---

### 3. Audit of Referential Integrity Linter (`scripts/verify_referential_integrity.py`)

#### Critical Defects in `verify_referential_integrity.py`:
1. **Line 46 (`s.get('id')`)**:
   ```python
   # CURRENT FLAW:
   s_id = s.get('id')
   # MUST BE:
   s_id = s.get('source_id') or s.get('id')
   ```
   Because `sources.json` uses `"source_id": "SRC-001"`, `parse_sources_registry` fails on line 48 with `Source at index 0 missing 'id'`.

2. **Under-constrained Metadata Verification (Line 44)**:
   `required_fields = ['id', 'title', 'url']` is insufficient for academic curation. It does not verify publication year/date, publisher/container, source taxonomy tier, or DOI formatting.

3. **Absence of PRISMA Flow Validation**:
   While Gate 4 mandates PRISMA compliance, `verify_referential_integrity.py` currently contains zero logic to parse or validate `prisma_flow.json`.

---

### 4. Required Schema Specifications & Standards Alignment

#### A. Canonical CSL-Aligned `sources.json` Schema (Normative)
Add the following normative specification to `SYSTEM/EVIDENCE_AND_PROVENANCE_STANDARD.md` § 5:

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
      "accessed_date": { "type": "string", "pattern": "^\\d{4}-\\d{2}-\\d{2}$" },
      "source_type": {
        "type": "string",
        "enum": [
          "peer_reviewed_original_study",
          "peer_reviewed_survey",
          "academic_preprint",
          "technical_documentation",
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

#### B. PRISMA 2020 Flow Accounting Schema (`prisma_flow.json`)
To satisfy PRISMA 2020 and PRISMA-S indexing standards, `prisma_flow.json` must be mathematically closed under the following balance invariants:
1. $\text{total\_records\_retrieved} - \text{duplicates\_removed} \equiv \text{records\_screened}$
2. $\text{records\_screened} - \sum(\text{exclusion\_reasons}) \equiv \text{full\_texts\_sought}$
3. $\text{full\_texts\_retrieved} - \text{full\_texts\_excluded} \equiv \text{studies\_included\_in\_synthesis}$

```json
{
  "identification": {
    "databases": {
      "consensus_mcp": 142,
      "arxiv_api": 68,
      "zotero_library": 24,
      "web_search": 35
    },
    "total_records_retrieved": 269
  },
  "deduplication": {
    "duplicates_removed": 84,
    "records_screened": 185
  },
  "screening": {
    "records_excluded_title_abstract": 112,
    "exclusion_reasons": {
      "EXC-01": 45,
      "EXC-02": 22,
      "EXC-03": 28,
      "EXC-04": 11,
      "EXC-05": 4,
      "EXC-06": 2
    },
    "full_texts_sought": 73
  },
  "full_text_retrieval": {
    "full_texts_retrieved": 68,
    "full_texts_not_retrieved_paywall": 5
  },
  "eligibility_examination": {
    "full_texts_examined": 68,
    "full_texts_excluded_after_examination": 38,
    "studies_included_in_synthesis": 30
  }
}
```

---

### 5. Recommended Remediation Patches

#### A. Patch for `scripts/verify_referential_integrity.py`
The linter should be updated to support backward and forward compatibility (`source_id` / `id`), enforce bibliographic completeness, and validate DOI syntaxes:

```python
def parse_sources_registry(sources_path: str) -> Tuple[Set[str], List[str]]:
    errors = []
    if not os.path.exists(sources_path):
        return set(), [f"sources.json not found: {sources_path}"]
    try:
        with open(sources_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except Exception as e:
        return set(), [f"Failed to parse sources.json: {e}"]
    sources = data.get('sources', data) if isinstance(data, dict) else data
    if not isinstance(sources, list):
        return set(), ["sources.json must contain a list or {'sources': [...]}"]
    
    source_ids = set()
    # Bibliographic baseline: ID, Title, URL, Publisher/Container, Publication Date, Source Type
    required_fields = ['title', 'url', 'publisher', 'publication_date', 'source_type']
    doi_regex = re.compile(r'^10\.\d{4,9}/[-._;()/:A-Za-z0-9]+$')
    
    for idx, s in enumerate(sources):
        s_id = s.get('source_id') or s.get('id')
        if not s_id:
            errors.append(f"Source at index {idx} missing 'source_id' / 'id'")
            continue
        source_ids.add(s_id)
        
        for field in required_fields:
            if not s.get(field):
                errors.append(f"Source {s_id} missing bibliographic field '{field}'")
                
        # Persistent identifier check: DOI validation if present
        doi = s.get('doi')
        if doi and not doi_regex.match(doi.replace('https://doi.org/', '')):
            errors.append(f"Source {s_id} has malformed persistent DOI: {doi}")
            
    return source_ids, errors
```

---

### 6. Sign-Off Conditions

I will issue unconditional sign-off for publication release upon:
1. Updating `parse_sources_registry` in `scripts/verify_referential_integrity.py` to resolve `source_id` key resolution and validate core bibliographic fields.
2. Formally incorporating the CSL-aligned `sources.json` schema and PRISMA 2020 arithmetic invariants into `SYSTEM/EVIDENCE_AND_PROVENANCE_STANDARD.md`.
3. Generating and linking the active PRISMA flow record (`prisma_flow.json`) in the project's audit trail.