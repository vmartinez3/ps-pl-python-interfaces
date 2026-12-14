"""
hardaware.py - Hardware that includes all AXI peripherals.

Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT)
All Rights Reserved
"""

from src.interfaces.address_map import (
    PROCESSING_CTRL,
    SIGNAL_CFG_1,
    SIGNAL_CFG_2,
    RAM_WRITE,
    RAM_READ,
    ALARM,
)

from src.modules.ps_pl_unit_controllers.signalConfig import SignalConfig
from src.modules.ps_pl_unit_controllers.processingControl import ProcessingControl
from src.modules.ps_pl_unit_controllers.ramOperations import RamOperations
from src.modules.alarm import Alarm


class Hardware:
    """Central access point for PS-PL hardware controllers."""

    def __init__(self, axi):

        self.processing = ProcessingControl(PROCESSING_CTRL, axi)

        self.signal_cfg_1 = SignalConfig(SIGNAL_CFG_1, axi)
        self.signal_cfg_2 = SignalConfig(SIGNAL_CFG_2, axi)

        self.ram_write = RamOperations(RAM_WRITE, axi)
        self.ram_read = RamOperations(RAM_READ, axi)

        self.alarm = Alarm(ALARM)
