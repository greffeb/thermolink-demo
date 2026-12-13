# ThermoLink — décodage d'un flux

Les trames de `frame.md` arrivent sur une liaison série, collées les unes aux autres, sans séparateur. Le flux peut contenir du bruit, des trames corrompues et des trames coupées entre deux lectures.

## API

Classe `StreamDecoder`, dans `py/stream.py`.

| Élément | Rôle |
|---|---|
| `feed(data: bytes) -> list[dict]` | Ajoute des octets reçus. Renvoie les trames valides trouvées, dans l'ordre, au format de `decode()` |
| `crc_errors` | Nombre de trames rejetées pour CRC faux, depuis la création |
| `skipped` | Nombre d'octets jetés, depuis la création |
| `pending` | Nombre d'octets gardés en attente de la suite |

## Algorithme

Après chaque `feed`, tant que le tampon n'est pas vide :

1. Si le premier octet n'est pas `0xA5` : le jeter (`skipped += 1`).
2. Sinon, s'il y a moins de 8 octets : s'arrêter et attendre le prochain `feed`.
3. Sinon, contrôler les 8 premiers octets avec `decode()` de `py/thermolink.py` :
   - trame valide : la renvoyer, retirer les 8 octets ;
   - CRC faux : `crc_errors += 1`, jeter **uniquement** l'octet `0xA5` (`skipped += 1`), puis reprendre à l'octet suivant. Une vraie trame peut commencer dans les 7 octets qui suivent.

Le décodeur ne vérifie rien d'autre que `decode()` : une trame au CRC faux est toujours rejetée, quelle que soit son origine.

## Bilan

À tout moment : `8 × trames renvoyées + skipped + pending = octets reçus`.
