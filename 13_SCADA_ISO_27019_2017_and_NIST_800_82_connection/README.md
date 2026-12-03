

# SCADA / ICS Security – ISO 27019 and NIST SP 800-82

## Lab Overview

**Objective:** Implement and verify security controls in a simulated SCADA/ICS environment.

**Environment:**
- Ubuntu 24.04
- Docker
- Python 3.12
- PyModbus 3.6.9
- Nmap
- TShark
- Open Policy Agent (OPA) 0.68.0

## Network Details

| Component | IP Address |
|---|---|
| OpenPLC | 172.30.0.10 |
| Conpot | 172.30.0.20 |
| HMI | 172.30.0.2 |
| OT Network | 172.30.0.0/24 |
| HMI Network | 172.31.0.0/24 |

## Task 1 – OpenPLC and HMI

- Built and deployed OpenPLC Docker image.
- Created the HMI polling script.
- Connected HMI to the OT network.
- Tested Modbus coils and holding registers.
- Verified PLC communication.

**File:** `hmi/hmi_poll.py`

**Evidence:** `evidence/task1_openplc_hmi.txt`

## Task 2 – Conpot Honeypot

- Deployed Conpot ICS honeypot.
- Connected Conpot to the OT network.
- Verified Modbus TCP service on port 5020.
- Checked container logs and connectivity.

**Evidence:** `evidence/task2_conpot.txt`

## Task 3 – Network Discovery

- Performed Nmap service discovery.
- Identified PLC and Conpot services.
- Used Modbus and S7 discovery scripts.
- Saved discovered assets in JSON format.

**File:** `inventory/discovered.json`

**Evidence:** `evidence/task3_nmap_scan.txt`

## Task 4 – Modbus Write Attack

- Created a Modbus write-testing script.
- Tested coil and holding-register modifications.
- Verified modified values through HMI.
- Confirmed successful write operations.

**File:** `attack/modbus_write.py`

**Evidence:** `evidence/task4_modbus_attack.txt`

## Task 5 – Traffic Capture and Detection

- Captured Modbus traffic using TShark.
- Analysed Modbus function codes.
- Detected write operations.
- Configured a write-flood detection script.
- Verified alert generation.

**Files:**
- `pcaps/attack.pcap`
- `detect/detect_writes.sh`

**Evidence:** `evidence/task5_tshark_detection.txt`

## Task 6 – Network Hardening

- Removed the PLC host Modbus port mapping.
- Restricted PLC web access to localhost.
- Verified host access to port 502 was blocked.
- Verified authorized HMI connectivity.
- Tested unauthorized network access.

**File:** `inventory/controls.json`

**Evidence:** `evidence/task6_hardening.txt`

**Note:** These tests verify network-level access restrictions, not application-level read-only Modbus permissions.

## Task 7 – OPA/Rego Policy

- Installed OPA version 0.68.0.
- Created SCADA security policy using Rego.
- Checked NIST SP 800-82 control references.
- Checked ISO 27019 control references.
- Verified mandatory controls.
- Tested compliant and non-compliant inventories.

**Files:**
- `policy/scada.rego`
- `policy/opa`

**Evidence:** `evidence/task7_opa_policy.txt`

## Final Verification

Run:

```bash
./validate.sh
```

**Verified checks:**
- PLC running
- Conpot running
- Conpot Modbus service reachable
- Network discovery inventory available
- Modbus write detection working
- Authorized HMI connectivity
- Host Modbus access blocked
- OPA policy validation successful
- Policy violation detection successful

**Final Result:** All validation checks passed.

**Evidence:** `evidence/final_validation.txt`

## Project Structure

```text
13_SCADA_ISO_27019_2017_and_NIST_800_82_connection/
├── attack/
├── detect/
├── evidence/
├── hmi/
├── inventory/
├── pcaps/
├── policy/
├── validate.sh
└── README.md
```

## Conclusion

Successfully completed the SCADA/ICS security implementation, including PLC deployment, honeypot monitoring, network discovery, Modbus attack testing, traffic analysis, network hardening, and automated policy validation.
