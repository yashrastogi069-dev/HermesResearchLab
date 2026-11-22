# Hermes Research Lab — Research Methodology & Literature Synthesis

**Document Version**: 2.0.0 (RLAB-SYS-001)  
**Author**: Research Director (@research-head)  
**Governing Standards**: PRISMA 2020, PRISMA-S, Cochrane Handbook, W3C PROV-O  
**Canonical Reference**: `C:/Users/win 10/HermesResearchLab/SYSTEM/RESEARCH_METHODOLOGY.md`  

---

## 1. Scope & Methodological Principles

The Hermes Research Lab conducts scientific, technical, and architectural investigations grounded in established empirical research methodologies. The Lab eliminates speculative assertions, ungrounded estimates, and superficial web summarization by enforcing systematic retrieval, multi-stage screening, and mathematical research saturation.

---

## 2. PRISMA 2020 / PRISMA-S Systematic Literature Review Protocol

Every substantial investigation must execute a deterministic 6-stage screening pipeline:

```mermaid
flowchart TD
    A[1. Records Retrieved: Consensus, arXiv, Zotero, Web] --> B[2. Records Deduplicated: Exact DOI + Title Levenshtein]
    B --> C[3. Title & Abstract Screened: Eligibility Criteria]
    C --> D[4. Full-Text Retrieved: PDF / Official Doc Examination]
    D --> E[5. Methodological & Metric Quality Scored]
    E --> F[6. Included & Registered in sources.json]
```

### 2.1 Search Strategy Records (SSR)
For every search session, the investigator must record an immutable Search Strategy Record:
- Database / Engine target (Consensus, arXiv, Zotero, Crossref, Google Scholar).
- Verbatim query string including boolean operators (`AND`, `OR`, `NOT`, exact phrases).
- Filter parameters applied (Publication year range, peer-review quartile, document type).
- Execution timestamp and total raw yield count.

### 2.2 Standard Exclusion Taxonomy
When screening records at Stage 3 and Stage 4, investigators must tag excluded records with standard exclusion codes:
- `EXC-01`: Out of scope (concept mismatch or irrelevant problem domain).
- `EXC-02`: Obsolete technology / superseded by newer model or library.
- `EXC-03`: Lacks empirical benchmark / pure opinion or speculative blog post.
- `EXC-04`: Incompatible experimental conditions (unreproducible baseline).
- `EXC-05`: Paywalled with no full-text or preprint available (recorded as inaccessible).
- `EXC-06`: Commercial marketing material lacking transparent methodology.

---

## 3. Mathematical Research Saturation Criteria

To avoid arbitrary search termination, investigations must adhere to formal mathematical saturation rules.

### Marginal Evidence Utility ($M_u$)
$$
M_u = \frac{\Delta E_{\text{new}}}{B}
$$
Where $\Delta E_{\text{new}}$ is the number of novel, non-redundant empirical facts or benchmarks discovered in a batch of $B$ retrieved sources.

### Tripartite Stopping Boundary
A search track is declared saturated and may terminate only when ALL three criteria are satisfied:
1. **Diminishing Returns**: $M_u < 0.10$ across two consecutive search batches (fewer than 1 novel finding per 10 sources examined).
2. **Taxonomic Closure**: 100% of the core concept matrix dimensions have at least 2 independent primary sources.
3. **Citation Circularity**: $\ge 85\%$ of backward citation traces lead to sources already registered in `sources.json`.

---

## 4. Search Expansion & Chaining Strategies

- **Backward Citation Chaining**: Trace references of seminal papers to locate foundational mathematical definitions, datasets, and baseline algorithms.
- **Forward Citation Chaining**: Query Google Scholar or Consensus to identify newer papers that benchmark against, critique, or improve upon the target system.
- **Semantic Concept Chaining**: Identify alternative terminology across disciplines (e.g., "table structure recognition" vs. "document layout parsing" vs. "vision-language tabular understanding").
- **Author & Institutional Tracking**: Monitor authoritative research labs (e.g., IBM Research for Docling, Stanford CRFM for ALCE, BAAI for BGE embeddings).

---

## 5. Tool Integration Protocols

### 5.1 Consensus MCP
- Use for academic peer-reviewed literature discovery.
- Target high-impact journals and conference proceedings (NeurIPS, ICML, ICLR, AAAI, CVPR, ACL, EMNLP, KDD).
- Extract full-text key findings and effect sizes.

### 5.2 Zotero MCP
- Canonical repository for bibliographic metadata and full-text PDF parsing.
- Extract exact character spans, figure captions, and tabular data via `zotero_get_item_fulltext` and `zotero_read_pdf_pages`.

### 5.3 Web Search & Extract
- Dedicated to official technical documentation, API specifications, and verified GitHub release tags.
- Always verify HTTP 200 status and persistent canonical URLs.

---

## 6. Six-Tier Source Credibility Hierarchy

| Tier | Source Category | Description & Usage | Weight |
| :--- | :--- | :--- | :--- |
| **Tier 1** | Peer-Reviewed Academic Literature | Formal journal articles and top-tier conference proceedings (ACM, IEEE, NeurIPS, ACL). Primary authority for algorithmic proofs and peer-audited benchmarks. | 1.00 |
| **Tier 2** | Verified Preprints with Source Code | Rigorous arXiv preprints accompanied by reproducible open-source code repositories and public evaluation data. | 0.85 |
| **Tier 3** | Official Specifications & Source Code | Authoritative documentation, Git commit histories, and API references published by core library maintainers. | 0.80 |
| **Tier 4** | Standards & Regulatory Bodies | Publications from ISO, IEEE, NIST, W3C, and national regulatory bodies. | 0.80 |
| **Tier 5** | Industry Technical Whitepapers | Engineering blog posts and technical reports from established commercial labs (Google, Microsoft, Meta, Anthropic). Requires independent replication. | 0.60 |
| **Tier 6** | Community Experiences & Forums | Discussions on Reddit, Hacker News, GitHub Issues. Classified strictly as user experience reports, never as verified empirical facts. | 0.30 |

---

## 7. Triangulation & Contradiction Resolution

When sources present conflicting data (e.g., throughput numbers or accuracy metrics):
1. **Deconstruct Test Conditions**: Check hardware (GPU model, VRAM, batch size), dataset version, metric definitions, and runtime environments.
2. **Trace to Primary Source**: Identify whether one source cited the other with a transcription error or metric conflation.
3. **Explicit Disclosure**: If a discrepancy cannot be reconciled, the final deliverable must document both findings, detail the differing test conditions, and quantify the resulting uncertainty.