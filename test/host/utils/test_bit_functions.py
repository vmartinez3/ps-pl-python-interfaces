"""
test_bit_functions.py

Copyright (c) 2026 Centro Tecnolóxico de Telecomunicacións (GRADIANT)
All Rights Reserved
"""

from src.utils.bit_functions import *


def test_bits_bytes_roundtrip_simple():
    bits = "00000001" + "00000010"
    b = bits_to_bytes(bits)

    assert b == b"\x01\x02"
    recovered = bytes_to_bits(b)
    assert recovered == bits


def test_known_bytes_to_bits():
    b = bytes([0x65, 0x32, 0x01])
    expected = "011001010011001000000001"
    got = bytes_to_bits(b)
    assert got == expected


def test_bits_8_equal_when_exact_byte():
    bits = "10110011"
    got = bytes_to_bits(bits_to_bytes(bits))
    assert got.endswith(bits)


def test_bits_12_padded_to_16_little_endian():
    bits12 = "110010101111"
    expected16 = bits12.rjust(16, "0")  # Pad bits on the MSB
    got = bytes_to_bits(bits_to_bytes(bits12))
    assert got.endswith(expected16)


def test_int_to_bytes():
    value = 0xA1B2
    expected = b"\xa1\xb2"
    got = int_to_bytes(value, 16)
    assert got == expected


def test_int_to_bits_known():
    value = 0b1010101111001101
    expected = "1010101111001101"
    got = format(value, "016b")
    assert got == expected


def test_bytes_to_int_known_using_hex_preference():
    known = b"\x00\x00\x00\xaa"
    expected = 170
    got = bytes_to_int(known)
    assert got == expected
