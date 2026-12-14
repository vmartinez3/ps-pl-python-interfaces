"""
axi_mm_adapter.py — Hardware adapter for memory (AXI Memory-Mapped via /dev/mem)

Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT)
All Rights Reserved
"""

import mmap
import os

from src.interfaces.ports import MemoryPort

PAGE_SIZE = 4096


class AXIMemoryAdapter(MemoryPort):
    """
    Memory adapter that accesses physical memory through /dev/mem.
    Requires root privileges and direct access to the target memory region.
    """

    def __init__(self):
        """Open /dev/mem with read/write access."""
        self._fd = os.open("/dev/mem", os.O_RDWR | os.O_SYNC)

    def write(self, phys_addr: int, data: bytes) -> None:
        """Write bytes to the specified physical address."""
        mm, offset = self._map(phys_addr, len(data))

        # Write data at the requested offset within the mapped page.
        mm[offset : offset + len(data)] = data

        mm.close()

    def read(self, phys_addr: int, size: int) -> bytes:
        """Read bytes from the specified physical address."""
        mm, offset = self._map(phys_addr, size)

        # Extract the requested region from the mapped memory.
        data = bytes(mm[offset : offset + size])

        mm.close()
        return data

    def close(self) -> None:
        """Close the /dev/mem file descriptor if it is open."""
        if self._fd is not None:
            os.close(self._fd)
            self._fd = None

    def _map(self, phys_addr: int, length: int) -> tuple[mmap.mmap, int]:
        """Map a physical memory region and return the mapping and offset."""
        # mmap offsets must be page-aligned.
        page_base = phys_addr & ~(PAGE_SIZE - 1)

        # Offset of the target address within the mapped page.
        page_offset = phys_addr - page_base

        mm = mmap.mmap(
            fileno=self._fd,
            length=page_offset + length,
            flags=mmap.MAP_SHARED,
            prot=mmap.PROT_READ | mmap.PROT_WRITE,
            offset=page_base,
        )

        return mm, page_offset

    def is_open(self) -> bool:
        """Return True if the memory device is currently open."""
        return self._fd is not None
