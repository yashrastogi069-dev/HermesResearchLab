#!/usr/bin/env python3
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
