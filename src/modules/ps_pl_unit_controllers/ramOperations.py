"""
ramOperations.py - RAM operations interface.

Provides access to RAM for writing and reading signals.

Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT)
All Rights Reserved
"""

import logging

from src.interfaces.ports import MemoryPort
from src.interfaces.address_map import HardwareInterface
from src.utils.bit_functions import bits_to_bytes, bytes_to_bits
from src.utils.signal_functions import reverse_bytes_ram

logger = logging.getLogger(__name__)


class RamOperations:
    """Interface for FPGA RAM operations."""

    def __init__(
        self,
        interface: HardwareInterface,
        memory: MemoryPort,
    ) -> None:

        self._interface = interface
        self._memory = memory

    def write_signal_bits(
        self,
        bit_signal: list[str],
        offset: int = 0,
    ) -> int:
        """Write a signal to RAM."""

        logger.debug("Writing signal to RAM: %s", self._interface.name)
        bit_signal_joined = "".join(bit_signal)
        data = bits_to_bytes(bit_signal_joined)
        data = reverse_bytes_ram(data)

        addr = self._interface.region.base_addr + offset

        self._validate_access(addr, len(data))

        self._memory.write(addr, data)

        return len(data)

    def read_signal_bits(
        self,
        size_in_bytes: int,
        offset: int = 0,
    ) -> str:
        """Read a signal from RAM."""

        addr = self._interface.region.base_addr + offset

        self._validate_access(addr, size_in_bytes)

        data = self._memory.read(addr, size_in_bytes)

        data = reverse_bytes_ram(data)

        return bytes_to_bits(data)

    def _validate_access(self, addr: int, size: int) -> None:
        """Validate memory access against the configured region."""

        if size <= 0:
            raise ValueError("Access size must be positive")

        start = self._interface.region.base_addr
        end = start + self._interface.region.size

        if addr < start or addr + size > end:
            raise ValueError("Memory access outside hardware region")
