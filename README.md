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
- Sous Windows : suivre le tutoriel ci-dessous (Git Bash seul n'a ni `make` ni `gcc`)

## Installation sous Windows

Toutes les commandes se lancent dans **PowerShell**.

### 1. Installer Git et MSYS2 (une seule fois)

```powershell
winget install -e --id Git.Git
winget install -e --id MSYS2.MSYS2
```

MSYS2 doit être dans `C:\msys64` (emplacement par défaut). **Fermer PowerShell et le rouvrir.**

### 2. Installer le compilateur, make et pytest (une seule fois)

```powershell
C:\msys64\usr\bin\bash.exe -lc "pacman -Syu --noconfirm"
C:\msys64\usr\bin\bash.exe -lc "pacman -Syu --noconfirm"
C:\msys64\usr\bin\bash.exe -lc "pacman -S --needed --noconfirm make mingw-w64-ucrt-x86_64-gcc mingw-w64-ucrt-x86_64-python-pytest"
```

La mise à jour est volontairement lancée deux fois : la première peut s'interrompre après avoir mis à jour le cœur de MSYS2.

### 3. Récupérer le dépôt (une seule fois)

```powershell
git clone https://github.com/greffeb/thermolink-demo.git
cd thermolink-demo
```

### 4. Ajouter MSYS2 au PATH (une seule fois)

```powershell
[Environment]::SetEnvironmentVariable('Path', 'C:\msys64\ucrt64\bin;C:\msys64\usr\bin;' + [Environment]::GetEnvironmentVariable('Path', 'User'), 'User')
```

Puis **redémarrer Windows**, pour que toutes les applications voient le nouveau PATH, y compris un agent de codage (OpenCode, Claude Code…) lancé normalement.

Ce réglage est permanent et vaut pour votre compte : les outils MSYS2 (dont `python3`) passent avant ceux du PATH utilisateur. Pour l'annuler, retirer ces deux dossiers dans « Modifier les variables d'environnement pour votre compte ».

### 5. Compiler et tester

Depuis le dossier `thermolink-demo` :

```powershell
make test
```

Résultat attendu sur `main` : `C : OK` et `8 passed`. Sur la branche `demo/s1` (`git switch demo/s1`), l'échec est volontaire.

### En cas de problème

```powershell
Get-Command gcc, make, python3 | Select-Object Name, Source
```

Les trois chemins doivent commencer par `C:\msys64`. Sinon, vérifier l'étape 4 et redémarrer Windows. Si c'est toujours le cas, une autre installation placée dans le PATH système passe avant.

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
