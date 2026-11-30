# CISSP Linux Security Labs

## Project Overview

This project demonstrates practical Linux security administration through four hands-on tasks.

The main focus is access control, authentication security, applied cryptography, and host audit logging.

## Environment

- Operating System: Ubuntu 24.04.5 LTS
- Architecture: x86_64
- OpenSSL: 3.0.13
- GnuPG: 2.4.4
- Python: 3.12.3
- Auditd: 3.1.2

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

## Security Notes

- All application credentials used in demonstrations are dummy lab data.
- Private cryptographic keys and plaintext secret files must never be uploaded.
- The internal CA and certificates are for lab use only.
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
