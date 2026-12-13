# ThermoLink

Projet fil rouge du Club IA Elsys. Petit, complet, testable : de quoi montrer ce qu'un agent de codage fait (et rate) sur un vrai dépôt.

## Le projet en une minute

Une sonde de température envoie une trame de 8 octets :

```
A5 | VER | SEQ | TEMP (2 octets) | STATUS | CRC (2 octets)
```

Le CRC (CRC-16/CCITT-FALSE) protège les 6 premiers octets. Le dépôt contient un encodeur et un décodeur en Python, et la même chose en C, qui doivent produire exactement les mêmes octets.

| Dossier | Rôle |
|---|---|
| `spec/` | Les spécifications. C'est la référence. |
| `py/` | Implémentation Python et ses tests : le fil rouge des TP |
| `c/` | Même API en C99 et ses tests (voir « La version C ») |
| `vectors/` | Générateur des vecteurs golden, avec un oracle indépendant (`binascii.crc_hqx`) |
| `tp/` | Les fiches TP |

## Installation sous Windows

Il faut seulement Git, Python et pytest. Toutes les commandes se lancent dans **PowerShell**.

### 1. Installer Git et Python (une seule fois)

```powershell
winget install -e --id Git.Git
winget install 9NQ7512CXL7T -e --accept-package-agreements --disable-interactivity
```

La seconde ligne installe le gestionnaire d'installation Python officiel. **Fermer PowerShell et le rouvrir**, puis :

```powershell
py install default
python -m pip install pytest
```

### 2. Récupérer le dépôt (une seule fois)

```powershell
git clone https://github.com/greffeb/thermolink-demo.git
cd thermolink-demo
```

Déjà cloné au TP 1 ? Depuis le dossier `thermolink-demo` :

```powershell
git switch main
git restore .
git pull
```

### 3. Tester

Depuis le dossier `thermolink-demo` :

```powershell
python -m pytest
```

Résultat attendu sur `main` : `8 passed`.

### 4. OpenCode

Installer l'**app de bureau** : https://opencode.ai/download. Si elle était ouverte pendant l'installation de Python, la fermer et la relancer : sinon l'agent ne trouvera pas `python`.

### En cas de problème

| Symptôme | Que faire |
|---|---|
| `python` ouvre le Microsoft Store ou est introuvable | Menu Démarrer → « Gérer les alias d'exécution d'application » : vérifier que les alias « Python (default) » sont activés. S'ils le sont déjà, les désactiver puis les réactiver. Rouvrir PowerShell. |
| `No module named pytest` | Relancer `python -m pip install pytest` |
| Toujours bloqué | Remplacer `python` par `py` dans les commandes |

## Commandes

```sh
python -m pytest              # tous les tests Python
python vectors/gen_vectors.py # régénère vectors/golden.json et c/golden.h
```

## Branches et tags

| Référence | État |
|---|---|
| `main` | Tout est vert |
| `demo/s1` (branche) | Bug CRC volontaire, pour le TP 1 |
| `demo/s2` (branche) | Point de départ du TP 2 (C et Python) |
| `s1-ref` (tag) | Ancienne référence de la séance 1 (version C) |

## Volontairement absent

`AGENTS.md` : c'est l'exercice du TP 1.

## Règle

Aucun code client ni donnée Elsys dans un modèle gratuit ou un serveur MCP tiers. Ce dépôt est public : ne rien y pousser de confidentiel.

## La version C (facultative)

La démo de la séance 2 est en C, et le TP 2 peut se faire en C. Il faut alors un `gcc` dans le PATH. `make` n'est pas nécessaire.

Vérifier d'abord : `gcc --version` dans PowerShell. Si la commande répond, rien à installer.

Sinon, deux possibilités :

- **WinLibs** (gcc seul, plus léger) : `winget install -e --id BrechtSanders.WinLibs.POSIX.UCRT`, puis fermer et rouvrir PowerShell et vérifier `gcc --version`. *Non testé sur un poste de l'agence.*
- **MSYS2** (la procédure du TP 1, plus longue) :

```powershell
winget install -e --id MSYS2.MSYS2
C:\msys64\usr\bin\bash.exe -lc "pacman -Syu --noconfirm"
C:\msys64\usr\bin\bash.exe -lc "pacman -Syu --noconfirm"
C:\msys64\usr\bin\bash.exe -lc "pacman -S --needed --noconfirm make mingw-w64-ucrt-x86_64-gcc"
[Environment]::SetEnvironmentVariable('Path', 'C:\msys64\ucrt64\bin;C:\msys64\usr\bin;' + [Environment]::GetEnvironmentVariable('Path', 'User'), 'User')
```

Puis redémarrer Windows. Si OpenCode était ouvert, le relancer : sinon l'agent ne trouvera pas `gcc`.

Tests C de la trame, depuis le dossier du dépôt :

```powershell
gcc -std=c99 -Wall -Wextra -Werror -Ic -o test_c c/thermolink.c c/test_thermolink.c; .\test_c
```

Résultat attendu : `C : OK`. Avec `make` (MSYS2, Linux, WSL) : `make test`.
