"""
test_axi_mm.py

Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT)
All Rights Reserved
"""

from test.mock.axi_mm_mock import MockMemoryAdapter as AXIMemoryAdapter


def test_open_close():
    """Ensure the adapter opens and closes cleanly."""
    memory = AXIMemoryAdapter()
    assert memory.is_open()

    memory.close()
    assert not memory.is_open()

    # Closing again should not throw
    memory.close()


def test_write_read():
    """Test write and read operations on raw memory."""
    memory = AXIMemoryAdapter()

    bytes_to_write = bytes.fromhex("ABCDEF1234")
    memory.write(phys_addr=0x00, data=bytes_to_write)
    bytes_read = memory.read(phys_addr=0x00, size=len(bytes_to_write))

    assert bytes_read == bytes_to_write
    memory.close()


def test_non_overlapping_writes():
    """Writes to different addresses must not affect each other."""
    memory = AXIMemoryAdapter()

    memory.write(phys_addr=0x00, data=b"A")
    memory.write(phys_addr=0x10, data=b"B")

    assert memory.read(0x00, 1) == b"A"
    assert memory.read(0x10, 1) == b"B"

    memory.close()
