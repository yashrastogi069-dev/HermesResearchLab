#!/usr/bin/env python3
"""
Utility script to install the updated Gate 4 and Gate 6 validator scripts for RLAB-SYS-002.
"""

import os

DIR = os.path.dirname(os.path.abspath(__file__))

REF_INTEGRITY_CODE = '''#!/usr/bin/env python3
"""
Automated Referential Integrity & Schema Validator for Hermes Research Lab (RLAB-SYS-002 / Architecture 2.1).

Enforces bidirectional consistency and structural validity across:
  1. In-text markdown tokens ([SRC-XXX], [CLM-XXX])
  2. Canonical RLAB Source Registry (sources.json)
  3. Claim-to-Evidence Matrix (claim_evidence_matrix.csv)

IMPORTANT DISCLAIMER:
Successful validation verifies syntactic, schema, and referential linkage consistency only.
It does NOT prove factual truth, semantic entailment, or source authenticity.
"""

import argparse
import csv
import json
import os
import re
import sys
from typing import Dict, List, Set, Tuple, Any

DATE_REGEX = re.compile(r'^[0-9]{4}-[0-9]{2}-[0-9]{2}$')
DOI_REGEX = re.compile(r'^10\.\d{4,9}/[-._;()/:A-Za-z0-9]+$')
VALID_EPISTEMIC_TYPES = {
    'FACT', 'INTERPRETATION', 'ESTIMATE', 'HYPOTHESIS', 'RECOMMENDATION',
    'INTP', 'ESTM', 'HYPO', 'RECM'
}


def parse_markdown_tokens(report_path: str) -> Tuple[Set[str], Set[str], List[str]]:
    errors = []
    if not os.path.exists(report_path):
        return set(), set(), [f"Report deliverable not found: {report_path}"]
    try:
        with open(report_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        return set(), set(), [f"Failed to read report {report_path}: {e}"]

    src_tokens = set(re.findall(r'\[(SRC-\d{3,})\]', content))
    clm_tokens = set(re.findall(r'\[(CLM-\d{3,})\]', content))
    return src_tokens, clm_tokens, errors


def parse_sources_registry(sources_path: str) -> Tuple[Dict[str, Dict[str, Any]], List[str]]:
    errors = []
    sources_map = {}
    if not os.path.exists(sources_path):
        return {}, [f"sources.json not found: {sources_path}"]
    try:
        with open(sources_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except Exception as e:
        return {}, [f"Failed to parse sources.json: {e}"]

    sources = data.get('sources', data) if isinstance(data, dict) else data
    if not isinstance(sources, list):
        return {}, ["sources.json must contain a list or {'sources': [...]}"]

    required_fields = ['title', 'url']

    for idx, s in enumerate(sources):
        if not isinstance(s, dict):
            errors.append(f"Source at index {idx} is not a valid JSON object")
            continue
        s_id = s.get('source_id') or s.get('id')
        if not s_id:
            errors.append(f"Source at index {idx} missing 'source_id' or 'id'")
            continue
        if s_id in sources_map:
            errors.append(f"Duplicate source ID detected in registry: {s_id}")
            continue
        sources_map[s_id] = s

        for field in required_fields:
            val = s.get(field)
            if not val or not str(val).strip():
                errors.append(f"Source {s_id} missing required field '{field}'")

        accessed = s.get('accessed_date')
        if accessed is not None:
            if not isinstance(accessed, str) or not DATE_REGEX.match(accessed):
                errors.append(f"Source {s_id} has invalid accessed_date format '{accessed}' (expected YYYY-MM-DD)")

        pub_date = s.get('publication_date')
        if pub_date is not None and isinstance(pub_date, str) and pub_date.strip():
            if not re.match(r'^[0-9]{4}(-[0-9]{2}(-[0-9]{2})?)?$', pub_date):
                errors.append(f"Source {s_id} has invalid publication_date '{pub_date}'")

        doi = s.get('doi')
        if doi and isinstance(doi, str) and doi.strip():
            clean_doi = doi.replace('https://doi.org/', '').replace('http://dx.doi.org/', '').strip()
            if not DOI_REGEX.match(clean_doi):
                errors.append(f"Source {s_id} has malformed DOI: '{doi}'")

    return sources_map, errors


def parse_claim_matrix(matrix_path: str, valid_source_ids: Set[str]) -> Tuple[Dict[str, Dict[str, Any]], List[str]]:
    errors = []
    claims_map = {}
    if not matrix_path or not os.path.exists(matrix_path):
        return {}, []

    try:
        with open(matrix_path, 'r', encoding='utf-8', newline='') as f:
            reader = csv.DictReader(f)
            for row_idx, row in enumerate(reader, start=2):
                c_id = row.get('claim_id') or row.get('id')
                if not c_id:
                    errors.append(f"Matrix row {row_idx}: missing claim_id")
                    continue
                c_id = c_id.strip()
                if c_id in claims_map:
                    errors.append(f"Duplicate claim ID in matrix: {c_id} at row {row_idx}")
                    continue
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
        errors.append(f"Failed to read matrix {matrix_path}: {e}")

    return claims_map, errors


def main():
    parser = argparse.ArgumentParser(description="Hermes Research Lab Referential Integrity & Schema Validator (Gate 6)")
    parser.add_argument('--report', required=True, help="Path to report markdown")
    parser.add_argument('--sources', required=True, help="Path to sources.json")
    parser.add_argument('--matrix', required=False, help="Path to claim_evidence_matrix.csv")
    args = parser.parse_args()

    print("=== Hermes Research Lab Referential Integrity & Schema Audit (Gate 6) ===")
    text_sources, text_claims, report_errors = parse_markdown_tokens(args.report)
    sources_map, reg_errors = parse_sources_registry(args.sources)
    reg_sources = set(sources_map.keys())

    total_defects = list(report_errors) + list(reg_errors)

    dangling_sources = text_sources - reg_sources
    if dangling_sources:
        total_defects.append(f"Dangling in-text citations not found in sources.json: {sorted(list(dangling_sources))}")

    unused_sources = reg_sources - text_sources
    if unused_sources:
        print(f"[NOTICE] Registered sources not explicitly cited in text: {len(unused_sources)} (e.g. {sorted(list(unused_sources))[:5]})")

    if args.matrix and os.path.exists(args.matrix):
        claims_map, matrix_errors = parse_claim_matrix(args.matrix, reg_sources)
        total_defects.extend(matrix_errors)
        matrix_claims = set(claims_map.keys())
        dangling_claims = text_claims - matrix_claims
        if dangling_claims:
            total_defects.append(f"In-text claims missing from claim_evidence_matrix.csv: {sorted(list(dangling_claims))}")

    if total_defects:
        print(f"\n[FAIL] Gate 6 Referential Integrity Audit Failed with {len(total_defects)} defect(s):", file=sys.stderr)
        for d in total_defects:
            print(f"  - {d}", file=sys.stderr)
        sys.exit(1)
    else:
        print(f"\n[PASS] Gate 6 Referential Integrity & Schema Verified!")
        print(f"  - In-Text Citations Checked: {len(text_sources)}")
        print(f"  - Canonical Sources Registered: {len(reg_sources)}")
        print(f"  - Schema & Foreign Key Consistency: 100% Validated")
        print(f"  - Disclaimer: Syntactic and linkage validation only; semantic claim entailment must be independently reviewed.")
        sys.exit(0)


if __name__ == '__main__':
    main()
'''

URL_LIVENESS_CODE = '''#!/usr/bin/env python3
"""
Automated Canonical URL Liveness & Reachability Validator for Hermes Research Lab (RLAB-SYS-002 / Gate 4).

Verifies network reachability, records redirect chains, status codes, and latency in structured JSON.

IMPORTANT DISCLAIMER:
URL accessibility (HTTP 200) confirms network reachability only.
It does NOT verify source authenticity, content integrity, or semantic claim support.
"""

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from typing import Any, Dict, List


def check_url(url: str, timeout: int = 8) -> Dict[str, Any]:
    if not url or not isinstance(url, str):
        return {'status': 'MISSING_URL', 'code': None, 'latency_s': 0.0, 'final_url': None, 'error': 'Empty or non-string URL'}
    if not url.startswith(('http://', 'https://')):
        return {'status': 'INVALID_SCHEME', 'code': None, 'latency_s': 0.0, 'final_url': None, 'error': 'URL must begin with http:// or https://'}

    req = urllib.request.Request(
        url,
        headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) HermesResearchLab/2.1'}
    )
    start = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            elapsed = round(time.time() - start, 3)
            code = resp.getcode()
            final_url = resp.geturl()
            redirected = (final_url != url)
            return {
                'status': 'OK',
                'code': code,
                'latency_s': elapsed,
                'final_url': final_url,
                'redirected': redirected,
                'error': None
            }
    except urllib.error.HTTPError as e:
        elapsed = round(time.time() - start, 3)
        return {
            'status': 'HTTP_ERROR',
            'code': e.code,
            'latency_s': elapsed,
            'final_url': getattr(e, 'url', url),
            'redirected': False,
            'error': f"HTTP {e.code}: {e.reason}"
        }
    except urllib.error.URLError as e:
        elapsed = round(time.time() - start, 3)
        is_timeout = 'timed out' in str(e.reason).lower()
        status_code = 'TIMEOUT' if is_timeout else 'URL_ERROR'
        return {
            'status': status_code,
            'code': None,
            'latency_s': elapsed,
            'final_url': url,
            'redirected': False,
            'error': str(e.reason)
        }
    except Exception as e:
        elapsed = round(time.time() - start, 3)
        return {
            'status': 'EXCEPTION',
            'code': None,
            'latency_s': elapsed,
            'final_url': url,
            'redirected': False,
            'error': str(e)
        }


def main():
    parser = argparse.ArgumentParser(description="Hermes URL Liveness & Diagnostic Reachability Validator (Gate 4)")
    parser.add_argument('--sources', required=True, help="Path to sources.json")
    parser.add_argument('--timeout', type=int, default=8, help="Request timeout in seconds")
    parser.add_argument('--output-report', help="Optional path to write structured JSON audit report")
    args = parser.parse_args()

    if not os.path.exists(args.sources):
        print(f"[ERROR] File not found: {args.sources}", file=sys.stderr)
        sys.exit(1)

    try:
        with open(args.sources, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except Exception as e:
        print(f"[ERROR] Failed to load JSON from {args.sources}: {e}", file=sys.stderr)
        sys.exit(1)

    sources = data.get('sources', data) if isinstance(data, dict) else data
    if not isinstance(sources, list):
        print(f"[ERROR] Expected list of sources in {args.sources}", file=sys.stderr)
        sys.exit(1)

    print(f"=== Validating URL Reachability & Diagnostic Status for {len(sources)} Source(s) ===")
    results = []
    failures = []
    
    for s in sources:
        s_id = s.get('source_id') or s.get('id', 'UNKNOWN')
        url = s.get('url')
        diag = check_url(url, timeout=args.timeout)
        diag['source_id'] = s_id
        diag['original_url'] = url
        results.append(diag)

        if diag['status'] == 'OK':
            red_str = f" (redirect -> {diag['final_url']})" if diag.get('redirected') else ""
            print(f"  [OK] {s_id}: HTTP {diag['code']} ({diag['latency_s']}s){red_str}")
        elif diag['status'] == 'HTTP_ERROR' and diag['code'] in (401, 403):
            print(f"  [WARN] {s_id}: HTTP {diag['code']} (Access Controlled / Bot Shield / Paywall) -> Manual check required")
        elif diag['status'] == 'HTTP_ERROR' and diag['code'] == 429:
            print(f"  [WARN] {s_id}: HTTP 429 (Rate Limited) -> Backoff required")
        else:
            print(f"  [FAIL] {s_id}: {diag['status']} ({diag.get('error')})")
            failures.append(f"{s_id}: {url} -> {diag['status']} ({diag.get('error')})")

    if args.output_report:
        try:
            with open(args.output_report, 'w', encoding='utf-8') as f:
                json.dump({'total': len(sources), 'failures': len(failures), 'results': results}, f, indent=2)
            print(f"[INFO] Structured URL audit report written to {args.output_report}")
        except Exception as e:
            print(f"[WARN] Failed to write report {args.output_report}: {e}", file=sys.stderr)

    print("\nNotice: Network availability (HTTP 200) does NOT prove claim support or source authenticity.")
    if failures:
        print(f"\n[FAIL] Gate 4 Audit: {len(failures)} source(s) unreachable or malformed.", file=sys.stderr)
        sys.exit(1)
    else:
        print(f"\n[PASS] All {len(sources)} canonical URL(s) reachability verified or classified.")
        sys.exit(0)


if __name__ == '__main__':
    main()
'''

with open(os.path.join(DIR, 'verify_referential_integrity.py'), 'w', encoding='utf-8') as f:
    f.write(REF_INTEGRITY_CODE.strip() + '\n')
print('Updated verify_referential_integrity.py successfully.')

with open(os.path.join(DIR, 'verify_url_liveness.py'), 'w', encoding='utf-8') as f:
    f.write(URL_LIVENESS_CODE.strip() + '\n')
print('Updated verify_url_liveness.py successfully.')
