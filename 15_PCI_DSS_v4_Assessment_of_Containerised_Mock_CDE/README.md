# PCI DSS v4.0 Assessment of a Containerised Mock Cardholder Data Environment

## Project Overview

This project demonstrates a practical security assessment of a containerised mock Cardholder Data Environment (CDE), aligned with selected PCI DSS v4.0 requirements.

The assessment covers:

- CDE construction and component scoping
- Docker network segmentation testing
- Linux security configuration assessment
- Container image vulnerability scanning
- TLS configuration assessment and remediation
- PAN discovery using the Luhn algorithm
- Sensitive Authentication Data (SAD) discovery
- Linux audit logging
- Evidence collection and a Mini Report on Compliance (ROC) summary

**Assessment date:** 3 December 2026
**Host operating system:** Ubuntu 24.04.5 LTS
**Container platform:** Docker Engine
**Assessment type:** Educational mock assessment

This is a learning and demonstration project. It is not a formal PCI DSS certification or an independent Qualified Security Assessor (QSA) assessment.

---

## 1. Environment and Architecture

### Host environment

| Component | Version / Configuration |
|---|---|
| Operating system | Ubuntu 24.04.5 LTS |
| Docker Engine | 29.10.1 |
| Docker Compose | 5.8.1 |
| OpenSCAP | 1.3.9 |
| Trivy | 0.69.3 |
| Lynis | 3.1.1 |
| Python | 3.12 |
| PostgreSQL container | PostgreSQL 15 Alpine |
| Nginx container | Nginx 1.27 Alpine |
| API container | Python 3.11 Alpine |

### Mock CDE components

| Container | Image | Purpose | Network |
|---|---|---|---|
| cde-web | nginx:1.27-alpine | HTTPS payment frontend | CDE |
| cde-api | python:3.11-alpine | Mock transaction application | CDE |
| cde-db | postgres:15-alpine | Mock cardholder database | CDE |
| oos-marketing | nginx:1.27-alpine | Out-of-scope marketing service | OOS |

### Network configuration

- CDE network: `cde_cde-net`
- Out-of-scope network: `cde_oos-net`
- Mock HTTPS frontend: host port `18443`
- Mock PostgreSQL: host port `15432`

The mock marketing service was placed on a separate Docker network. Segmentation was tested from the out-of-scope container against the CDE database.

The host ports were selected to avoid conflicts with existing host services.

---

## 2. Task 1 — Build the Mock CDE

Created a containerised environment consisting of:

1. Nginx HTTPS frontend
2. Python API container
3. PostgreSQL database
4. Separate marketing container

The Compose configuration defines separate CDE and out-of-scope networks.

The frontend was tested using HTTPS, and the database was checked for successful initialization and sample records.

**Evidence:** `evidence/task1-build-verification.txt`

Main configuration:
- `cde/docker-compose.yml`
- `cde/nginx.conf`
- `cde/initdb.sql`
- `cde/app-transactions.log`

---

## 3. Task 2 — CDE Scoping

Documented the components that store, process, transmit, or connect to the mock cardholder data environment.

### In-scope components

- `cde-web`
- `cde-api`
- `cde-db`

### Out-of-scope component

- `oos-marketing`

The marketing service was assigned a separate network. Its access to the CDE database was tested rather than assumed to be isolated.

**Related requirement:** PCI DSS Requirement 12.5.2

**Evidence:** `evidence/01-scope.md`

---

## 4. Task 3 — Network Segmentation Testing

Used Nmap to test network reachability between the out-of-scope marketing service and the CDE database.

Testing included:

1. Initial segmentation test.
2. Deliberate negative test by temporarily connecting the marketing container to the CDE network.
3. Restoration of the original network separation.
4. Final verification that the marketing container was isolated again.

The initial and restored tests showed the database port as filtered. The deliberate negative test demonstrated that connectivity became possible when the marketing container was attached to the CDE network.

**Related requirement:** PCI DSS Requirement 11.4.5

**Evidence:**
- `evidence/02-nmap-host.txt`
- `evidence/03-segmentation-oos-to-db.txt`
- `evidence/04-segmentation-negative-test.txt`
- `evidence/05-segmentation-restored.txt`

---

## 5. Task 4 — Operating System Security Assessment

### OpenSCAP

Used OpenSCAP with the CIS Level 1 Server profile for Ubuntu 24.04.

Benchmark source:
- SCAP Security Guide 0.1.83
- Ubuntu 24.04 datastream
- Profile: `xccdf_org.ssgproject.content_profile_cis_level1_server`

Assessment results:

| Result | Count |
|---|---:|
| Passed | 224 |
| Failed | 143 |
| Not applicable | 41 |
| Not selected | 240 |
| Total | 648 |

OpenSCAP score: **59.644066%**

Exit code: 2, indicating failed security checks were present.

### Lynis

Lynis system audit completed with a hardening index of **63**.

The results identify areas requiring further host hardening.

**Related requirement:** PCI DSS Requirement 2.2

**Evidence:**
- `evidence/04-oscap-results.xml`
- `evidence/04-oscap-report.html`
- `evidence/04-oscap-console.txt`
- `evidence/04-openscap-status.txt`
- `evidence/04-oscap-build.txt`
- `evidence/04-lynis-report.dat`

**Limitation:** Ubuntu 24.04.5 was assessed because that was the available host. The Ubuntu 22.04 benchmark specified in the LMS reference instructions was not used.

---

## 6. Task 5 — Container Vulnerability Assessment

Used Trivy 0.69.3 to scan the three local container images.

Severity filter: HIGH and CRITICAL.

### Results

| Image | HIGH | CRITICAL | Total |
|---|---:|---:|---:|
| PostgreSQL 15 Alpine | 39 | 1 | 40 |
| Nginx 1.27 Alpine | 77 | 3 | 80 |
| Python 3.11 Alpine | 25 | 0 | 25 |
| **Combined** | **141** | **4** | **145** |

The PostgreSQL scan was also exported as JSON and validated.

The findings require remediation and follow-up scanning. The images were not considered vulnerability-free.

### Greenbone / OpenVAS

The optional Greenbone live scan was skipped because feed synchronisation and scanner configuration were not completed.

No Greenbone scan results are claimed.

**Related requirement:** PCI DSS Requirement 11.3

**Evidence:**
- `evidence/05-trivy-postgres.txt`
- `evidence/05-trivy-postgres.json`
- `evidence/05-trivy-nginx.txt`
- `evidence/05-trivy-python.txt`
- `evidence/05-trivy-images.txt`
- `evidence/05-image-inventory.txt`
- `evidence/05-trivy-version.txt`
- `evidence/05-scan-status.txt`
- `evidence/05-greenbone-status.txt`

---

## 7. Task 6 — TLS and Cryptography Assessment

Used:
- sslscan
- testssl.sh

Target: Mock CDE Nginx frontend on host port `18443`.

### Initial assessment

The baseline scanner tests reported:

- TLS 1.0: Not offered
- TLS 1.1: Not offered
- TLS 1.2: Offered
- TLS 1.3: Not offered

The baseline tests did not demonstrate that TLS 1.0 or TLS 1.1 was negotiable.

### Configuration improvement

Updated the Nginx configuration to permit TLS 1.2 and TLS 1.3 only.

The TLS 1.2 cipher list was restricted to ECDHE-RSA AES-GCM suites.

The web container was recreated to ensure the updated bind-mounted configuration was applied.

### Final verification

- TLS 1.0: Disabled
- TLS 1.1: Disabled
- TLS 1.2: Enabled
- TLS 1.3: Enabled
- Strong TLS cipher suites observed
- HTTPS endpoint returned HTTP 200
- Nginx configuration test passed

**Related requirement:** PCI DSS Requirement 4.2.1

**Evidence:**
- `evidence/06-sslscan-before.txt`
- `evidence/06-sslscan-after.txt`
- `evidence/06-testssl-before.txt`
- `evidence/06-testssl-after.txt`
- `evidence/06-tls-status.txt`

---

## 8. Task 7 — Cardholder Data Discovery

Developed a Python PAN discovery scanner at:

`scripts/pan_scan.py`

### Scanner capabilities

- Reads supplied files.
- Detects candidate digit sequences between 13 and 19 digits.
- Supports spaces and hyphens as separators.
- Normalises candidate PANs.
- Validates candidates using the Luhn checksum algorithm.
- Masks valid PANs, showing only the first six and last four digits.
- Reports the number of distinct valid PANs.

### Assessment result

The scanner identified:

- Two valid PAN occurrences in the API log.
- Three valid PAN occurrences in the database dump.
- Three distinct valid PANs overall.

The invalid test numbers were excluded.

Final scanner summary:

`DISTINCT_VALID_PANS=3`

### Sensitive Authentication Data finding

The database assessment detected a CVV field and confirmed that CVV values were present for all three mock customer records.

This represents a serious Requirement 3.3.1 finding. Sensitive authentication data must not be retained after authorisation.

### Public repository data protection

The original raw PAN/CVV-bearing exports are retained locally for assessment purposes and excluded from public Git tracking.

The source fixtures have been replaced with redacted post-assessment examples. The original discovery results remain documented in the masked findings report.

**Related requirements:** PCI DSS Requirements 3.2, 3.3.1 and 3.5

**Evidence:**
- `evidence/07-pan-findings.txt`
- `evidence/07-sad-finding.txt`

Raw local exports:
- `evidence/07-api-log.txt`
- `evidence/07-db-dump.sql`

These raw exports are excluded from Git.

---

## 9. Task 8 — Audit Logging and ROC Summary

Confirmed that the Linux auditd service was active.

Added audit rules for:
- `/etc/shadow`
- `/etc/passwd`
- `/home`

Rule keys:
- `pci_auth`
- `pci_files`

Loaded the rules using `augenrules` and verified them with `auditctl`.

Generated a test file at `/home/test-pci-evidence-file` and used `ausearch` to confirm that the audit event was recorded with the `pci_files` key.

### Audit evidence

- `evidence/08-audit-rules.txt`
- `evidence/08-audit-event.txt`

### Mini Report on Compliance

Created an assessment summary:

`evidence/00-roc-summary.md`

### Evidence integrity

Created a SHA-256 manifest for the shareable evidence files:

`evidence/MANIFEST.sha256`

All listed checksums were verified successfully.

**Related requirements:** PCI DSS Requirements 10 and 12

---

## 10. Project Structure

```text
15_PCI_DSS_v4_Assessment_of_Containerised_Mock_CDE/
├── README.md
├── .gitignore
├── validate.sh
├── cde/
│   ├── app-transactions.log
│   ├── certs/
│   │   └── server.crt
│   ├── docker-compose.yml
│   ├── initdb.sql
│   └── nginx.conf
├── scripts/
│   └── pan_scan.py
├── scap/
│   └── scap-security-guide-0.1.83.tar.bz2
└── evidence/
    ├── 00-roc-summary.md
    ├── 01-scope.md
    ├── 02-nmap-host.txt
    ├── 03-segmentation-oos-to-db.txt
    ├── 04-*
    ├── 05-*
    ├── 06-*
    ├── 07-pan-findings.txt
    ├── 07-sad-finding.txt
    ├── 08-audit-rules.txt
    ├── 08-audit-event.txt
    ├── task1-build-verification.txt
    └── MANIFEST.sha256
```

Raw sensitive exports and the private TLS key are excluded from Git.

The `validate.sh` file is a local validation helper and is not part of the public repository.

---

## 11. Validation Results

The final assessment validation checked:

- Task 1: CDE containers running.
- Task 2: Scope documentation present.
- Task 3: Segmentation evidence present.
- Task 4: OpenSCAP and Lynis evidence present.
- Task 5: Trivy reports and JSON validation present.
- Task 6: TLS 1.2 and TLS 1.3 verification evidence present.
- Task 7: Three distinct valid PANs detected and SAD finding recorded.
- Task 8: Audit event and rules verified.
- ROC summary and evidence manifest present.
- SHA-256 checksums valid.
- Python scanner syntax valid.
- Editable source files free of trailing whitespace.

All ten final validation checks passed.

---

## 12. Outstanding Security Findings

The assessment identified issues that must not be mistaken for full compliance:

1. CVV values were present in the original mock database.
2. PAN values were present in the original mock database and application logs.
3. OpenSCAP reported 143 failed checks.
4. Lynis reported a hardening index of 63.
5. Trivy identified 145 HIGH and CRITICAL findings across the three images.
6. Greenbone live scanning was not performed.

The findings are documented for remediation and future reassessment.

---

## 13. Security and Assessment Limitations

- This is an educational mock CDE, not a production payment environment.
- No real payment-card data should be used.
- The raw Task 7 exports contain mock sensitive data and must not be published.
- The private TLS key is excluded from Git.
- The included public repository fixtures are redacted post-assessment examples.
- The existing running containers were created before the source fixtures were sanitised.
- Recreating the environment from the redacted fixtures will not reproduce the original PAN/CVV discovery results.
- The mock database password is for lab use only and must never be reused in production.
- The assessment does not establish PCI DSS certification.

---

## Conclusion

This project demonstrates a practical security assessment workflow for a containerised mock CDE.

It covers environment construction, scoping, network segmentation, operating system hardening, vulnerability scanning, TLS verification, cardholder data discovery, audit logging, evidence integrity and compliance reporting.

The assessment successfully verified the implemented controls while identifying security gaps requiring remediation.

The evidence and findings provide a documented baseline for further security improvement and reassessment.
