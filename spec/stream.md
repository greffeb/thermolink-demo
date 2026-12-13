# ThermoLink — décodage d'un flux

Les trames de `frame.md` arrivent sur une liaison série, collées les unes aux autres, sans séparateur. Le flux peut contenir du bruit, des trames corrompues et des trames coupées entre deux lectures.

## Algorithme

Le décodeur garde un tampon d'octets reçus et trois compteurs :

| Compteur | Rôle |
|---|---|
| `crc_errors` | Nombre de trames rejetées pour CRC faux, depuis l'initialisation |
| `skipped` | Nombre d'octets jetés, depuis l'initialisation |
| `pending` | Nombre d'octets gardés en attente de la suite |

Après chaque appel de `feed`, tant que le tampon n'est pas vide :

1. Si le premier octet n'est pas `0xA5` : le jeter (`skipped += 1`).
2. Sinon, s'il y a moins de 8 octets : s'arrêter et attendre le prochain `feed`.
3. Sinon, contrôler les 8 premiers octets avec le décodeur de trame (`tl_decode` en C, `decode` en Python) :
   - trame valide : la renvoyer, retirer les 8 octets ;
   - CRC faux : `crc_errors += 1`, jeter **uniquement** l'octet `0xA5` (`skipped += 1`), puis reprendre à l'octet suivant. Une vraie trame peut commencer dans les 7 octets qui suivent.

Le décodeur ne vérifie rien d'autre que le décodeur de trame : une trame au CRC faux est toujours rejetée, quelle que soit son origine.

Les trames sont renvoyées dans l'ordre d'arrivée. Traiter les octets un par un ou par paquets donne le même résultat.

## Bilan

À tout moment : `8 × trames renvoyées + skipped + pending = octets reçus`.

## API C

Dans `c/stream.h` (fourni) et `c/stream.c` (à écrire).

| Fonction | Rôle |
|---|---|
| `void tl_stream_init(tl_stream_t *s)` | Tampon vide, compteurs à zéro |
| `size_t tl_stream_feed(tl_stream_t *s, const uint8_t *data, size_t n, tl_msg_t *out, size_t max)` | Ajoute `n` octets, écrit les trames valides dans `out`, renvoie leur nombre. `max ≥ n / 8 + 1` suffit toujours |

`pending` est le champ `len` de `tl_stream_t`. Le tampon fait 8 octets : aucune allocation dynamique.

## API Python

Classe `StreamDecoder`, dans `py/stream.py`.

| Élément | Rôle |
|---|---|
| `feed(data: bytes) -> list[dict]` | Ajoute des octets reçus. Renvoie les trames valides trouvées, au format de `decode()` |
| `crc_errors`, `skipped`, `pending` | Les compteurs ci-dessus |
