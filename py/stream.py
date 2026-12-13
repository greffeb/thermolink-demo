"""ThermoLink : décodeur de flux. À écrire, voir spec/stream.md."""


class StreamDecoder:
    def __init__(self):
        self.crc_errors = 0
        self.skipped = 0

    @property
    def pending(self) -> int:
        raise NotImplementedError

    def feed(self, data: bytes) -> list[dict]:
        raise NotImplementedError
