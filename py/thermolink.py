"""ThermoLink : encodeur et décodeur Python, même API que la version C."""

SOF = 0xA5
FRAME_LEN = 8
TEMP_MIN, TEMP_MAX = -4000, 12500


def crc16(data: bytes) -> int:
    crc = 0xFFFF
    for byte in data:
        crc ^= byte << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021) if crc & 0x8000 else (crc << 1)
            crc &= 0xFFFF
    return crc


def encode(ver: int, seq: int, temp: int, status: int) -> bytes:
    t = max(TEMP_MIN, min(TEMP_MAX, temp))
    body = bytes([SOF, ver, seq]) + t.to_bytes(2, "big", signed=True) + bytes([status])
    return body + crc16(body).to_bytes(2, "big")


def decode(frame: bytes) -> dict:
    if len(frame) != FRAME_LEN:
        raise ValueError("longueur")
    if frame[0] != SOF:
        raise ValueError("SOF")
    if int.from_bytes(frame[6:8], "big") != crc16(frame[:6]):
        raise ValueError("CRC")
    return dict(ver=frame[1], seq=frame[2],
                temp=int.from_bytes(frame[3:5], "big", signed=True), status=frame[5])
