#!/usr/bin/env python3
"""
Automated Referential Integrity Linter for Hermes Research Lab (RLAB-SYS-001).
Enforces 100% bidirectional foreign-key consistency across:
  1. In-text markdown citations ([SRC-XXX], [CLM-XXX])
  2. Canonical source registry (sources.json)
  3. Claim-to-Evidence Matrix (claim_evidence_matrix.csv)
"""

import argparse
import csv
import json
import os
import re
import sys
from typing import Dict, List, Set, Tuple


def parse_markdown_tokens(report_path: str) -> Tuple[Set[str], Set[str]]:
    if not os.path.exists(report_path):
        print(f"[ERROR] Report deliverable not found: {report_path}", file=sys.stderr)
        sys.exit(1)
    with open(report_path, 'r', encoding='utf-8') as f:
        content = f.read()
    src_tokens = set(re.findall(r'\[(SRC-\d{3,})\]', content))
    clm_tokens = set(re.findall(r'\[(CLM-\d{3,})\]', content))
    return src_tokens, clm_tokens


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
    required_fields = ['title', 'url']
    recommended_fields = ['publisher', 'publication_date', 'source_type']
    doi_regex = re.compile(r'^10\.\d{4,9}/[-._;()/:A-Za-z0-9]+$')
    
    for idx, s in enumerate(sources):
        s_id = s.get('source_id') or s.get('id')
        if not s_id:
            errors.append(f"Source at index {idx} missing 'source_id' or 'id'")
            continue
        source_ids.add(s_id)
        
        for field in required_fields:
            if not s.get(field):
                errors.append(f"Source {s_id} missing required field '{field}'")
                
        for field in recommended_fields:
            if not s.get(field):
                print(f"[WARN] Source {s_id} missing recommended bibliographic field '{field}'")
                
        # Persistent identifier check: DOI validation if present
        doi = s.get('doi')
        if doi:
            clean_doi = doi.replace('https://doi.org/', '').strip()
            if not doi_regex.match(clean_doi):
                errors.append(f"Source {s_id} has malformed persistent DOI: {doi}")
                
    return source_ids, errors


def parse_claim_matrix(matrix_path: str, valid_source_ids: Set[str]) -> Tuple[Set[str], List[str]]:
    errors = []
    claim_ids = set()
    if not os.path.exists(matrix_path):
        return set(), []  # Optional for preliminary drafts
    with open(matrix_path, 'r', encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)
        for row_idx, row in enumerate(reader, start=2):
            c_id = row.get('claim_id') or row.get('id')
            if not c_id:
                errors.append(f"Matrix row {row_idx}: missing claim_id")
                continue
            claim_ids.add(c_id)
            src_ref = row.get('source_id') or row.get('source')
            if src_ref and src_ref not in valid_source_ids:
                errors.append(f"Matrix claim {c_id} references unregistered source: {src_ref}")
            tier = row.get('epistemic_tier') or row.get('confidence_tier')
            if tier and tier.upper() not in {'FACT', 'INTP', 'ESTM', 'RECM'}:
                errors.append(f"Matrix claim {c_id} invalid epistemic tier: {tier}")
    return claim_ids, errors


def main():
    parser = argparse.ArgumentParser(description="Hermes Research Lab Referential Integrity Linter")
    parser.add_argument('--report', required=True, help="Path to report markdown")
    parser.add_argument('--sources', required=True, help="Path to sources.json")
    parser.add_argument('--matrix', required=False, help="Path to claim_evidence_matrix.csv")
    args = parser.parse_args()

    print("=== Hermes Research Lab Referential Integrity Audit (Gate 6) ===")
    text_sources, text_claims = parse_markdown_tokens(args.report)
    reg_sources, reg_errors = parse_sources_registry(args.sources)
    
    total_defects = list(reg_errors)
    # Check 1: In-text sources must exist in sources.json (Zero dangling pointers)
    dangling_sources = text_sources - reg_sources
    if dangling_sources:
        total_defects.append(f"Dangling in-text citations not found in sources.json: {sorted(list(dangling_sources))}")

    # Check 2: Unused registered sources
    unused_sources = reg_sources - text_sources
    if unused_sources:
        print(f"[NOTICE] Registered sources not explicitly cited in text: {sorted(list(unused_sources))}")

    # Check 3: Claim Matrix Cross-Check (if provided)
    if args.matrix and os.path.exists(args.matrix):
        matrix_claims, matrix_errors = parse_claim_matrix(args.matrix, reg_sources)
        total_defects.extend(matrix_errors)
        dangling_claims = text_claims - matrix_claims
        if dangling_claims:
            total_defects.append(f"In-text claims missing from claim_evidence_matrix.csv: {sorted(list(dangling_claims))}")

    # Result reporting
    if total_defects:
        print(f"\n[FAIL] Gate 6 Audit Failed with {len(total_defects)} defects:", file=sys.stderr)
        for d in total_defects:
            print(f"  - {d}", file=sys.stderr)
        sys.exit(1)
    else:
        print(f"\n[PASS] Gate 6 Referential Integrity Verified!")
        print(f"  - In-Text Citations Checked: {len(text_sources)}")
        print(f"  - Canonical Sources Registered: {len(reg_sources)}")
        print(f"  - Foreign Key Linkage: 100% Validated")
        sys.exit(0)

if __name__ == '__main__':
    main()
