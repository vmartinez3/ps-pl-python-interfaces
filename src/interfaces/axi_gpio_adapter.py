"""
axi_gpio_adapter.py — Hardware adapter for a GPIO (AXI GPIO)
Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT)
All Rights Reserved
"""

import gpiod
import logging

from src.interfaces.description import GPIODescription
from src.interfaces.ports import GPIOPort


class AXIGPIOAdapter(GPIOPort):
    """GPIO adapter for AXI-based GPIO peripherals.

    This adapter implements the GPIOPort interface using the Linux
    GPIO character device API through the `gpiod` library.

    The adapter validates the provided GPIO configuration during
    initialization and drives the GPIO to off state by default.
    """

    def __init__(self, gpio_handler: GPIODescription):
        """Initialize and validate the GPIO instance.

        Verifies that:
        - The GPIO chip exists in the system.
        - The configured pin number is valid.
        - The configured base address is valid.
        - The detected GPIO label matches the expected address.

        After validation, the GPIO output is forced to the off
        state as a safety measure.
        """
        self.logger = logging.getLogger(__name__)
        self._gpio_handler = gpio_handler
        self._validate_gpio_handler()
        self.gpio_off()

    def gpio_on(self) -> None:
        """Set the GPIO output to the active state."""
        self._write_gpio(True)

    def gpio_off(self) -> None:
        """Set the GPIO output to the inactive state."""
        self._write_gpio(False)

    def gpio_read(self) -> bool:
        """Return the current logical state of the GPIO."""
        return self._read_gpio()

    def _write_gpio(self, value: bool) -> None:
        """Write a logical value to the GPIO output.

        Args:
            value: True to drive the line active, False to drive it inactive.
        """
        # Shell implementation:
        # sudo devmem <base_addr> 32 <value>

        line_config = gpiod.LineSettings(direction=gpiod.line.Direction.OUTPUT)

        with gpiod.request_lines(
            self._gpio_handler.devPort,
            consumer="axi-gpio-write",
            config={self._gpio_handler.pin: line_config},
        ) as request:
            request.set_value(
                self._gpio_handler.pin,
                gpiod.line.Value.ACTIVE if value else gpiod.line.Value.INACTIVE,
            )

        return

    def _read_gpio(self) -> bool:
        """Read and return the GPIO logical state.

        Returns:
            True if the GPIO line is active.
            False if the GPIO line is inactive.
        """
        # Shell implementation:
        # sudo devmem <base_addr> 32

        line_config = gpiod.LineSettings(direction=gpiod.line.Direction.INPUT)

        with gpiod.request_lines(
            self._gpio_handler.devPort,
            consumer="axi-gpio-read",
            config={self._gpio_handler.pin: line_config},
        ) as request:
            value = request.get_value(self._gpio_handler.pin)

        # Convert gpiod enum value into a boolean.
        return value == gpiod.line.Value.ACTIVE

    def _check_gpio_port_existence(self) -> bool:
        """Check whether the configured GPIO chip exists.

        Returns:
            True if the GPIO chip is present and recognized by the
            kernel GPIO driver, otherwise False.
        """
        if gpiod.is_gpiochip_device(self._gpio_handler.devPort):
            return True
        return False

    def _validate_gpio_label(self) -> bool:
        """Verify that the detected GPIO label matches the expected address.

        Returns:
            True if the configured base address is found in the GPIO
            chip label. Otherwise returns the actual label reported
            by the driver for diagnostic purposes.
        """
        with gpiod.Chip(self._gpio_handler.devPort) as chip:
            info = chip.get_info()

            # AXI GPIO labels are expected to contain the base address.
            if str(hex(self._gpio_handler.base_addr))[2:] in info.label:
                return True

            return info.label

    def _validate_gpio_handler(self) -> None:
        """Validate the GPIO configuration before use.

        Checks:
        - Pin number is non-negative.
        - Base address is non-negative.
        - GPIO chip exists in the system.
        - Detected GPIO label matches the expected base address.

        Raises:
            ValueError: If any validation fails.
        """
        if self._gpio_handler.pin < 0:
            raise ValueError("pin must be >= 0")

        if self._gpio_handler.base_addr < 0:
            raise ValueError("base_addr must be >= 0")

        if not self._check_gpio_port_existence():
            raise ValueError(f"{self._gpio_handler.devPort} does not exist")

        retval_gpio_addr_match = self._validate_gpio_label()

        if retval_gpio_addr_match is not True:
            message = (
                f"Error: {self._gpio_handler.base_addr} does not match, "
                f"label of gpio is: {retval_gpio_addr_match}"
            )
            self.logger.error(message)
