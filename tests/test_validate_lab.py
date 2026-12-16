"""Regression tests for SOC lab validation helpers."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate_lab import credential_findings


class CredentialScannerTests(unittest.TestCase):
    def test_detects_password_assignment_without_returning_secret(self):
        findings = credential_findings('password = "SuperSecretValue123!"')
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0][1], "password")
        self.assertNotIn("SuperSecretValue123!", repr(findings))

    def test_detects_api_token_assignment(self):
        findings = credential_findings("GITHUB_ACCESS_TOKEN=ghp_12345678901234567890")
        self.assertEqual(len(findings), 1)

    def test_ignores_security_documentation_words(self):
        text = "Never expose a password or token. Store API keys securely."
        self.assertEqual(credential_findings(text), [])

    def test_ignores_documented_placeholders(self):
        text = 'API_KEY="YOUR_API_KEY"\nPASSWORD="<redacted>"'
        self.assertEqual(credential_findings(text), [])

    def test_does_not_report_short_values(self):
        self.assertEqual(credential_findings("password=abc"), [])


if __name__ == "__main__":
    unittest.main()
