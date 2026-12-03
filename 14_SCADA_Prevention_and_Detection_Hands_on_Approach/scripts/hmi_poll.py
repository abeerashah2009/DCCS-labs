#!/usr/bin/env python3
"""Simulated HMI: polls the PLC every 2 seconds with legitimate READ requests."""
import time
import sys
from pymodbus.client import ModbusTcpClient

HOST = sys.argv[1] if len(sys.argv) > 1 else "172.30.0.10"
c = ModbusTcpClient(HOST, port=5020)

if not c.connect():
    print("HMI: cannot connect to PLC", flush=True)
    sys.exit(1)

print(f"HMI polling {HOST}:5020 (Ctrl-C to stop)", flush=True)

try:
    while True:
        lvl = c.read_holding_registers(0, 1, slave=1)
        pump = c.read_coils(0, 1, slave=1)

        if lvl.isError() or pump.isError():
            print("HMI: Modbus read error", flush=True)
        else:
            print(
                f"tank_level={lvl.registers[0]}  pump_on={pump.bits[0]}",
                flush=True
            )

        time.sleep(2)
except KeyboardInterrupt:
    pass
finally:
    c.close()
