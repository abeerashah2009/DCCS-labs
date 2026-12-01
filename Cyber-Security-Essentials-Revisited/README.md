# Cyber Security Essentials Revisited
## Hardening, Auditing and Defending a Linux Host with Open-Source Tools

## Project Overview

This project demonstrates practical Linux host security using open-source security tools on Ubuntu 24.04.5 LTS.

The work covers least-privilege access control, firewall configuration, cryptography, security auditing, SSH hardening, kernel auditing, intrusion prevention, and vulnerability management.

## Environment

- Operating System: Ubuntu 24.04.5 LTS
- Shell: Bash
- Firewall: UFW
- Cryptography: OpenSSL and GPG
- Security Auditing: Lynis, OpenSCAP and auditd
- SSH Security: OpenSSH
- Intrusion Prevention: Fail2ban
- Vulnerability Scanner: Trivy
- Test Application: OWASP Juice Shop
- Container Runtime: Docker

## Tasks Completed

### Task 1 — Least-Privilege Access Control

- Created dedicated `webapp` group.
- Configured the `appsvc` service account.
- Created an `auditor` account.
- Applied ownership and restrictive permissions to application directories and files.
- Configured ACL permissions to allow the auditor read-only access.
- Verified that the auditor cannot write to the protected records file.
- Configured a secure default umask of `027`.

Evidence: `Task-01-Least-Privilege-Access-Control/evidence/`

### Task 2 — Host Firewall Policy

- Configured UFW with default incoming deny and outgoing allow policies.
- Applied rate limiting to SSH on TCP port 22.
- Restricted the application port 3000 to localhost.
- Verified the firewall status and configured rules.
- Inspected the resulting firewall rules.

Evidence: `Task-02-Host-Firewall-Policy/evidence/`

### Task 3 — Cryptography in Practice

- Generated a self-signed TLS certificate using OpenSSL.
- Created a 3072-bit RSA private key.
- Configured Subject Alternative Names for the certificate.
- Protected the private key with file permissions `600`.
- Generated a GPG signing key.
- Created and verified a detached digital signature.
- Tested tamper detection by modifying the signed file and verifying that the signature failed.

Evidence: `Task-03-Cryptography-in-Practice/evidence/`

Private keys and secret key material were kept outside the Git repository.

### Task 4 — Automated Hardening Audit

- Performed a Lynis security audit.
- Recorded a Lynis hardening index of 61.
- Reviewed the audit warnings and security suggestions.
- Ran an OpenSCAP assessment using the CIS Ubuntu 22.04 Level 1 Server profile.

**OpenSCAP limitation:** The available benchmark was for Ubuntu 22.04, while this system runs Ubuntu 24.04.5. The assessment produced no pass or fail rule results. Therefore, it must not be interpreted as a compliance attestation or as a measurement of zero security.

No automatic remediation was applied.

Evidence: `Task-04-Automated-Hardening-Audit/evidence/`

### Task 5 — SSH Hardening

- Created an SSH hardening configuration drop-in.
- Disabled root login.
- Disabled empty passwords.
- Restricted authentication attempts.
- Configured login grace time and SSH client keepalive settings.
- Disabled X11 forwarding.
- Validated SSH configuration syntax.
- Verified effective SSH settings and service status.
- Reviewed remaining Lynis SSH recommendations.

Evidence: `Task-05-Harden-SSH/evidence/`

### Task 6 — Kernel Auditing with auditd

- Configured audit rules for sensitive account and authentication files.
- Added monitoring for application data access.
- Configured auditing for sudo execution.
- Loaded and verified audit rules.
- Generated test events and inspected them using `ausearch`.
- Checked audit daemon status and audit statistics.

Evidence: `Task-06-Kernel-Auditing/evidence/`

### Task 7 — Intrusion Prevention with Fail2ban

- Configured Fail2ban defaults.
- Enabled the SSH jail.
- Used a test authentication log containing simulated failed login attempts.
- Verified detection using `fail2ban-regex`.
- Tested manual IP banning and unbanning.
- Verified the jail status.

The test used simulated authentication failures rather than a real SSH attack.

Evidence: `Task-07-Intrusion-Prevention/evidence/`

### Task 8 — Vulnerability Management

- Pulled the OWASP Juice Shop Docker image.
- Started the container with port 3000 bound to `127.0.0.1`.
- Verified application availability using HTTP.
- Confirmed that the application listens on the loopback address.
- Ran a Trivy filesystem secret scan against the cryptography working directory.
- Reviewed the reported private-key finding.
- Verified that private key material was not tracked in Git.
- Ran a Trivy image vulnerability scan against `bkimminich/juice-shop:latest`.
- Saved the complete JSON vulnerability report as `juice-trivy.json`.
- Identified 10 CRITICAL and 37 HIGH vulnerability findings.
- Documented five distinct CRITICAL vulnerability IDs, including installed and fixed package versions, where available.

The filesystem secret scan detected one HIGH-severity `AsymmetricPrivateKey` finding in the protected working directory. The private key has permissions `600` and is outside the repository.

The image scan reported 10 CRITICAL and 37 HIGH findings. Five distinct CRITICAL vulnerability IDs and their package details are documented in `critical-vulnerabilities.txt`. One of the reported critical findings has no fix version listed in the scan output.

Evidence: `Task-08-Vulnerability-Management/evidence/`

## Final Verification

The final validation script checked the completed tasks.

- Task 1: Access control and write protection — PASS
- Task 2: UFW and SSH rate limiting — PASS
- Task 3: TLS certificate and GPG signature — PASS
- Task 4: Lynis and OpenSCAP report files — PASS
- Task 5: SSH hardening settings — PASS
- Task 6: Audit rules and captured events — PASS
- Task 7: Fail2ban jail and simulated login detection — PASS
- Task 8: Juice Shop availability and filesystem secret scan — PASS
- Trivy image vulnerability scan — PASS (10 CRITICAL, 37 HIGH findings)

## Important Limitations

1. The OpenSCAP benchmark available for this assessment targets Ubuntu 22.04, not Ubuntu 24.04.
2. The Juice Shop image scan identified vulnerabilities; the results are documented for assessment and remediation. The scan does not establish that the image is safe for production use.
3. The TLS certificate is self-signed and is intended for lab testing, not production trust.
4. The Fail2ban detection test used simulated authentication log entries.
5. Localhost testing does not independently establish the firewall's behavior from an external network.

## Conclusion

This project provided practical experience in Linux security hardening, access control, firewall management, cryptographic verification, security auditing, SSH configuration, audit logging, intrusion prevention, and vulnerability scanning.

The completed tasks were verified using the relevant system tools. Outstanding limitations have been documented rather than reported as successful security scans.
