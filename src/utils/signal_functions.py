"""
signal_functions.py - Utils for signal and RAM related topics.

Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT)
All Rights Reserved
"""


def reverse_bytes_ram(
    singular_burst_bytes_array: bytearray,
) -> bytearray:
    """Reverse the byte order within a single burst."""

    reordered_burst_array = bytearray()

    for byte_idx in range(len(singular_burst_bytes_array)):
        reverse_byte_idx = len(singular_burst_bytes_array) - byte_idx - 1

        reordered_burst_array.insert(
            byte_idx, singular_burst_bytes_array[reverse_byte_idx]
        )

    return reordered_burst_array
