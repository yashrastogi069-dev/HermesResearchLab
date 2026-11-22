#!/usr/bin/env python3
"""Automated Referential Integrity & Schema Validator for Hermes Research Lab (RLAB-SYS-002)."""
import argparse, csv, json, os, re, sys
from typing import Dict, List, Set, Tuple, Any
DATE_REGEX = re.compile(r'^[0-9]{4}-[0-9]{2}-[0-9]{2}$')
DOI_REGEX = re.compile(r'^10\.\d{4,9}/[-._;()/:A-Za-z0-9]+$')
VALID_EPISTEMIC_TYPES = {'FACT', 'INTERPRETATION', 'ESTIMATE', 'HYPOTHESIS', 'RECOMMENDATION', 'INTP', 'ESTM', 'HYPO', 'RECM'}

def parse_markdown_tokens(report_path):
    if not os.path.exists(report_path): return set(), set(), [f'Report deliverable not found: {report_path}']
    try:
        with open(report_path, 'r', encoding='utf-8') as f: content = f.read()
    except Exception as e:
        return set(), set(), [f'Failed to read report {report_path}: {e}']
    src_tokens = set(re.findall(r'\[(SRC-\d{3,})\]', content))
    clm_tokens = set(re.findall(r'\[(CLM-\d{3,})\]', content))
    return src_tokens, clm_tokens, []

def parse_sources_registry(sources_path):
    errors = []
    sources_map = {}
    if not os.path.exists(sources_path): return {}, [f'sources.json not found: {sources_path}']
    try:
        with open(sources_path, 'r', encoding='utf-8') as f: data = json.load(f)
    except Exception as e:
        return {}, [f'Failed to parse sources.json: {e}']
    sources = data.get('sources', data) if isinstance(data, dict) else data
    if not isinstance(sources, list): return {}, ['sources.json must contain a list or {sources: [...]']
    for idx, s in enumerate(sources):
        if not isinstance(s, dict):
            errors.append(f'Source at index {idx} is not a valid JSON object'); continue
        s_id = s.get('source_id') or s.get('id')
        if not s_id:
            errors.append(f"Source at index {idx} missing 'source_id' or 'id'"); continue
        if s_id in sources_map:
            errors.append(f'Duplicate source ID detected in registry: {s_id}'); continue
        sources_map[s_id] = s
        for field in ['title', 'url']:
            val = s.get(field)
            if not val or not str(val).strip():
                errors.append(f"Source {s_id} missing required field '{field}'")
        accessed = s.get('accessed_date')
        if accessed is not None:
            if not isinstance(accessed, str) or not DATE_REGEX.match(accessed):
                errors.append(f"Source {s_id} has invalid accessed_date format '{accessed}' (expected YYYY-MM-DD)")
        doi = s.get('doi')
        if doi and isinstance(doi, str) and doi.strip():
            clean_doi = doi.replace('https://doi.org/', '').replace('http://dx.doi.org/', '').strip()
            if not DOI_REGEX.match(clean_doi):
                errors.append(f"Source {s_id} has malformed DOI: '{doi}'")
    return sources_map, errors

def parse_claim_matrix(matrix_path, valid_source_ids):
    errors = []
    claims_map = {}
    if not matrix_path or not os.path.exists(matrix_path): return {}, []
    try:
        with open(matrix_path, 'r', encoding='utf-8', newline='') as f:
            reader = csv.DictReader(f)
            for row_idx, row in enumerate(reader, start=2):
                c_id = row.get('claim_id') or row.get('id')
                if not c_id: errors.append(f'Matrix row {row_idx}: missing claim_id'); continue
                c_id = c_id.strip()
                if c_id in claims_map: errors.append(f'Duplicate claim ID in matrix: {c_id} at row {row_idx}'); continue
                claims_map[c_id] = row
                raw_sources = row.get('source_ids') or row.get('source_id') or row.get('source') or ''
                if raw_sources.strip():
                    linked_sources = [s.strip() for s in re.split(r'[;,]', raw_sources) if s.strip()]
                    for src_ref in linked_sources:
                        if src_ref not in valid_source_ids:
                            errors.append(f"Matrix claim {c_id} references unregistered source: '{src_ref}'")
                tier = row.get('epistemic_type') or row.get('epistemic_tier') or row.get('confidence_tier')
                if tier and tier.strip():
                    norm_tier = tier.strip().upper()
                    if norm_tier not in VALID_EPISTEMIC_TYPES:
                        errors.append(f"Matrix claim {c_id} invalid epistemic type: '{tier}'. Allowed: {sorted(list(VALID_EPISTEMIC_TYPES))}")
    except Exception as e:
        errors.append(f'Failed to read matrix {matrix_path}: {e}')
    return claims_map, errors

def main():
    parser = argparse.ArgumentParser(description='Hermes Referential Integrity Validator')
    parser.add_argument('--report', required=True)
    parser.add_argument('--sources', required=True)
    parser.add_argument('--matrix', required=False)
    args = parser.parse_args()
    text_sources, text_claims, report_errors = parse_markdown_tokens(args.report)
    sources_map, reg_errors = parse_sources_registry(args.sources)
    reg_sources = set(sources_map.keys())
    total_defects = list(report_errors) + list(reg_errors)
    dangling_sources = text_sources - reg_sources
    if dangling_sources: total_defects.append(f'Dangling in-text citations not found in sources.json: {sorted(list(dangling_sources))}')
    if args.matrix and os.path.exists(args.matrix):
        claims_map, matrix_errors = parse_claim_matrix(args.matrix, reg_sources)
        total_defects.extend(matrix_errors)
        matrix_claims = set(claims_map.keys())
        dangling_claims = text_claims - matrix_claims
        if dangling_claims: total_defects.append(f'In-text claims missing from claim_evidence_matrix.csv: {sorted(list(dangling_claims))}')
    if total_defects:
        print(f'[FAIL] Referential integrity audit failed with {len(total_defects)} defect(s):', file=sys.stderr)
        for d in total_defects: print(f'  - {d}', file=sys.stderr)
        sys.exit(1)
    else:
        print('[PASS] Gate 6 Referential Integrity & Schema Verified!')
        sys.exit(0)

if __name__ == '__main__':
    main()
