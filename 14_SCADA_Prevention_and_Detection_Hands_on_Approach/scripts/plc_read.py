#!/usr/bin/env python3
import sys
from pymodbus.client import ModbusTcpClient

host = sys.argv[1] if len(sys.argv) > 1 else "172.30.0.10"
c = ModbusTcpClient(host, port=5020)
assert c.connect(), "cannot connect"
coils = c.read_coils(0, 10, slave=1)
hregs = c.read_holding_registers(0, 10, slave=1)
print("coils  :", coils.bits[:10])
print("hregs  :", hregs.registers)
c.close()
