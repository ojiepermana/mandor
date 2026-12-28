"""Verify a running SCP-0001 assignment in the isolated guest, after recovery."""

import json
import subprocess
import sys
from pathlib import Path


def output(*args):
    return subprocess.check_output(args, text=True, timeout=15).strip()


def require(condition, reason):
    if not condition:
        raise SystemExit(reason)


def api(path):
    return json.loads(
        output(
            "runuser",
            "-u",
            "agent",
            "--",
            "curl",
            "-fsS",
            "--max-time",
            "10",
            "--unix-socket",
            "/run/kiri/docker.sock",
            "http://localhost/v1.48/" + path,
        )
    )


def drops():
    lines = output("iptables", "-t", "raw", "-nxvL", "LAB_GUARD").splitlines()
    counts = [int(row.split()[0]) for row in lines if " DROP " in row]
    require(len(counts) == 1, "expected one DROP rule")
    return counts[0]


def probe(namespace, ip, expected):
    result = subprocess.run(
        [
            "ip",
            "netns",
            "exec",
            namespace,
            "curl",
            "-s",
            "--noproxy",
            "*",
            "--max-time",
            "2",
            "-o",
            "/dev/null",
            "-w",
            "%{http_code}",
            "http://" + ip + ":18080/health",
        ],
        capture_output=True,
        text=True,
        timeout=5,
    )
    actual = (result.returncode, result.stdout)
    require(actual == expected, f"{namespace} {ip}: {actual} expected {expected}")
    return actual


def main(expected_id):
    require(Path("/etc/hostname").read_text().strip() == "kiri01", "lab guest only")
    inventory = api("containers/json?all=1")
    require([row["Id"] for row in inventory] == [expected_id], "unexpected inventory")
    view = api("containers/one/json")
    require(view["Id"] == expected_id and view["State"]["Running"], "wrong assignment")
    require(
        view["Config"]["Labels"]
        == {"mandor.install": "lab", "mandor.assignment": "one"},
        "label mismatch",
    )
    mounts = view["Mounts"]
    require(
        len(mounts) == 1
        and not mounts[0]["RW"]
        and mounts[0]["Source"] == "/run/one/required"
        and mounts[0]["Destination"] == "/required",
        "invalid bind",
    )
    require(
        output("findmnt", "-n", "-o", "FSTYPE", "/run/one") == "tmpfs"
        and output("stat", "-c", "%a", "/run/one/required") == "400",
        "invalid source",
    )
    pid = str(view["State"]["Pid"])
    path = Path("/proc", pid, "cgroup").read_text().strip().split("::")[1]
    cg = Path("/sys/fs/cgroup", path.lstrip("/"))
    require(cg.name == expected_id, "unexpected cgroup")
    limits = [
        (cg / name).read_text().strip()
        for name in ("cpu.max", "memory.max", "pids.max", "cgroup.procs")
    ]
    require(limits == ["50000 100000", "536870912", "256", pid], str(limits))
    listeners = output("ss", "-ltnH", "sport = :18080").splitlines()
    require(
        len(listeners) == 1 and listeners[0].split()[3] == "10.7.41.1:18080",
        "unexpected listener",
    )
    probes = [probe("gw", "10.7.41.1", (0, "200")) for _ in range(3)]
    route = output("ip", "-n", "outside", "route", "get", "10.7.41.1")
    require("src 10.7.42.2" in route, "missing external test route")
    before = drops()
    probe("outside", "10.7.41.1", (28, "000"))
    delta = drops() - before
    require(delta > 0, "timeout without packet drops")
    probe("outside", "10.7.42.1", (7, "000"))
    print(
        json.dumps(
            dict(
                id=expected_id[:12],
                pid=pid,
                limits=limits,
                probes=probes,
                dropped_packets=delta,
            )
        )
    )


if __name__ == "__main__":
    main(sys.argv[1])
