
# SCADA Prevention and Detection - Hands-on Approach

## Overview

This lab demonstrates the setup of a simulated Modbus/TCP industrial control system (ICS), normal HMI communication, Modbus reconnaissance, unauthorized write activity, network traffic capture, intrusion detection, protocol analysis, and honeypot interaction.

The environment uses Docker containers and security tools on an isolated Docker network.

## Lab Environment

| Component | Version / Configuration |
|---|---|
| Operating System | Ubuntu 24.04.5 LTS |
| Python | 3.12.3 |
| PyModbus | 3.6.9 |
| Docker | 29.9.0 |
| Nmap | 7.94SVN |
| TShark | 4.2.2 |
| Suricata | 7.0.3 |
| Zeek | 8.0.12 |
| Docker Network | scada-net |
| Network Subnet | 172.30.0.0/24 |

## Network Architecture

| Component | Container / Process | IP Address | Modbus Port |
|---|---|---|---|
| PLC Simulator | plc | 172.30.0.10 | 5020 |
| Conpot Honeypot | conpot | 172.30.0.20 | 5020 |
| HMI Poller | Python process | Docker host | Client |

The PLC and Conpot honeypot are connected to the Docker network `scada-net`.

**Note:** This lab environment uses TCP port 5020 for Modbus/TCP. The Conpot image also starts its Modbus service on port 5020 by default.

## Project Structure

```text
14_SCADA_Prevention_and_Detection_Hands_on_Approach/
├── evidence/
│   ├── setup_prerequisites.txt
│   ├── task1_plc.txt
│   ├── task2_baseline.txt
│   ├── task3_modbus_recon.txt
│   ├── task3_service_scan.txt
│   ├── task4_attack.txt
│   ├── task5_suricata.txt
│   ├── task6_zeek.txt
│   └── task7_conpot.txt
├── pcaps/
│   └── attack.pcap
├── scripts/
│   ├── attack_write.py
│   ├── hmi_poll.py
│   ├── plc_read.py
│   └── plc_server.py
├── suricata/
│   ├── rules/
│   │   └── scada.rules
│   └── suricata.yaml
├── zeek-logs/
│   ├── modbus-port.zeek
│   ├── conn.log
│   ├── modbus.log
│   └── packet_filter.log
└── README.md
```

## Task 1 - Modbus/TCP PLC Simulator

A simulated PLC was deployed using Python and PyModbus.

PLC network details:

- IP address: `172.30.0.10`
- TCP port: `5020`
- Docker network: `scada-net`

Initial PLC data:

- Coils: `[True, False, ...]`
- Holding registers: `[42, 80, 0, ...]`

The PLC simulator provides Modbus/TCP communication for the HMI and security testing activities.

Evidence: `evidence/task1_plc.txt`

## Task 2 - Legitimate HMI Baseline Traffic

A Python HMI polling script was used to simulate normal industrial communication.

Script:

```bash
.venv/bin/python scripts/hmi_poll.py 172.30.0.10
```

The HMI reads:

- Holding register 0 for the tank level.
- Coil 0 for the pump state.

The polling interval is two seconds.

Observed baseline values:

```text
tank_level=42  pump_on=True
```

The HMI poller was running as a background process during the lab.

Evidence: `evidence/task2_baseline.txt`

## Task 3 - Modbus Network Reconnaissance

Nmap was used to identify the Modbus service port on the PLC.

Modbus discovery:

```bash
sudo nmap -p 5020 \
  --script modbus-discover \
  --script-args=modbus-discover.aggressive=true \
  172.30.0.10
```

Service detection:

```bash
sudo nmap -sV -p 5020 172.30.0.10
```

Observed result:

```text
5020/tcp open zenginkyo-1
```

Nmap identified the port as open but could not identify a definitive service version.

Evidence:

- `evidence/task3_modbus_recon.txt`
- `evidence/task3_service_scan.txt`

## Task 4 - Unauthorized Modbus Write Simulation

An authorized write simulation was performed against the isolated PLC.

Script:

```bash
.venv/bin/python scripts/attack_write.py 172.30.0.10
```

The script performed:

1. Function Code 5 (Write Single Coil) to set coil 0 to `False`.
2. Function Code 6 (Write Single Register) to write `999` to holding register address 1.
3. Read-back verification of the modified values.

Verified PLC state:

```text
Coils: [False, False]
Holding registers: [42, 999]
```

Network traffic was captured in:

```text
pcaps/attack.pcap
```

The capture contains 76 packets.

Modbus packet verification:

```bash
sudo tshark -r pcaps/attack.pcap \
  -d tcp.port==5020,mbtcp \
  -Y 'modbus.func_code == 5 || modbus.func_code == 6' \
  -T fields -e modbus.func_code | sort | uniq -c
```

Verified write packets:

```text
2  5
2  6
```

Evidence: `evidence/task4_attack.txt`

## Task 5 - Suricata Modbus Attack Detection

Suricata 7.0.3 was configured to inspect Modbus traffic on TCP port 5020.

Custom rules were created for:

- Function Code 5: Write Single Coil.
- Function Code 6: Write Single Register.
- Function Code 15: Write Multiple Coils.
- Function Code 16: Write Multiple Registers.
- Function Code 43: Read Device Identification.

The rules are stored in:

```text
suricata/rules/scada.rules
```

The configuration is stored in:

```text
suricata/suricata.yaml
```

The PCAP was replayed offline:

```bash
sudo suricata -k none \
  -c suricata/suricata.yaml \
  -r pcaps/attack.pcap
```

Verified alerts:

```text
1000001 SCADA Modbus Write Single Coil (FC5)
1000002 SCADA Modbus Write Single Register (FC6)
```

The alerts were written to `eve.json` in the lab directory.

Evidence: `evidence/task5_suricata.txt`

## Task 6 - Zeek Modbus Protocol Hunting

Zeek 8.0.12 was used to analyze the captured Modbus traffic.

A custom script registers the Modbus analyzer for TCP port 5020:

```text
zeek-logs/modbus-port.zeek
```

The PCAP was replayed with checksum validation disabled:

```bash
cd zeek-logs
/opt/zeek/bin/zeek -C -r ../pcaps/attack.pcap modbus-port.zeek
```

The `-C` option was necessary because the captured packets had checksum issues that otherwise caused Zeek to discard packets.

Modbus logs were generated in:

```text
zeek-logs/modbus.log
```

Verified write operations:

```text
2 WRITE_SINGLE_COIL
2 WRITE_SINGLE_REGISTER
```

Evidence: `evidence/task6_zeek.txt`

## Task 7 - Conpot ICS Honeypot

The Conpot ICS honeypot was deployed as a Docker container on `scada-net`.

Container:

```text
Name: conpot
IP: 172.30.0.20
Modbus TCP port: 5020
```

The container was started using the image's default command:

```bash
sudo docker run -d \
  --name conpot \
  --network scada-net \
  --ip 172.30.0.20 \
  honeynet/conpot:latest
```

The Conpot logs confirmed that the Modbus protocol was enabled and its server started on port 5020.

Port verification:

```bash
sudo nmap -Pn -p 5020 172.30.0.20
```

Observed result:

```text
5020/tcp open zenginkyo-1
```

A Modbus Read Holding Registers request was sent to the honeypot. Conpot accepted the connection, logged the request, and returned Modbus exception code 2 (`IllegalAddress`).

This confirms that the honeypot received and processed the Modbus request. It does not indicate a successful register read.

Evidence: `evidence/task7_conpot.txt`

## Key Findings

1. A simulated PLC successfully provided Modbus/TCP communication.
2. Normal HMI polling generated legitimate read traffic.
3. Nmap identified the Modbus service port.
4. Modbus write operations changed the simulated PLC state.
5. TShark verified Function Codes 5 and 6 in the packet capture.
6. Suricata detected the two write operation types using custom rules.
7. Zeek identified the corresponding Modbus write operations.
8. Conpot received and logged a Modbus request from the lab host.

## Important Technical Notes

- The lab uses TCP port 5020 instead of the standard Modbus TCP port 502.
- The Conpot image's default Modbus service also uses port 5020.
- Nmap service detection did not identify a definitive service version.
- The Conpot request returned `IllegalAddress`; no successful register read is claimed.
- Zeek required `-C` during offline PCAP analysis because of packet checksum issues.
- Suricata generated alerts for Function Codes 5 and 6. The other configured rules were loaded but were not observed triggering in this capture.
- The HMI poller and PLC/Conpot containers were kept running after verification.

## Conclusion

This lab demonstrated a practical SCADA/ICS security workflow using a simulated PLC, HMI traffic, Modbus reconnaissance, controlled write activity, packet capture, Suricata detection, Zeek protocol analysis, and a Conpot honeypot.

The collected evidence documents the activities and verification results for all seven tasks.
