from __future__ import annotations

import csv
import unittest
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path("extracted/soc-lab-splunk")
DATA = ROOT / "sample-data" / "auth_events.csv"
QUERIES = ROOT / "splunk-queries"


class LabArtifactTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with DATA.open(newline="", encoding="utf-8") as handle:
            cls.rows = list(csv.DictReader(handle))

    def test_auth_events_have_expected_schema_and_values(self):
        required = {
            "timestamp", "host", "source_ip", "user",
            "event_type", "action", "process", "command",
        }
        self.assertTrue(required.issubset(self.rows[0].keys()))
        for row in self.rows:
            self.assertTrue(row["host"])
            self.assertTrue(row["source_ip"])
            self.assertTrue(row["user"])
            parsed = datetime.fromisoformat(row["timestamp"].replace("Z", "+00:00"))
            self.assertIsNotNone(parsed.tzinfo)

    def test_alex_has_failures_followed_by_success(self):
        events = [
            row for row in self.rows
            if row["source_ip"] == "10.10.10.21" and row["user"] == "alex"
        ]
        actions = [row["action"] for row in events]
        self.assertEqual(actions.count("failure"), 4)
        self.assertEqual(actions.count("success"), 1)
        self.assertEqual(actions[-1], "success")

    def test_linux_root_failed_login_scenario_exists(self):
        failures = [
            row for row in self.rows
            if row["host"] == "LINUX-LAB01"
            and row["user"] == "root"
            and row["action"] == "failure"
        ]
        self.assertEqual(len(failures), 3)

    def test_powershell_review_data_exists(self):
        events = [
            row for row in self.rows
            if row["event_type"] == "process"
            and row["process"] == "powershell.exe"
        ]
        self.assertGreaterEqual(len(events), 2)
        self.assertTrue(all(row["command"].strip() for row in events))

    def test_documented_spl_queries_exist_and_use_dataset_fields(self):
        expected = {
            "failed-login-detection.spl": ("event_type", "action", "source_ip", "user"),
            "brute-force-review.spl": ("event_type", "action", "source_ip", "user"),
            "powershell-review.spl": ("event_type", "process", "command"),
        }
        for filename, fields in expected.items():
            query = (QUERIES / filename).read_text(encoding="utf-8")
            for field in fields:
                self.assertIn(field, query, f"{filename} is missing field {field}")


if __name__ == "__main__":
    unittest.main()
