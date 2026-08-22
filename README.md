# SOC Lab — Splunk

A hands-on cybersecurity learning project focused on **SIEM-based log monitoring, detection, and basic incident triage using Splunk**.

> **Lab note:** This repository uses synthetic/sample security events for educational purposes. The included events do not represent real production incidents.

## 🎯 Objectives

* Monitor and analyse Windows/Linux-style security events
* Practise log analysis using Splunk
* Write Splunk Processing Language (SPL) queries
* Detect repeated failed authentication attempts
* Investigate suspicious authentication activity
* Review PowerShell process activity
* Practise basic SOC alert triage and documentation

## 🏗️ Lab Architecture

```text
Synthetic Windows/Linux Events
            |
            v
      +-------------+
      |    Splunk   |
      |     SIEM    |
      +-------------+
            |
       SPL Searches
            |
            v
    Detection & Triage
            |
            v
   Investigation Notes
```

## 📁 Repository Structure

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

## 🔍 Detection Scenarios

### 1. Repeated Failed Logins

Identify multiple failed authentication attempts from the same source IP and investigate whether the activity could indicate brute-force or password-spraying behaviour.

### 2. Successful Login After Failed Attempts

Correlate authentication failures with a subsequent successful login and review the account, source IP, host, and timing.

### 3. PowerShell Activity

Review PowerShell process execution and command-line activity to identify events that may require additional investigation.

## 🛠️ Tools & Technologies

* **Splunk SIEM**
* **Splunk Processing Language (SPL)**
* Windows/Linux security log concepts
* SOC monitoring and alert triage
* Basic incident investigation

## 📊 Example SPL Query

```spl
index=main event_type=authentication action=failure
| stats count by source_ip, user, host
| sort - count
```

This query groups failed authentication events by source IP, user, and host to help identify repeated failures.

## 📝 Incident Triage

The repository includes a basic triage scenario involving multiple authentication failures followed by a successful login.

The investigation considers:

* Source IP reputation and expected activity
* Account ownership
* Timing of authentication events
* Additional endpoint and network events
* Possible privilege or sensitive-resource access

The activity should be treated as **suspicious and requiring investigation**, rather than automatically being considered a confirmed compromise.

## 📸 Lab Screenshots

Screenshots from an actual Splunk lab can be added to the `screenshots/` directory.

Recommended screenshots include:

* Failed-login search results
* Authentication statistics
* Splunk dashboards or visualisations
* Detection results from the sample dataset

Do not upload passwords, API keys, tokens, personal information, or confidential data.

## ⚠️ Disclaimer

This project is created for **educational and cybersecurity training purposes**. Only investigate systems, networks, and data that you own or have explicit authorization to access.
