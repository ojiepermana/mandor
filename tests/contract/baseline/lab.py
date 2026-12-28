"""B01. Two fresh isolated synthetic HTTP windows, using only local images."""
import argparse
import json
import os
import signal
import subprocess
import sys
import time
import uuid
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOCKET = Path.home() / ".kiri/run/docker.sock"
ENDPOINT = f"unix://{SOCKET}"
CLI_ENV = {key: value for key, value in os.environ.items() if not key.startswith("DOCKER_")}
PG = "postgres:19-alpine"
NODE = "node:26.10.0-bookworm-slim"
IMAGES = {"dummy": PG, "approval-api": PG, "generator": NODE}
SIZES = {"dummy": 256, "approval-api": 16, "generator": 16}
SEED = """
CREATE TABLE approvals AS SELECT i AS id, i % 2 = 0 AS approved
FROM generate_series(1, 16) i;
CREATE ROLE reader LOGIN;
GRANT SELECT ON approvals TO reader;
SELECT count(*), count(*) FILTER (WHERE approved) FROM approvals;
"""


def cli(*args, stdin=None, timeout=30):
    return subprocess.run(["docker", *args], input=stdin, env=CLI_ENV, text=True, check=True,
                          timeout=timeout, stdout=subprocess.PIPE).stdout.strip()


def docker(*args, **kwargs):
    return cli("--host", ENDPOINT, *args, **kwargs)


def require(value, reason):
    if not value:
        raise RuntimeError(reason)


def inspect(kind, name):
    return json.loads(docker(kind, "inspect", name))[0]


def audit(network, ids):
    net = inspect("network", network)
    require(net["Internal"] and net["Driver"] == "bridge" and not net["EnableIPv6"],
            "network isolation failed")
    active = set(net["Containers"])
    require({ids["approval-api"], ids["dummy"]} <= active <= set(ids.values()), "unexpected network member")
    for role, identifier in ids.items():
        data = inspect("container", identifier)
        host = data["HostConfig"]
        require((not data["State"]["Running"] or identifier in active) and
                set(data["NetworkSettings"]["Networks"]) == {network} and
                not host.get("PortBindings") and not host.get("PublishAllPorts") and
                not host.get("Binds") and all(m["Type"] == "tmpfs" for m in data["Mounts"]) and
                not host.get("Privileged") and
                host["ReadonlyRootfs"] and host["NanoCpus"] == 500000000 and
                host["Memory"] == 256 * 1024 ** 2 and host["PidsLimit"] == 64 and
                set(host["Tmpfs"]) == {"/tmp", "/var/lib/postgresql"} and
                not data["State"].get("Restarting") and data.get("RestartCount", 0) == 0,
                f"unexpected settings for {role}")
        if role != "generator":
            require(data["State"]["Running"], f"{role} stopped")


def cleanup(label, ids, network_id):
    # A create/run can fail after creation but before the CLI returns the ID.
    failures = []

    def attempt(*args):
        try:
            return docker(*args).splitlines()
        except (subprocess.SubprocessError, OSError) as error:
            failures.append(f"{args[0]} {args[1]}: {error}")
            return []

    containers = set(ids.values())
    containers.update(attempt("container", "ls", "-aq", "--no-trunc", "--filter", "label=" + label))
    for identifier in sorted(containers):
        attempt("container", "rm", "-f", identifier)
    networks = set(attempt("network", "ls", "-q", "--no-trunc", "--filter", "label=" + label))
    if network_id:
        networks.add(network_id)
    for identifier in sorted(networks):
        attempt("network", "rm", identifier)
    require(not failures, f"cleanup {label}: " + " | ".join(failures))


def run_window(smoke, images, scripts):
    network = "mandor-b01-" + uuid.uuid4().hex
    label = "mandor.b01=" + network
    ids = {}

    def start(role, *command):
        identifier = docker(
            "run", "--detach", "--pull=never", "--name", network + "-" + role,
            "--label", label, "--network", network, "--network-alias", role,
            "--user", "70:70" if role != "generator" else "1000:1000",
            "--read-only", "--cap-drop=ALL", "--security-opt=no-new-privileges",
            "--cpus=0.5", "--memory=256m", "--pids-limit=64",
            "--tmpfs", "/tmp:rw,noexec,nosuid,nodev,size=8m",
            "--tmpfs", f"/var/lib/postgresql:rw,noexec,nosuid,nodev,size={SIZES[role]}m",
            images[IMAGES[role]], *command)
        ids[role] = identifier
        return identifier

    network_id = None
    try:
        network_id = docker("network", "create", "--internal", "--label", label, network)
        db = start("dummy", "sh", "-ec", """
            initdb -D "$PGDATA" -A trust --locale=C >/dev/null
            echo 'host postgres reader samenet trust' >> "$PGDATA/pg_hba.conf"
            exec postgres -D "$PGDATA" -h '*' -k /tmp
        """)
        for _ in range(50):
            if docker("exec", db, "sh", "-c", "pg_isready -h /tmp -U postgres || :").endswith("accepting connections"):
                break
            time.sleep(0.2)
        else:
            raise RuntimeError("database did not start")
        seed = docker("exec", "-i", db, "psql", "-XAtq", "-v", "ON_ERROR_STOP=1",
                      "-h", "/tmp", "-U", "postgres", stdin=SEED)
        require(seed == "16|8", "incorrect seed")
        api = start("approval-api", "sh", "-ec", """
            until test -f /tmp/serve; do sleep 0.05; done
            exec nc -lk -p 8080 -e sh /tmp/serve
        """)
        docker("exec", "-i", api, "sh", "-ec", "cat >/tmp/input && mv /tmp/input /tmp/serve",
               stdin=scripts["serve.sh"])
        mode = "smoke" if smoke else "full"
        generator = start("generator", "sh", "-ec",
                          "until test -f /tmp/load.mjs; do sleep 0.05; done\n"
                          f"exec node /tmp/load.mjs {mode}")
        audit(network, ids)
        docker("exec", "-i", generator, "sh", "-ec", "cat >/tmp/input && mv /tmp/input /tmp/load.mjs",
               stdin=scripts["load.mjs"])
        require(docker("wait", generator, timeout=330) == "0", "generator failed")
        audit(network, ids)
        result = json.loads(docker("logs", generator))
        result["service"] = {}
        for counter in ("counts", "sent"):
            marks = Counter(docker("exec", api, "cat", "/tmp/" + counter).splitlines())
            expected = {"P": 2, "S": 19, "F": 1} if smoke else {"P": 30, "S": 950, "F": 50}
            require(marks == expected, f"unexpected service {counter}: {marks}")
            result["service"][counter] = dict(marks)
        for group, total, faults in (("synthetic", marks["S"] + marks["F"], marks["F"]),
                                     ("probes", marks["P"], 0)):
            client = result["client"][group]
            require(client["requests"] == client["responses"] == total and
                    client["http200"] == total - faults and client["http5xx"] == faults and
                    client["errors"] == client["late"] == 0, f"client mismatch for {group}")
        duration = 6000 if smoke else 300000
        require(duration <= result["elapsedMs"] < duration + 1000, "invalid window duration")
        result["isolationChecksPassed"] = ["before", "after"]
        result["realRequests"] = 0
        return result
    finally:
        cleanup(label, ids, network_id)


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--smoke", action="store_true")
    parser.add_argument("--save", type=Path)
    options = parser.parse_args(argv)
    if options.save and (options.smoke or options.save.exists()):
        parser.error("--save requires a new path and full measurements")
    context = cli("context", "inspect", "kiri", "--format", "{{.Endpoints.docker.Host}}")
    require(context == ENDPOINT and SOCKET.is_socket(), "requires local Kiri Unix socket")
    require(docker("info", "--format", "{{.OSType}}/{{.Architecture}}") == "linux/aarch64",
            "requires Linux arm64")
    scripts = {name: (HERE / name).read_text() for name in ("load.mjs", "serve.sh")}
    images = {}
    for tag in (PG, NODE):
        image = inspect("image", tag)
        require(image["Os"] == "linux" and image["Architecture"] == "arm64", "wrong image platform")
        images[tag] = image["Id"]
    result = {"profile": "B01-smoke" if options.smoke else "B01-v1",
              "images": images, "windows": []}
    for index in range(1 if options.smoke else 2):
        print(f"Window {index+1} starting", flush=True)
        window = run_window(options.smoke, images, scripts)
        result["windows"].append(window)
        print(json.dumps(window), flush=True)
    if options.save:
        with options.save.open("x") as output:
            print(json.dumps(result, indent=2), file=output)


if __name__ == "__main__":
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
    main()
