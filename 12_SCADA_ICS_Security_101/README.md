# SCADA / ICS Security 101

## Lab Overview

This lab demonstrates practical security risks in Industrial Control Systems (ICS) and Supervisory Control and Data Acquisition (SCADA) environments.

The practical exercises cover:

- OpenPLC deployment
- Modbus TCP simulator configuration
- Modbus service discovery with Nmap
- Cleartext Modbus traffic capture using TShark
- Modbus register and coil manipulation using Metasploit
- Conpot ICS honeypot deployment and monitoring
- Docker network segmentation using host firewall rules

## Environment

- Operating System: Ubuntu 24.04
- Container Platform: Docker
- Network: `scadanet`
- Docker subnet: `172.30.0.0/24`
- Gateway: `172.30.0.1`
- Python: 3.12
- Modbus library: PyModbus 3.6.9
- Network discovery: Nmap
- Packet analysis: TShark
- Exploitation testing: Metasploit Framework
- Honeypot: Conpot

### Lab Network Layout

| Component | IP Address | Service |
|---|---|---|
| OpenPLC | 172.30.0.10 | TCP 8080, 502 |
| Modbus Simulator | 172.30.0.20 | TCP 502 |
| Conpot Honeypot | 172.30.0.30 | TCP 5020 |
| Engineering Workstation | 172.30.0.50 | Authorized source |

All published host ports were bound to localhost where configured.

## Task 1 – Deploy OpenPLC

Deployed OpenPLC using the available `tuttas/openplc_v3` Docker image because the originally specified image was unavailable.

Verified:

- OpenPLC container started successfully.
- Web interface responded with HTTP 200.
- Modbus TCP port accepted connections.
- Container was connected to the isolated `scadanet` network.

Evidence: `evidence/task-01-openplc.txt`

## Task 2 – Configure Modbus Simulator

Created a Python-based Modbus TCP simulator using PyModbus 3.6.9.

Files:

- `pump_sim.py`
- `Dockerfile.sim`

Initial simulated values:

- Holding Register 0: 1500
- Holding Register 1: 40
- Pump Coil: OFF
- Valve Coil: OFF

Built the Docker image `pump-sim:1.0` and deployed the simulator at `172.30.0.20`.

Verified Modbus connectivity and successfully read holding registers and coils.

Evidence: `evidence/task-02-modbus-simulator.txt`

## Task 3 – Modbus Discovery with Nmap

Performed Modbus TCP port discovery against the simulator.

Verified:

- TCP port 502 was open.
- The Modbus service was reachable.
- A direct PyModbus client successfully communicated with Unit ID 1.
- Holding register values were returned successfully.

Note: Nmap confirmed the open Modbus port, while the Unit ID was independently verified using PyModbus.

Evidence: `evidence/task-03-nmap-discovery.txt`

## Task 4 – Capture Modbus Traffic with TShark

Captured Modbus TCP communication and inspected the packet capture.

Performed register read and write operations and verified the traffic using the Modbus protocol filter.

Observed:

- Function Code 3: Read Holding Registers
- Function Code 6: Write Single Register
- Register address: 0
- Written value: 2200 decimal
- Hexadecimal value: `0x0898`

This demonstrated that Modbus TCP communication exposed control values in cleartext.

Evidence:

- `evidence/modbus.pcap`
- `evidence/task-04-tshark.txt`
- `evidence/tshark-capture.log`

## Task 5 – Modbus Testing with Metasploit

Used the Metasploit `auxiliary/scanner/scada/modbusclient` module.

Read operation:

- Target: `172.30.0.20`
- Port: `502`
- Unit Number: `1`
- Action: `READ_REGISTERS`
- Data Address: `0`
- Number of registers: `2`

The simulator returned:

- Register 0: 2200
- Register 1: 40

Write operations:

- Changed pump and valve coils to ON.
- Wrote 65535 to holding register 0.

Independent PyModbus verification confirmed:

- Pump Coil: ON
- Valve Coil: ON
- Holding Register 0: 65535

Resource files:

- `msf_read.rc`
- `msf_attack.rc`

Evidence:

- `evidence/task-05-metasploit-read.txt`
- `evidence/task-05-metasploit-attack.txt`
- `evidence/task-05-verification.txt`

## Task 6 – Deploy Conpot ICS Honeypot

Deployed the Conpot honeypot using the default template.

Verified:

- Container started successfully.
- Modbus protocol initialized.
- Conpot started its Modbus service on TCP port 5020 inside the container.
- Nmap confirmed TCP port 5020 was open.
- Conpot recorded a Modbus session from `172.30.0.2`.
- Connection and disconnection events appeared in the logs.

The honeypot provided visibility into suspicious access attempts against an industrial service.

Evidence: `evidence/task-06-conpot.txt`

## Task 7 – Host Firewalling and Network Segmentation

Implemented an allowlist policy using the Docker `DOCKER-USER` iptables chain.

Firewall policy:

1. Allow TCP port 502 from engineering workstation `172.30.0.50` to simulator `172.30.0.20`.
2. Drop other TCP connections to port 502 on the simulator.

The initial rules did not affect Docker bridge traffic because bridge netfilter was not enabled. Loaded `br_netfilter` and enabled:

`net.bridge.bridge-nf-call-iptables=1`

Verification results:

| Test | Result |
|---|---|
| Before firewall | Port 502 open |
| Unauthorized scanner | Port 502 filtered |
| Engineering IP 172.30.0.50 | Port 502 open |
| Metasploit read after firewall | Connection timeout |
| Firewall ACCEPT rule | Verified |
| Firewall DROP rule | Verified |

The firewall counters confirmed that both allow and drop rules were processing packets.

Evidence:

- `evidence/task-07-firewall.txt`
- `evidence/task-07-metasploit-blocked.txt`

## Security Findings

### Modbus TCP Security

Modbus TCP does not provide built-in authentication or encryption. An attacker with network access can potentially read and modify industrial registers and coils.

### Network Discovery

Nmap can identify exposed Modbus services and help map industrial network assets.

### Cleartext Communication

TShark demonstrated that Modbus register values can be observed in packet captures.

### Unauthorized Control Operations

Metasploit demonstrated how standard Modbus functions can be used to modify simulated control values.

### Honeypot Monitoring

Conpot recorded connections to its Modbus service and provided useful visibility into scanning activity.

### Network Segmentation

Restricting access to Modbus TCP through firewall allowlists reduced unauthorized network access while preserving access for the designated engineering workstation.

## Final Conclusion

This lab demonstrated an end-to-end ICS security workflow:

1. Deploy industrial control services.
2. Discover exposed Modbus services.
3. Inspect unencrypted industrial traffic.
4. Test unauthorized control operations.
5. Monitor suspicious activity using an ICS honeypot.
6. Enforce network segmentation using Docker firewall controls.

The practical findings highlight the importance of network isolation, strict access control, continuous monitoring, and secure industrial network architecture.

## Evidence Directory

All task evidence is stored in the `evidence/` directory, including terminal outputs, packet captures, and verification records.

## Project Files

- `pump_sim.py` – Modbus simulator
- `Dockerfile.sim` – Simulator Docker image definition
- `msf_read.rc` – Metasploit read resource script
- `msf_attack.rc` – Metasploit write resource script
- `discovery.txt` – Discovery output
- `evidence/` – Task evidence and packet capture
