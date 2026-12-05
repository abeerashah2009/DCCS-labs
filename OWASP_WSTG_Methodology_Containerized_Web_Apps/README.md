# OWASP WSTG Assessment of Containerized Web Applications

## Overview

This lab applies selected OWASP Web Security Testing Guide (WSTG) testing methods to two intentionally vulnerable web applications: OWASP Juice Shop and DVWA.

The environment uses Docker containers and command-line security testing tools. Testing was performed against local lab services only.

## Scope

- OWASP Juice Shop
- Damn Vulnerable Web Application (DVWA)
- Local Docker network and TLS reverse proxy

## Tools Used

- Docker and Docker Compose
- Nmap
- WhatWeb
- Gobuster
- ffuf
- curl
- OpenSSL
- testssl.sh
- Python Requests
- jwt_tool
- sqlmap
- OWASP ZAP Baseline Scan

## Testing Activities

1. Information gathering and service fingerprinting
2. Configuration and TLS assessment
3. Web content discovery
4. Authentication testing
5. Session and JWT analysis
6. SQL injection testing
7. Automated OWASP ZAP baseline scanning

## Key Results

- Identified exposed services and application technologies.
- Discovered web paths and API endpoints.
- Tested DVWA authentication using a CSRF-aware Python script.
- Analyzed a Juice Shop JWT and tested rejection of generated `alg:none` variants.
- Confirmed SQL injection in the Juice Shop product search parameter using sqlmap.
- Enumerated database tables; administrator credential extraction was not verified.
- Completed the ZAP baseline scan with 59 PASS, 9 WARN, and 0 FAIL.

## Important Limitations

- Hydra's standard form module was not used because DVWA login requires a changing CSRF token.
- The SQL injection user-table dump was corrupted and was not treated as verified credential evidence.
- ZAP alerts are automated findings and require manual validation.
- The TLS assessment used a self-signed certificate.
- Only the listed lab targets were assessed.

## Evidence

The `findings/` directory contains scan outputs, testing summaries, and reports.

The `tls/` directory contains the TLS proxy configuration and public certificate.

The `scripts/` directory contains supporting automation scripts.

## Safety

This assessment was conducted in an isolated, intentionally vulnerable lab environment. Sensitive tokens, cookies, passwords, private keys, and generated database dumps are excluded from version control.
