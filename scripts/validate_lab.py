"""Validate the SOC lab's sample data, SPL field references, and fixtures."""

import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

REQUIRED_COLUMNS = {"timestamp", "host", "source_ip", "user", "event_type", "action"}
SPL_FIELDS = {
    "brute-force-review.spl": {"_time", "event_type", "action", "source_ip", "user", "host"},
    "failed-login-detection.spl": {"event_type", "action", "source_ip", "user", "host"},
    "powershell-review.spl": {"_time", "host", "source_ip", "user", "process", "command"},
}
CREDENTIAL_ASSIGNMENT = re.compile(
    r"""(?im)\b(?P<key>[A-Z0-9_]*(?:PASSWORD|PASSWD|PWD|SECRET|TOKEN|API_KEY|PRIVATE_KEY)[A-Z0-9_]*)\b\s*[:=]\s*(?P<value>"[^"\r\n]*"|'[^'\r\n]*'|[^\s,;#]+)"""
)
PLACEHOLDERS = {"", "redacted", "your_api_key", "your-token", "changeme", "change_me", "placeholder", "example", "xxx"}


def credential_findings(text: str):
    """Return line/category metadata only; never return or print the matched value."""
    findings = []
    for line_number, line in enumerate(text.splitlines(), 1):
        for match in CREDENTIAL_ASSIGNMENT.finditer(line):
            value = match.group("value").strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in (chr(34), chr(39)):
                value = value[1:-1]
            if value.lower() in PLACEHOLDERS or value.startswith("<") and value.endswith(">"):
                continue
            if len(value) < 8:
                continue
            findings.append((line_number, match.group("key").lower()))
    return findings


def validate_csv(path: Path):
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
        columns = set(reader.fieldnames or [])

    missing = REQUIRED_COLUMNS - columns
    if missing:
        print(f"ERROR: {path} missing required columns: {sorted(missing)}")
        return 1, rows, columns
    if not rows:
        print(f"ERROR: {path} is empty")
        return 1, rows, columns
    print(f"Validated {len(rows)} sample events in {path}")
    return 0, rows, columns


def validate_spl(directory: Path, columns):
    errors = 0
    for filename, required_fields in SPL_FIELDS.items():
        path = directory / filename
        if not path.is_file() or path.stat().st_size == 0:
            print(f"ERROR: Missing or empty SPL query: {path}")
            errors += 1
            continue
        missing = (required_fields - {"_time"}) - columns
        if missing:
            print(f"ERROR: {path} references fields absent from the dataset: {sorted(missing)}")
            errors += 1
        query = path.read_text(encoding="utf-8")
        if "index=main" not in query:
            print(f"ERROR: {path} does not select the documented index=main")
            errors += 1
    return errors


def validate_scenarios(rows):
    errors = 0
    failures = defaultdict(list)
    for row in rows:
        key = (row.get("source_ip"), row.get("user"), row.get("host"))
        if row.get("event_type") == "authentication" and row.get("action") == "failure":
            failures[key].append(row.get("timestamp", ""))
    burst_keys = {key for key, timestamps in failures.items() if len(timestamps) >= 3}
    if not burst_keys:
        print("ERROR: No repeated authentication-failure scenario found")
        errors += 1
    followed_by_success = any(
        row.get("event_type") == "authentication"
        and row.get("action") == "success"
        and (row.get("source_ip"), row.get("user"), row.get("host")) in burst_keys
        for row in rows
    )
    if not followed_by_success:
        print("ERROR: No successful login after a repeated-failure scenario")
        errors += 1
    if not any(row.get("event_type") == "process" and row.get("process") == "powershell.exe" for row in rows):
        print("ERROR: No PowerShell process scenario found")
        errors += 1
    return errors


def main() -> int:
    errors, rows, columns = validate_csv(Path("sample-data/auth_events.csv"))
    errors += validate_spl(Path("splunk-queries"), columns)
    errors += validate_scenarios(rows)

    for directory in (Path("sample-data"), Path("notes")):
        if not directory.exists():
            continue
        for path in directory.glob("*"):
            if not path.is_file():
                continue
            findings = credential_findings(path.read_text(encoding="utf-8", errors="replace"))
            for line_number, category in findings:
                print(f"ERROR: Credential-like assignment ({category}) in {path}:{line_number}")
                errors += 1

    if errors:
        print(f"\n{errors} validation error(s) found")
        return 1
    print("\nAll lab validations passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
