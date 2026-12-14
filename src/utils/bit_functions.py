"""
bit_functions.py - Bit manipulation and conversion utilities.

Provides helper functions for converting between bit strings,
integers, hexadecimal values and byte arrays.

Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT)
All Rights Reserved
"""

import math


def bits_to_bytes(bit_str: str) -> bytes:
    """Convert a bit string into a byte sequence."""
    len_bits_to_bytes = math.ceil(len(bit_str) / 4) % 2 + len(bit_str) // 4
    hex_value = "{:0{}X}".format(int(bit_str, 2), len_bits_to_bytes)
    bytes_value = bytes.fromhex(hex_value)
    return bytes_value


def bytes_to_bits(bytes_obj: bytes) -> str:
    """Convert a byte sequence into a bit string."""
    hex_value = bytes_obj.hex()
    bit_str = hex_to_bits(hex_value)
    return bit_str


def hex_to_bits(hex_value) -> str:
    """Convert a hexadecimal value into a bit string."""
    if isinstance(hex_value, int):
        hex_str = format(hex_value, "x")  # no 0x prefix
    else:
        hex_str = hex_value.lower().removeprefix("0x")

    return format(int(hex_str, 16), f"0{len(hex_str) * 4}b")


def int_to_bytes(int_value: int, n_bits: int = 32) -> bytes:
    """Convert an integer into a byte sequence."""
    bits_value = int_to_bits(int_value, n_bits)
    bytes_value = bits_to_bytes(bits_value)
    return bytes_value


def bytes_to_int(bytes_obj: bytes) -> int:
    """Convert a byte sequence into an integer."""
    bits_value = bytes_to_bits(bytes_obj)
    int_value = bits_to_int(bits_value)
    return int_value


def bits_to_int(bit_str: str):
    """Convert a bit string into an integer."""
    int_value = int(bit_str, 2)
    return int_value


def int_to_bits(int_value: int, n_bits: int = 0) -> str:
    """Convert an integer into a bit string.

    Args:
    int_value: Integer value to convert.
    n_bits: Optional output width. If specified, the
    resulting bit string is zero-padded to the
    requested length.
    """
    bits_value = format(int_value, "b")
    if n_bits:
        bits_value = bits_value.zfill(n_bits)
    return bits_value
