"""
ports.py - Ports of declared hardware adapters (AXI Memory-Mapped and AXI GPIO)

Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT)
All Rights Reserved
"""

from abc import ABC, abstractmethod


class MemoryPort(ABC):
    """Port for physical memory access.

    Consumers interact through read and write operations on physical
    addresses without depending on how memory is mapped or accessed.
    """

    @abstractmethod
    def write(self, phys_addr: int, data: bytes) -> None:
        """Write data to a physical memory address."""
        ...

    @abstractmethod
    def read(self, phys_addr: int, size: int) -> bytes:
        """Read bytes from a physical memory address."""
        ...

    @abstractmethod
    def close(self) -> None:
        """Release any resources associated with the memory interface."""
        ...

    def is_open(self) -> bool:
        """Return whether the memory interface is available.

        Adapters may override this method if they support querying
        their current state.
        """
        return True

    def __del__(self):
        """Ensure resources are released when the object is destroyed."""
        self.close()


class GPIOPort(ABC):
    """Port for GPIO control.

    Consumers interact with GPIO state operations without depending
    on the underlying hardware driver or implementation.
    """

    @abstractmethod
    def gpio_on(self) -> None:
        """Drive the GPIO to its active state."""
        ...

    @abstractmethod
    def gpio_off(self) -> None:
        """Drive the GPIO to its inactive state."""
        ...

    @abstractmethod
    def gpio_read(self) -> bool:
        """Return the current logical state of the GPIO."""
        ...
