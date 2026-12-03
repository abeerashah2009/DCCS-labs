#!/usr/bin/env python3
"""Minimal Modbus/TCP PLC simulator for the SCADA detection lab."""
import logging
from pymodbus.datastore import (
    ModbusSequentialDataBlock,
    ModbusSlaveContext,
    ModbusServerContext,
)
from pymodbus.server import StartTcpServer

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("plc")

def build_context():
    coils = ModbusSequentialDataBlock(0, [1, 0, 0, 0, 0, 0, 0, 0, 0, 0])
    hregs = ModbusSequentialDataBlock(0, [42, 80, 0, 0, 0, 0, 0, 0, 0, 0])
    discrete = ModbusSequentialDataBlock(0, [0] * 10)
    inputs = ModbusSequentialDataBlock(0, [0] * 10)
    slave = ModbusSlaveContext(di=discrete, co=coils, hr=hregs, ir=inputs, zero_mode=True)
    return ModbusServerContext(slaves=slave, single=True)

if __name__ == "__main__":
    ctx = build_context()
    log.info("PLC simulator starting on 0.0.0.0:5020")
    StartTcpServer(context=ctx, address=("0.0.0.0", 5020))
