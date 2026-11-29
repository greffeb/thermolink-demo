import json
import pathlib

import pytest

from thermolink import crc16, decode, encode

GOLDEN = json.loads((pathlib.Path(__file__).parent.parent / "vectors" / "golden.json").read_text())


def test_crc_check_value():
    assert crc16(b"123456789") == 0x29B1


@pytest.mark.parametrize("v", GOLDEN, ids=[v["name"] for v in GOLDEN])
def test_golden(v):
    assert encode(v["ver"], v["seq"], v["temp"], v["status"]).hex() == v["frame"]


def test_reject_bad_crc():
    f = bytearray(encode(1, 7, 2150, 0))
    f[7] ^= 0x01
    with pytest.raises(ValueError, match="CRC"):
        decode(bytes(f))


def test_roundtrip():
    assert decode(encode(1, 42, -1234, 3)) == dict(ver=1, seq=42, temp=-1234, status=3)
