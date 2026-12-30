"""Use generated neutral records only. No access to the participant directory."""
import http.client
import io
import json
import sys
import tempfile
import threading
import unittest
from contextlib import contextmanager, redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

import qa
from package_data import COUNT, LIMIT, REVIEW, case_path, private, read_json, save
from server import ADDRESS, HOST, ORIGIN, Handler, LocalServer, Register, launch

CLIENT = "0" * 32
SECOND = "1" * 32


@contextmanager
def sandbox():
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        protocol = root / "neutral.md"
        protocol.write_text("Latihan teknis")
        for folder in ("cases", "private-pairs"):
            (root / folder).mkdir(mode=0o700)
            for i in range(1, COUNT + 1):
                save(root / folder / f"{i:02}.json", {
                    "symptom": f"Latihan {i}",
                    "dokploy": "Contoh teknis",
                    "logs": "Contoh lokal",
                    "http": [{"path": "/", "response": "Contoh HTTP"}],
                })
        save(root / "key.json", {"test": True})
        yield root, protocol


def demo_package(root, protocol):
    with redirect_stdout(io.StringIO()):
        qa.freeze(root, protocol, "AI-00", qa.fingerprint(qa.inspect(root, protocol)), REVIEW)


class ReviewTest(unittest.TestCase):
    def test_private_review_and_one_time_publication(self):
        with sandbox() as (root, protocol), redirect_stdout(io.StringIO()) as output:
            qa.main(["--check"], root, protocol)
            reviewed = output.getvalue().split()[-1]
            self.assertRegex(reviewed, r"^[a-f0-9]{64}$")
            command = ["--freeze", "--reviewer", "AI-01", "--fingerprint", reviewed, "--attest", REVIEW]
            qa.main(command, root, protocol)
            qa.main(["--check"], root, protocol)
            path = root / "approval.json"
            receipt = read_json(path)
            self.assertEqual(receipt["scope"], "M0/M0b")
            self.assertEqual(receipt["type"], "independent-ai-exploration-v1")
            self.assertEqual(receipt["fingerprint"], reviewed)
            with self.assertRaises(ValueError):
                qa.main(command, root, protocol)
            self.assertEqual(read_json(path), receipt)
            self.assertFalse((root / "register.json").exists())

    def test_explicit_review_required(self):
        with sandbox() as (root, protocol), redirect_stderr(io.StringIO()):
            for command in ([], ["--freeze"], ["--check", "--freeze"], ["--freeze", "--reviewer", "AI-01"],
                            ["--status", "--attest", REVIEW], ["--freeze", "--scope", "T29"]):
                with self.subTest(command=command), self.assertRaises(SystemExit):
                    qa.main(command, root, protocol)
            reviewed = qa.fingerprint(qa.inspect(root, protocol))
            for reviewer, statement in (("QA-01", REVIEW), ("OP-01", REVIEW), ("AI-01", "T29"),
                                        ("AI-01", ""), ("AI-01", "SAHKAN"), ("AI-01 manusia", REVIEW)):
                with self.subTest(reviewer=reviewer, statement=statement), self.assertRaises(ValueError):
                    qa.freeze(root, protocol, reviewer, reviewed, statement)
            self.assertFalse((root / "approval.json").exists())

    def test_stale_review_and_existing_register(self):
        with sandbox() as (root, protocol):
            reviewed = qa.fingerprint(qa.inspect(root, protocol))
            save(root / "key.json", {"test": False})
            with self.assertRaises(ValueError):
                qa.freeze(root, protocol, "AI-01", reviewed, REVIEW)
            reviewed = qa.fingerprint(qa.inspect(root, protocol))
            save(root / "register.json", {"attempts": []})
            with self.assertRaises(ValueError):
                qa.freeze(root, protocol, "AI-01", reviewed, REVIEW)
            self.assertFalse((root / "approval.json").exists())


class LocalTest(unittest.TestCase):
    def setUp(self):
        source = sandbox()
        self.root, self.protocol = source.__enter__()
        self.addCleanup(source.__exit__, None, None, None)
        demo_package(self.root, self.protocol)
        self.register = Register(self.root, self.protocol)

    def command(self, op, client=CLIENT, **values):
        return self.register.command(dict(op=op, client=client,
                                          sequence=self.register.data["sequence"], **values))

    def test_explicit_start_resume_and_replay(self):
        self.assertEqual(self.command("open")["phase"], "ready")
        self.assertFalse(self.register.path.exists())
        self.command("start")
        private(self.register.path)
        with self.assertRaises(ValueError):
            self.command("start")
        with self.assertRaises(ValueError):
            self.register.command({"op": "logs", "client": CLIENT, "sequence": 0})
        self.assertEqual(self.command("open", SECOND)["phase"], "occupied")
        self.assertNotIn("symptom", self.command("open", SECOND))
        self.assertEqual(self.command("resume", SECOND)["phase"], "active")
        with self.assertRaises(ValueError):
            self.command("logs")
        deadline = self.register.active["deadline_ms"]
        self.register = Register(self.root, self.protocol)
        self.assertEqual(self.register.active["deadline_ms"], deadline)
        self.assertEqual(len(self.register.active["interruptions"]), 2)

    def test_lock_and_tamper(self):
        receipt = self.root / "approval.json"
        original = read_json(receipt)
        save(receipt, dict(original, qa="OP-01"))
        self.assertEqual(self.command("open")["phase"], "locked")
        with self.assertRaises(ValueError):
            self.command("start")
        save(receipt, original)
        self.command("start")
        self.protocol.write_text("Perubahan")
        self.assertEqual(self.command("open")["phase"], "locked")
        self.protocol.write_text("Latihan teknis")
        save(self.root / "key.json", {"test": False})
        self.assertEqual(self.command("open")["phase"], "locked")

    def test_no_approval_and_no_register(self):
        with sandbox() as (root, protocol), redirect_stdout(io.StringIO()):
            qa.check(root, protocol)
            qa.status(root, protocol)
            self.assertFalse((root / "approval.json").exists())
            self.assertEqual(Register(root, protocol).command({"op": "open", "client": CLIENT}),
                             {"phase": "locked"})

    def test_receipt_restrictions(self):
        receipt = self.root / "approval.json"
        original = read_json(receipt)
        for change in ({"qa": "QA-01"}, {"attestation": "SAHKAN"}, {"scope": "T29"},
                       {"type": "human"}, {"approved_at": "sample"}, {"fingerprint": "0" * 64},
                       {"verified_by_human": True}, {"participant": "AI-01"}):
            with self.subTest(change=change):
                save(receipt, dict(original, **change))
                self.assertEqual(self.command("open")["phase"], "locked")
                with self.assertRaises(ValueError):
                    self.command("start")
        self.assertFalse(self.register.path.exists())

    def test_register_must_reference_frozen_receipt(self):
        self.command("start")
        register = read_json(self.register.path)
        del register["receipt"]
        save(self.register.path, register)
        with self.assertRaises(ValueError):
            Register(self.root, self.protocol)
        with self.assertRaises(KeyError):
            qa.status(self.root, self.protocol)

    def test_mode(self):
        case_path(self.root, 1).chmod(0o644)
        self.assertEqual(self.command("open")["phase"], "locked")

    def test_single_service(self):
        def check(register):
            private(self.root / "session.lock")
            with self.assertRaises(BlockingIOError):
                launch(self.root, self.protocol)
        with patch("server.serve", check):
            launch(self.root, self.protocol)

    def test_no_key_or_future_case_read(self):
        read_bytes, read_text = Path.read_bytes, Path.read_text

        def visible(path):
            if path.is_relative_to(self.root):
                self.assertIn(path.name, ("approval.json", "01.json", "neutral.md"))
                self.assertNotIn("private-pairs", path.parts)

        def checked_bytes(path):
            visible(path)
            return read_bytes(path)

        def checked_text(path, *args, **kwargs):
            visible(path)
            return read_text(path, *args, **kwargs)

        with patch.object(Path, "read_bytes", checked_bytes), patch.object(Path, "read_text", checked_text):
            self.command("start")
            self.command("dokploy")
            self.command("logs")
            self.command("http", path="/")

    def test_durations_and_four_attempts(self):
        for number in range(1, COUNT + 1):
            self.assertEqual(self.command("start")["completed"], number)
            self.command("assisted")
            self.command("ssh")
            self.command("interrupt")
            with self.assertRaises(ValueError):
                self.command("submit", diagnosis="A", action="B")
            self.command("identify", revision="X")
            with self.assertRaises(ValueError):
                self.command("identify", revision="Y")
            self.command("submit", diagnosis="A", action="B")
            row = read_json(self.register.path)["attempts"][-1]
            self.assertTrue(row["assisted"] and row["ssh"])
            self.assertLessEqual(row["identified_ms"], row["elapsed_ms"])
        self.assertEqual(self.command("open")["phase"], "done")
        with self.assertRaises(ValueError):
            self.command("start")

    def test_clock_change_and_restart(self):
        register = self.register
        self.command("start")
        start = register.active["start_ms"]
        mono = register.mono()
        register.wall = lambda: start - 15000
        register.mono = lambda: mono + 10000
        register.expire()
        self.assertLessEqual(self.command("open")["remaining_ms"], 290000)
        self.assertTrue(register.active["clock_changed"])
        self.register = Register(self.root, self.protocol)
        row = read_json(self.register.path)["attempts"][0]
        self.assertTrue(row["timeout"])
        self.assertEqual(row["elapsed_ms"], LIMIT * 1000)

    def test_expire_without_request(self):
        self.command("start")
        self.register.wall = lambda: self.register.active["deadline_ms"]
        self.register.expire()
        self.assertTrue(read_json(self.register.path)["attempts"][0]["timeout"])

    def test_restart_after_partial_rollback(self):
        self.command("start")
        row = self.register.active
        start, mono = row["start_ms"], row["start_mono_ms"]
        self.register.wall = lambda: start + 5000
        self.register.mono = lambda: mono + 5000
        self.command("logs")
        with patch("time.time_ns", return_value=(start + 60000) * 1_000_000), \
             patch("time.monotonic_ns", return_value=(mono + 120000) * 1_000_000):
            self.register = Register(self.root, self.protocol)
            self.assertEqual(self.command("open")["remaining_ms"], 180000)
            self.assertTrue(self.register.active["clock_changed"])

    def test_write_failure(self):
        self.command("start")
        for target, durable in [("os.replace", False), ("os.fsync", True)]:
            failures = [None, OSError()] if durable else [OSError()]
            with patch(target, side_effect=failures), self.assertRaises(OSError):
                self.command("logs")
            with self.assertRaises(ValueError):
                self.command("open")
            self.register = Register(self.root, self.protocol)
            self.assertEqual(len(self.register.active["actions"]), int(durable))
            self.assertTrue(self.register.active["interruptions"])

    def test_http(self):
        with LocalServer((ADDRESS[0], 0), Handler) as server:
            server.register = self.register
            thread = threading.Thread(target=server.serve_forever, args=(.02,), daemon=True)
            thread.start()
            try:
                def send(method, path, **headers):
                    connection = http.client.HTTPConnection(*server.server_address, timeout=2)
                    headers.setdefault("Host", HOST)
                    headers.setdefault("Content-Type", "application/json")
                    connection.request(method, path, json.dumps({"op": "open", "client": CLIENT}), headers)
                    response = connection.getresponse()
                    self.assertEqual(response.getheader("Cache-Control"), "no-store")
                    response.read()
                    connection.close()
                    return response.status
                self.assertEqual(send("GET", "/"), 200)
                self.assertEqual(send("GET", "/", **{"Sec-Fetch-Site": "cross-site",
                                                      "Sec-Fetch-Mode": "navigate",
                                                      "Sec-Fetch-Dest": "document"}), 200)
                self.assertEqual(send("GET", "/key.json"), 403)
                self.assertEqual(send("POST", "/command", Origin=ORIGIN), 200)
                self.assertEqual(send("POST", "/command"), 403)
                self.assertEqual(send("POST", "/command", Origin="null"), 403)
                self.assertEqual(send("POST", "/command", Host="other", Origin=ORIGIN), 403)
                self.assertFalse(self.register.path.exists())
            finally:
                server.shutdown()
                thread.join()


if __name__ == "__main__":
    if sys.argv[1:] == ["--demo"]:
        try:
            with sandbox() as (temp, sample):
                demo_package(temp, sample)
                print("Latihan teknis sementara. Tutup dengan Ctrl+C.", flush=True)
                launch(temp, sample)
        except KeyboardInterrupt:
            pass
    else:
        unittest.main()
