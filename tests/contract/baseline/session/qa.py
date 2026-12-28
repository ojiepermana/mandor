"""Local human QA command. Never imported by the HTTP service."""
import argparse
import datetime
import json
import os
import re
import sys
import tempfile
from pathlib import Path

from package_data import (LIMIT, PROTOCOL, ROOT, case_data, digest, inventory,
                          private, read_json, require, save, tool_hash, verify)


def inspect(root, protocol):
    private(root, directory=True)
    files = inventory(root)
    require(read_json(root / "key.json"))
    for name in files:
        if name != "key.json":
            case_data(root / name)
    return {
        "participant": "OP-01", "seconds": LIMIT, "protocol": digest(protocol),
        "tool": tool_hash(), "identity": files,
        "hashes": {name: digest(root / name) for name in files},
    }


def check(root, protocol):
    package = inspect(root, protocol)
    if not (root / "approval.json").exists():
        print("Paket siap diperiksa. Pengesahan belum ada.")
        return
    verify(root, protocol)
    receipt = read_json(root / "approval.json")
    require(all(receipt[key] == value for key, value in package.items()))
    print("Paket cocok dengan catatan pengesahan.")


def approve(root, protocol):
    require(sys.stdin.isatty())
    package = inspect(root, protocol)
    require(not (root / "approval.json").exists() and not (root / "register.json").exists())
    reviewer = input("ID samaran QA manusia (QA dan dua angka, misalnya QA-01): ")
    require(re.fullmatch(r"QA-[0-9]{2}", reviewer))
    print("Khusus QA manusia yang independen dari OP-01.")
    print("Pastikan peserta, rubrik, tenggat, pasangan, kunci dan alat telah Anda periksa.")
    require(input("Untuk mengesahkan paket ini ketik SAHKAN: ") == "SAHKAN")
    require(package == inspect(root, protocol))
    package.update(qa=reviewer, approved_at=datetime.datetime.now(datetime.timezone.utc).isoformat())
    # Publish once, even if two reviewers opened the prompt simultaneously.
    with tempfile.TemporaryDirectory(dir=root) as temporary:
        path = Path(temporary) / "receipt.json"
        save(path, package)
        os.link(path, root / "approval.json")
    print("Pengesahan dicatat secara lokal.")


def status(root):
    private(root, directory=True)
    attempts = []
    if (root / "register.json").exists():
        attempts = read_json(root / "register.json")["attempts"]
    print(json.dumps({
        "approved": (root / "approval.json").exists() and verify(root) is not None,
        "started": len(attempts),
        "submitted": sum("submitted_at" in row for row in attempts),
        "timeouts": sum(row["timeout"] for row in attempts),
        "interrupted": sum(bool(row["interruptions"]) for row in attempts),
    }))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--check", action="store_true")
    options.add_argument("--status", action="store_true")
    args = parser.parse_args()
    try:
        if args.check:
            check(ROOT, PROTOCOL)
        elif args.status:
            status(ROOT)
        else:
            approve(ROOT, PROTOCOL)
    except (OSError, ValueError, TypeError, KeyError, EOFError):
        sys.exit("Paket privat, protokol atau pengesahan belum sesuai. Hubungi QA.")
