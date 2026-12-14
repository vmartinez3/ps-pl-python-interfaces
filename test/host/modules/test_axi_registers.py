"""test_axi_registers.py

Tests for AXI memory-mapped register access.

Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT) 
All Rights Reserved
"""

import pytest

from src.modules.axi_registers import AXIRegisterInterface
from test.mock.axi_mm_mock import MockMemoryAdapter as AXIMemoryAdapter


@pytest.fixture
def registers():
    memory = AXIMemoryAdapter()
    return AXIRegisterInterface(memory), memory


def test_write_read_u32(registers):
    axi, _ = registers

    address = 0x1000
    value = 0x12345678

    axi.write_u32(address, value)

    assert axi.read_u32(address) == value


def test_write_read_base_address(registers):
    axi, _ = registers

    address = 0xA4000000
    value = 0xA4000000

    axi.write_u32(address, value)

    assert axi.read_u32(address) == value


def test_byte_ordering(registers):
    axi, memory = registers

    address = 0x1000
    value = 0x12345678

    axi.write_u32(address, value)

    # The memory representation must use reversed byte ordering.
    assert memory.read(address, 4) == bytearray([0x78, 0x56, 0x34, 0x12])

    # Reading must restore the original integer.
    assert axi.read_u32(address) == value

    def test_read_bit(registers):
        axi, _ = registers

    address = 0x1000

    axi.write_u32(address, 0b0101)

    assert axi.read_bit(address, 0) is True
    assert axi.read_bit(address, 1) is False
    assert axi.read_bit(address, 2) is True
    assert axi.read_bit(address, 3) is False


def test_set_bit(registers):
    axi, _ = registers

    address = 0x1000

    axi.write_u32(address, 0b0001)

    axi.set_bit(address, 2)

    assert axi.read_u32(address) == 0b0101


def test_clear_bit(registers):
    axi, _ = registers

    address = 0x1000

    axi.write_u32(address, 0b1111)

    axi.clear_bit(address, 2)

    assert axi.read_u32(address) == 0b1011


def test_set_bits_value(registers):
    axi, _ = registers

    address = 0x1000

    axi.write_u32(address, 0b00000001)

    axi.set_bits_value(
        addr=address,
        lsb=4,
        value=0b101,
    )

    assert axi.read_u32(address) == 0b01010001


def test_poll_until_success(registers):
    axi, _ = registers

    address = 0x1000

    axi.write_u32(address, 0b1010)

    assert (
        axi.poll_until(
            addr=address,
            mask=0b0010,
            expected=0b0010,
            timeout_s=0.1,
        )
        is True
    )


def test_poll_until_timeout(registers):
    axi, _ = registers

    address = 0x1000

    axi.write_u32(address, 0b0000)

    assert (
        axi.poll_until(
            addr=address,
            mask=0b0001,
            expected=0b0001,
            timeout_s=0.01,
            period_s=0.001,
        )
        is False
    )


def test_wait_status_bit_success(registers):
    axi, _ = registers

    address = 0x1000

    axi.write_u32(address, 0b0100)

    assert (
        axi.wait_status_bit(
            addr=address,
            bit=2,
            timeout_s=0.1,
        )
        is True
    )


def test_wait_status_bit_timeout(registers):
    axi, _ = registers

    address = 0x1000

    axi.write_u32(address, 0b0000)

    assert (
        axi.wait_status_bit(
            addr=address,
            bit=2,
            timeout_s=0.01,
            period_s=0.001,
        )
        is False
    )
