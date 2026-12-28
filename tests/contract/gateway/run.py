"""Provision disposable certificates, emulate a Manager and verify each boundary."""
import hashlib
import json
import os
from pathlib import Path
import platform
import select
import ssl
import subprocess as sp
import sys
import time
import tomllib
from datetime import datetime, timezone

GATEWAY = "/lab/gateway-lab"
VAULT = Path("vault")
ACTIVE = Path("active")


def emit(step, **fields):
    print(json.dumps(dict(utc=datetime.now(timezone.utc).isoformat(), step=step,
                          **fields), separators=(",", ":")), flush=True)


def encode(value):
    return json.dumps(value, separators=(",", ":")).encode()


def openssl(*args):
    sp.run(["openssl", *args], check=True, stdout=sp.DEVNULL, stderr=sp.DEVNULL)


def provision():
    # Keep keys outside the volume that holds the persistent route and marker.
    assert any(row.split()[1:3] == ["/tmp", "tmpfs"]
               for row in Path("/proc/mounts").read_text().splitlines())
    private = Path("/tmp/vault")
    private.mkdir(mode=0o700)
    VAULT.symlink_to(private, target_is_directory=True)
    for ca in ("lab", "other"):
        openssl("req", "-x509", "-newkey", "ec", "-pkeyopt", "ec_paramgen_curve:P-256",
                "-nodes", "-subj", f"/CN={ca}", "-days", "2",
                "-keyout", f"vault/{ca}.key", "-out", f"vault/{ca}.crt")
    Path("ca.crt").write_bytes(Path("vault/lab.crt").read_bytes())
    Path("ca.crt").chmod(0o644)
    fingerprints = {}
    for identifier in ("a1", "a2", "b1", "badkey", "expired", "wrongname", "untrusted"):
        ca = "other" if identifier == "untrusted" else "lab"
        name = "b.test" if identifier in ("b1", "wrongname") else "a.test"
        days = "-1" if identifier == "expired" else "1"
        cert = f"vault/{identifier}.crt"
        key = f"vault/{identifier}.key"
        Path("vault/extensions").write_text(
            f"subjectAltName=DNS:{name}\nbasicConstraints=CA:FALSE\nextendedKeyUsage=serverAuth\n")
        openssl("req", "-newkey", "ec", "-pkeyopt", "ec_paramgen_curve:P-256",
                "-nodes", "-subj", f"/CN={name}", "-keyout", key, "-out", "vault/request")
        openssl("x509", "-req", "-in", "vault/request", "-CA", f"vault/{ca}.crt",
                "-CAkey", f"vault/{ca}.key", "-days", days,
                "-extfile", "vault/extensions", "-out", cert)
        if identifier == "badkey":
            Path(key).write_bytes(Path("vault/b1.key").read_bytes())
        der = ssl.PEM_cert_to_DER_cert(Path(cert).read_text())
        fingerprints[identifier] = hashlib.sha256(der).hexdigest()
    for ca in ("lab", "other"):
        Path(f"vault/{ca}.key").unlink()
    for path in [*VAULT.iterdir(), VAULT, Path("ca.crt")]:
        fd = os.open(path, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)
    return fingerprints


def snapshot(version, a=None):
    def endpoint(port, revision, identifier):
        return dict(port=port, revision=revision, certificate=identifier,
                    fingerprint=FINGERPRINTS[identifier])
    return dict(group="lab", epoch=1, base=version - 1, version=version,
                a=endpoint(9101, version, a or f"a{version}"),
                b=endpoint(9102, 1, "b1"))


def marker(routes):
    return dict(group="lab", epoch=1, version=routes["version"],
                checksum=hashlib.sha256(encode(routes)).hexdigest(),
                a=routes["a"]["certificate"], b=routes["b"]["certificate"])


def send(proc, value):
    proc.stdin.write(encode(value) + b"\n")
    proc.stdin.flush()


def read(proc, timeout=10):
    if not select.select([proc.stdout], [], [], timeout)[0]:
        raise TimeoutError("waiting for lab process")
    line = proc.stdout.readline()
    if not line:
        raise RuntimeError(f"lab process exited {proc.wait()}")
    return json.loads(line)


def ask(proc, value):
    send(proc, value)
    return read(proc)


def gateway(point=""):
    proc = sp.Popen([GATEWAY], env=dict(os.environ, CRASH_AT=point),
                    stdin=sp.PIPE, stdout=sp.PIPE, bufsize=0)
    for _ in range(200):
        if proc.poll() is not None:
            raise RuntimeError("startup failed")
        if any("0100007F:20FB " in row and row.split()[3] == "0A"
               for row in Path("/proc/net/tcp").read_text().splitlines()):
            return proc
        time.sleep(.01)
    proc.kill()
    proc.wait()
    raise TimeoutError("gateway startup")


def inventory(proc, routes):
    expected = marker(routes)
    assert ask(proc, {"type": "inspect"}) == {"active": expected}
    assert json.loads(ACTIVE.read_bytes()) == expected
    samples = ask(client, "inventory")
    assert len(samples) == 6
    for i, sample in enumerate(samples):
        host = "ab"[i // 3]
        site = routes[host]
        assert sample["status"] == 200 and sample["backend"] == f"{host}.test/v{site['revision']}", sample
        if i % 3:
            assert sample["fingerprint"] == site["fingerprint"]
    return samples


def initialize():
    Path("initial.json").write_bytes(encode(snapshot(1)))
    sp.run([GATEWAY, "init"], check=True)


def messages(routes, reverse=False):
    pair = marker(routes)
    route = dict(type="route", routes=routes, checksum=pair["checksum"])
    cert = dict(type="cert", version=pair["version"], a=pair["a"], b=pair["b"])
    return (cert, route) if reverse else (route, cert)


def deliver(proc, routes, reverse=False):
    first, second = messages(routes, reverse)
    assert ask(proc, first) == {"staged": True}
    return ask(proc, second)


def rotate(proc, seconds):
    send(client, dict(seconds=seconds, fingerprints=FINGERPRINTS))
    for i, (identifier, rejection) in enumerate((("a2", None), ("badkey", "key"),
                                                 ("expired", "expired")), start=1):
        assert read(client, timeout=seconds + 5) == {"at": i * seconds * 20 + 2}
        sent = time.monotonic_ns()
        result = deliver(proc, snapshot(2 if i == 1 else 3, identifier))
        if rejection:
            assert result == {"rejected": rejection}, result
        else:
            assert result == {"applied": marker(snapshot(2)), "replay": False}, result
        send(client, {"version": 2, "sent_ns": sent, "ack_ns": time.monotonic_ns()})
        emit("B02 activation", case=identifier, result=result, request=i * seconds * 20 + 2)
    load = read(client, timeout=seconds + 5)
    assert load["requests"] == seconds * 100
    emit("B02", **load, inventory=inventory(proc, snapshot(2)))


def negatives(proc):
    cases = ask(client, "negative")
    for identifier, rejection in (("badkey", "key"), ("expired", "expired"),
                                   ("wrongname", "san"), ("untrusted", "chain")):
        result = deliver(proc, snapshot(3, identifier))
        assert result == {"rejected": rejection}, result
        cases[identifier] = rejection
        inventory(proc, snapshot(2))
    routes = snapshot(3, "a2")
    for rejection in ("checksum", "pair"):
        route, cert = messages(routes)
        if rejection == "checksum":
            route["checksum"] = "0" * 64
        else:
            cert["a"] = "a1"
        assert ask(proc, route) == {"staged": True}
        assert ask(proc, cert) == {"rejected": rejection}
        cases[rejection] = rejection
    assert deliver(proc, snapshot(1)) == {"rejected": "stale"}
    emit("B03", cases=cases, stale="rejected", inventory=inventory(proc, snapshot(2)))


def crash(reverse, point):
    # Each fault starts from a clean provisioned v1 in its own trial.
    ACTIVE.unlink()
    initialize()
    proc = gateway(point)
    first, second = messages(snapshot(2), reverse)
    assert ask(proc, first) == {"staged": True}
    inventory(proc, snapshot(1))
    send(proc, second)
    ack = None
    if point == "after_ack":
        ack = read(proc)
        assert ack == {"applied": marker(snapshot(2)), "replay": False}
    assert read(proc) == {"boundary": point}
    proc.kill()
    assert proc.wait(timeout=3) == -9
    recovered = snapshot(1 if point == "before_marker" else 2)
    assert json.loads(ACTIVE.read_bytes()) == marker(recovered)
    proc = gateway()
    try:
        samples = inventory(proc, recovered)
        replay = deliver(proc, recovered, reverse)
        assert replay == {"applied": marker(recovered), "replay": True}, replay
        inventory(proc, recovered)
        emit("B04", order="cert,route" if reverse else "route,cert", point=point,
             signal=9, before=1, ack_before=ack is not None,
             recovered=replay["applied"], replay=True,
             clients=[dict(backend=r["backend"], fingerprint=r.get("fingerprint"))
                      for r in samples if r.get("tls") == "TLSv1.3"])
    finally:
        proc.kill()
        proc.wait()


def recovery():
    for reverse in (False, True):
        for point in ("before_marker", "after_marker", "before_swap", "after_swap",
                      "before_ack", "after_ack"):
            crash(reverse, point)
    # The marker must not silently select another candidate on a failed restart.
    damaged = Path(json.loads(ACTIVE.read_bytes())["checksum"] + ".json")
    damaged.write_bytes(encode(snapshot(1)))
    for action in ("wrong_snapshot", "absent_marker"):
        if action == "absent_marker":
            ACTIVE.unlink()
        result = sp.run([GATEWAY], timeout=3, stderr=sp.PIPE)
        assert result.returncode == 1, result.returncode
    emit("B05", restarts=12, failed_closed=["wrong_snapshot", "absent_marker"])


if __name__ == "__main__":
    mode = sys.argv[1]
    if not __debug__ or mode not in ("b01", "smoke", "full"):
        raise ValueError("need Python assertions and an explicit lab mode")
    assert Path.cwd() == Path("/state")
    assert [p.name for p in Path("/sys/class/net").iterdir() if p.is_dir()] == ["lo"]
    os.umask(0o077)
    FINGERPRINTS = provision()
    initialize()
    manifest = tomllib.loads(Path("/lab/Cargo.toml").read_text())
    packages = tomllib.loads(Path("/lab/Cargo.lock").read_text())["package"]
    pingora = next(p for p in packages if p["name"] == "pingora")
    assert "libssl.so.3" in sp.check_output(["ldd", GATEWAY], text=True)
    emit("profile", mode=mode, arch=platform.machine(), kernel=platform.release(),
         rust=sp.check_output(["rustc", "--version"], text=True).strip(),
         pingora=pingora["version"], features=manifest["dependencies"]["pingora"]["features"],
         openssl=ssl.OPENSSL_VERSION, python=platform.python_version(),
         runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         client_sha256=hashlib.sha256(Path("/lab/client.py").read_bytes()).hexdigest(),
         candidate_id=hashlib.sha256(Path(GATEWAY).read_bytes()).hexdigest())
    client = sp.Popen(["python3", "-u", "/lab/client.py"], stdin=sp.PIPE,
                      stdout=sp.PIPE, user=65534, group=65534, extra_groups=[], bufsize=0)
    try:
        assert read(client) == {"ready": True}
        proc = gateway()
        try:
            emit("B01", inventory=inventory(proc, snapshot(1)))
            if mode != "b01":
                rotate(proc, 300 if mode == "full" else 5)
                negatives(proc)
        finally:
            proc.kill()
            proc.wait()
        if mode != "b01":
            recovery()
    finally:
        client.stdin.close()
        client.wait(timeout=5)
