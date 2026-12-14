"""
test_signal_config.py
Tests for FPGA signal configuration.

Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT)
All Rights Reserved
"""

import pytest

from src.interfaces.address_map import SIGNAL_CFG_1
from src.modules.ps_pl_unit_controllers.signalConfig import SignalConfig
from src.modules.axi_registers import AXIRegisterInterface
from test.mock.axi_mm_mock import MockMemoryAdapter as AXIMemoryAdapter


@pytest.fixture
def signal_config():
    memory = AXIMemoryAdapter()
    axi = AXIRegisterInterface(memory)

    peripheral = SignalConfig(SIGNAL_CFG_1, axi)

    return peripheral, axi, memory


def test_initialization(signal_config):
    peripheral, _, _ = signal_config

    assert peripheral._base_addr == SIGNAL_CFG_1.region.base_addr
    assert peripheral._size_bytes == SIGNAL_CFG_1.region.size


def test_verify_base_address_value(signal_config):
    peripheral, axi, _ = signal_config

    address = SIGNAL_CFG_1.region.base_addr

    axi.write_u32(address, address)

    assert peripheral.verify_base_address_value() is True


def test_verify_invalid_base_address_value(signal_config):
    peripheral, axi, _ = signal_config

    address = SIGNAL_CFG_1.region.base_addr

    axi.write_u32(address, 0x12345678)

    assert peripheral.verify_base_address_value() is False


def test_set_awgn_scale_value(signal_config):
    peripheral, axi, _ = signal_config

    value = 0xABC

    peripheral.set_awgn_scale_value(value)

    assert axi.read_u32(SIGNAL_CFG_1.region.base_addr + 0x4) == value


def test_set_attenuation_value(signal_config):
    peripheral, axi, _ = signal_config

    value = 0x1234

    peripheral.set_attenuation_value(value)

    assert axi.read_u32(SIGNAL_CFG_1.region.base_addr + 0x8) == value


def test_get_awgn_scale_number_of_bits(signal_config):
    peripheral, _, _ = signal_config

    assert peripheral.get_awgn_scale_number_of_bits() == 11


def test_get_attenuation_number_of_bits(signal_config):
    peripheral, _, _ = signal_config

    assert peripheral.get_attenuation_number_of_bits() == 16


@pytest.mark.parametrize(
    "value",
    [
        0x000,
        0x001,
        0x123,
        0xABC,
        0xFFF,
    ],
)
def test_awgn_scale_values(signal_config, value):
    peripheral, axi, _ = signal_config

    peripheral.set_awgn_scale_value(value)

    assert axi.read_u32(SIGNAL_CFG_1.region.base_addr + 0x4) == value


@pytest.mark.parametrize(
    "value",
    [
        0x0000,
        0x0001,
        0x1234,
        0x7FFF,
        0xFFFF,
    ],
)
def test_attenuation_values(signal_config, value):
    peripheral, axi, _ = signal_config

    peripheral.set_attenuation_value(value)

    assert axi.read_u32(SIGNAL_CFG_1.region.base_addr + 0x8) == value
