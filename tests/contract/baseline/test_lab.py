"""Offline checks. No calls to Docker or network services."""
import subprocess
import unittest
from unittest.mock import call, patch

import lab


class IsolationTests(unittest.TestCase):
    def test_remote_context_stops_before_engine_access(self):
        with patch.object(lab, "cli", return_value="tcp://remote.invalid:2376") as cli:
            with self.assertRaisesRegex(RuntimeError, "local Kiri"):
                lab.main([])
            cli.assert_called_once_with("context", "inspect", "kiri", "--format", "{{.Endpoints.docker.Host}}")

    def test_engine_commands_pin_socket(self):
        with patch.object(lab, "cli") as cli:
            lab.docker("info")
            cli.assert_called_once_with("--host", lab.ENDPOINT, "info")

    def test_cleanup_recovers_unrecorded_ids_and_continues_after_failure(self):
        label = "mandor.b01=mandor-b01-test"
        match = "label=" + label
        calls = [
            call("container", "ls", "-aq", "--no-trunc", "--filter", match),
            call("container", "rm", "-f", "a"),
            call("container", "rm", "-f", "b"),
            call("network", "ls", "-q", "--no-trunc", "--filter", match),
            call("network", "rm", "net"),
        ]
        results = ["a\nb", subprocess.CalledProcessError(1, "rm"), "", "net", ""]
        with patch.object(lab, "docker", side_effect=results) as docker:
            with self.assertRaisesRegex(RuntimeError, "cleanup mandor.b01"):
                lab.cleanup(label, {"dummy": "a"}, None)
            self.assertEqual(docker.call_args_list, calls)

    def test_interrupt_during_creation_still_reconciles_network(self):
        with patch.object(lab, "docker", side_effect=[KeyboardInterrupt(), "", "net", ""]) as docker:
            with self.assertRaises(KeyboardInterrupt):
                lab.run_window(True, {}, {})
            label = docker.call_args_list[0].args[4]
            self.assertTrue(label.startswith("mandor.b01=mandor-b01-"))
            self.assertEqual(docker.call_args_list[-2:], [
                call("network", "ls", "-q", "--no-trunc", "--filter", "label=" + label),
                call("network", "rm", "net"),
            ])


if __name__ == "__main__":
    unittest.main()
