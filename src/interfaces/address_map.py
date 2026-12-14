"""
address_map.py - AXI system address mapping of PS-PL interfaces.

Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT)
All Rights Reserved
"""

from src.interfaces.description import AddressRegion, HardwareInterface, GPIODescription

# AXI peripherals
PROCESSING_CTRL = HardwareInterface(
    name="processing_ctrl",
    region=AddressRegion(0xA400_0000, 0x1000),
)

NCO_CTRL = HardwareInterface(
    name="nco_ctrl",
    region=AddressRegion(0xA400_1000, 0x1000),
)

SIGNAL_CFG_1 = HardwareInterface(
    name="signal_cfg_1",
    region=AddressRegion(0xA400_2000, 0x1000),
)

SIGNAL_CFG_2 = HardwareInterface(
    name="signal_cfg_2",
    region=AddressRegion(0xA400_3000, 0x1000),
)


# RAM
RAM_WRITE = HardwareInterface(
    name="ram_write",
    region=AddressRegion(0x3000_0000, 0x1000_0000),
)

RAM_READ = HardwareInterface(
    name=f"ram_read",
    region=AddressRegion(0x1000_0000, 0x1000_0000),
)


# GPIO
ALARM = GPIODescription(
    name="alarm",
    pin=0,
    device="/dev/gpiochip0",
)
