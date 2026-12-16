"""Validate SOC lab sample data and SPL queries."""

import csv
import sys
from pathlib import Path


REQUIRED_COLUMNS = {"timestamp", "host", "source_ip", "user", "event_type", "action"}


def validate_csv(path: Path) -> int:
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    if not rows:
        print(f"ERROR: {path} is empty")
        return 1

    for i, row in enumerate(rows, 1):
        missing = REQUIRED_COLUMNS - set(row.keys())
        if missing:
            print(f"ERROR: Row {i} missing columns: {missing}")
            return 1

    print(f"Validated {len(rows)} sample events in {path}")
    return 0


def main() -> int:
    errors = 0

    csv_path = Path("sample-data/auth_events.csv")
    if csv_path.exists():
        errors += validate_csv(csv_path)
    else:
        print(f"WARNING: {csv_path} not found")
        errors += 1

    spl_files = list(Path("splunk-queries").glob("*.spl"))
    for f in spl_files:
        if not f.stat().st_size:
            print(f"ERROR: {f} is empty")
            errors += 1
        else:
            print(f"SPL query: {f}")

    # Check for secrets in sample data
    for p in list(Path("sample-data").glob("*.csv")) + list(Path("notes").glob("*.md")):
        if p.exists():
            text = p.read_text(errors="ignore")
            for kw in ("password", "secret", "token", "api_key", "private_key"):
                if kw in text.lower():
                    print(f"ERROR: Potential secret keyword '{kw}' found in {p}")
                    errors += 1

    if errors:
        print(f"\n{errors} validation error(s) found")
        return 1

    print("\nAll validations passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
