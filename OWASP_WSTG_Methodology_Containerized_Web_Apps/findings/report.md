# WSTG Assessment Findings

## Task 1 - Information Gathering
- Juice Shop: Node.js / Express SPA on port 3000 (verify with scan output).
- DVWA: Apache / PHP on port 8080 (verify with scan output).
- Juice Shop /ftp/: see findings/juice-ftp.txt for observed content.
- Nmap, WhatWeb and HTTP header evidence saved under findings/.

## Task 1 - Information Gathering
- Juice Shop: OWASP Juice Shop identified by page title; HTTP 200 on port 3000.
- Nmap identified HTTP responses, but did not identify the service name.
- WhatWeb detected HTML5, jQuery 2.2.4 and module scripts; Express was not independently fingerprinted.
- Juice Shop response headers are recorded in headers-juice.txt.
- Juice Shop /ftp/ returned HTTP 200 and exposed a directory listing; see juice-ftp.html.
- DVWA: Apache 2.4.69 (Debian), PHP 8.5.12; HTTP 302 redirects to login.php.
- Full scan and header outputs are saved in the findings directory.

## Task 2 - Configuration & Deployment
- HTTP security header audit: findings/security-headers.txt
- TLS test endpoint: local nginx reverse proxy on port 8443.
- Certificate: locally generated self-signed certificate.
- TLS scan results: findings/testssl-juice.txt

## Task 3 - Content Discovery
- DVWA directory discovery results: findings/gobuster-dvwa.txt
- DVWA file fuzzing results: findings/ffuf-dvwa.json
- Juice Shop REST/API endpoint responses: findings/juice-endpoints.txt
- Only endpoints confirmed by the recorded scan results are treated as discovered.

## Task 4 - Authentication Testing
- DVWA database initialized; four tables confirmed.
- Manual test confirmed default credentials admin:password (302 redirect to /index.php).
- Hydra automation was not completed because the login requires a changing CSRF token.
- Account lockout/rate limiting was not assessed.
- Evidence: findings/task4-authentication.txt
- Automated authentication test completed using a CSRF-aware Python requests script.
- Fresh login CSRF token retrieved before each password attempt.
- Valid credentials identified: admin:password.
- Results: findings/auth-automated.txt
- Hydra's standard form module was not used because it does not extract DVWA's changing CSRF token.

## Task 5 - Session / JWT Testing (WSTG-SESS)
- Juice Shop registration returned HTTP 201 and issued an RS256 JWT.
- Decoded payload included user data and a password field; sensitive-data exposure noted.
- jwt_tool decoded the token and generated alg:none variants.
- Forged token tested against /rest/user/whoami; response was {"user":{}}.
- Result: alg:none token was rejected; admin access was not obtained.
- Evidence: findings/jwt-analysis.txt, findings/jwt-none.txt, findings/task5-jwt-summary.txt

## Task 6 - SQL Injection Testing (WSTG-INPV-05)

- Baseline product search returned 2 products.
- Initial malformed input produced HTTP 500 with an SQLite error.
- Broader sqlmap testing confirmed the `q` parameter as injectable.
- Confirmed techniques: boolean-based blind and time-based blind.
- Identified backend DBMS: SQLite.
- Enumerated database tables, including Users and Products.
- User-table dump output was corrupted; administrator credentials/hash were not verified.
- Evidence: `sqlmap-full.txt`, `sqlmap-tables.txt`, `task6-sqli-summary.txt`.

## Task 7 - Automated Baseline Scan with OWASP ZAP

- Target: Juice Shop at `http://juiceshop:3000`.
- Scan completed using the ZAP Baseline Docker image.
- Summary: 59 PASS, 9 WARN, 0 FAIL, 0 in progress.
- Alerts included missing Content Security Policy, Cross-Domain Misconfiguration, Timestamp Disclosure, Dangerous JavaScript Functions, and missing or invalid security headers.
- These are automated scan alerts and require manual validation before being treated as exploitable vulnerabilities.
- Evidence: `zap-run.txt`, `zap-baseline.json`, `zap-baseline.html`.
