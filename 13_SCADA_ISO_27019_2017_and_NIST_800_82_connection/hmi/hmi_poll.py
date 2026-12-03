#!/usr/bin/env python3
"""Minimal HMI: read 8 coils and 8 holding registers from the PLC."""
import sys
from pymodbus.client import ModbusTcpClient

HOST = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 502

client = ModbusTcpClient(HOST, port=PORT, timeout=3)
if not client.connect():
    print(f"CONNECT FAIL to {HOST}:{PORT}")
    sys.exit(1)

coils = client.read_coils(0, 8, slave=1)
regs = client.read_holding_registers(0, 8, slave=1)

if coils.isError():
    print("coils: ERROR", coils)
else:
    print("coils[0-7]  :", coils.bits[:8])

if regs.isError():
    print("regs : ERROR", regs)
else:
    print("holdreg[0-7]:", regs.registers)

client.close()
