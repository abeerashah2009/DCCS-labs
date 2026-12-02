# Lab 10 — Hunting SSH Brute-Force and Lateral Movement

## Overview

This lab demonstrates SSH brute-force detection, authentication log parsing, threat hunting, and attack-chain correlation using a Dockerized Elastic Stack.

**Technology Stack**
- Elasticsearch 8.13.4
- Kibana 8.13.4
- Logstash
- Docker and Docker Compose
- Elasticsearch Query DSL
- EQL (Event Query Language)
- ES|QL
- Python 3
- Synthetic SSH and auditd telemetry

## Tasks Completed

### Task 1 — Deploy Elastic Stack
- Deployed a secured single-node Elasticsearch cluster.
- Configured Kibana connectivity.
- Verified cluster health and authentication.

### Task 2 — Generate SSH Authentication Events
- Created two SSH test containers.
- Generated 85 authentication events.
- Recorded 60 failed and 25 successful login events.
- Performed a Hydra SSH password-testing exercise against the test container.

### Task 3 — Build SSH Ingest Pipeline
- Created the `ssh-auth` ingest pipeline.
- Parsed SSH authentication messages using Grok.
- Extracted timestamps, host, username, source IP, port, and authentication outcome.
- Added event categorization and fingerprinting.

### Task 4 — Configure Logstash Ingestion
- Created an Elasticsearch index template.
- Configured Logstash file ingestion.
- Indexed 85 SSH authentication events.
- Verified 60 failures and 25 successful events.

### Task 5 — Detect Brute-Force Activity
- Identified the top failed-login source IP.
- Calculated distinct targeted usernames.
- Correlated repeated failures with a later successful login.
- Applied bucket-selector filtering.

### Task 6 — EQL Attack-Chain Detection
- Detected failure-to-success SSH sequences.
- Identified lateral movement between hosts.
- Correlated the attacker's authentication activity with subsequent access.

### Task 7 — ES|QL and Python Threat Hunting
- Ranked hosts by failed SSH logins.
- Examined root login activity.
- Created a Python detection script using the Elasticsearch client.
- Generated brute-force compromise alerts.
- Passed all seven validation checks.

## Challenge Extension — Synthetic Auditd Correlation

- Generated synthetic auditd-style EXECVE events.
- Created the `auditd-exec` ingest pipeline.
- Parsed process execution events for `nmap`, `curl`, and `wget`.
- Indexed three events into `auditd-2024.05`.
- Used cross-index EQL to correlate a successful root SSH login on `web01` with subsequent suspicious process execution.
- Extended the Python hunt script to generate a cross-index alert.

**Note:** Auditd events in this extension are synthetic test telemetry, not collected from a live host auditd service.

## Evidence

Task evidence and challenge-extension results are stored in the `evidence/` directory.

## Security Notes

- Elasticsearch credentials are stored in the local `.env` file and excluded from Git.
- Generated data, virtual environments, and sensitive test files are excluded from version control.
- Test credentials are for this isolated lab environment only.
