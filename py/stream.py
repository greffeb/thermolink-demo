"""ThermoLink : décodeur de flux (spec/stream.md)."""
from thermolink import FRAME_LEN, SOF, decode


class StreamDecoder:
    def __init__(self):
        self._buf = bytearray()
        self.crc_errors = 0
        self.skipped = 0

    @property
    def pending(self) -> int:
        return len(self._buf)

    def feed(self, data: bytes) -> list[dict]:
        self._buf += data
        frames = []
        while self._buf:
            if self._buf[0] != SOF:
                del self._buf[0]
                self.skipped += 1
            elif len(self._buf) < FRAME_LEN:
                break
            else:
                try:
                    frames.append(decode(bytes(self._buf[:FRAME_LEN])))
                    del self._buf[:FRAME_LEN]
                except ValueError:
                    self.crc_errors += 1
                    self.skipped += 1
                    del self._buf[0]
        return frames
