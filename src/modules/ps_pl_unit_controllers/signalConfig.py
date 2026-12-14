"""
signalConfig.py - Signal processing configuration interface.

Provides access to the FPGA signal-configuration registers, including
delay, phase rotation, AWGN scaling and attenuation parameters.

Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT)
All Rights Reserved
"""

from src.interfaces.description import RegisterSpec, Access, BitField
from src.modules.ps_pl_unit_controllers.unit_controller_base import UnitControllerBase

import logging

logger = logging.getLogger(__name__)


class SignalConfig(UnitControllerBase):
    """Controller for the FPGA signal-configuration block.

    Handles configuration of AWGN scaling
    and attenuation parameters through AXI registers.
    """

    def __init__(self, peripheral, axi) -> None:
        """Initialize the signal-configuration register map."""

        super().__init__(
            axi=axi,
            base_addr=peripheral.region.base_addr,
            size_bytes=peripheral.region.size,
        )

        if not self.verify_base_address_value():
            logger.warning("Base address value is not base address.")

        self._reg_AWGN_scale = self._add_register(
            RegisterSpec(
                address=self._base_addr + 0x4,
                access=Access("RW"),
                default_value=0x0,
                width=12,
                fields={
                    "VALUE": BitField(lsb=0, width=12),
                },
            )
        )

        self._reg_attenuation = self._add_register(
            RegisterSpec(
                address=self._base_addr + 0x8,
                access=Access("RW"),
                default_value=0x00007FFF,
                width=16,
                fields={"VALUE": BitField(lsb=0, width=16)},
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

    def set_awgn_scale_value(self, value: int) -> None:
        """Set the value of the white noise scale"""
        self._axi.write_u32(self._reg_AWGN_scale.address, value)
        return

    def set_attenuation_value(self, value: int) -> None:
        """Set the value of attenuation"""
        self._axi.write_u32(self._reg_attenuation.address, value)
        return

    def get_awgn_scale_number_of_bits(self) -> int:
        """Get the white noise scaling number of unsigned bits"""
        return self._reg_AWGN_scale.width - 1

    def get_attenuation_number_of_bits(self) -> int:
        """Get the attenuation number of bits"""
        return self._reg_attenuation.width
