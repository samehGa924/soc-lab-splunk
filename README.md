# SOC Lab — Splunk

A hands-on cybersecurity learning project focused on SIEM-based log monitoring, detection, and basic incident triage using Splunk.

> **Lab note:** This repository contains synthetic/sample data and documented lab exercises. It does not claim that the included events came from a real production environment.

## Objectives

- Ingest and inspect Windows/Linux-style security events
- Search logs with Splunk Processing Language (SPL)
- Identify suspicious authentication activity
- Detect repeated failed logins
- Investigate unusual PowerShell activity
- Practise basic alert triage and documentation

## Lab Architecture

```text
Synthetic Windows/Linux Events
            |
            v
      +-------------+
      |    Splunk   |
      |     SIEM    |
      +-------------+
            |
       SPL searches
            |
            v
 Detection / Triage
            |
            v
 Investigation Notes
```

## Repository Structure

```text
soc-lab-splunk/
├── README.md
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

## Example Detection Scenarios

### 1. Repeated Failed Logins
Search for repeated authentication failures from the same source IP and review whether the activity may indicate password spraying or brute-force behaviour.

### 2. Successful Login After Failures
Correlate failed authentication attempts with a later successful login and investigate the account, source IP, and timing.

### 3. Suspicious PowerShell
Review PowerShell execution events for unusual command-line patterns and determine whether the event requires escalation.

## Tools

- Splunk
- SPL
- Windows/Linux log concepts
- Basic incident triage

## Disclaimer

This is an educational cybersecurity lab. Only investigate systems and data that you are authorized to access.
