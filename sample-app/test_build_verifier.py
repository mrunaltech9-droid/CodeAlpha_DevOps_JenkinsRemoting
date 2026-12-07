"""Unit tests for the Jenkins remoting sample workload."""

import unittest
from sample_app_helper import load_verifier


class BuildVerifierTests(unittest.TestCase):
    def setUp(self):
        self.mod = load_verifier()

    def test_collect_agent_report_contains_required_fields(self):
        report = self.mod.collect_agent_report("agent-linux-build", "build")
        self.assertEqual(report["nodeName"], "agent-linux-build")
        self.assertEqual(report["role"], "build")
        self.assertEqual(report["status"], "verified")
        self.assertTrue(report["hostname"])

    def test_validate_manifest_rejects_missing_fields(self):
        self.assertFalse(self.mod.validate_manifest({"nodeName": "", "role": "build"}))
        self.assertTrue(
            self.mod.validate_manifest(
                {
                    "nodeName": "agent-linux-test",
                    "role": "test",
                    "hostname": "host-1",
                    "platform": "Linux",
                    "status": "verified",
                }
            )
        )

    def test_cli_main_returns_zero_on_valid_check(self):
        exit_code = self.mod.main(["--node", "agent-linux-test", "--role", "test", "--check"])
        self.assertEqual(exit_code, 0)


if __name__ == "__main__":
    unittest.main()
