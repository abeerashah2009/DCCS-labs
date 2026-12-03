# Mini Report on Compliance - Findings Summary

Assessment date: 2026-12-03
Environment: Ubuntu 24.04.5, containerised mock CDE

| Requirement | Control | Result | Evidence |
|---|---|---|---|
| 12.5.2 | CDE scope documented | In Place | 01-scope.md |
| 11.4.5 | Segmentation tested | In Place | 03-segmentation-oos-to-db.txt, 04-segmentation-negative-test.txt, 05-segmentation-restored.txt |
| 2.2 | OS hardening assessment | Partial - findings open | 04-oscap-results.xml, 04-lynis-report.dat |
| 11.3 | Vulnerability scanning | Tested - findings open | 05-trivy-postgres.txt, 05-trivy-nginx.txt, 05-trivy-python.txt |
| 4.2.1 | TLS configuration | Remediated and verified | 06-tls-status.txt, 06-sslscan-after.txt, 06-testssl-after.txt |
| 3.2 / 3.5 | PAN protection at rest | NOT IN PLACE | 07-pan-findings.txt, 07-db-dump.sql |
| 3.3.1 | Prohibited SAD/CVV storage | NOT IN PLACE | 07-sad-finding.txt, 07-db-dump.sql |
| 10 | Audit logging rules and event test | In Place - tested | 08-audit-rules.txt, 08-audit-event.txt |

## Key findings requiring remediation

1. Requirement 3.3.1: CVV values are present in the mock database. Sensitive authentication data must not be retained after authorisation.
2. Requirements 3.2 / 3.5: Valid PANs were discovered in the database dump and application log. Stored PAN must be protected using an approved method.
3. Requirement 2.2: OpenSCAP and Lynis identified host hardening gaps that require review and remediation.
4. Vulnerability management: Trivy identified HIGH and CRITICAL vulnerabilities in the assessed container images. Remediation and rescanning are required.

## Assessment limitations

- This is a lab assessment, not a PCI DSS certification or formal Report on Compliance.
- The host runs Ubuntu 24.04.5; the LMS reference environment specifies Ubuntu 22.04.
- Greenbone live scanning was skipped and documented separately.
- The Trivy results cover the three assessed container images; a separate host vulnerability scan was not performed.
- TLS 1.0 and 1.1 were not offered by the baseline scanner tests; the final Nginx configuration was restricted to TLS 1.2 and TLS 1.3 and verified.
