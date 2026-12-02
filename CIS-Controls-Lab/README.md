
# Implementing and Auditing CIS Controls on an Ubuntu Host

## Project Overview

This project demonstrates the implementation and auditing of selected CIS security controls on an Ubuntu Linux host for the Meridian Logistics scenario.

The work covers asset inventory, secure configuration, vulnerability management, audit logging, malware detection, network monitoring, container security benchmarking, and encrypted evidence backups.

The project includes configuration changes, security scans, verification tests, and saved evidence.

## Environment

| Component | Details |
|---|---|
| Operating System | Ubuntu 24.04.5 LTS |
| Platform | AWS EC2 |
| Instance Resources | 2 vCPU, approximately 3.7 GiB RAM |
| Docker | 29.9.0 |
| Docker Compose | 5.6.0 |
| Nmap | 7.94SVN |
| Lynis | 3.0.9 |
| OpenSCAP | 1.3.9 |
| Trivy | 0.69.3 |
| Grype | 0.122.1 |
| Restic | 0.16.4 |
| ClamAV | 1.5.4 |
| Suricata | 7.0.3 |

Note: The original lab title referenced Ubuntu 22.04. The actual environment used for this implementation was Ubuntu 24.04.5 LTS. Security content and checks were adapted to the installed operating system.

## CIS Controls Implemented

### 1. CIS Controls 1 and 2 – Asset and Software Inventory

- Collected operating system and hardware information.
- Enumerated installed packages.
- Identified running services.
- Reviewed listening network ports.
- Performed a local Nmap service and port scan.
- Verified that SSH was listening on TCP port 22.

Evidence:
- `CIS01_os_snapshot.txt`
- `CIS01_nmap_selfscan.txt`
- `CIS02_installed_packages.txt`
- `CIS02_running_services.txt`
- `CIS02_listening_ports.txt`

### 2. CIS Control 4 – Secure Configuration

Baseline security assessment was performed using Lynis and OpenSCAP.

Lynis:
- Baseline hardening index: 60
- After-hardening index: 61

OpenSCAP:
- Used the Ubuntu 24.04 SCAP Security Guide datastream.
- Evaluated the CIS Level 1 Server profile.
- Recorded the baseline assessment results.

OpenSCAP baseline results:

| Result | Count |
|---|---:|
| Pass | 227 |
| Fail | 140 |
| Not Applicable | 41 |
| Not Selected | 240 |
| Total | 648 |

Configuration hardening included:

- UFW firewall enabled.
- Default incoming traffic denied.
- Default outgoing traffic allowed.
- SSH access rate-limited on TCP port 22.
- Password quality requirements configured.
- Minimum password length set to 14 characters.
- Password complexity requirements configured.
- Weak password rejection tested.

Evidence:
- `CIS04_lynis_before.txt`
- `CIS04_lynis_before_summary.txt`
- `CIS04_oscap_before_stdout.txt`
- `CIS04_oscap_before_results.xml`
- `CIS04_oscap_before_report.html`
- `CIS04_baseline_summary.txt`
- `CIS04_ufw_status.txt`
- `CIS04_pwquality.conf`
- `CIS04_password_policy_test.txt`
- `CIS04_pam_pwquality.txt`
- `CIS04_lynis_after.txt`
- `CIS04_lynis_after_summary.txt`

### 3. CIS Control 8 – Audit Logging

Configured Linux audit logging and persistent system logs.

Implemented:

- Audit rules for identity-related files.
- Monitoring of sudoers configuration.
- Monitoring of login-related files.
- Monitoring of selected privileged command execution.
- Immutable audit configuration.
- Persistent journald storage.
- Rsyslog authentication-event testing.

Verification:
- Audit immutable mode enabled.
- Audit lost-event count: 0.
- Audit backlog: 0.
- Identity and privileged execution events successfully captured.
- Journald and rsyslog services verified.

Evidence:
- `CIS08_audit_status_before.txt`
- `CIS08_augenrules_load.txt`
- `CIS08_audit_rules.txt`
- `CIS08_audit_status_after.txt`
- `CIS08_identity_event.txt`
- `CIS08_privileged_event.txt`
- `CIS08_journald_config.txt`
- `CIS08_journald_usage.txt`
- `CIS08_journal_directory.txt`
- `CIS08_rsyslog_authtest.txt`
- `CIS08_final_summary.txt`

### 4. CIS Control 7 – Continuous Vulnerability Management

Installed and used Trivy and Grype for vulnerability assessment.

Tools:
- Trivy 0.69.3
- Grype 0.122.1

Host filesystem scan:
- HIGH and CRITICAL findings: 6,718.

Python 3.4-slim image scan:

| Scanner | Result |
|---|---:|
| Trivy HIGH/CRITICAL | 91 |
| Grype Critical | 48 |
| Grype High | 126 |
| Grype Medium | 116 |
| Grype Low | 61 |
| Grype Negligible | 83 |
| Grype Unknown | 1 |
| Grype Total | 435 |

Grype was updated from the originally installed version because its vulnerability database was significantly outdated.

Important: Scanner findings require review and prioritization. They do not automatically establish that every finding is exploitable on the host.

Greenbone/OpenVAS was not deployed. It was deferred after reviewing the available RAM, disk space, and system resources. A full deployment and feed synchronization were not completed.

Evidence:
- `CIS07_trivy_rootfs.json`
- `CIS07_trivy_python34.json`
- `CIS07_grype_python34.json`
- `CIS07_greenbone_resource_check.txt`
- `CIS07_final_summary.txt`

### 5. CIS Controls 10 and 13 – Malware and Network Threat Detection

#### ClamAV

- Installed ClamAV.
- Updated antivirus signatures.
- Verified the ClamAV service.
- Performed an EICAR test-file detection test.
- Successfully detected the test file.

Result: `Eicar-Signature FOUND`

#### Suricata

- Installed Suricata 7.0.3.
- Configured monitoring on network interface `ens5`.
- Updated Emerging Threats rules.
- Successfully loaded 53,573 rules.
- Validated the Suricata configuration.
- Enabled and verified the Suricata service.
- Generated test traffic and confirmed alert SID 2100498.

Evidence:
- `CIS10_clamav_eicar.txt`
- `CIS13_suricata_configtest.txt`
- `CIS13_suricata_alert.txt`
- `CIS10_CIS13_final_summary.txt`

### 6. Container and Kubernetes Security Benchmarking

#### Docker Bench Security

- Executed Docker Bench Security.
- Completed 86 benchmark checks.
- Recorded benchmark score: 2.
- Reviewed security warnings relating to Docker host configuration and auditing.

The benchmark findings were retained for review and future hardening.

#### Kubernetes Benchmark

The kind cluster and kube-bench assessment were deferred because the EC2 host had limited available memory and disk capacity.

No Kubernetes cluster benchmark is claimed as completed.

Evidence:
- `CIS_docker_bench.log`
- `CIS_docker_bench_summary.txt`
- `CIS_docker_version.txt`
- `CIS_kind_resource_check.txt`

### 7. CIS Control 3 – Encrypted Evidence Backup

Used Restic to create an encrypted local backup repository.

Implemented:
- Initialized an encrypted Restic repository.
- Backed up the lab evidence directory.
- Verified repository integrity.
- Listed backup snapshots.
- Restored a snapshot into a separate test directory.
- Compared restored evidence with the original evidence.

Final verification:
- Restic backup completed successfully.
- Repository integrity check passed.
- Restore completed successfully.
- Restored evidence matched the source evidence directory.

The Restic password was kept outside the project files and repository.

Evidence:
- `CIS03_restic_snapshots.txt`
- `CIS03_restic_check.txt`
- `CIS03_restore_test.txt`

## Final Validation

A final validation script checked the saved evidence and selected system configurations.

| Validation Result | Count |
|---|---:|
| Passed | 22 |
| Failed | 0 |
| Deferred | 2 |
| Total | 24 |

The two deferred items were:

1. Greenbone/OpenVAS deployment and feed synchronization.
2. kind cluster and kube-bench assessment.

Both were deferred because of the resource limitations of the EC2 instance.

Final result: Validation passed with documented deferred items.

Validation files:
- `validate-final.sh`
- `CIS_final_validation.txt`

## Project Directory Structure

```text
cis-lab/
├── evidence/
│   ├── CIS01_*
│   ├── CIS02_*
│   ├── CIS03_*
│   ├── CIS04_*
│   ├── CIS07_*
│   ├── CIS08_*
│   ├── CIS10_*
│   ├── CIS13_*
│   └── CIS_docker_*
├── evidence-repo/
├── reports/
├── scripts/
│   └── save-evidence.sh
├── scap/
├── docker-bench-security/
├── restore-test/
├── validate-final.sh
├── CIS_final_validation.txt
└── README.md
```

Note: The encrypted Restic repository and raw evidence contain lab data and should not be published publicly. The directory structure above is illustrative; generated reports and supporting files may vary.

## Security and Evidence Handling

- No passwords or secret credentials are included in this project documentation.
- The Restic repository is encrypted.
- Raw evidence and backup data should remain private.
- Scanner findings should be reviewed before remediation decisions.
- System-specific identifiers and private infrastructure details should not be published.

## Conclusion

This project demonstrates practical implementation and auditing of selected CIS security controls on an Ubuntu Linux server.

The work included system inventory, security configuration, vulnerability scanning, audit logging, malware detection, network monitoring, Docker benchmarking, and encrypted backup verification.

The final validation completed with 22 passing checks, zero failed checks, and two documented deferred activities due to infrastructure resource limitations.
