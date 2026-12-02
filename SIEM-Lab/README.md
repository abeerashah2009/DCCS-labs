# SIEM Lab – Centralised Security Monitoring and Detection

## Project Overview

This project demonstrates the deployment of a Security Information and Event Management (SIEM) environment using OpenSearch, Filebeat, rsyslog and Linux auditd.

The lab collects Linux authentication events, network device syslog messages and Linux audit records. OpenSearch ingest pipelines normalise incoming events, while data-quality checks and SSH brute-force detection demonstrate security monitoring and investigation workflows.

## Technology Stack

- Ubuntu Server 24.04
- Docker Engine and Docker Compose
- OpenSearch 2.18.0
- Filebeat OSS 7.12.1
- rsyslog
- Linux auditd
- Bash and JSON
- OpenSearch Alerting

## Project Architecture

Linux Authentication Logs ─┐
Remote Firewall Syslog ─────┤
Remote Switch Syslog ────────┼── Filebeat / rsyslog
Linux Audit Records ─────────┘          |
                                        v
                              OpenSearch Ingest Pipelines
                                        |
                                        v
                              SIEM Indices and Mappings
                                        |
                         ┌──────────────┴──────────────┐
                         v                             v
                  Data Quality Checks         SSH Brute-Force Alert

## Repository Structure

SIEM-Lab/
├── .env.example
├── .gitignore
├── README.md
├── docker-compose.yml
├── bin/
│   ├── oscurl
│   ├── detect-bruteforce
│   └── dq-report
├── evidence/
│   ├── task-01/
│   ├── task-02/
│   ├── task-03/
│   ├── task-04/
│   ├── task-05/
│   ├── task-06/
│   ├── task-07/
│   └── task-08/
├── opensearch/
│   ├── alerting/
│   ├── pipelines/
│   ├── security/
│   └── templates/
└── tests/

## Tasks Completed

### Task 1 – OpenSearch Deployment

- Deployed OpenSearch 2.18.0 using Docker Compose.
- Configured a single-node cluster.
- Enabled HTTPS and TLS.
- Restricted the OpenSearch API port to localhost.
- Verified authentication and HTTPS access.

### Task 2 – Data Model, Retention and Least Privilege

- Created SIEM index templates and field mappings.
- Configured a 30-day index retention policy.
- Created a dedicated Filebeat writer role and user.
- Tested permitted write operations and restricted read/delete access.

### Task 3 – Syslog Collection and Baseline Activity

- Configured rsyslog to receive UDP and TCP syslog traffic.
- Created separate remote log files for firewall and switch devices.
- Generated sample Cisco ASA firewall and Cisco switch events.
- Generated baseline Linux authentication activity.

### Task 4 – Linux Audit Trail

- Installed and enabled auditd.
- Configured monitoring rules for identity files, privilege-related configuration and root command execution.
- Generated test activity and verified audit events.

### Task 5 – Ingest Pipelines and Normalisation

Created three OpenSearch ingest pipelines:

- siem-auth – Linux authentication and sudo events.
- siem-firewall – Cisco ASA firewall and switch events.
- siem-audit – Linux audit event enrichment.

Configured parsing and normalisation of relevant fields, including event outcome, source IP and network event details.

### Task 6 – Filebeat Deployment and Security

- Installed and configured Filebeat OSS 7.12.1.
- Collected authentication, remote syslog and audit log records.
- Configured authenticated OpenSearch output using a dedicated writer account.
- Configured a CA certificate path and independently verified the certificate.
- Verified Filebeat service health, configuration and OpenSearch connectivity.

Compatibility note:

The lab VM required a systemd compatibility wrapper for Filebeat because of a thread-creation issue involving clone3 under the host security restrictions. The wrapper used strace to return ENOSYS for clone3.

The Filebeat output test displayed a certificate-chain verification warning. An independent OpenSSL check returned Verification: OK and Verify return code: 0 (ok). Both observations are documented accurately.

Filebeat host configuration and certificates are not included in this repository.

### Task 7 – Data Quality and Parser Repair

- Created a Bash data-quality reporting script.
- Checked document counts, parsing errors, missing timestamps and field mappings.
- Repaired the firewall/switch parsing pipeline.
- Reprocessed 11 historical network documents.
- Verified zero network parse errors after the repair.

Authentication parsing errors were not all eliminated globally. The SSH test-event parsing issue addressed in Task 8 was repaired separately.

### Task 8 – SSH Brute-Force Detection

- Generated controlled SSH authentication failures.
- Created a detection script using a 15-minute search window.
- Configured an OpenSearch Alerting monitor with a threshold of 10 failed logins.
- Verified that the monitor triggered for 25 matching test events.
- Investigated related authentication, firewall and audit records.

The source IP 198.51.100.66 was used as a synthetic test address. This was a controlled lab simulation, not evidence of a real external attack.

## Scripts

| Script | Purpose |
|---|---|
| bin/oscurl | Authenticated helper for local OpenSearch API requests |
| bin/dq-report | Reports index counts, parse errors and mapping checks |
| bin/detect-bruteforce | Detects source IPs exceeding a failed-login threshold |
| tests/send-syslog.sh | Sends sample firewall or switch syslog events |
| tests/bruteforce.sh | Generates controlled SSH failure test events |

## Configuration and Setup

1. Install Docker Engine, Docker Compose and jq.
2. Copy .env.example to .env.
3. Set a strong local value for OPENSEARCH_INITIAL_ADMIN_PASSWORD.
4. Keep .env, private keys and certificates out of version control.
5. Review configuration files before deployment.
6. Configure Filebeat separately on the host using local credentials and the CA certificate.

Example commands:

    cp .env.example .env
    nano .env
    docker compose up -d

The oscurl helper reads .env from the project directory by default. Its location can be overridden with SIEM_LAB_ENV_FILE.

TLS warning:

The oscurl helper currently uses curl -k, which disables server certificate verification. This is retained for the isolated lab workflow only. Use proper CA verification before adapting the helper for production.

## Evidence

Task verification output is stored in the following files:

- Task 1: evidence/task-01/verification.txt
- Task 2: evidence/task-02/verification.txt
- Task 3: evidence/task-03/verification.txt
- Task 4: evidence/task-04/verification.txt
- Task 5: evidence/task-05/verification.txt
- Task 6: evidence/task-06/verification.txt
- Task 7: evidence/task-07/verification.txt
- Task 8: evidence/task-08/verification.txt

## Security and Repository Hygiene

- Real credentials are not stored in this repository.
- .env is excluded from version control.
- Private keys and certificate files are excluded.
- Runtime state, data directories and log files are excluded.
- The repository contains configuration templates, scripts, test fixtures and task verification evidence.

## Project Outcome

Completed an end-to-end SIEM lab covering log collection, secure ingestion, event normalisation, retention, least-privilege access, data-quality validation and SSH brute-force alerting.
