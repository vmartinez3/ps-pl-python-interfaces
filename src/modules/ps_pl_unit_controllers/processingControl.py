"""
processingControl.py - Processing block control interface.

Provides control and status access for the main FPGA processing block
through memory-mapped AXI registers. This includes system status monitoring.

Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT)
All Rights Reserved
"""

import logging
from src.interfaces.description import (
    RegisterSpec,
    Access,
    BitField,
)
from src.modules.ps_pl_unit_controllers.unit_controller_base import UnitControllerBase

logger = logging.getLogger(__name__)


class ProcessingControl(UnitControllerBase):
    """Controller for the FPGA processing block.

    Handles configuration, control and status monitoring of the
    processing subsystem and its associated
    """

    def __init__(self, peripheral, axi):
        "Initialize the processing control block"
        super().__init__(
            axi,
            base_addr=peripheral.region.base_addr,
            size_bytes=peripheral.region.size,
        )
        if not self.verify_base_address_value():
            logger.warning("Base address value is not base address.")

        self._reg_system_status = self._add_register(
            RegisterSpec(
                address=self._base_addr + 0x4,
                access=Access("R"),
                width=4,
                fields={
                    "AURORA_CHANNEL_UP_1": BitField(lsb=0),
                    "NCO_CONFIG_READY_1": BitField(lsb=1),
                    "AURORA_CHANNEL_UP_2": BitField(lsb=2),
                    "NCO_CONFIG_READY_2": BitField(lsb=3),
                },
            )
        )

    def verify_base_address_value(self) -> bool:
        # Verify that the peripheral base register reports the expected base address.
        value_in_baseaddr = self._axi.read_u32(self._base_addr)
        if value_in_baseaddr != self._base_addr:
            logger.warning(
                "Value in base address (0x%08X) is different than 0x%08X",
                value_in_baseaddr,
                self._base_addr,
            )
            return False
        return True

    def is_aurora_ch1_up(self) -> bool:
        """Return whether the Aurora link is operational."""
        return self._axi.read_bit(
            self._reg_system_status.address,
            self._reg_system_status.fields["AURORA_CHANNEL_UP_1"].lsb,
        )

    def is_aurora_ch2_up(self) -> bool:
        """Return whether the Aurora link is operational."""
        return self._axi.read_bit(
            self._reg_system_status.address,
            self._reg_system_status.fields["AURORA_CHANNEL_UP_2"].lsb,
        )

    def is_nco_ready_to_config(self) -> bool:
        """Return whether the NCO block is ready for configuration"""
        return self._axi.read_bit(
            self._reg_system_status.address,
            self._reg_system_status.fields["NCO_CONFIG_READY_1"].lsb,
        ) and self._axi.read_bit(
            self._reg_system_status.address,
            self._reg_system_status.fields["NCO_CONFIG_READY_2"].lsb,
        )
