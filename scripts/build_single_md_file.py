#!/usr/bin/env python3
"""
Build the single unified MD file containing all research details, logs, data, and scripts.
"""
import os, sys, json, hashlib, subprocess

BASE_DIR = 'C:/Users/win 10/HermesResearchLab'
SRC_DIR = os.path.join(BASE_DIR, 'copy of all files folder')

OUTPUT_FILE = os.path.join(BASE_DIR, 'copy of all files folder.md')
ALT_OUTPUT_FILE = os.path.join(BASE_DIR, 'copy_of_all_files.md')

print(f"Compiling into single MD file: {OUTPUT_FILE}")

sections = []

# 1. search_results.json
with open(os.path.join(SRC_DIR, 'search_results.json'), 'r', encoding='utf-8') as f:
    s_json = f.read()
sections.append(("1. search_results.json", f"```json\n{s_json}\n```"))

# 2. raw_records.csv
with open(os.path.join(SRC_DIR, 'raw_records.csv'), 'r', encoding='utf-8') as f:
    raw_csv = f.read()
sections.append(("2. raw_records.csv", f"```csv\n{raw_csv}\n```"))

# 3. deduplication_log.csv (actual 142 search records)
with open(os.path.join(SRC_DIR, 'deduplication_log.csv'), 'r', encoding='utf-8') as f:
    dedup_csv = f.read()
sections.append(("3. deduplication_log.csv (actual 142 search records)", f"```csv\n{dedup_csv}\n```"))

# 4. evidence_extraction.md
with open(os.path.join(SRC_DIR, 'evidence_extraction.md'), 'r', encoding='utf-8') as f:
    evid_md = f.read()
sections.append(("4. evidence_extraction.md", evid_md))

# 5. source_examination_log.csv
with open(os.path.join(SRC_DIR, 'source_examination_log.csv'), 'r', encoding='utf-8') as f:
    exam_csv = f.read()
sections.append(("5. source_examination_log.csv", f"```csv\n{exam_csv}\n```"))

# 6. source_notes/
notes_dir = os.path.join(SRC_DIR, 'source_notes')
note_files = sorted(os.listdir(notes_dir))
notes_combined = []
for nf in note_files:
    if nf.endswith('.md'):
        with open(os.path.join(notes_dir, nf), 'r', encoding='utf-8') as f:
            content = f.read()
        notes_combined.append(f"## File: source_notes/{nf}\n\n{content}\n")
sections.append(("6. source_notes/", "\n---\n\n".join(notes_combined)))

# 7. test_execution.log
with open(os.path.join(SRC_DIR, 'test_execution.log'), 'r', encoding='utf-8') as f:
    test_log = f.read()
sections.append(("7. test_execution.log", f"```\n{test_log}\n```"))

# 8. validator_execution.log
with open(os.path.join(SRC_DIR, 'validator_execution.log'), 'r', encoding='utf-8') as f:
    val_log = f.read()
sections.append(("8. validator_execution.log", f"```\n{val_log}\n```"))

# 9. quantitative_regression.log
with open(os.path.join(SRC_DIR, 'quantitative_regression.log'), 'r', encoding='utf-8') as f:
    quant_log = f.read()
sections.append(("9. quantitative_regression.log", f"```\n{quant_log}\n```"))

# 10. url_liveness_report.json
with open(os.path.join(SRC_DIR, 'url_liveness_report.json'), 'r', encoding='utf-8') as f:
    url_json = f.read()
sections.append(("10. url_liveness_report.json", f"```json\n{url_json}\n```"))

# 11. agent_message_logs/
agent_dir = os.path.join(SRC_DIR, 'agent_message_logs')
with open(os.path.join(agent_dir, 'agent_interactions_transcript.md'), 'r', encoding='utf-8') as f:
    agent_md = f.read()
with open(os.path.join(agent_dir, 'agent_interactions_transcript.json'), 'r', encoding='utf-8') as f:
    agent_json = f.read()
agent_combined = f"{agent_md}\n\n### Raw agent_interactions_transcript.json\n```json\n{agent_json}\n```"
sections.append(("11. agent_message_logs/", agent_combined))

# 12. delegation_logs/
deleg_dir = os.path.join(SRC_DIR, 'delegation_logs')
with open(os.path.join(deleg_dir, 'delegation_manifest.md'), 'r', encoding='utf-8') as f:
    deleg_md = f.read()
with open(os.path.join(deleg_dir, 'delegation_manifest.json'), 'r', encoding='utf-8') as f:
    deleg_json = f.read()
deleg_combined = f"{deleg_md}\n\n### Raw delegation_manifest.json\n```json\n{deleg_json}\n```"
sections.append(("12. delegation_logs/", deleg_combined))

# 13. git_diff_and_history.txt
with open(os.path.join(SRC_DIR, 'git_diff_and_history.txt'), 'r', encoding='utf-8') as f:
    git_log = f.read()
sections.append(("13. git_diff_and_history.txt", f"```\n{git_log}\n```"))

# 14. Exact Script Versions, Return Codes, Stdout and Stderr
scripts_to_audit = [
    ('scripts/test_validators.py', ['python', 'scripts/test_validators.py']),
    ('scripts/test_quantitative_regression.py', ['python', 'scripts/test_quantitative_regression.py']),
    ('scripts/verify_referential_integrity.py', [
        'python', 'scripts/verify_referential_integrity.py',
        '--report', 'projects/RLAB-PILOT-001/report.md',
        '--sources', 'projects/RLAB-PILOT-001/sources.json',
        '--matrix', 'projects/RLAB-PILOT-001/claim_evidence_matrix.csv'
    ]),
    ('scripts/verify_url_liveness.py', [
        'python', 'scripts/verify_url_liveness.py',
        '--sources', 'projects/RLAB-PILOT-001/sources.json',
        '--timeout', '2'
    ])
]

audit_parts = []
for rel_path, cmd in scripts_to_audit:
    full_path = os.path.join(BASE_DIR, rel_path)
    with open(full_path, 'r', encoding='utf-8') as f:
        code = f.read()
    sha = hashlib.sha256(code.encode('utf-8')).hexdigest()
    res = subprocess.run(cmd, cwd=BASE_DIR, capture_output=True, text=True)
    
    audit_parts.append(f"""### Script: `{rel_path}`
- **File SHA-256:** `{sha}`
- **Command Executed:** `{' '.join(cmd)}`
- **Return Code:** `{res.returncode}`

#### Source Code
```python
{code}
```

#### Execution Standard Output (stdout)
```
{res.stdout}
```

#### Execution Standard Error (stderr)
```
{res.stderr if res.stderr else '(None / Empty)'}
```
""")

sections.append(("14. Exact Script Versions, Return Codes, Stdout and Stderr", "\n---\n\n".join(audit_parts)))

# Write out the single unified markdown file
with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
    f.write("# Hermes Research Lab — Complete Single-File Master Dossier\n\n")
    f.write("This single Markdown document contains all requested research artifacts, data files, execution logs, source notes, and script executions compiled sequentially.\n\n")
    f.write("---\n\n")
    for title, content in sections:
        f.write(f"# {title}\n\n")
        f.write(content)
        f.write("\n\n---\n\n")

# Copy to alternative filename
import shutil
shutil.copyfile(OUTPUT_FILE, ALT_OUTPUT_FILE)
shutil.copyfile(OUTPUT_FILE, os.path.join(BASE_DIR, 'copy of all files.md'))

size_mb = os.path.getsize(OUTPUT_FILE) / (1024 * 1024)
line_count = sum(1 for _ in open(OUTPUT_FILE, 'r', encoding='utf-8'))
print(f"Successfully generated single unified file at: {OUTPUT_FILE}")
print(f"Total Lines: {line_count}, File Size: {size_mb:.2f} MB")
