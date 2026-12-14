# Démo séance 1 : le test CRC échoue

Branche `demo/s1`. Bug volontaire : init du CRC à `0x0000` au lieu de `0xFFFF` (CRC-16/XMODEM au lieu de CCITT-FALSE). La spec impose `0xFFFF` et la valeur de contrôle `0x29B1`.

En séance, le bug était dans `c/thermolink.c`. Il est maintenant dans `py/thermolink.py`.

## Déroulé

1. **Chat** : coller la sortie des tests dans un chat. Il propose une hypothèse sans voir le code.
2. **Agent, mode plan** : « Les tests échouent. Trouve la cause en t'appuyant sur `spec/frame.md`. Ne modifie rien. »
3. **Exécution** : accepter le correctif, relancer les tests, relire `git diff` (une ligne).

## Remise à zéro

```sh
git restore py/thermolink.py
```
