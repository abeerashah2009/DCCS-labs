#!/usr/bin/env python3
"""Pump-station Modbus/TCP slave for the SCADA lab."""
from pymodbus.datastore import (
    ModbusServerContext,
    ModbusSlaveContext,
    ModbusSequentialDataBlock,
)
from pymodbus.server import StartTcpServer

def build_context():
    coils = ModbusSequentialDataBlock(0, [0, 0] + [0] * 98)
    discrete = ModbusSequentialDataBlock(0, [0] * 100)
    holding = ModbusSequentialDataBlock(0, [1500, 40] + [0] * 98)
    inputs = ModbusSequentialDataBlock(0, [0] * 100)

    slave = ModbusSlaveContext(
        di=discrete, co=coils, hr=holding, ir=inputs, zero_mode=True
    )
    context = ModbusServerContext(slaves={1: slave}, single=False)
    return context

if __name__ == "__main__":
    context = build_context()
    print("Pump simulator listening on 0.0.0.0:502 (unit id 1)", flush=True)
    StartTcpServer(context=context, address=("0.0.0.0", 502))
