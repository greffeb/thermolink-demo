# ThermoLink

Projet fil rouge du Club IA Elsys. Petit, complet, testable : de quoi montrer ce qu'un agent de codage fait (et rate) sur un vrai dépôt.

## Le projet en une minute

Une sonde de température envoie une trame de 8 octets :

```
A5 | VER | SEQ | TEMP (2 octets) | STATUS | CRC (2 octets)
```

Le CRC (CRC-16/CCITT-FALSE) protège les 6 premiers octets. Le dépôt contient un encodeur et un décodeur en C et en Python, qui doivent produire exactement les mêmes octets.

| Dossier | Rôle |
|---|---|
| `spec/frame.md` | La spécification. C'est la référence. |
| `c/` | Implémentation C99 et ses tests |
| `py/` | Même API en Python et ses tests |
| `vectors/` | Générateur des vecteurs golden, avec un oracle indépendant (`binascii.crc_hqx`) |
| `docs/` | Scripts des démos |
| `Makefile` | `make test` lance tous les tests |

## Prérequis

- `gcc` (ou `cc`), `make`, `python3`, `pytest` (`pip install pytest`)
- Sous Windows : WSL ou MSYS2 (Git Bash seul n'a ni `make` ni `gcc`)

## Commandes

```sh
make test      # tests C et Python
make vectors   # régénère vectors/golden.json et c/golden.h
```

## Branches et tags

| Référence | État |
|---|---|
| `s1-ref` (tag) | Tout est vert |
| `demo/s1` (branche) | Bug CRC volontaire, pour la démo et le TP de la séance 1 |

Un tag de départ par séance s'ajoutera au fil du club.

## Volontairement absent

`AGENTS.md` : c'est l'exercice du TP 1.

## Règle

Aucun code client ni donnée Elsys dans un modèle gratuit ou un serveur MCP tiers. Ce dépôt est public : ne rien y pousser de confidentiel.
