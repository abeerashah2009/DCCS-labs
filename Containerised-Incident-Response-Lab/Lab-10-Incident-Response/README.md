# Lab 10 – Containerised Incident Response

## Overview
An isolated Docker-based security assessment and incident response lab covering reconnaissance, web vulnerability testing, authentication testing, intrusion detection, host monitoring, evidence preservation, containment, and recovery.

## Environment
- Ubuntu Linux
- Docker and Docker Compose
- DVWA
- Metasploitable2
- OWASP Juice Shop
- Isolated Docker network: `irlab_labnet`

## Tools
Nmap, Gobuster, Nikto, sqlmap, Metasploit Framework, Suricata, auditd, rkhunter, and chkrootkit.

## Tasks and Results

| Task | Description | Result |
|---|---|---|
| 1 | Network reconnaissance | Completed |
| 2 | Web enumeration and scanning | Completed |
| 3 | Juice Shop SQL injection testing | SQLi confirmed |
| 4 | DVWA authentication testing | Successful test; Hydra not verified |
| 5 | vsftpd 2.3.4 assessment | Banner identified; exploitation unconfirmed |
| 6 | Suricata intrusion detection | SQLi alert confirmed |
| 7 | Host monitoring and rootkit checks | Audit event confirmed; scans incomplete |
| 8 | Incident response | Evidence preserved; containment confirmed; FTP recovery unverified |

## Project Structure

- `docker-compose.yml` – lab services and network configuration
- `dvwa_test.sh` – CSRF-aware DVWA authentication test
- `gobuster.sh` – Gobuster container launcher
- `gobuster-image/` – Gobuster image build configuration
- `recon/` – selected reconnaissance reports
- `evidence/` – selected task evidence, incident report, and checksums

## Incident Response
- Preserved selected IDS, audit, and reconnaissance evidence.
- Confirmed a Suricata SQL injection alert for Juice Shop traffic.
- Applied containment rules for TCP ports 21 and 6200 to the Metasploitable target.
- Verified that `/tmp/attacker_note.txt` was absent.
- Restarted the Metasploitable container.
- Documented FTP recovery as unverified.

## Security Recommendations
- Use parameterized SQL queries and least-privilege database accounts.
- Apply MFA, rate limiting, and account lockout controls.
- Remove vulnerable and unnecessary services.
- Monitor network traffic and suspicious host activity.
- Preserve evidence and verify its integrity.

## Disclaimer
All testing was performed in an isolated, controlled lab environment for educational and defensive cybersecurity purposes. No external systems were targeted.

Sensitive credentials, password lists, raw packet captures, and large raw IDS logs are intentionally excluded from this repository.
