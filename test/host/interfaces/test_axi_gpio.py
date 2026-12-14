"""
test_axi_gpio.py

Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT)
All Rights Reserved
"""

from test.mock.axi_gpio_mock import MockGPIOAdapter as AXIGPIOAdapter
from src.interfaces.description import GPIODescription


def test_gpio_on_off_read():
    gpio_handler = GPIODescription(name="alarm", pin=0, device="/dev/gpiochip0")
    gpio = AXIGPIOAdapter(gpio_handler)

    # Default value is off
    assert gpio.gpio_read() is False
    gpio.gpio_on()
    assert gpio.gpio_read() is True
    gpio.gpio_off()
    assert gpio.gpio_read() is False
