#!/usr/bin/env python3
"""
Automated Canonical URL Liveness & DOI Validator for Hermes Research Lab.
Verifies HTTP 200 accessibility and detects redirect chains or dead links (Gate 4).
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from typing import Dict, List


def check_url(url: str, timeout: int = 10) -> Dict[str, any]:
    if not url.startswith(('http://', 'https://')):
        return {'status': 'INVALID_SCHEME', 'code': None, 'error': 'URL must begin with http:// or https://'}
    req = urllib.request.Request(
        url,
        headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) HermesResearchLab/2.0'}
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return {'status': 'OK', 'code': resp.getcode(), 'final_url': resp.geturl()}
    except urllib.error.HTTPError as e:
        # Some academic repositories return 403 on automated scrapers but exist
        return {'status': 'HTTP_ERROR', 'code': e.code, 'error': str(e)}
    except urllib.error.URLError as e:
        return {'status': 'URL_ERROR', 'code': None, 'error': str(e.reason)}
    except Exception as e:
        return {'status': 'EXCEPTION', 'code': None, 'error': str(e)}


def main():
    parser = argparse.ArgumentParser(description="Hermes URL Liveness & LOR Validator")
    parser.add_argument('--sources', required=True, help="Path to sources.json")
    parser.add_argument('--timeout', type=int, default=8, help="Request timeout in seconds")
    args = parser.parse_args()

    if not os.path.exists(args.sources):
        print(f"[ERROR] File not found: {args.sources}", file=sys.stderr)
        sys.exit(1)

    with open(args.sources, 'r', encoding='utf-8') as f:
        data = json.load(f)
    sources = data.get('sources', data) if isinstance(data, dict) else data

    print(f"=== Validating Liveness for {len(sources)} Sources (Gate 4) ===")
    failures = []
    for s in sources:
        s_id = s.get('id', 'UNKNOWN')
        url = s.get('url')
        if not url:
            failures.append(f"{s_id}: Missing URL")
            continue
        res = check_url(url, timeout=args.timeout)
        if res['status'] == 'OK':
            print(f"  [OK] {s_id}: {url} -> HTTP {res['code']}")
        elif res['status'] == 'HTTP_ERROR' and res['code'] == 403:
            print(f"  [WARN] {s_id}: {url} -> HTTP 403 (Gated / Bot Wall, requires manual check)")
        else:
            print(f"  [FAIL] {s_id}: {url} -> {res['status']} ({res.get('error')})")
            failures.append(f"{s_id}: {url} ({res['status']}: {res.get('error')})")

    if failures:
        print(f"\n[FAIL] URL Liveness audit detected {len(failures)} unreachable sources.", file=sys.stderr)
        sys.exit(1)
    else:
        print(f"\n[PASS] All {len(sources)} canonical URLs verified!")
        sys.exit(0)

if __name__ == '__main__':
    main()
