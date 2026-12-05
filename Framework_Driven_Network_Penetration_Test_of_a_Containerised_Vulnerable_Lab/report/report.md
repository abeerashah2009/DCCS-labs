% Internal Network Penetration Test - Lab Report
% Tester: ubuntu
% 2026-12-05

# 1. Executive Summary

The assessment identified critical security weaknesses in the isolated lab network. The vsftpd 2.3.4 backdoor allowed root-level compromise of 172.28.0.10. SQL injection in DVWA exposed database contents, while weak SSH credentials and anonymous SMB access created additional risks.

# 2. Scope and Methodology

This assessment followed PTES phases and the NIST SP 800-115 four-phase model: Planning, Discovery, Attack and Reporting. Findings are mapped to MITRE ATT&CK techniques.

Authorised scope: 172.28.0.0/24.

# 3. Discovery Results

Target A: 172.28.0.10 - 25 open TCP ports identified.
Target B: 172.28.0.20 - HTTP port 80 identified.
Services included FTP, SSH, SMB, HTTP, MySQL and other legacy services.

# 4. Findings

| ID | Finding | Severity | Evidence |
|---|---|---|---|
| F1 | vsftpd 2.3.4 backdoor | Critical | Root Meterpreter session confirmed |
| F2 | DVWA SQL injection | High | sqlmap confirmed injectable parameter and database access |
| F3 | Weak SSH credential | High | msfadmin credential independently verified |
| F4 | Anonymous SMB share access | Medium | Anonymous access to tmp share confirmed |
| F5 | Outdated Samba 3.0.20 | High | Service version identified |

# 5. Proof of Exploitation

## 5.1 vsftpd Backdoor - ATT&CK T1210

Metasploit successfully triggered the vsftpd 2.3.4 backdoor on 172.28.0.10. Meterpreter getuid returned root, and the shell confirmed uid=0(root).

## 5.2 SQL Injection - ATT&CK T1190

sqlmap confirmed SQL injection in the DVWA id parameter. Database enumeration and users table extraction were successful.

## 5.3 Weak SSH Credential - ATT&CK T1110

The msfadmin username and password were independently verified using sshpass. Hydra itself could not negotiate the legacy SSH algorithms, so its SSH attack result is not claimed as successful.

## 5.4 SMB Enumeration - ATT&CK T1135

Anonymous SMB enumeration identified WORKGROUP and shares including tmp, opt, IPC$ and ADMIN$. Anonymous listing of tmp was successful.

# 6. Recommendations

1. Immediately replace vsftpd 2.3.4 with a supported, patched FTP service or disable FTP.
2. Upgrade Samba and disable SMB1 and anonymous share access.
3. Use parameterised SQL queries and validate all user input.
4. Replace weak and default passwords with unique strong credentials; enforce SSH key authentication.
5. Restrict MySQL access to trusted application hosts and firewall unnecessary ports.
6. Segment internal services and monitor authentication and network activity.

# 7. Conclusion

The assessment demonstrated that legacy services and weak application controls can result in serious compromise, including root access and database exposure. Residual risk remains until the identified issues are remediated. A retest should be performed after remediation, ideally within 2-4 weeks, to confirm that vulnerabilities have been resolved.
