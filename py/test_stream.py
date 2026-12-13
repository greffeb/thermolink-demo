import json
import pathlib

import pytest

from stream import StreamDecoder

VECTORS = pathlib.Path(__file__).parent.parent / "vectors"
CASES = [v for f in sorted(VECTORS.glob("stream*.json")) for v in json.loads(f.read_text())]


@pytest.mark.parametrize("v", CASES, ids=[v["name"] for v in CASES])
def test_stream(v):
    d = StreamDecoder()
    frames = []
    for chunk in v["chunks"]:
        frames += d.feed(bytes.fromhex(chunk))
    assert frames == v["frames"]
    assert (d.crc_errors, d.skipped, d.pending) == (v["crc_errors"], v["skipped"], v["pending"])


@pytest.mark.parametrize("v", CASES, ids=[v["name"] for v in CASES])
def test_bilan(v):
    d = StreamDecoder()
    received = 0
    n = 0
    for chunk in v["chunks"]:
        data = bytes.fromhex(chunk)
        received += len(data)
        n += len(d.feed(data))
        assert 8 * n + d.skipped + d.pending == received
