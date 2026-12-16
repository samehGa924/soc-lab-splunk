# SOC Lab — Splunk

A practical learning repository for SIEM-based monitoring, SPL searches, and introductory incident triage using synthetic security events.

> **Environment:** Educational lab only. The sample events are synthetic and do not represent real production incidents.

## What this lab covers

- Reviewing authentication failures and repeated login activity.
- Correlating failed logins with later successful authentication.
- Reviewing PowerShell process activity.
- Writing and explaining Splunk Processing Language (SPL) searches.
- Recording investigation notes and triage decisions.

## Repository contents

The current repository includes the complete lab materials in [soc-lab-splunk.zip](soc-lab-splunk.zip). The archive contains:

```text
soc-lab-splunk/
├── README.md
├── .gitignore
├── sample-data/
│   └── auth_events.csv
├── splunk-queries/
│   ├── failed-login-detection.spl
│   ├── brute-force-review.spl
│   └── powershell-review.spl
├── notes/
│   └── incident-triage.md
└── screenshots/
    └── README.md
```

**Note:** The files above are currently packaged in the ZIP archive rather than individually browsable at the repository root. Extracting them into normal Git-tracked directories is a recommended next cleanup step; the archive is preserved in this change.

## Example SPL

```spl
index=main event_type=authentication action=failure
| stats count by source_ip, user, host
| sort - count
```

This groups failed authentication events by source IP, user, and host to help identify repeated failures. Interpret results as leads for investigation, not automatic proof of compromise.

## Make the lab files browsable

The ZIP archive is preserved as the original source package. To inspect it locally before committing extracted files:

**Linux / macOS**
```bash
unzip -l soc-lab-splunk.zip
mkdir -p extracted-lab
unzip -q soc-lab-splunk.zip -d extracted-lab
find extracted-lab -maxdepth 4 -type f -print
```

**Windows PowerShell**
```powershell
Expand-Archive -LiteralPath .\soc-lab-splunk.zip -DestinationPath .\extracted-lab
Get-ChildItem .\extracted-lab -Recurse -File
```

Review the extracted files and remove secrets or personal data before publishing. Then move the verified lab directories (for example, `sample-data/`, `splunk-queries/`, and `notes/`) to the repository root. Keep the ZIP only if it adds value; avoid maintaining duplicate copies of the same content.

## Suggested workflow

1. Import the synthetic sample data into a dedicated Splunk lab.
2. Run each query and confirm its field names match the imported data.
3. Record relevant observations, timestamps, users, hosts, and source addresses.
4. Correlate with additional endpoint and network evidence before reaching a conclusion.
5. Document false positives and remediation recommendations.

## Run the lab

See [docs/SPLUNK_SETUP.md](docs/SPLUNK_SETUP.md) for step-by-step CSV ingestion, timestamp configuration, included SPL searches, and expected observations from the synthetic dataset.

## Evidence and limitations

- The repository describes an educational exercise, not production SOC experience.
- No real incident response or compromise claim is made.
- Add screenshots only after capturing genuine results from your own Splunk environment.
- Do not upload credentials, API keys, personal information, or confidential logs.

## Authorization

Use only systems and datasets you own or are explicitly authorized to investigate.
