"""
axi_mm_mock.py — Mock adapter (memfd, no /dev/mem needed)

Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT)
All Rights Reserved
"""

import os
import mmap

from src.interfaces.ports import MemoryPort

PAGE_SIZE = 4096


class MockMemoryAdapter(MemoryPort):
    """Mock adapter: memfd en vez de /dev/mem."""

    def __init__(self):
        self._fd = os.memfd_create("fake_devmem")
        os.ftruncate(self._fd, 0xB000_0000)

    def write(self, phys_addr: int, data: bytes) -> None:
        mm, offset = self._map(phys_addr, len(data))
        mm[offset : offset + len(data)] = data
        mm.close()

    def read(self, phys_addr: int, size: int) -> bytes:
        mm, offset = self._map(phys_addr, size)
        data = bytes(mm[offset : offset + size])
        mm.close()
        return data

    def close(self) -> None:
        if self._fd is not None:
            os.close(self._fd)
            self._fd = None

    def _map(self, phys_addr: int, length: int):
        page_base = phys_addr & ~(PAGE_SIZE - 1)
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
        return self._fd is not None
