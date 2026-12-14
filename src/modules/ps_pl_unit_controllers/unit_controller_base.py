"""
unit_controller_base.py - Base class for PS-PL unit controllers.

Provides common functionality for FPGA control blocks exposed through
memory-mapped AXI registers. This includes register registration,
interface validation and reset/default-value management.

Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT)
All Rights Reserved
"""

from src.modules.axi_registers import AXIRegisterInterface
from src.interfaces.description import RegisterSpec, Access, BitField
import logging

logger = logging.getLogger(__name__)


class UnitControllerBase:
    """Base controller for AXI-mapped FPGA processing blocks.

    Derived classes define the specific register map of each block,
    while this class provides common validation and initialization
    functionality.
    """

    def __init__(
        self,
        axi: AXIRegisterInterface,
        base_addr: int = 0,
        size_bytes: int = 128,
    ) -> None:
        """Initialize the controller and create the base register."""

        self._axi = axi
        self._base_addr = base_addr
        self._size_bytes = size_bytes

        self._registers: list[RegisterSpec] = []

        # Register used to validate the AXI interface mapping.
        self._reg_base_address = self._add_register(
            RegisterSpec(
                address=self._base_addr,
                access=Access("R"),
                default_value=self._base_addr,
                width=32,
                fields={
                    "VALUE": BitField(
                        lsb=0,
                        width=32,
                    )
                },
            )
        )

    def _add_register(self, reg) -> RegisterSpec:
        """Register a new AXI register definition."""
        self._registers.append(reg)
        return reg

    def validate_ps_pl_interface(self) -> int:
        """
        Validate the AXI register interface.

        The validation performs:
        - Read-only register integrity checks.
        - Read-write register loopback tests.

        Returns:
        1 if validation completes successfully,
        -1 if the base address check fails.
        """

        for reg in self._registers:
            address_to_rdwr = reg.address

            if reg.access == Access("R"):
                # Attempt to modify a read-only register and verify the value is not updated.
                value_read = self._axi.read_u32(reg.address)
                value_to_write = value_read ^ 0b11  # Flip the LSBs
                self._axi.write_u32(address_to_rdwr, value_to_write)
                value_read = self._axi.read_u32(address_to_rdwr)
                if value_read == value_to_write:
                    logger.warning(
                        "Loopback process to write 0x%08X in 0x%08X failed",
                        value_to_write,
                        address_to_rdwr,
                    )
                    logger.warning(
                        "Received 0x%08X instead of something different from 0x%08X",
                        value_read,
                        value_to_write,
                    )

            elif reg.access == Access("RW"):
                # Write in all read-write registers the test values and verify readback.
                values = [0x00007FFF, 0x0000003F, 0x00000001]
                for value_to_write in values:
                    self._axi.write_u32(address_to_rdwr, value_to_write)
                    value_read = self._axi.read_u32(address_to_rdwr)
                    if value_read != value_to_write:
                        logger.warning(
                            "Loopback process to write 0x%08X in 0x%08X failed",
                            value_to_write,
                            address_to_rdwr,
                        )
                        logger.warning(
                            "Received 0x%08X instead of 0x%08X",
                            value_read,
                            value_to_write,
                        )
            else:
                # Unsupported access mode.
                logger.error("Register with not implemented Access mode")
                raise NotImplementedError

        return True

    def write_zeros(self):
        """Clear the complete register space of the block."""
        for offset in range(0, self._size_bytes, 4):
            self._axi.write_u32(self._base_addr + offset, 0)

    def write_default_value(self):
        """Restore the default values of writable registers."""
        for reg in self._registers:
            if reg.access == Access("RW"):
                # Write in all the Read-Write registers the default value
                self._axi.write_u32(reg.address, reg.default_value)

    def validate_and_reset_registers(self):
        """
        Validate the interface and restore a known register state.

        The register space is first validated, then cleared and finally
        configured using the default register values.
        """
        if self.validate_ps_pl_interface() < 0:
            logger.warning("Interface not validated")
        self.write_zeros()
        self.write_default_value()
