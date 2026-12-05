# Finding F-001: SQL Injection in DVWA sqli module

- WSTG reference: WSTG-INPV-05 (Testing for SQL Injection)
- PTES phase: Exploitation / Reporting
- Target: http://127.0.0.1:8080/vulnerabilities/sqli/
- Parameter: id (GET)
- CVSS v3.1: CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N = 8.1 (High)

## Description
The id parameter is concatenated into a SQL query without parameterisation.
An authenticated attacker can inject SQL to read database records,
including the users table containing password hashes.

## Proof of Concept
Authenticated DVWA SQL injection was manually verified.
SQLmap identified MariaDB and successfully dumped the dvwa.users table.

## Impact
Disclosure and potential modification of application data, including credential exposure.

## Remediation
Use parameterised queries and prepared statements.
Apply least-privilege database accounts.
Validate and canonicalise input server-side.
