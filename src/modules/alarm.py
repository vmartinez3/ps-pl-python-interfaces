"""
alarm.py - GPIO-based alarm signaling.

A successful operation is indicated by a blink pattern.
A failure is indicated by a continuously asserted LED.

Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT)
All Rights Reserved
"""

from time import sleep

from src.interfaces.ports import GPIOPort


class Alarm:
    """GPIO-based status signaling."""

    SUCCESS_BLINKS = 3
    SUCCESS_TOGGLE_TIME = 0.05

    def __init__(self, gpio_alarm: GPIOPort):
        """Initialize the alarm signaling interface."""
        self.__gpio_alarm = gpio_alarm

    def indicate_success(self) -> None:
        """Signal a successful operation by blinking the alarm output."""
        for _ in range(self.SUCCESS_BLINKS):
            self.__gpio_alarm.gpio_on()
            sleep(self.SUCCESS_TOGGLE_TIME)

            self.__gpio_alarm.gpio_off()
            sleep(self.SUCCESS_TOGGLE_TIME)
        self.clear()
        return

    def indicate_failure(self) -> None:
        """Signal a failure and keep the alarm asserted."""
        self.__gpio_alarm.gpio_on()

    def clear(self) -> None:
        """Clear the current alarm indication."""
        self.__gpio_alarm.gpio_off()

    def is_active(self) -> bool:
        """Return whether the alarm output is currently active."""
        return self.__gpio_alarm.gpio_read()
