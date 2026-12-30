"""Private inputs and durable writes for the local comparator."""
import datetime
import hashlib
import json
import os
import re
import stat
import tempfile
from pathlib import Path

ROOT = Path.home() / ".local/share/mandor-scp0059"
HERE = Path(__file__).resolve().parent
PROTOCOL = HERE.parents[3] / "docs/engineering/scp-0059-b02.md"
COUNT = 4
LIMIT = 300
REVIEW = "REVIEW_INDEPENDEN_TEKNIS_KESETARAAN_RUBRIK_M0_M0B"
RECEIPT_TYPE = "independent-ai-exploration-v1"
SCOPE = "M0/M0b"


def require(condition):
    if not condition:
        raise ValueError("Paket atau status sesi tidak valid.")


def private(path, directory=False):
    info = path.lstat()
    require(info.st_uid == os.getuid())
    if directory:
        require(stat.S_ISDIR(info.st_mode) and stat.S_IMODE(info.st_mode) == 0o700)
    else:
        require(stat.S_ISREG(info.st_mode) and stat.S_IMODE(info.st_mode) == 0o600)
        require(info.st_nlink == 1)
    return info


def read_json(path):
    private(path)
    return json.loads(path.read_text(encoding="utf-8"))


def save(path, data):
    private(path.parent, directory=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, mode="w", delete=False) as output:
        json.dump(data, output, allow_nan=False)
        output.flush()
        os.fsync(output.fileno())
    os.replace(output.name, path)
    directory = os.open(path.parent, os.O_RDONLY)
    try:
        os.fsync(directory)
    finally:
        os.close(directory)


def case_data(path):
    case = read_json(path)
    require(isinstance(case, dict) and set(case) == {"symptom", "dokploy", "logs", "http"})
    for field in ("symptom", "dokploy", "logs"):
        require(isinstance(case[field], str) and case[field].strip())
    require(isinstance(case["http"], list) and case["http"])
    paths = set()
    for item in case["http"]:
        require(isinstance(item, dict) and set(item) == {"path", "response"})
        path = item["path"]
        require(isinstance(path, str) and path.startswith("/") and not path.startswith("//"))
        require(path not in paths and not any(c.isspace() for c in path))
        paths.add(path)
        require(isinstance(item["response"], str) and item["response"].strip())
    return case


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def tool_hash():
    files = ("package_data.py", "qa.py", "server.py", "index.html", "app.js", "style.css")
    return {name: digest(HERE / name) for name in files}


def identity(path):
    info = private(path)
    return [info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns]


def case_path(root, number):
    return root / "cases" / f"{number:02}.json"


def fingerprint(package):
    canonical = json.dumps(package, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def validate_review(reviewer, statement):
    require(isinstance(reviewer, str) and re.fullmatch(r"AI-[0-9]{2}", reviewer))
    require(statement == REVIEW)


def verify(root, protocol=PROTOCOL):
    """The HTTP process checks file identities without loading QA material."""
    private(root, directory=True)
    receipt = read_json(root / "approval.json")
    require(isinstance(receipt, dict) and set(receipt) == {
        "type", "scope", "participant", "seconds", "protocol", "tool", "identity", "hashes",
        "qa", "attestation", "approved_at", "fingerprint",
    })
    validate_review(receipt["qa"], receipt["attestation"])
    timestamp = datetime.datetime.fromisoformat(receipt["approved_at"])
    require(timestamp.tzinfo == datetime.timezone.utc and timestamp.isoformat() == receipt["approved_at"])
    package = {key: receipt[key] for key in ("type", "scope", "participant", "seconds",
                                             "protocol", "tool", "identity", "hashes")}
    require(package["type"] == RECEIPT_TYPE and package["scope"] == SCOPE)
    require(package["protocol"] == digest(protocol) and package["tool"] == tool_hash())
    require(package["participant"] == "OP-01" and package["seconds"] == LIMIT)
    require(package["identity"] == inventory(root))
    require(isinstance(package["hashes"], dict) and package["identity"].keys() == package["hashes"].keys())
    require(all(re.fullmatch(r"[0-9a-f]{64}", value) for value in package["hashes"].values()))
    require(receipt["fingerprint"] == fingerprint(package))
    return digest(root / "approval.json")


def inventory(root):
    files = [root / "key.json"]
    for folder in ("cases", "private-pairs"):
        group = root / folder
        private(group, directory=True)
        files.extend(group / f"{i:02}.json" for i in range(1, COUNT + 1))
    return {str(path.relative_to(root)): identity(path) for path in files}
