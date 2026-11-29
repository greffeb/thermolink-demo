# ThermoLink — format de trame v1

Trame de 8 octets, envoyée par une sonde de température.

| Octet | Champ  | Description |
|-------|--------|-------------|
| 0     | SOF    | Début de trame, toujours 0xA5 |
| 1     | VER    | Version du format, 0x01 |
| 2     | SEQ    | Numéro de séquence, 0..255, reboucle |
| 3-4   | TEMP   | Température, int16 big-endian, en 0,01 °C, saturée à [-40,00 ; +125,00] |
| 5     | STATUS | Bits d'état (libre en v1) |
| 6-7   | CRC    | CRC-16 sur les octets 0 à 5, big-endian |

## CRC

CRC-16/CCITT-FALSE : poly 0x1021, init 0xFFFF, sans réflexion, xorout 0x0000.
Valeur de contrôle : CRC("123456789") = 0x29B1.

## Décodage

Le décodeur refuse une trame si : longueur ≠ 8, SOF ≠ 0xA5, ou CRC faux.
