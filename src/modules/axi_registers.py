"""
axi_registers.py - Register-level access to AXI peripherals.

Encapsulates memory-mapped register operations and common
bit-field manipulations used by FPGA control modules.

Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT)
All Rights Reserved
"""

import time

from src.interfaces.ports import MemoryPort
from src.utils.bit_functions import (
    bytes_to_int,
    int_to_bytes,
)
from src.utils.signal_functions import reverse_bytes_ram


class AXIRegisterInterface:
    """Helper for AXI memory-mapped register access."""

    def __init__(self, memory: MemoryPort):
        """Initialize the register interface."""
        self._memory = memory

    def read_u32(self, addr: int) -> int:
        """Read a 32-bit register value."""

        data = self._memory.read(addr, 4)
        data_reordered = reverse_bytes_ram(bytearray(data))

        return bytes_to_int(data_reordered)

    def write_u32(self, addr: int, value: int) -> None:
        """Write a 32-bit register value."""

        data = int_to_bytes(value)

        # Convert CPU ordering into memory burst ordering.
        reordered_data = reverse_bytes_ram(bytearray(data))

        self._memory.write(addr, reordered_data)

    def read_bit(self, addr: int, bit: int) -> bool:
        """Read a single bit from a register."""

        return bool(self.read_u32(addr) & (1 << bit))

    def set_bit(self, addr: int, bit: int) -> None:
        """Set a register bit."""

        current = self.read_u32(addr)
        new_value = current | (1 << bit)

        self.write_u32(addr, new_value)

    def clear_bit(self, addr: int, bit: int) -> None:
        """Clear a register bit."""

        current = self.read_u32(addr)
        new_value = current & ~(1 << bit)

        self.write_u32(addr, new_value)

    def set_bits_value(self, addr: int, lsb: int, value: int) -> None:
        """Write a value into a bit field.

        The field value is shifted to the specified LSB position
        and merged into the current register value.
        """

        current = self.read_u32(addr)
        new_value = current | (value << lsb)

        self.write_u32(addr, new_value)

    def poll_until(
        self,
        addr: int,
        mask: int,
        expected: int,
        timeout_s: float = 1.0,
        period_s: float = 0.001,
    ) -> bool:
        """Poll a register until a masked value matches.

        Args:
            addr: Register address.
            mask: Mask applied to the register value.
            expected: Expected masked value.
            timeout_s: Maximum polling time.
            period_s: Delay between polls.

        Returns:
            True if the expected value is observed before timeout.
        """

        end_time = time.monotonic() + timeout_s

        while time.monotonic() < end_time:

            if (self.read_u32(addr) & mask) == expected:
                return True

            time.sleep(period_s)

        return (self.read_u32(addr) & mask) == expected

    def wait_status_bit(
        self,
        addr: int,
        bit: int,
        timeout_s: float = 1.0,
        period_s: float = 0.001,
    ) -> bool:
        """Wait until a status bit becomes asserted."""

        return self.poll_until(
            addr=addr,
            mask=(1 << bit),
            expected=(1 << bit),
            timeout_s=timeout_s,
            period_s=period_s,
        )
