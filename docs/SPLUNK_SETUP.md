# Splunk Setup and Validation Guide

This guide uses only the synthetic CSV included in `soc-lab-splunk.zip`. It does not require access to a production environment.

## 1. Extract the archive

Linux / macOS:

```bash
unzip -q soc-lab-splunk.zip -d extracted-lab
```

Windows PowerShell:

```powershell
Expand-Archive -LiteralPath .\soc-lab-splunk.zip -DestinationPath .\extracted-lab
```

Locate `sample-data/auth_events.csv` inside the extracted `soc-lab-splunk` directory.

## 2. Add the CSV to Splunk

1. Open your local Splunk instance and sign in.
2. Select **Add Data** → **Upload**.
3. Choose `auth_events.csv`.
4. Select CSV as the source type (or confirm Splunk detects the header row and comma delimiter correctly).
5. Set the destination index to `main`, matching the included SPL searches. If you use a different index, replace `index=main` in each query.
6. In timestamp settings, select the `timestamp` field if automatic timestamp recognition does not identify it. The values are ISO-8601 UTC timestamps ending in `Z`.
7. Review the preview, then submit the upload.

The exact menus can differ between Splunk versions. Confirm the extracted fields are named `timestamp`, `host`, `source_ip`, `user`, `event_type`, `action`, `process`, and `command`.

## 3. Run the included searches

Run each query in **Search & Reporting**. Set the time picker to cover **20 August 2026** (or choose **All time**) because that is the date used by the synthetic events.

### Failed authentication events

```spl
index=main event_type=authentication action=failure
| stats count by source_ip, user, host
| sort - count
```

Expected dataset-level observation: the sample contains four failures for `alex` from `10.10.10.21`, three failures for `root` from `10.10.10.55`, and one failure for `admin` from `10.10.10.45`. These are synthetic records, not live detections.

### Repeated failures in a five-minute bucket

```spl
index=main event_type=authentication action=failure
| bin _time span=5m
| stats count by _time, source_ip, user, host
| where count >= 3
| sort - count
```

Expected dataset-level observation: the four `alex` failures and three `root` failures each fall within a five-minute period. The query is a simple lab threshold, not a production-ready brute-force detection rule.

### PowerShell process review

```spl
index=main event_type=process process=powershell.exe
| table _time host source_ip user process command
| sort - _time
```

Expected dataset-level observation: two PowerShell process events are present for user `sam`. Their command lines are benign examples (`Get-Process` and `Get-Service`); their presence alone is not evidence of malicious activity.

## 4. Triage responsibly

For a real alert, validate the source address, user context, endpoint telemetry, authentication outcome, and subsequent activity. Correlate with additional evidence before escalating or calling an event a compromise. The included scenario is intentionally synthetic and should be treated as a practice exercise only.

## 5. Troubleshooting

- **No events returned:** confirm the selected time range includes 20 August 2026 and that the destination index is `main`.
- **Fields are missing:** confirm Splunk recognized the CSV header row and comma delimiter.
- **Wrong timestamps:** configure the `timestamp` field as the event timestamp and verify UTC parsing.
- **Different index:** replace `index=main` in the SPL examples with your chosen index.
