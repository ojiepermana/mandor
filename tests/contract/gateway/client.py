"""Independent unprivileged HTTP client and two loopback backends."""
import hashlib
import http.client
import json
import os
from collections import Counter
import time
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack, closing
import socket
import ssl
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

IP = "127.0.0.1"
NAMES = ("a.test", "b.test")
VERSIONS = ("TLSv1.2", "TLSv1.3")


class Backend(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    disable_nagle_algorithm = True

    def do_GET(self):
        identity = f"{self.server.name}{self.path}".encode()
        self.send_response(200)
        self.send_header("Content-Length", str(len(identity)))
        self.end_headers()
        self.wfile.write(identity)

    def log_message(self, *args):
        pass


def context(version):
    ctx = ssl.create_default_context(cafile="ca.crt")
    selected = getattr(ssl.TLSVersion, version.replace(".", "_"))
    ctx.minimum_version = ctx.maximum_version = selected
    return ctx


class Connection:
    def __init__(self, name, version):
        self.name = name
        self.sock = socket.create_connection((IP, 8443 if version else 8080), timeout=4)
        self.peer = {}
        if version:
            self.sock = CONTEXTS[version].wrap_socket(self.sock, server_hostname=name)
            cert = self.sock.getpeercert()
            self.peer = dict(
                tls=self.sock.version(),
                san=cert["subjectAltName"][0][1],
                issuer=cert["issuer"][0][0][1],
                fingerprint=hashlib.sha256(self.sock.getpeercert(True)).hexdigest(),
            )
            assert self.peer["tls"] == version and self.peer["san"] == name
            assert self.peer["issuer"] == "lab"
        self.peer["source_port"] = self.sock.getsockname()[1]

    def request(self, hosts=None, path="/"):
        hosts = hosts if hosts is not None else [self.name]
        fields = "".join(f"Host: {h}\r\n" for h in hosts)
        self.sock.sendall(f"GET {path} HTTP/1.1\r\n{fields}\r\n".encode())
        response = http.client.HTTPResponse(self.sock)
        response.begin()
        body = response.read()
        return dict(self.peer, status=response.status,
                    backend=body.decode() if response.status == 200 else None)

    def close(self):
        self.sock.close()


def fresh(name, version, **kwargs):
    conn = Connection(name, version)
    try:
        return conn.request(**kwargs)
    finally:
        conn.close()


def inventory():
    return [fresh(name, version) for name in NAMES for version in (None, *VERSIONS)]


def negative():
    results = {}
    for version in VERSIONS:
        ctx = context(version)
        # No client-side hostname check here: the server itself must reject.
        ctx.check_hostname = False
        for name in ("unknown.test", None):
            with socket.create_connection((IP, 8443), timeout=3) as sock:
                try:
                    ctx.wrap_socket(sock, server_hostname=name)
                except ssl.SSLError as exc:
                    assert exc.reason in ("SSLV3_ALERT_HANDSHAKE_FAILURE", "TLSV1_ALERT_INTERNAL_ERROR",
                                          "TLSV1_UNRECOGNIZED_NAME"), exc
                    results[f"{version} {name}"] = exc.reason
                else:
                    raise AssertionError("gateway accepted unknown SNI")
    for case, version, params, expected in (
        ("duplicate", VERSIONS[0], dict(hosts=NAMES), 400),
        ("malformed", None, dict(hosts=["a.test,b.test"]), 400),
        ("missing", None, dict(hosts=[]), 400),
        ("mismatch", VERSIONS[1], dict(hosts=["b.test"]), 421),
        ("unknown", None, dict(hosts=["missing.test"]), 404),
        ("path", None, dict(path="/missing"), 404),
    ):
        result = fresh("a.test", version, **params)
        assert result["status"] == expected, (case, result)
        results[case] = expected
    return results


def sample(name, version, conn):
    start = time.monotonic_ns()
    result = conn.request() if conn else fresh(name, version)
    return start, time.monotonic_ns(), result


def load(seconds, fingerprints):
    counts = Counter()
    total = seconds * 100
    samples = []
    with ExitStack() as stack:
        held = [stack.enter_context(closing(Connection(name, VERSIONS[i])))
                for i, name in enumerate(NAMES)]
        # One worker per held socket keeps each HTTP/1.1 round trip serial.
        # sample() timestamps the actual start after any queueing delay.
        workers = [stack.enter_context(ThreadPoolExecutor(max_workers=1)) for _ in held]
        pool = stack.enter_context(ThreadPoolExecutor(max_workers=10))
        started = time.monotonic_ns()
        for i in range(total):
            # Keep scheduling work while the Manager stages and commits changes.
            target = started + i * 10_000_000
            time.sleep(max(0, target - time.monotonic_ns()) / 1e9)
            if i in (total // 5 + 2, 2 * total // 5 + 2, 3 * total // 5 + 2):
                print(json.dumps({"at": i}), flush=True)
            index = i % 2
            name = NAMES[index]
            slot = (i // 2) % 50
            conn = held[index] if slot == 0 else None
            version = None if slot % 10 == 0 else VERSIONS[slot % 2]
            kind = "held" if conn else version or "http"
            executor = workers[index] if conn else pool
            task = executor.submit(sample, name, version, conn)
            samples.append((task, target, name, kind))
    time.sleep(max(0, seconds - (time.monotonic_ns() - started) / 1e9))
    elapsed = (time.monotonic_ns() - started) / 1e9
    replies = [json.loads(sys.stdin.readline()) for _ in range(3)]
    assert all(reply["version"] == 2 for reply in replies)
    change = replies[0]
    crossing = max_lag = 0
    last_held = {}
    fresh_tls = Counter()
    for task, target, name, kind in samples:
        sent, received, result = task.result()
        max_lag = max(max_lag, sent - target)
        before = received < change["sent_ns"]
        after = sent >= change["ack_ns"]
        if kind == "held":
            assert sent >= last_held.get(name, 0), (name, "overlapping requests")
            last_held[name] = received
        elif kind in VERSIONS and (before or after):
            phase = "before" if before else "after"
            fresh_tls[f"{name} {phase} {kind}"] += 1
        if name == "b.test" or kind == "held" or before:
            revision = 1
        elif after:
            revision = 2
        else:
            # The request can straddle the commit. Still reject a mixed pair.
            crossing += 1
            revision = 1 if result["backend"] == "a.test/v1" else 2
        expected = fingerprints[f"{name[0]}{revision}"]
        assert result["status"] == 200 and result["backend"] == f"{name}/v{revision}", result
        if kind != "http":
            assert result["fingerprint"] == expected, result
        counts[f"{name} v{revision} {kind}"] += 1
    assert elapsed < seconds + 1 and sum(counts.values()) == total, elapsed
    assert counts["a.test v1 held"] == counts["b.test v1 held"] == seconds
    for name in NAMES:
        for phase in ("before", "after"):
            for version in VERSIONS:
                assert fresh_tls[f"{name} {phase} {version}"], (name, phase, version)
    return dict(requests=total, elapsed_s=round(elapsed, 4), max_lag_ms=round(max_lag / 1e6, 2),
                crossing=crossing, held_ports=[c.peer["source_port"] for c in held],
                counts=counts, fresh_tls=fresh_tls)


def main():
    assert os.geteuid() == 65534 and not os.access("vault", os.R_OK)
    for i, name in enumerate(NAMES):
        server = ThreadingHTTPServer((IP, 9101 + i), Backend)
        server.name = name
        threading.Thread(target=server.serve_forever, daemon=True).start()
    print(json.dumps({"ready": True}), flush=True)
    for line in sys.stdin:
        command = json.loads(line)
        if command == "inventory":
            result = inventory()
        elif command == "negative":
            result = negative()
        elif isinstance(command, dict) and "seconds" in command:
            result = load(command["seconds"], command["fingerprints"])
        else:
            raise ValueError("unknown command")
        print(json.dumps(result), flush=True)


if __name__ == "__main__":
    CONTEXTS = {version: context(version) for version in VERSIONS}
    main()
