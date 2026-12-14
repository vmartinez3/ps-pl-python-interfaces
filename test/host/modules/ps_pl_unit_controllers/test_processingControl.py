"""
test_processingControl.py

Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT)
All Rights Reserved
"""

import pytest

from src.interfaces.address_map import PROCESSING_CTRL
from src.modules.ps_pl_unit_controllers.processingControl import ProcessingControl
from src.modules.axi_registers import AXIRegisterInterface
from test.mock.axi_mm_mock import MockMemoryAdapter as AXIMemoryAdapter


@pytest.fixture
def processing():
    memory = AXIMemoryAdapter()
    registers = AXIRegisterInterface(memory=memory)
    peripheral = ProcessingControl(PROCESSING_CTRL, registers)
    return peripheral, registers, memory


def test_initial_status_is_down(processing):
    peripheral, _, _ = processing

    assert peripheral.is_aurora_ch1_up() is False
    assert peripheral.is_aurora_ch2_up() is False


def test_initial_nco_is_not_ready(processing):
    peripheral, _, _ = processing
    assert peripheral.is_nco_ready_to_config() is False


@pytest.mark.parametrize(
    ("bit", "method"),
    [
        (0, "is_aurora_ch1_up"),
        (2, "is_aurora_ch2_up"),
    ],
)
def test_aurora_channel_status(processing, bit, method):
    peripheral, registers, _ = processing

    registers.write_u32(
        PROCESSING_CTRL.region.base_addr + 0x4,
        1 << bit,
    )

    assert getattr(peripheral, method)() is True


def test_nco_ready_status(processing):
    peripheral, registers, _ = processing

    registers.write_u32(
        PROCESSING_CTRL.region.base_addr + 0x4,
        0b1010,
    )

    assert peripheral.is_nco_ready_to_config() is True


def test_all_status_bits_asserted(processing):
    peripheral, registers, _ = processing

    registers.write_u32(
        PROCESSING_CTRL.region.base_addr + 0x4,
        0b1111,
    )

    assert peripheral.is_aurora_ch1_up() is True
    assert peripheral.is_aurora_ch2_up() is True
    assert peripheral.is_nco_ready_to_config() is True


def test_unrelated_bits_do_not_affect_status(processing):
    peripheral, registers, _ = processing

    # Only bits outside the defined status fields are asserted.
    registers.write_u32(
        PROCESSING_CTRL.region.base_addr + 0x4,
        0xFFFFFFF0,
    )

    assert peripheral.is_aurora_ch1_up() is False
    assert peripheral.is_aurora_ch2_up() is False
    assert peripheral.is_nco_ready_to_config() is False


def test_verify_base_address_value(processing):
    peripheral, registers, _ = processing

    # Incorrect base address value.
    registers.write_u32(
        PROCESSING_CTRL.region.base_addr,
        0x12345678,
    )

    assert peripheral.verify_base_address_value() is False

    # Correct base address value.
    registers.write_u32(
        PROCESSING_CTRL.region.base_addr,
        PROCESSING_CTRL.region.base_addr,
    )

    assert peripheral.verify_base_address_value() is True


def test_aurora_channels_are_independent(processing):
    peripheral, registers, _ = processing

    registers.write_u32(
        PROCESSING_CTRL.region.base_addr + 0x4,
        0b0001,
    )

    assert peripheral.is_aurora_ch1_up() is True
    assert peripheral.is_aurora_ch2_up() is False
