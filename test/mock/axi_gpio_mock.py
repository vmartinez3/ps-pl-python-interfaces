"""
axi_gpio_mock.py — Mock adapter for GPIOPort

Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT)
All Rights Reserved
"""

from src.interfaces.ports import GPIOPort
from src.interfaces.description import GPIODescription


class MockGPIOAdapter(GPIOPort):
    """Mock in-memory de GPIO."""

    def __init__(self, gpio_descriptor: GPIODescription):
        self._gpio_descriptor = gpio_descriptor
        self._state: bool = False

    def gpio_on(self) -> None:
        self._state = True

    def gpio_off(self) -> None:
        self._state = False

    def gpio_read(self) -> bool:
        return self._state
