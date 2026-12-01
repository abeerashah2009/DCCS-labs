# Incident Report - Lab IR-001

## 1. Summary
An isolated Docker security lab was assessed for web, authentication, and FTP vulnerabilities; SQL injection was detected, while a successful vsftpd compromise and host-level attacker artefact were not verified.

## 2. Timeline (identification)
- Recon: Nmap identified Metasploitable services including FTP port 21, SSH 22 and HTTP 80; Nikto reported web-server findings.
- Exploitation vector 1 (web): SQL injection testing against Juice Shop `/rest/products/search` parameter `q` identified a SQLi vulnerability; the login bypass was also tested.
- Exploitation vector 2 (auth): A custom CSRF-aware DVWA login test confirmed a successful DVWA authentication test (credential withheld). Hydra success was not verified.
- Exploitation vector 3 (service): Metasploitable exposed vsftpd 2.3.4 on TCP 21. Metasploit's check indicated a potentially vulnerable banner, but no root shell or port 6200 listener was verified.

## 3. Detection
- Network (Suricata): `LAB SQLi UNION in query` fired once for traffic to 172.30.0.30:3000.
- Host (auditd): The `tmp_writes` rule recorded creation of `/tmp/ir_test_marker` on the analysis host.
- Victim IOC: `/tmp/attacker_note.txt` was not found on 172.30.0.20; port 6200 was not listening.

## 4. Containment
Inserted DOCKER-USER DROP rules for TCP ports 21 and 6200 destined for 172.30.0.20. Both rules were confirmed at the top of the chain.

## 5. Eradication
Checked for and removed `/tmp/attacker_note.txt` if present; post-removal verification confirmed the file was absent.

## 6. Recovery
Restarted the Metasploitable container and confirmed it returned to running state. The internal FTP banner check returned no output, so FTP service recovery remains unverified.

## 7. Lessons Learned / Recommendations
- SQL injection: Use parameterized queries, input validation, and least-privilege database accounts.
- Brute force: Apply rate limiting, account lockout controls, MFA, and monitoring for repeated failed logins.
- vsftpd: Remove or upgrade the vulnerable vsftpd 2.3.4 service, disable unnecessary FTP access, and use secure alternatives such as SFTP.
- Detection engineering: Use Suricata signatures and threshold-based alerts to identify suspicious traffic while reducing alerts from isolated login failures.
- Host monitoring: Retain auditd rules and investigate unexpected file writes and process execution.
