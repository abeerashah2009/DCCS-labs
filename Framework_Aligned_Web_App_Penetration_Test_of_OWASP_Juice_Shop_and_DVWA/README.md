# Framework-Aligned Web Application Penetration Testing

## Overview
Security assessment of OWASP Juice Shop and DVWA using Linux CLI tools.

## Targets
- OWASP Juice Shop: http://127.0.0.1:3000
- DVWA: http://127.0.0.1:8080

## Tasks Completed
1. Scoping and reconnaissance
2. Content discovery and mapping
3. SQL injection testing
4. OS command injection testing
5. Authentication testing
6. Automated DAST using OWASP ZAP and Nuclei
7. CVSS 3.1 scoring and vulnerability reporting

## Tools
Nmap, WhatWeb, Nikto, Gobuster, FFUF, SQLmap, Commix, Hydra, Playwright, OWASP ZAP, Nuclei, Python.

## Evidence
Task verification records are stored in `evidence/`.
Scan outputs are stored in `scan/`.
Reconnaissance results are stored in `recon/`.
The CVSS finding and scoring script are stored in `report/`.

## Key Finding
DVWA SQL Injection:
- Reference: WSTG-INPV-05
- CVSS 3.1: 8.1 (High)
- Remediation: Parameterized queries, prepared statements, least-privilege database access, and server-side input validation.

## Notes
Testing was performed against intentionally vulnerable local lab applications.
The Nuclei scan was interrupted after partial results were saved.
Sensitive credentials, tokens, and database dumps are excluded from version control.
