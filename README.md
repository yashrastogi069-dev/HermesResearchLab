# Hermes Research Lab

Welcome to the **Hermes Research Lab**, an evidence-driven multi-agent research workspace designed for comprehensive, verifiable, and independently reviewed research investigations.

## Canonical Workspace Location
- **Windows Local Path**: `C:\Users\win 10\HermesResearchLab`
- **POSIX / Forward-Slash Path**: `C:/Users/win 10/HermesResearchLab`

*(Note: This directory resides directly inside the Windows user profile, strictly outside OneDrive and any redirected cloud folders).*

## Purpose and Mission
The Hermes Research Lab conducts thorough, evidence-grounded research investigations across technical architectures, commercial markets, industry developments, and methodological frameworks. The Lab operates under strict quality standards:
1. Accuracy over speed.
2. Evidence over assumptions.
3. Primary source verification over summary repetition.
4. Independent peer review on all major deliverables.
5. Complete separation between verified facts, interpretations, estimates, and hypotheses.

## Agent Roles and Responsibilities
- **Research Head (`@research-head`)**: Research Director and Chief Orchestrator. Owns research briefs, investigation plans, workstream delegation, synthesis of findings, peer review commissioning, final report publication, and retrospectives.
- **Senior Research Analyst (`@researcher`)**: Permanent lead empirical investigator. Executes primary investigations, gathers credible sources, analyzes data, evaluates contradictions, and produces structured findings.
- **Chief Reviewer (`@chief-reviewer`)**: Independent QA auditor and adversarial challenger. Audits plans, primary sources, claim-to-evidence mappings, calculations, and enforces Quality Gate G7.
- **Research Librarian (`@research-librarian`)**: Curates canonical bibliographies, resolves DOIs, tracks provenance/freshness, and manages Zotero collections.
- **Technical & Quantitative Analyst (`@technical-quantitative-analyst`)**: Independently validates equations, statistical derivations, hardware sizing, and benchmark reproducibility.
- **Temporary Subagents**: Specialized investigators and independent reviewers spawned on demand via `delegate_task` for isolated workstreams.

## Quickstart: Installing the 5-Agent Team
Portable, sanitized agent profiles (`SOUL.md`, `profile.yaml`, `config.yaml`, and custom `skills/`) live in `profiles/`. To install them into your local Hermes home without overwriting existing `.env` or `state.db` files:

```bash
python scripts/install_profiles.py
# Preview changes first:
python scripts/install_profiles.py --dry-run
```

## Directory Structure
```text
HermesResearchLab/
│
├── AGENTS.md                  # Authoritative shared operating protocol and evidence standards
├── README.md                  # This file: lab purpose, navigation, conventions, and roles
│
├── profiles/                  # Portable Hermes Bot profiles for all 5 permanent team members
│   ├── research-head/         # SOUL.md, profile.yaml, config.yaml, custom research skills
│   ├── researcher/            # SOUL.md, profile.yaml, config.yaml, custom research skills
│   ├── chief-reviewer/        # SOUL.md, profile.yaml, config.yaml
│   ├── research-librarian/    # SOUL.md, profile.yaml, config.yaml
│   └── technical-quantitative-analyst/ # SOUL.md, profile.yaml, config.yaml
│
├── scripts/                   # Automated quality-gate validators & profile installer
│
├── projects/                  # Research project directories
│   └── PROJECT_ID/            # Unique directory per investigation
│
├── templates/                 # Standardized markdown templates
│   ├── brief.template.md      # Research intake and problem definition
│   ├── plan.template.md       # Workstream allocations and milestone schedules
│   ├── findings.template.md   # Worker findings and evidence logging
│   ├── review.template.md     # Independent peer review checklist and verdicts
│   └── report.template.md     # Consolidated executive report
│
├── knowledge/                 # Permanent, reusable domain knowledge
│   ├── INDEX.md               # Registry of verified knowledge assets
│   ├── technology/            # Technical architectures and evaluations
│   ├── business/              # Business models and strategy
│   ├── markets/               # Market data and competitive landscape
│   └── research_methods/      # Methodological notes and guidelines
│
└── improvements/              # Lab evolution and retrospectives
    └── improvement_proposals.md # Formal proposals for protocol refinements
```

## Project File Naming Conventions
Every investigation in `projects/PROJECT_ID/` follows standard artifact naming:
- `brief.md`: Problem statement, boundaries, key research questions, deliverables.
- `plan.md`: Workstream breakdown, assigned subagents, and milestones.
- `findings_<worker-id>.md`: Isolated worker findings (prevents overwriting across agents).
- `sources.json`: Machine-readable catalog of all cited sources (`SRC-001`, `SRC-002`...).
- `review.md`: Independent peer review report with severity rankings (CRITICAL, HIGH, MEDIUM, LOW).
- `report.md`: Final consolidated research report.
- `retrospective.md`: Post-investigation analysis of what worked and improvements.

## Research Reports and Knowledge Storage
- **Project Deliverables**: Saved permanently within `projects/PROJECT_ID/`.
- **Reusable Knowledge**: High-confidence, generalized findings are transferred into `knowledge/<domain>/` and registered in `knowledge/INDEX.md`.
- **Isolation Guarantee**: All research outputs reside here in `HermesResearchLab/`, completely separate from Hermes internal profile storage and credentials.
