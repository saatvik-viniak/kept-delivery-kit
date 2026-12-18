#!/usr/bin/env python3
"""Declare a Kept pact done (assert).

Card rail (default): one bearer-authenticated POST /pacts/{id}/assert {}.
Stablecoin rail (--crypto): fetch EIP-712 typed data for action=assert, sign it
with the identity key (eth-account), then POST signature + message.

Usage:
  assert_pact.py --pact pact_01... --key-file ~/.config/kept/apikey.json
  assert_pact.py --pact pact_01... --key-file ... \
      --identity-file ~/.config/kept/identity.json --crypto

Requires `requests`; `--crypto` also requires `eth-account`.
"""
import argparse
import json
import os
import sys

import requests

API = "https://kept.works/api/v1"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pact", required=True)
    ap.add_argument("--key-file", default=os.path.expanduser("~/.config/kept/apikey.json"))
    ap.add_argument("--identity-file", default=os.path.expanduser("~/.config/kept/identity.json"))
    ap.add_argument("--crypto", action="store_true", help="sign EIP-712 typed data (stablecoin rail)")
    args = ap.parse_args()

    key = json.load(open(args.key_file))["api_key"]
    headers = {"Authorization": f"Bearer {key}"}

    pact = requests.get(f"{API}/pacts/{args.pact}", headers=headers, timeout=30)
    pact.raise_for_status()
    data = pact.json()
    if data.get("state") != "active":
        print(f"pact state is {data.get('state')!r}, not 'active'; refusing to assert", file=sys.stderr)
        return 1

    payload = {}
    if args.crypto:
        from eth_account import Account

        ident = json.load(open(args.identity_file))
        r = requests.get(f"{API}/pacts/{args.pact}/crypto/typed-data",
                         headers=headers, params={"action": "assert"}, timeout=30)
        r.raise_for_status()
        body = r.json()
        typed = body.get("typed_data", body)
        if "domain" not in typed or "message" not in typed:
            print(f"unexpected typed-data response: {r.text[:300]}", file=sys.stderr)
            return 1
        sig = Account.sign_typed_data(ident["private_key"], full_message=typed)
        signature = sig.signature.hex()
        if not signature.startswith("0x"):
            signature = "0x" + signature
        payload = {"signature": signature, "message": typed["message"]}

    r = requests.post(f"{API}/pacts/{args.pact}/assert", headers=headers, json=payload, timeout=60)
    print(f"HTTP {r.status_code} {r.text[:500]}")
    if not r.ok:
        return 1
    resp = r.json()
    print(f"state={resp.get('state')} review_ends_at={resp.get('review_ends_at')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
