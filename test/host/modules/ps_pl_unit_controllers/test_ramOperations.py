"""
test_ram_operations.py
Tests for FPGA RAM operations.

Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT)
All Rights Reserved
"""

import pytest

from src.interfaces.address_map import RAM_WRITE
from src.modules.ps_pl_unit_controllers.ramOperations import RamOperations
from test.mock.axi_mm_mock import MockMemoryAdapter as AXIMemoryAdapter


@pytest.fixture
def ram():
    memory = AXIMemoryAdapter()
    peripheral = RamOperations(RAM_WRITE, memory)

    return peripheral, memory


def test_write_signal_bits(ram):
    peripheral, memory = ram

    bit_signal = [
        "00000001",
        "00000010",
        "00000011",
        "00000100",
    ]

    bytes_written = peripheral.write_signal_bits(bit_signal)

    assert bytes_written == 4

    expected_data = bytearray([0x04, 0x03, 0x02, 0x01])

    assert memory.read(RAM_WRITE.region.base_addr, 4) == expected_data


def test_read_signal_bits(ram):
    peripheral, memory = ram

    address = RAM_WRITE.region.base_addr

    memory.write(address, bytearray([0x04, 0x03, 0x02, 0x01]))

    result = peripheral.read_signal_bits(size_in_bytes=4)

    assert result == "00000001000000100000001100000100"


def test_write_read_roundtrip(ram):
    peripheral, _ = ram

    bit_signal = [
        "00000001",
        "00000010",
        "00000011",
        "00000100",
    ]

    peripheral.write_signal_bits(bit_signal)

    result = peripheral.read_signal_bits(size_in_bytes=4)

    assert result == "".join(bit_signal)


def test_write_with_offset(ram):
    peripheral, memory = ram

    offset = 0x100

    bit_signal = ["00000001", "00000010"]

    peripheral.write_signal_bits(
        bit_signal=bit_signal,
        offset=offset,
    )

    expected_data = bytearray([0x02, 0x01])

    assert (
        memory.read(
            RAM_WRITE.region.base_addr + offset,
            2,
        )
        == expected_data
    )


def test_read_with_offset(ram):
    peripheral, memory = ram

    offset = 0x100

    memory.write(
        RAM_WRITE.region.base_addr + offset,
        bytearray([0x02, 0x01]),
    )

    result = peripheral.read_signal_bits(
        size_in_bytes=2,
        offset=offset,
    )

    assert result == "0000000100000010"


def test_write_outside_region_raises_error(ram):
    peripheral, _ = ram

    bit_signal = ["00000001"]

    with pytest.raises(ValueError):
        peripheral.write_signal_bits(
            bit_signal=bit_signal,
            offset=RAM_WRITE.region.size,
        )


def test_read_outside_region_raises_error(ram):
    peripheral, _ = ram

    with pytest.raises(ValueError):
        peripheral.read_signal_bits(
            size_in_bytes=4,
            offset=RAM_WRITE.region.size - 2,
        )


def test_read_zero_bytes(ram):
    peripheral, _ = ram

    with pytest.raises(ValueError):
        peripheral.read_signal_bits(size_in_bytes=0)


def test_read_negative_bytes(ram):
    peripheral, _ = ram

    with pytest.raises(ValueError):
        peripheral.read_signal_bits(size_in_bytes=-1)
