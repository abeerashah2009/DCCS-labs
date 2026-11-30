# CISSP Linux Security Labs

## Project Overview

This project demonstrates practical Linux security administration through seven hands-on tasks.

The focus includes access control, authentication security, applied cryptography, host auditing, firewall configuration, security auditing, and vulnerability assessment.

## Environment

- Operating System: Ubuntu 24.04.5 LTS
- Architecture: x86_64
- OpenSSL: 3.0.13
- GnuPG: 2.4.4
- Python: 3.12.3
- Auditd: 3.1.2
- Trivy: 0.76.2
- OpenSCAP: 1.3.9
- Lynis: Installed and executed
- Docker: Used for container security testing

---

## Task 1 — Access Control and Least Privilege

### Objectives

- Create dedicated service and operator accounts.
- Configure Linux users and groups.
- Apply restricted sudo permissions.
- Configure filesystem permissions and ACLs.
- Deploy a systemd-managed demo service.

### Implementation

- Created a service account with a non-interactive shell.
- Created an operator account and the `appops` group.
- Restricted sudo access to checking and restarting the demo service.
- Applied ACL permissions to the application log directory and file.
- Created a Python HTTP service running under a dedicated account.
- Bound the service to localhost.
- Applied systemd hardening options.

### Verification

- Validated sudoers configuration.
- Verified service status and local HTTP response.
- Confirmed permitted log access.
- Confirmed unauthorized root access was denied.

**Evidence:** `Task-01/evidence/`

---

## Task 2 — PAM Password Policy and Account Lockout

### Objectives

- Configure password complexity requirements.
- Apply authentication failure controls.
- Configure account lockout settings.

### Password Policy

- Minimum password length: 12 characters.
- At least one digit.
- At least one uppercase letter.
- At least one lowercase letter.
- At least one special character.
- Four character classes required.
- Maximum consecutive repeated characters: 3.
- Password retry limit: 3.

### Account Lockout Policy

- Failed attempts allowed: 4.
- Unlock time: 600 seconds.
- Failure interval: 900 seconds.

### Verification

- Verified PAM password quality configuration.
- Tested weak password rejection.
- Successfully changed the operator password.
- Tested successful PAM authentication using `pamtester`.
- Inspected the faillock counter.

**Testing limitation:** Four consecutive failed login attempts were not deliberately triggered. The lockout policy was configured, but live lockout enforcement was not demonstrated.

**Evidence:** `Task-02/evidence/`

---

## Task 3 — Applied Cryptography with OpenSSL and GnuPG

### 3.1 Symmetric Encryption

- Used OpenSSL AES-256-CBC encryption.
- Used PBKDF2 key derivation.
- Configured 100,000 iterations.
- Verified encryption and decryption using file comparison.

**Algorithm note:** The implemented OpenSSL command uses AES-256-CBC, not AES-256-GCM. OpenSSL's `enc` command does not support GCM mode.

### 3.2 Internal Certificate Authority

- Generated an RSA 4096-bit CA private key.
- Created a self-signed internal CA certificate.
- Generated an RSA 2048-bit application key.
- Created and signed an application certificate.
- Configured Subject Alternative Names:
  - `app.internal.local`
  - `localhost`
  - `127.0.0.1`
- Verified the certificate using OpenSSL.

### 3.3 GnuPG Digital Signature

- Generated an RSA 3072-bit signing key.
- Created a detached digital signature.
- Verified the original release artifact.
- Modified the artifact to test tamper detection.
- Confirmed signature verification failed for the modified file.
- Restored the original file and verified its signature again.

**Security note:** Private keys, the GPG keyring, plaintext secrets, and local key-generation configuration are excluded using `.gitignore`.

**Evidence:** `Task-03/crypto/evidence/`

---

## Task 4 — Host Audit Logging with auditd

### Objectives

- Configure Linux audit logging.
- Monitor sensitive system files.
- Record identity and privilege-related events.
- Investigate audit records.

### Audit Rules

Configured watches for:

- `/etc/passwd`
- `/etc/shadow`
- `/etc/sudoers`
- `/etc/sudoers.d/`
- `/var/log/appdemo/`
- `/usr/bin/passwd`

### Verification

- Enabled and started the auditd service.
- Loaded and verified audit rules.
- Created and removed a temporary test account.
- Inspected identity-related audit events using `ausearch`.
- Verified records for `/etc/passwd` and `/etc/shadow`.
- Reviewed audit summaries using `aureport`.

**Evidence:** `Task-04/auditd/evidence/`

---

## Task 5 — Host Firewall Configuration with UFW

### Objectives

- Configure host firewall rules.
- Apply default incoming and outgoing policies.
- Allow required application and administration ports.
- Verify firewall status and rules.

### Implementation

- Configured default incoming traffic policy as deny.
- Configured default outgoing traffic policy as allow.
- Allowed SSH traffic on TCP port 22.
- Allowed Juice Shop traffic on TCP port 3000.
- Enabled UFW logging.
- Enabled the UFW firewall.

### Verification

- Verified that UFW was active.
- Inspected firewall rules and default policies.
- Examined the underlying nftables rules.

**Testing limitation:** An external Nmap test unexpectedly reported a temporary port 8888 listener as open. The attempted external deny verification was inconclusive. No claim is made that this test proved port 8888 was filtered.

**Evidence:** `Task-05/evidence/`

---

## Task 6 — Linux Security Auditing with Lynis and OpenSCAP

### Objectives

- Perform a Linux security audit.
- Review system hardening recommendations.
- Prepare OpenSCAP security assessment tooling.

### Lynis Audit

- Installed and executed Lynis.
- Recorded a hardening index of 60.
- Reviewed security recommendations, including:
  - System updates.
  - Additional security packages.
  - Fail2ban.
  - GRUB password protection.
  - Service hardening.
  - Core dump restrictions.
  - Password policy improvements.
  - Umask configuration.

### OpenSCAP

- Installed OpenSCAP version 1.3.9.
- Identified an available Ubuntu 22.04 security datastream, while the target system runs Ubuntu 24.04.5.

**Testing limitation:** The required SCAP Security Guide release download repeatedly timed out. A compatible assessment datastream was not obtained, and an OpenSCAP compliance scan was not completed. No compliance result is claimed.

**Evidence:** `Task-06/evidence/`

---

## Task 7 — Container Image Security and OWASP ZAP

### Objectives

- Prepare a container image for vulnerability scanning.
- Deploy OWASP Juice Shop for web security testing.
- Perform an OWASP ZAP baseline scan.
- Preserve scan reports and document incomplete checks.

### Juice Shop Deployment

- Pulled `bkimminich/juice-shop:v15.3.0`.
- Started the Juice Shop Docker container.
- Published application port 3000.
- Verified the application returned HTTP 200.

### OWASP ZAP Baseline Scan

- Pulled the OWASP ZAP stable Docker image.
- Ran a baseline scan against the local Juice Shop application.
- Generated HTML and JSON reports.

**ZAP scan summary:**

- PASS: 59
- FAIL: 0
- WARN: 9
- INFO: 0

The scan reported warnings involving security headers, content security policy, JavaScript functions, and other web application observations. These findings should be reviewed and addressed before production use.

### Trivy Image Scan

- Installed Trivy version 0.76.2.
- Pulled the Juice Shop image successfully.

**Testing limitation:** Trivy vulnerability database downloads from the configured repositories stalled and were interrupted. The image vulnerability scan and Critical vulnerability count were therefore not completed. No clean vulnerability scan result is claimed.

**Evidence:** `Task-07/evidence/`

---

## Security Notes

- All application credentials used in demonstrations are dummy lab data.
- Private cryptographic keys and plaintext secret files must never be uploaded.
- The internal CA and certificates are for lab use only.
- Juice Shop is an intentionally vulnerable training application, not a production service.
- Security scan warnings and incomplete assessments must be reviewed before claiming compliance.
- Production security changes require careful testing.

---

## Skills Demonstrated

- Linux Security Administration
- User and Group Management
- Least Privilege
- Sudoers Configuration
- POSIX ACLs
- systemd Service Hardening
- PAM Authentication
- Password Quality Enforcement
- Account Lockout Configuration
- OpenSSL Encryption
- X.509 Certificates
- Certificate Authority
- GnuPG Digital Signatures
- auditd
- ausearch
- aureport
- UFW Firewall
- nftables
- Lynis Security Auditing
- OpenSCAP Tooling
- Docker
- Container Security Testing
- Trivy
- OWASP ZAP
- Web Application Security Assessment
