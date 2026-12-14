"""
description.py - Classes that define register-level access to AXI peripherals.

Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT)
All Rights Reserved
"""

from dataclasses import dataclass, field
from enum import Enum


@dataclass(frozen=True)
class AddressRegion:
    base_addr: int
    size: int


@dataclass(frozen=True)
class HardwareInterface:
    """Description of a hardware resource."""

    name: str
    region: AddressRegion | None = None


class Access(Enum):
    """Register access permissions."""

    R = "R"
    W = "W"
    RW = "RW"


@dataclass(frozen=True)
class BitField:
    """Definition of a register bit field.

    Attributes:
        lsb: Least significant bit of the field.
        width: Field width in bits.
    """

    lsb: int
    width: int = 1


@dataclass(frozen=True)
class RegisterSpec:
    """Register description used by higher-level drivers.

    Attributes:
        address: Physical register address.
        access: Register access permissions.
        width: Register width in bits.
        default_value: Optional reset value.
        fields: Named bit fields contained in the register.
    """

    address: int
    access: Access
    width: int = 32
    default_value: int | None = None
    fields: dict[str, BitField] = field(default_factory=dict)


@dataclass(frozen=True)
class GPIODescription:
    """Description of a GPIO resource."""

    name: str
    pin: int
    device: str
