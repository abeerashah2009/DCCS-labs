# Framework-Driven Network Penetration Testing Lab

## Overview
An authorised internal network penetration testing assessment using an isolated Docker lab.

## Scope
- Network: 172.28.0.0/24
- Target A: Metasploitable 2
- Target B: DVWA

## Methodology
- PTES
- NIST SP 800-115
- MITRE ATT&CK

## Tasks Completed
1. Pre-engagement and scope definition
2. Network discovery with Masscan and Nmap
3. Vulnerability analysis with NSE and Searchsploit
4. Web testing with Nikto and SQLmap
5. Credential testing with Hydra and SSH verification
6. Metasploit exploitation and root access verification
7. SMB enumeration and anonymous share testing
8. Framework-aligned Markdown and HTML reporting

## Key Findings
- vsftpd 2.3.4 backdoor: root access confirmed
- DVWA SQL injection: database extraction confirmed
- Weak SSH credential: independently verified
- Anonymous SMB share access: confirmed
- Legacy Samba service identified

## Evidence
Sanitised scan outputs, exploitation proof, task evidence and reports are stored in `evidence/` and `report/`.

Sensitive database dumps and temporary credentials are excluded.

## Recommendations
Patch legacy services, fix SQL injection, enforce strong authentication, disable anonymous SMB access and restrict unnecessary network services.

## Disclaimer
This project was conducted in an isolated, authorised educational lab environment.
