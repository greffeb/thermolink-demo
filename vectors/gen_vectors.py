"""Génère les vecteurs golden à partir de la spec, avec un oracle indépendant.

L'oracle est binascii.crc_hqx (CRC-CCITT de la bibliothèque standard),
pas le code de py/ : si les deux implémentations se trompent de la même
façon, les vecteurs ne les suivent pas.
"""
import binascii
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

CASES = [
    ("nominal",        dict(ver=1, seq=0,   temp=2150,   status=0)),
    ("negatif",        dict(ver=1, seq=1,   temp=-1234,  status=0x03)),
    ("zero",           dict(ver=1, seq=255, temp=0,      status=0)),
    ("sature_haut",    dict(ver=1, seq=10,  temp=20000,  status=0)),
    ("sature_bas",     dict(ver=1, seq=11,  temp=-5000,  status=0)),
]


def frame(ver, seq, temp, status):
    t = max(-4000, min(12500, temp))
    body = bytes([0xA5, ver, seq]) + t.to_bytes(2, "big", signed=True) + bytes([status])
    crc = binascii.crc_hqx(body, 0xFFFF)  # CRC-16/CCITT-FALSE
    return body + crc.to_bytes(2, "big")


def main():
    assert binascii.crc_hqx(b"123456789", 0xFFFF) == 0x29B1
    vectors = [dict(name=n, **p, frame=frame(**p).hex()) for n, p in CASES]
    (ROOT / "vectors" / "golden.json").write_text(json.dumps(vectors, indent=2) + "\n", newline="\n")

    lines = ["/* Genere par vectors/gen_vectors.py, ne pas editer. */",
             "#ifndef GOLDEN_H", "#define GOLDEN_H", '#include "thermolink.h"',
             "typedef struct { const char *name; tl_msg_t msg; uint8_t frame[TL_FRAME_LEN]; } golden_t;",
             "static const golden_t golden[] = {"]
    for v in vectors:
        b = ", ".join(f"0x{x:02X}" for x in bytes.fromhex(v["frame"]))
        lines.append(f'    {{"{v["name"]}", {{{v["ver"]}, {v["seq"]}, {v["temp"]}, {v["status"]}}}, {{{b}}}}},')
    lines += ["};", "#define GOLDEN_COUNT (sizeof golden / sizeof golden[0])", "#endif", ""]
    (ROOT / "c" / "golden.h").write_text("\n".join(lines), newline="\n")
    print(f"golden.json : {len(vectors)} vecteurs")


if __name__ == "__main__":
    main()
