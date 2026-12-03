#!/usr/bin/env python3
"""Test unauthenticated Modbus coil and register writes."""
import sys, time
from pymodbus.client import ModbusTcpClient

HOST = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 502
COUNT = int(sys.argv[3]) if len(sys.argv) > 3 else 50

c = ModbusTcpClient(HOST, port=PORT, timeout=3)
if not c.connect():
    print("CONNECT FAIL")
    sys.exit(1)

ok = 0
for i in range(COUNT):
    r1 = c.write_coil(0, True, slave=1)
    r2 = c.write_register(0, 1337, slave=1)
    if not r1.isError() and not r2.isError():
        ok += 1
    time.sleep(0.02)

print(f"writes_attempted={COUNT} writes_ok={ok}")
c.close()
