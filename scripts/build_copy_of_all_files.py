#!/usr/bin/env python3
"""
Comprehensive Builder for Hermes Research Lab 'copy of all files folder'
and Consolidated Master Markdown Merger File.
"""
import os, sys, json, csv, subprocess, shutil, hashlib

BASE_DIR = 'C:/Users/win 10/HermesResearchLab'
TARGET_DIR = os.path.join(BASE_DIR, 'copy of all files folder')
TARGET_DIR_ALT = os.path.join(BASE_DIR, 'copy_of_all_files_folder')
PILOT_DIR = os.path.join(BASE_DIR, 'projects/RLAB-PILOT-001')

os.makedirs(TARGET_DIR, exist_ok=True)
os.makedirs(TARGET_DIR_ALT, exist_ok=True)

print(f"[INFO] Target folder initialized at: {TARGET_DIR}")

# 1. Load Pilot Sources and Claims
with open(os.path.join(PILOT_DIR, 'sources.json'), 'r', encoding='utf-8') as f:
    sources_data = json.load(f)

with open(os.path.join(PILOT_DIR, 'claim_evidence_matrix.csv'), 'r', encoding='utf-8') as f:
    claims_reader = csv.DictReader(f)
    claims_data = list(claims_reader)

print(f"Loaded {len(sources_data)} sources and {len(claims_data)} claims.")

# 2. Execute Test Suites and capture exact command, exit code, stdout, stderr
commands_to_run = [
    ('test_validators', ['python', 'scripts/test_validators.py']),
    ('test_quantitative_regression', ['python', 'scripts/test_quantitative_regression.py']),
    ('verify_referential_integrity', [
        'python', 'scripts/verify_referential_integrity.py',
        '--report', 'projects/RLAB-PILOT-001/report.md',
        '--sources', 'projects/RLAB-PILOT-001/sources.json',
        '--matrix', 'projects/RLAB-PILOT-001/claim_evidence_matrix.csv'
    ]),
    ('verify_url_liveness', [
        'python', 'scripts/verify_url_liveness.py',
        '--sources', 'projects/RLAB-PILOT-001/sources.json',
        '--output-report', os.path.join(TARGET_DIR, 'url_liveness_report.json')
    ])
]

execution_logs = {}
for name, cmd in commands_to_run:
    print(f"Running {name}...")
    res = subprocess.run(cmd, cwd=BASE_DIR, capture_output=True, text=True)
    execution_logs[name] = {
        'command': ' '.join(cmd),
        'exit_code': res.returncode,
        'stdout': res.stdout,
        'stderr': res.stderr
    }

# Save individual log files
with open(os.path.join(TARGET_DIR, 'validator_execution.log'), 'w', encoding='utf-8') as f:
    f.write(f"COMMAND: {execution_logs['test_validators']['command']}\n")
    f.write(f"RETURN CODE: {execution_logs['test_validators']['exit_code']}\n")
    f.write(f"=== STDOUT ===\n{execution_logs['test_validators']['stdout']}\n")
    f.write(f"=== STDERR ===\n{execution_logs['test_validators']['stderr']}\n")
    f.write(f"\n----------------------------------------\n\n")
    f.write(f"COMMAND: {execution_logs['verify_referential_integrity']['command']}\n")
    f.write(f"RETURN CODE: {execution_logs['verify_referential_integrity']['exit_code']}\n")
    f.write(f"=== STDOUT ===\n{execution_logs['verify_referential_integrity']['stdout']}\n")
    f.write(f"=== STDERR ===\n{execution_logs['verify_referential_integrity']['stderr']}\n")

with open(os.path.join(TARGET_DIR, 'quantitative_regression.log'), 'w', encoding='utf-8') as f:
    f.write(f"COMMAND: {execution_logs['test_quantitative_regression']['command']}\n")
    f.write(f"RETURN CODE: {execution_logs['test_quantitative_regression']['exit_code']}\n")
    f.write(f"=== STDOUT ===\n{execution_logs['test_quantitative_regression']['stdout']}\n")
    f.write(f"=== STDERR ===\n{execution_logs['test_quantitative_regression']['stderr']}\n")

with open(os.path.join(TARGET_DIR, 'test_execution.log'), 'w', encoding='utf-8') as f:
    for k, v in execution_logs.items():
        f.write(f"=== TEST SUITE: {k} ===\n")
        f.write(f"Command: {v['command']}\nExit Code: {v['exit_code']}\n")
        f.write(f"[STDOUT]\n{v['stdout']}\n")
        if v['stderr']:
            f.write(f"[STDERR]\n{v['stderr']}\n")
        f.write("\n" + "="*60 + "\n\n")

# 3. Git Diff and History
git_log_res = subprocess.run(['git', 'log', '--graph', '--oneline', '--decorate', '--all', '-n', '20'], cwd=BASE_DIR, capture_output=True, text=True)
git_diff_res = subprocess.run(['git', 'diff', 'v2.0.0...HEAD'], cwd=BASE_DIR, capture_output=True, text=True)
git_status_res = subprocess.run(['git', 'status'], cwd=BASE_DIR, capture_output=True, text=True)

with open(os.path.join(TARGET_DIR, 'git_diff_and_history.txt'), 'w', encoding='utf-8') as f:
    f.write("=== HERMES RESEARCH LAB GIT LOG HISTORY ===\n")
    f.write(git_log_res.stdout + "\n\n")
    f.write("=== GIT STATUS ===\n")
    f.write(git_status_res.stdout + "\n\n")
    f.write("=== GIT DIFF (v2.0.0 to v2.1.0-complete) ===\n")
    f.write(git_diff_res.stdout + "\n")

print("Wrote execution logs and git history.")
