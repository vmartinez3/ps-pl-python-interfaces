"""
test_alarm.py

Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT)
All Rights Reserved
"""

from src.modules.alarm import Alarm
from test.mock.axi_gpio_mock import MockGPIOAdapter as AXIGPIOAdapter
from src.interfaces.description import GPIODescription


def test_init_success_uses_pin_plus_base_and_ends_off():
    gpio_description = GPIODescription(
        name="alarm",
        pin=0,
        device="/dev/gpiochip0",
    )
    gpio = AXIGPIOAdapter(gpio_description)
    alarm = Alarm(gpio_alarm=gpio)

    alarm.indicate_success()

    assert gpio.gpio_read() is False


def test_error_success_uses_pin_plus_base_and_ends_off():
    gpio_description = GPIODescription(
        name="alarm",
        pin=0,
        device="/dev/gpiochip0",
    )
    gpio = AXIGPIOAdapter(gpio_description)
    alarm = Alarm(gpio_alarm=gpio)

    alarm.indicate_failure()

    assert gpio.gpio_read() is True
