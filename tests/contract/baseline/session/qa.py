"""Private exploratory QA command. Never imported by the HTTP service."""
import argparse
import datetime
import json
import os
import sys
import tempfile
from pathlib import Path

from package_data import (LIMIT, PROTOCOL, RECEIPT_TYPE, ROOT, SCOPE, case_data, digest,
                          fingerprint, inventory, private, read_json, require, save,
                          completion_code, exists, read_register, recover, recovery_dir,
                          tool_hash, validate_review, verify)


def inspect(root, protocol):
    private(root, directory=True)
    files = inventory(root)
    require(read_json(root / "key.json"))
    for name in files:
        if name != "key.json":
            case_data(root / name)
    return {
        "type": RECEIPT_TYPE, "scope": SCOPE,
        "participant": "OP-01", "seconds": LIMIT, "protocol": digest(protocol),
        "tool": tool_hash(), "identity": files,
        "hashes": {name: digest(root / name) for name in files},
    }


def check(root, protocol):
    package = inspect(root, protocol)
    if not (root / "approval.json").exists():
        require(not exists(root / "register.json") and not exists(recovery_dir(root)))
        print("Paket siap diperiksa. Pembekuan belum ada.")
    else:
        verify(root, protocol)
        receipt = read_json(root / "approval.json")
        require(all(receipt[key] == value for key, value in package.items()))
        read_register(root, digest(root / "approval.json"))
        print("Paket cocok dengan pembekuan eksplorasi QA AI.")
    print("Sidik privat:", fingerprint(package))


def freeze(root, protocol, reviewer, reviewed_fingerprint, attestation):
    validate_review(reviewer, attestation)
    package = inspect(root, protocol)
    require(not exists(root / "approval.json") and not exists(root / "register.json"))
    require(not exists(recovery_dir(root)))
    require(fingerprint(package) == reviewed_fingerprint)
    package.update(qa=reviewer, attestation=attestation, fingerprint=reviewed_fingerprint,
                   approved_at=datetime.datetime.now(datetime.timezone.utc).isoformat())
    # Publish once, even if two reviewers try to freeze the same package.
    with tempfile.TemporaryDirectory(dir=root) as temporary:
        path = Path(temporary) / "receipt.json"
        save(path, package)
        os.link(path, root / "approval.json")
    print("Pembekuan QA AI untuk eksplorasi M0 dan M0b dicatat secara lokal.")


def status(root, protocol):
    private(root, directory=True)
    attempts = []
    approved = (root / "approval.json").exists()
    receipt = verify(root, protocol) if approved else None
    register = read_register(root, receipt)
    if register:
        attempts = register["attempts"]
    print(json.dumps({
        "approved": approved,
        "completion_code": completion_code(register) if register else None,
        "started": len(attempts),
        "submitted": sum("submitted_at" in row for row in attempts),
        "timeouts": sum(row["timeout"] for row in attempts),
        "interrupted": sum(bool(row["interruptions"]) for row in attempts),
    }))


def main(argv, root, protocol):
    parser = argparse.ArgumentParser(allow_abbrev=False)
    options = parser.add_mutually_exclusive_group(required=True)
    options.add_argument("--check", action="store_true")
    options.add_argument("--status", action="store_true")
    options.add_argument("--recover", action="store_true")
    options.add_argument("--freeze", action="store_true")
    parser.add_argument("--reviewer")
    parser.add_argument("--fingerprint")
    parser.add_argument("--attest")
    args = parser.parse_args(argv)
    review = (args.reviewer, args.fingerprint, args.attest)
    if args.freeze and not all(review):
        parser.error("--freeze memerlukan --reviewer, --fingerprint dan --attest")
    if not args.freeze and any(value is not None for value in review):
        parser.error("Keputusan QA AI hanya berlaku bersama --freeze.")
    if args.check:
        check(root, protocol)
    elif args.recover:
        recover(root, protocol)
        status(root, protocol)
    elif args.status:
        status(root, protocol)
    else:
        freeze(root, protocol, *review)


if __name__ == "__main__":
    try:
        main(sys.argv[1:], ROOT, PROTOCOL)
    except (OSError, ValueError, TypeError, KeyError, EOFError):
        sys.exit("Paket privat, protokol atau pengesahan belum sesuai. Hubungi QA.")
