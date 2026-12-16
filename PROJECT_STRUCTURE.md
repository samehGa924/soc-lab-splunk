# Project Structure and Maintenance Notes

## Current Git layout

At the time of this update, the Git repository contains:

- `README.md`
- `soc-lab-splunk.zip`

The ZIP archive contains the sample CSV, three SPL searches, an incident-triage note, and a screenshot placeholder.

## Recommended future layout

For easier code review and recruiter browsing, extract the archive into these tracked paths:

```text
sample-data/auth_events.csv
splunk-queries/failed-login-detection.spl
splunk-queries/brute-force-review.spl
splunk-queries/powershell-review.spl
notes/incident-triage.md
screenshots/README.md
```

Keep the ZIP only if it is useful as a release artifact. Avoid maintaining two divergent copies of the same files.

## Before publishing evidence

- Confirm all event data is synthetic or safely anonymized.
- Verify SPL field names against the dataset.
- Capture screenshots from a real Splunk lab run.
- Label simulated results clearly.
- Never imply that a simulated alert represents a real incident.
