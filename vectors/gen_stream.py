"""Génère les vecteurs de flux (spec/stream.md) par construction.

Chaque cas est assemblé à partir de trames connues et de bruit choisi.
Le résultat attendu est écrit à la main, cas par cas ; le script vérifie
seulement que la construction tient (pas de 0xA5 parasite, CRC vraiment
faux là où il doit l'être). Il n'utilise pas le code de py/.
"""
import binascii
import json
import pathlib

from gen_vectors import frame

ROOT = pathlib.Path(__file__).resolve().parent.parent


def msg(ver, seq, temp, status):
    return dict(ver=ver, seq=seq, temp=temp, status=status)


def crc_ok(b8: bytes) -> bool:
    return binascii.crc_hqx(b8[:6], 0xFFFF) == int.from_bytes(b8[6:8], "big")


def no_sof(b: bytes) -> bytes:
    assert 0xA5 not in b, f"0xA5 parasite dans {b.hex()}"
    return b


A, B, C = msg(1, 1, 2150, 0), msg(1, 2, 2160, 0), msg(1, 3, -1234, 0x03)
FA, FB, FC = frame(**A), frame(**B), frame(**C)

# Trame A au CRC faux : un bit du CRC inversé.
FA_BAD = FA[:7] + bytes([FA[7] ^ 0x01])
assert not crc_ok(FA_BAD)
no_sof(FA_BAD[1:])

# Faux départ : 0xA5 0x00 suivis d'une vraie trame.
FAUX = bytes([0xA5, 0x00]) + FA
assert not crc_ok(FAUX[:8])

# Trame dont le SEQ vaut 0xA5 : valide, l'octet 0xA5 interne ne compte pas.
D = msg(1, 0xA5, 2500, 0)
FD = frame(**D)

NOISE = no_sof(bytes([0x00, 0xFF, 0x13, 0x37, 0x42]))

# (nom, morceaux reçus, trames attendues, crc_errors, skipped, pending)
CASES = [
    ("une_trame",        [FA],                       [A],       0, 0, 0),
    ("trois_trames",     [FA + FB + FC],             [A, B, C], 0, 0, 0),
    ("bruit_avant",      [NOISE + FA],               [A],       0, 5, 0),
    ("bruit_apres",      [FA + NOISE],               [A],       0, 5, 0),
    ("crc_faux",         [FA_BAD + FB],              [B],       1, 8, 0),
    ("faux_depart",      [FAUX],                     [A],       1, 2, 0),
    ("sof_dans_trame",   [FD + FB],                  [D, B],    0, 0, 0),
    ("coupee_en_deux",   [FA[:3], FA[3:] + FB],      [A, B],    0, 0, 0),
    ("octet_par_octet",  [bytes([x]) for x in FA + FB], [A, B], 0, 0, 0),
    ("fin_incomplete",   [FA + FB[:5]],              [A],       0, 0, 5),
]


def main():
    vectors = []
    for name, chunks, frames, crc_errors, skipped, pending in CASES:
        total = sum(len(c) for c in chunks)
        assert 8 * len(frames) + skipped + pending == total, name
        vectors.append(dict(name=name, chunks=[c.hex() for c in chunks], frames=frames,
                            crc_errors=crc_errors, skipped=skipped, pending=pending))
    (ROOT / "vectors" / "stream.json").write_text(json.dumps(vectors, indent=2) + "\n", newline="\n")

    lines = ["/* Genere par vectors/gen_stream.py, ne pas editer. */",
             "/* Le type stream_case_t est defini dans c/test_stream.c. */",
             "static const stream_case_t stream_golden[] = {"]
    lines += [c_case(v) for v in vectors]
    lines += ["};", "#define STREAM_GOLDEN_COUNT (sizeof stream_golden / sizeof stream_golden[0])", ""]
    (ROOT / "c" / "stream_golden.h").write_text("\n".join(lines), newline="\n")
    print(f"stream.json, stream_golden.h : {len(vectors)} vecteurs")


def c_case(v):
    """Un cas au format stream_case_t (c/test_stream.c)."""
    data = b"".join(bytes.fromhex(c) for c in v["chunks"])
    hexa = ", ".join(f"0x{x:02X}" for x in data)
    sizes = ", ".join(str(len(bytes.fromhex(c))) for c in v["chunks"])
    frames = ", ".join(f'{{{f["ver"]}, {f["seq"]}, {f["temp"]}, {f["status"]}}}' for f in v["frames"])
    return (f'    {{"{v["name"]}", {{{hexa}}}, {len(data)}, {{{sizes}}}, {len(v["chunks"])},\n'
            f'     {{{frames}}}, {len(v["frames"])}, {v["crc_errors"]}, {v["skipped"]}, {v["pending"]}}},')


if __name__ == "__main__":
    main()
