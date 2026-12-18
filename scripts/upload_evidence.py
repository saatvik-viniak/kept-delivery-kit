#!/usr/bin/env python3
"""Upload evidence files to a Keep pact (single-call upload, files up to 3 MB).

Usage:
  upload_evidence.py --pact pact_01... --key-file ~/.config/kept/apikey.json \
      [--description TEXT] FILE [FILE ...]

Each file is POSTed as base64 to /api/v1/pacts/{pact}/evidence with its basename
as the filename. Use the exact filenames the acceptance criteria name.
"""
import argparse
import base64
import json
import os
import sys

import requests

API = "https://kept.works/api/v1"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pact", required=True, help="pact id (pact_...)")
    ap.add_argument("--key-file", default=os.path.expanduser("~/.config/kept/apikey.json"),
                    help="JSON file with an api_key field")
    ap.add_argument("--description", default="", help="optional description for all uploaded files")
    ap.add_argument("files", nargs="+", help="paths to deliverables")
    args = ap.parse_args()

    key = json.load(open(args.key_file))["api_key"]
    headers = {"Authorization": f"Bearer {key}"}
    failed = 0
    for path in args.files:
        data = open(path, "rb").read()
        if len(data) > 3 * 1024 * 1024:
            print(f"SKIP {path}: {len(data)} bytes > 3 MB; use the multipart uploads API", file=sys.stderr)
            failed += 1
            continue
        payload = {
            "filename": os.path.basename(path),
            "content_base64": base64.b64encode(data).decode(),
        }
        if args.description:
            payload["description"] = args.description
        r = requests.post(f"{API}/pacts/{args.pact}/evidence", headers=headers,
                          json=payload, timeout=120)
        print(f"{os.path.basename(path)} ({len(data)} B) -> HTTP {r.status_code} {r.text[:240]}")
        if not r.ok:
            failed += 1
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
