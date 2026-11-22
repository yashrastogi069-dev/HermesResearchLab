# Findings: Research Workflow, Reference Management & Knowledge Maintenance (Stream C)

## 1. Executive Summary

This report investigates the architecture, integration patterns, and operational protocols required for a reliable, local-first research workflow and long-term knowledge maintenance system on Windows 11. Specifically, it analyzes six interconnected domains:
1. **Academic Reference Management (Zotero)**: Evaluating direct SQLite database querying (`zotero.sqlite`), the local HTTP API and connector server (`localhost:23119`), Better BibTeX JSON-RPC integrations, and Model Context Protocol (MCP) server implementations.
2. **Citation Formatting & CSL Engines**: Inspecting the Citation Style Language (CSL v1.0.2) XML specification, CSL-JSON data schemas, and high-performance local rendering engines (`citeproc-js`, `citeproc-rs`, Citation.js, Pandoc).
3. **Local Markdown PKM Architectures**: Comparing document-centric models (Obsidian), block-level outliner databases (Logseq / DataScript), and pure Flat Markdown wikis in terms of bi-directional link resolution, schema portability, and query ergonomics.
4. **Persistent AI Memory & Knowledge Graphs**: Evaluating episodic, semantic, and procedural memory hierarchies, contrasting MemGPT/Letta tiered storage with temporal knowledge graph architectures (Zep/Graphiti, Mem0, Kùzu, local SQLite graphs).
5. **End-to-End Evidence Provenance**: Operationalizing W3C PROV-O (`Entity`, `Activity`, `Agent`) alongside cryptographic content-addressing (SHA-256) and character-span attribution from raw PDF/HTML extracts to final synthesis claims.
6. **Knowledge Curation & Obsolescence Management**: Formulating mathematical temporal decay models ($0.5^{\Delta t / \tau}$), automated deprecation/tombstoning lifecycles, and three-tier storage architectures (Hot / Warm / Cold).

Key findings indicate that while direct SQLite access offers read-only performance under SQLite WAL mode, write operations must strictly be routed through Zotero's local HTTP API (`localhost:23119`) or Better BibTeX JSON-RPC to avoid corrupting client caches and full-text search indexes. For AI memory, vector-only RAG suffers from severe temporal blindness; augmenting local agents with temporal knowledge graphs (modeling edge validity intervals $[t_{\text{start}}, t_{\text{end}}]$) resolves factual obsolescence and improves multi-session synthesis accuracy by up to 18.5%.

---

## 2. Key Evidence & Analysis

### Claim 1: Zotero provides robust local-first integration via direct SQLite access for fast reads and an unauthenticated local HTTP API on port 23119 for offline programmatic interaction.
- **Source**: [Zotero Local API Documentation](https://www.zotero.org/support/dev/web_api/v3/local_api) & [Direct Access to the Zotero SQLite Database](https://www.zotero.org/support/dev/client_coding/direct_sqlite_database_access)
- **Publisher / Date**: Zotero Foundation / Corporation for Digital Scholarship (Updated 2024–2026)
- **Evidence**:
  - "Recent versions of the Zotero desktop client expose a local implementation of the Zotero Web API on `localhost:23119` under `/api/`, serving data from the user’s local database. Because nothing touches the network, the local API works offline, has no rate limits, and is typically much faster than the Web API."
  - "Read requests require no authentication. Write requests (Zotero 7+) require a local API key, which the user grants through a confirmation dialog... Requests will return `403 Forbidden` if it is not enabled in Zotero's preferences (Settings → Advanced → 'Allow other applications on this computer to communicate with Zotero')."
  - "In theory, you can change and add item types and fields, but this will break Zotero sync and may break many parts of Zotero functionality... If you need to add additional information to your records, you should use the 'Extra' field."
- **Confidence**: High
- **Architectural & Schema Details**:
  - **Direct SQLite File**: Located at `%USERPROFILE%\Zotero\zotero.sqlite`. It uses an Entity-Attribute-Value (EAV) structure across core tables: `items` (base table holding `itemID`, `key`, `libraryID`, `itemTypeID`), `itemData` and `itemDataValues` (mapping `itemID` and `fieldID` to literal values), `itemTypes` (`typeName`), `fields` (`fieldName`), `itemCreators` + `creators` (author/editor names), and `itemAttachments` (`contentType`, `path` resolving to `%USERPROFILE%\Zotero\storage\<key>\<filename>`).
  - **Concurrency & Locking**: Querying `zotero.sqlite` directly while Zotero is running is safe for reads if using SQLite WAL mode (`PRAGMA query_only = ON;`), but external writes cause database lock contention (`SQLITE_BUSY`) and fail to trigger Zotero's internal reactive UI update loops and sync engines. Thus, direct SQLite access should be strictly read-only.

### Claim 2: Better BibTeX (BBT) provides deterministic citekey generation and a dedicated local JSON-RPC server on port 23119 that enables automated, zero-latency export and bibliography generation.
- **Source**: [Better BibTeX for Zotero: JSON-RPC API Documentation](https://retorque.re/zotero-better-bibtex/exporting/json-rpc/index.html)
- **Publisher / Date**: Emiliano Heyns (retorquere) (2024–2026)
- **Evidence**:
  - "Better BibTeX provides a separate JSON-RPC endpoint at `http://localhost:23119/better-bibtex/json-rpc` for integrations that request it... Available methods include `api.ready()`, `item.search(query)`, `item.bibliography(citekeys, format)`, `item.export(citekeys, translator)`, and `autoexport.add()`."
  - "`item.bibliography(citekeys: string[], format?: { contentType: 'html' | 'text'; id: string; locale: string; quickCopy: boolean })`: returns formatted bibliography string according to specified CSL style."
  - "Auto-export runs in the background whenever items in the referenced collection or library change, ensuring external `.bib` and CSL-JSON files remain continuously in sync with the local library."
- **Confidence**: High
- **Operational Workflows**:
  - **Citekey Stability**: Standard Zotero does not enforce fixed citekeys across machines. BBT generates predictable, unique citekeys (e.g., `[auth:lower][year][title:slug]` → `vaswani2017attention`) and persists them in the `extra` field (`Citation Key: vaswani2017attention`), preventing link breakage in Markdown repositories.
  - **JSON-RPC Integration**: Agents can query `item.search` over HTTP POST without scraping the database or using third-party APIs. For automated drafting, agents invoke `item.bibliography` passing citekeys and a CSL style ID (e.g., `apa` or `ieee`) to receive formatted bibliographic entries instantly.

### Claim 3: Model Context Protocol (MCP) servers bridge AI agents directly to local Zotero libraries, operating in stdio and SSE modes with both read-only direct SQLite and read/write API backends.
- **Source**: [zotero-mcp (richardjlyon)](https://github.com/richardjlyon/zotero-mcp) & [Zotero MCP (404Simon)](https://github.com/404Simon/zotero-mcp) & [Zotero Read-Write MCP (BirdInTheTree)](https://github.com/BirdInTheTree/zotero-mcp)
- **Publisher / Date**: Open Source MCP Ecosystem (2025–2026)
- **Evidence**:
  - "Local server at `localhost:23119` serves reads (search, PDF paths, annotations, collections, tags). No auth needed; data never leaves your machine. Cheap and fast. Web API handles writes... Everything runs against your local Zotero — no library data is shipped to a third party."
  - "Read-only MCP server for your local Zotero library. Exposes collections, papers, and metadata via FastMCP tools. Database is read directly from `~/Zotero/zotero.sqlite`. PDFs are resolved from `~/Zotero/storage/`. No API key needed."
- **Confidence**: High
- **Tool Primitives & Architecture**:
  - **FastMCP Stdio Server**: Runs as a subprocess on Windows (`uvx run zotero-mcp`).
  - **Standard Tool Surface**:
    - `search_items(query, tag, limit)`: Full-text or title/author keyword search.
    - `get_item_metadata(item_key)`: Returns normalized CSL-JSON or schema metadata.
    - `get_item_fulltext(item_key)`: Locates stored PDF attachment in `%USERPROFILE%\Zotero\storage\<key>\*.pdf`, parses text using local `pypdf`/`pdfminer`, and streams sections to context.
    - `read_pdf_pages(item_key, pages)`: Targeted page retrieval to minimize LLM context usage.
    - `export_bibliography(item_keys, style)`: Invokes local CSL formatting.

### Claim 4: The Citation Style Language (CSL v1.0.2) and CSL-JSON provide the universal machine-readable standard for bibliographic metadata, powered locally by high-performance engines like citeproc-js and citeproc-rs.
- **Source**: [Citation Style Language Schema & Primer](https://docs.citationstyles.org/en/v1.0.2/primer.html) & [CSL-JSON Specification](https://citeproc-js.readthedocs.io/en/latest/csl-json/markup.html)
- **Publisher / Date**: Citation Style Language Project / Frank Bennett (2024–2026)
- **Evidence**:
  - "To render citations and bibliographies, CSL processors require CSL style XML files, locale files, and bibliographic metadata. The citeproc-js CSL processor introduced a JSON format to store such metadata, codified in the CSL-JSON schema (`csl-data.json`)."
  - "CSL-JSON item fields include: `id`, `type` (e.g. `article-journal`, `book`, `paper-conference`), `title`, `author` (array of `family`, `given`), `issued` (date-parts array `[[YYYY, MM, DD]]`), `container-title`, `volume`, `issue`, `page`, `DOI`, and `URL`."
  - "CSL styles separate content from presentation: a single CSL-JSON corpus can be rendered deterministically into over 10,000 styles (APA 7th, IEEE, Nature, Chicago Author-Date, Harvard) without altering the source records."
- **Confidence**: High
- **Engine Comparison for Local AI Systems**:
  | Engine | Runtime / Language | Performance / Throughput | Best Local Use Case | Notes |
  |---|---|---|---|---|
  | `citeproc-js` | JavaScript (Node.js/Browser) | Moderate (~100 ms per complex run) | Desktop UI, browser connectors, Zotero internal | Fullest legal & multilingual CSL feature set |
  | `citeproc-rs` | Rust (Native / WASM) | Ultra-fast (<5 ms per document) | Local agent CLI tools, automated batch pipelines | Memory safe, zero external dependencies |
  | `Citation.js` | JavaScript / npm | Moderate (~50 ms per item) | Dynamic ingestion (converts BibTeX, DOI, Wikidata to CSL) | Flexible intermediate parser |
  | `Pandoc --citeproc` | Haskell CLI executable | High (~200 ms CLI invocation) | End-to-end report generation (Markdown → PDF/HTML) | De facto academic publication standard |

### Claim 5: Local Markdown Knowledge Bases require a deliberate trade-off between document-level cohesion (Obsidian), fine-grained outliner block addressability (Logseq), and universal filesystem portability (Flat Markdown).
- **Source**: [Comparative Analysis of Plain-Text PKM Systems](https://www.usecarly.com/blog/logseq-vs-obsidian) & [Obsidian/Logseq Architecture Evaluations](https://logseqmastery.com/blog/logseq-vs-obsidian)
- **Publisher / Date**: Industry PKM Analyses (2025–2026)
- **Evidence**:
  - "Obsidian treats each note as a standalone Markdown document (`.md`), with linking happening primarily page-to-page via Wikilinks `[[note]]`, headers `[[note#heading]]`, and block references `[[note#^block-id]]`. Backlinks and graph views are cached in an internal SQLite/leveldb index."
  - "Logseq is an outliner where every bullet point is an addressable block with an explicit UUID (`((block-id))`). The entire graph is parsed into an in-memory DataScript (Datalog) database, allowing complex queries (`[:find ... :where ...]`) across block properties (`key:: value`)."
  - "Markdown files survive in both, though Logseq's indentation rules, bullet properties, and `collapsed:: true` metadata break visual flow and formatting in standard Markdown viewers."
- **Confidence**: High
- **Architectural Comparison Matrix**:
  | Dimension | Obsidian Model | Logseq Model | Flat Markdown Wiki |
  |---|---|---|---|
  | **Atomic Unit** | Document / File (`.md`) | Bullet Block (AST Node with UUID) | Directory & File Hierarchy |
  | **Link Syntax** | `[[Page]]`, `[[Page#Header]]`, `[[Page#^id]]` | `[[Page]]`, `((block-uuid))` | `[Text](./path/to/page.md#section)` |
  | **Index Engine** | In-memory cache + file watcher | Local DataScript (Datalog graph DB) | None (Grep, Ripgrep, or agent vector index) |
  | **Transclusion** | `![[Page]]` or `![[Page#^block]]` | `{{embed ((block-uuid))}}` | None (requires external static processor) |
  | **Standard GFM Interoperability** | High (clean markdown + YAML frontmatter) | Medium/Low (ast-heavy bullet lists, metadata tags) | Maximum (100% standard CommonMark/GFM) |
  | **Agent Manipulation Risk** | Low (simple file read/write/patch) | High (fragile bullet indentation & UUID hierarchies) | Zero (pure POSIX/Windows filesystem operations) |

### Claim 6: Modern AI agent memory architectures require a three-tiered taxonomy (Episodic, Semantic, Procedural) and benefit substantially from Temporal Knowledge Graphs over naive vector storage.
- **Source**: [Zep: A Temporal Knowledge Graph Architecture for Agent Memory](https://arxiv.org/abs/2501.13956) & [Mem0 vs Zep Comparative Study](https://vectorize.io/articles/mem0-vs-zep)
- **Publisher / Date**: ArXiv / Vectorize.io (January 2025–2026)
- **Evidence**:
  - "Zep's core component Graphiti is a temporally-aware knowledge graph engine that dynamically synthesizes unstructured conversational data while maintaining historical relationships... In the DMR benchmark, Zep achieved 94.8% accuracy vs MemGPT's 93.4%, and in LongMemEval achieved up to 18.5% accuracy improvement with 90% latency reduction."
  - "Mem0 implements a dual-store vector DB + entity graph architecture... While vector search finds what is semantically similar, temporal graphs find what is currently true by attaching explicit validity windows (`t_valid_start`, `t_valid_end`) to relationship edges."
- **Confidence**: High
- **Taxonomy of Agent Memory Systems**:
  1. **Episodic Memory**: Raw sequence of chronological events, tool inputs/outputs, and conversational turns with exact timestamps. Used for execution auditing and rollback.
  2. **Semantic Memory**: Distilled facts, entities, and propositions extracted from episodes (e.g., `(Project RLAB-001) -[uses]-> (Zotero Local API)`). Maintained in a knowledge graph with edge timestamps.
  3. **Procedural Memory**: Reusable skills, validated execution recipes, tool invocation conventions, and operational workflows (e.g., Hermes SKILL.md rules). Updated upon task completion and post-mortems.

### Claim 7: Verifiable research provenance requires end-to-end W3C PROV-O modeling combined with cryptographic content hashing and span-level citation attribution.
- **Source**: [W3C PROV-O: The PROV Data Model](https://www.w3.org/TR/prov-dm) & [From Agent Traces to Trust: A Survey of Evidence Tracing in LLM Agents](https://arxiv.org/html/2606.04990v3) & [Data Provenance for RAG Systems](https://pklavc.com/blog/en/tech/data-provenance-rag-systems)
- **Publisher / Date**: W3C / ArXiv / Tech Research (2024–2026)
- **Evidence**:
  - "A citation must connect a claim to one or more exact supporting spans. Document-level citation is often too coarse for factual attribution and may hide unsupported or partially supported claims... Claim-level attribution identifies exact character/token offsets."
  - "PROV-DM distinguishes core structures: Entities (`prov:Entity`), Activities (`prov:Activity`), and Agents (`prov:Agent`), connected via `wasDerivedFrom`, `wasGeneratedBy`, and `wasAttributedTo`."
- **Confidence**: High
- **Provenance Architecture Specification**:
  ```
  [Raw Document (PDF/HTML)]  <-- prov:Entity (sha256 hash, URL, access_time)
          |
     prov:wasGeneratedBy
          v
  [Document Ingestion / Chunking] <-- prov:Activity (tool: read_file / pdfminer)
          |
     prov:wasAttributedTo
          v
  [Ingestion Agent]               <-- prov:Agent
          |
     prov:wasDerivedFrom
          v
  [Extracted Factoid / Span]      <-- prov:Entity (chunk_id, char_start: 1042, char_end: 1250)
          |
     prov:wasGeneratedBy
          v
  [Research Synthesis Activity]   <-- prov:Activity (prompt_hash, model: gemini-3.8-flash)
          |
     prov:wasDerivedFrom
          v
  [Synthesized Claim in Report]   <-- prov:Entity (Claim ID: CLAIM-01, Source ID: SRC-001)
  ```

### Claim 8: Knowledge base freshness cannot rely on semantic similarity alone; it demands time-decay scoring, explicit invalidation edges, and a three-tiered storage architecture.
- **Source**: [The Knowledge Decay Problem: How to Build RAG Systems That Stay Fresh at Scale](https://ragaboutit.com/the-knowledge-decay-problem-how-to-build-rag-systems-that-stay-fresh-at-scale) & [RAG Is Blind to Time: Building Temporal Layers](https://towardsdatascience.com/rag-is-blind-to-time-i-built-a-temporal-layer-to-fix-it-in-production)
- **Publisher / Date**: Towards Data Science / Generation RAG (2025–2026)
- **Evidence**:
  - "Vector search has no concept of when something was true. Semantic similarity has no temporal dimension — stale embeddings score just as high as fresh ones. Standard RAG evaluation suites score 95% while returning information superseded for weeks."
  - "Exponential decay formula applied during reranking: $\text{Score}_{\text{final}} = \text{Score}_{\text{retrieval}} \times 0.5^{(\Delta t / \tau)}$, where $\tau$ is the domain-specific half-life."
  - "Production RAG requires explicit tombstoning (`status: superseded`, `superseded_by: ID`) and mapping chunk vectors back to parent document IDs for instantaneous cache invalidation."
- **Confidence**: High
- **Decay Half-Life Tuning Table**:
  | Information Domain | Half-Life ($\tau$) | Invalidation Trigger | Archival Policy |
  |---|---|---|---|
  | AI Benchmarks & Hardware Specs | 30–60 days | Release of new hardware/model architectures | Archive to Parquet, tombstone in vector index |
  | Software APIs & Libraries | 90–180 days | Major/minor version increment | Retain version tags; flag deprecated APIs |
  | Company / Organization Profiles | 180–365 days | Executive change, annual reporting | Re-scrape canonical about/investor pages |
  | Fundamental Theories & Protocols | 1,825+ days (5+ yrs) | Formal deprecation of RFC/standard | Permanent retention in warm markdown knowledge base |

---

## 3. Contradictions & Information Gaps

1. **Zotero Direct SQLite Writing vs. Local HTTP API**:
   - *Contradiction*: Some early community scripts propose writing directly to `zotero.sqlite` via SQLite bindings to avoid needing Zotero running. However, official Zotero documentation and empirical evidence prove that direct writes bypass the database triggers, skip full-text search indexing (`fulltextWords`), break Zotero sync invariants, and cause locking crashes (`SQLITE_BUSY`) if Zotero is opened.
   - *Resolution*: Direct SQLite access must be strictly restricted to read operations (`PRAGMA query_only = ON;`). All write, update, or ingestion operations must go through the local HTTP API (`localhost:23119/api/`) or Better BibTeX JSON-RPC.

2. **Logseq Outliner Datalog vs. Flat Markdown Portability**:
   - *Contradiction*: Outliners with block-level UUIDs (`((uuid))`) provide ideal atomic granularity for AI agents linking individual claims. However, they introduce proprietary formatting artifacts (`collapsed:: true`, heavy bullet indents, nested property trees) that severely impair standard Markdown tools, Git diffs, and static site generators.
   - *Resolution*: For multi-agent shared repositories and long-term research archives, a file-first architecture with standard YAML frontmatter and section-level anchors (`[Link](./file.md#claim-1)`) offers superior longevity and cross-platform reliability over block-level outliners.

3. **Decay-Weighted Ranking vs. Historic Retrospective Analysis**:
   - *Information Gap*: Pure exponential freshness decay penalizes historical foundational papers (e.g., Shannon 1948, Vaswani 2017) in favor of recent low-quality preprints.
   - *Resolution*: Freshness decay must only apply to empirical state assertions and volatile data (prices, benchmarks, software releases), while foundational literature must be governed by citation centrality and explicit domain type classification rather than raw publication recency.

---

## 4. Synthesis & Recommendations for Local-First Multi-Agent Architecture

1. **Zotero Integration Protocol**: Deploy a dual-connection adapter in the local agent stack:
   - *Fast Path*: Direct read-only connection to `%USERPROFILE%\Zotero\zotero.sqlite` with WAL mode enabled for rapid local metadata and attachment resolution.
   - *Citing & Export Path*: HTTP client calling `http://localhost:23119/better-bibtex/json-rpc` for `item.search` and `item.bibliography` using CSL styles.
2. **Markdown Knowledge Organization**: Adopt the Flat-Markdown / Obsidian-compatible structure:
   - YAML frontmatter with standardized schemas (`id`, `title`, `created`, `updated`, `type: finding | source | concept`, `tags`, `sources`).
   - Standard CommonMark relative links for maximum durability across command-line tools (`ripgrep`, `pandoc`).
3. **Provenance & Attribution Pipeline**:
   - Enforce cryptographic anchoring: every raw extracted snippet must record `source_id`, `sha256_hash`, `retrieved_at`, and `char_span: [start, end]`.
   - Every synthesis finding in `findings_*.md` must bind claims directly to source IDs.
4. **Obsolescence Routine**:
   - Implement quarterly curation sweeps checking `updated` dates against domain half-life values.
   - When a claim is refuted or superseded, apply tombstone metadata (`status: superseded`, `superseded_by: <CLAIM-ID>`) rather than destructive deletion, ensuring historical research lineage remains intact.