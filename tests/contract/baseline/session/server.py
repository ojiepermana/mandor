"""Single participant, loopback only. No subprocesses, proxies or outbound requests."""
import fcntl
import json
import os
import re
import threading
import time
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from package_data import (COUNT, HERE, LIMIT, PROTOCOL, ROOT, case_data, case_path,
                          digest, private, read_json, require, save, verify)

ADDRESS = ("127.0.0.1", 59059)
HOST = "%s:%d" % ADDRESS
ORIGIN = "http://" + HOST
ASSETS = {"/": ("index.html", "text/html"), "/app.js": ("app.js", "text/javascript"),
          "/style.css": ("style.css", "text/css")}


def utc(ms):
    return datetime.fromtimestamp(ms / 1000, timezone.utc).isoformat(timespec="milliseconds")


def field(data, key):
    value = data.get(key)
    require(isinstance(value, str) and 0 < len(value.strip()) <= 2000)
    return value.strip()


class Register:
    def __init__(self, root, protocol=PROTOCOL):
        self.root = root
        self.protocol = protocol
        private(root, directory=True)
        self.path = root / "register.json"
        self.lock = threading.Lock()
        self.wall = lambda: time.time_ns() // 1_000_000
        self.mono = lambda: time.monotonic_ns() // 1_000_000
        self.anchor = self.wall() - self.mono()
        self.initial_anchor = self.anchor
        self.blocked = False
        self.cassette = None
        self.data = {"operator": "OP-01", "sequence": 0, "attempts": []}
        if self.path.exists():
            self.data = read_json(self.path)
            require(self.approved())
            if self.active:
                self.load_case(self.active["case"])
                row = self.active
                self.initial_anchor = row["start_ms"] - row["start_mono_ms"]
                self.anchor = max(self.anchor, self.initial_anchor)
                if self.wall() < row["last_ms"] or self.mono() < row["start_mono_ms"]:
                    self.anchor = self.active["deadline_ms"] - self.mono()
                self.interrupt("restart")

    def clock(self):
        wall, mono = self.wall(), self.mono()
        self.anchor = max(self.anchor, wall - mono)
        return self.anchor + mono

    def approved(self):
        try:
            receipt = verify(self.root, self.protocol)
            if self.path.exists() or "receipt" in self.data:
                return receipt == self.data.get("receipt")
            return True
        except (ValueError, KeyError, TypeError, OSError):
            return False

    @property
    def active(self):
        attempts = self.data["attempts"]
        if attempts and "ended_at" not in attempts[-1]:
            return attempts[-1]
        return None

    def load_case(self, number):
        path = case_path(self.root, number)
        hashes = read_json(self.root / "approval.json")["hashes"]
        require(hashes[f"cases/{number:02}.json"] == digest(path))
        self.cassette = case_data(path)

    def commit(self):
        self.blocked = True
        self.data["sequence"] += 1
        if self.active:
            self.active["last_ms"] = self.clock()
        save(self.path, self.data)
        self.blocked = False

    def interrupt(self, reason):
        self.active["interruptions"].append({"at": utc(self.clock()), "reason": reason})
        self.commit()
        self.expire()

    def expire(self):
        if self.blocked:
            return
        row = self.active
        if row and abs(self.wall() - self.initial_anchor - self.mono()) > 1000 and not row.get("clock_changed"):
            row["clock_changed"] = True
            row["interruptions"].append({"at": utc(self.clock()), "reason": "clock_changed"})
            self.commit()
        if row and self.clock() >= row["deadline_ms"]:
            row.update(timeout=True, ended_at=utc(row["deadline_ms"]), elapsed_ms=LIMIT * 1000)
            self.cassette = None
            self.commit()

    def view(self, client):
        attempts = self.data["attempts"]
        result = {"sequence": self.data["sequence"], "completed": len(attempts)}
        if not self.approved():
            return {"phase": "locked"}
        row = self.active
        if row is None:
            result["phase"] = "done" if len(attempts) == COUNT else "ready"
        elif row["client"] != client:
            result["phase"] = "occupied"
        else:
            result.update(phase="active", symptom=self.cassette["symptom"],
                          paths=[item["path"] for item in self.cassette["http"]],
                          remaining_ms=max(0, row["deadline_ms"] - self.clock()),
                          identified="identified_at" in row,
                          assisted=row["assisted"], ssh=row["ssh"])
        return result

    def command(self, data):
        require(not self.blocked)
        client = field(data, "client")
        require(re.fullmatch(r"[a-f0-9]{32}", client))
        op = field(data, "op")
        self.expire()
        if op == "open":
            return self.view(client)
        require(self.approved() and data.get("sequence") == self.data["sequence"])
        if op == "start":
            return self.start(client)
        row = self.active
        require(row is not None)
        if op == "resume" and client != row["client"]:
            row["client"] = client
            self.interrupt("client_changed")
            return self.view(client)
        require(row["client"] == client)
        now = self.clock()
        require(row["start_ms"] <= now < row["deadline_ms"])
        event = {"op": op, "at": utc(now), "elapsed_ms": now - row["start_ms"]}
        result = {}
        if op in ("dokploy", "logs"):
            result["output"] = self.cassette[op]
        elif op == "http":
            event["path"] = field(data, "path")
            responses = {item["path"]: item["response"] for item in self.cassette["http"]}
            require(event["path"] in responses)
            result["output"] = responses[event["path"]]
        elif op == "identify":
            require("identified_at" not in row)
            row.update(revision=field(data, "revision"), identified_at=utc(now),
                       identified_ms=event["elapsed_ms"])
        elif op in ("assisted", "ssh"):
            row[op] = True
        elif op == "interrupt":
            row["interruptions"].append({"at": utc(now), "reason": "hidden"})
        elif op == "submit":
            require("identified_at" in row)
            diagnosis = field(data, "diagnosis")
            action = field(data, "action")
            row.update(diagnosis=diagnosis, action=action, submitted_at=utc(now),
                       ended_at=utc(now), elapsed_ms=event["elapsed_ms"])
            self.cassette = None
        else:
            raise ValueError()
        row["actions"].append(event)
        self.commit()
        return dict(self.view(client), **result)

    def start(self, client):
        number = len(self.data["attempts"]) + 1
        require(self.active is None and number <= COUNT)
        self.load_case(number)
        self.data["receipt"] = verify(self.root, self.protocol)
        now = self.wall()
        mono = self.mono()
        self.anchor = now - mono
        self.initial_anchor = self.anchor
        self.data["attempts"].append({
            "case": number, "client": client, "started_at": utc(now),
            "start_ms": now, "start_mono_ms": mono, "deadline_ms": now + LIMIT * 1000,
            "timeout": False, "assisted": False, "ssh": False,
            "interruptions": [], "actions": [],
        })
        self.commit()
        return self.view(client)


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def setup(self):
        super().setup()
        self.connection.settimeout(4)

    def send(self, status, content=b"", mime="text/plain"):
        self.send_response(status)
        self.send_header("Content-Type", mime + "; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'none'; script-src 'self'; "
                         "style-src 'self'; connect-src 'self'; frame-ancestors 'none'; "
                         "base-uri 'none'; form-action 'none'")
        self.end_headers()
        self.wfile.write(content)

    def local(self):
        return (self.headers.get_all("Host") == [HOST]
                and self.headers.get("Sec-Fetch-Site", "none") in ("none", "same-origin")
                and self.headers.get_all("Origin", [ORIGIN]) == [ORIGIN])

    def do_GET(self):
        navigation = (self.path == "/" and self.headers.get_all("Host") == [HOST]
                      and self.headers.get("Sec-Fetch-Mode") == "navigate"
                      and self.headers.get("Sec-Fetch-Dest") == "document")
        if not (self.local() or navigation) or self.path not in ASSETS:
            return self.send(403)
        name, mime = ASSETS[self.path]
        self.send(200, (HERE / name).read_bytes(), mime)

    def do_POST(self):
        if (not self.local() or self.path != "/command"
                or self.headers.get_all("Origin") != [ORIGIN]
                or self.headers.get_all("Content-Type") != ["application/json"]
                or self.headers.get("Transfer-Encoding")):
            return self.send(403)
        try:
            lengths = self.headers.get_all("Content-Length")
            require(lengths and len(lengths) == 1 and 0 < int(lengths[0]) <= 32768)
            data = json.loads(self.rfile.read(int(lengths[0])))
            require(isinstance(data, dict))
            register = self.server.register
            with register.lock:
                result = register.command(data)
        except (ValueError, TypeError, KeyError, OSError):
            return self.send(409)
        self.send(200, json.dumps(result).encode(), "application/json")


class LocalServer(ThreadingHTTPServer):
    def service_actions(self):
        with self.register.lock:
            try:
                self.register.expire()
            except OSError:
                print("Penyimpanan gagal. Hentikan sesi dan hubungi QA.", flush=True)

    def handle_error(self, request, client_address):
        print("Permintaan terputus.", flush=True)


def serve(register):
    with LocalServer(ADDRESS, Handler) as server:
        server.register = register
        print(ORIGIN, flush=True)
        server.serve_forever(poll_interval=0.25)


def launch(root, protocol):
    private(root, directory=True)
    lock = os.open(root / "session.lock", os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW, 0o600)
    try:
        private(root / "session.lock")
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        serve(Register(root, protocol))
    finally:
        os.close(lock)


if __name__ == "__main__":
    try:
        launch(ROOT, PROTOCOL)
    except KeyboardInterrupt:
        pass
    except (OSError, ValueError, KeyError, TypeError):
        raise SystemExit("Periksa paket privat dan pastikan hanya satu layanan berjalan.")
