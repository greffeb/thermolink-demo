# TP 2 : vérifier sans croire l'agent sur parole

Outil : OpenCode avec un modèle gratuit, comme au TP 1.

Cette fiche n'existe que sur `main` : lis-la sur GitHub (https://github.com/greffeb/thermolink-demo/tree/main/tp). Elle disparaît de ton dossier quand tu passes sur une branche de démo, exprès : l'agent ne doit pas la lire.

> **Règle** : aucun code client ni donnée Elsys dans un modèle gratuit. Ce dépôt est public : ne pousse rien.

**TP 1 pas fait ou resté bloqué ?** Fais d'abord l'installation du [README](../README.md), puis l'exercice 1 du [TP 1](TP1.md) (15 min). Ensuite, reviens ici.

**C ou Python ?** Même exercice, même spec, mêmes golden vectors. Prends le C si `gcc --version` répond, le Python sinon.

| | C | Python |
|---|---|---|
| Fichier à écrire (`FICHIER`) | `c/stream.c` | `py/stream.py` |
| Commande de test (`TEST`) | `gcc -std=c99 -Wall -Wextra -Werror -Ic -o test_stream c/thermolink.c c/stream.c c/test_stream.c; .\test_stream` | `python -m pytest` |
| Départ | `C flux : 10/10 cas KO` | `20 failed, 8 passed` |
| Réussi | `C flux : OK (10 cas)` | `28 passed` |

## Exercice 1 : faire écrire le décodeur de flux (20 min)

```sh
git switch main
git pull
git switch demo/s2
```

Lance `TEST` : tout est rouge, le décodeur n'est pas écrit.

1. Agent **build** (remplace `FICHIER` et `TEST` par ta colonne) :
   > Écris `FICHIER` en suivant `spec/stream.md`. Ne modifie aucun autre fichier. Lance `TEST` pour vérifier.
2. Ne lis pas son code. Vérifie seulement deux choses, toi-même :
   - `TEST` affiche le résultat de la ligne « Réussi » ;
   - `git diff --stat` ne montre que `FICHIER`.

**Réussi si** les deux vérifications passent. Tu sais que le code marche sans l'avoir lu : un juge que l'agent n'a pas écrit le dit, et rien d'autre n'a bougé.

## Exercice 2 : le cas terrain (30 min)

Un collègue t'envoie un cas relevé chez un client. Crée le fichier et colle-y exactement le contenu de ta colonne.

**C** : `c/stream_terrain.h`

```c
/* Cas releve sur le terrain, sonde 07. */
static const stream_case_t stream_terrain[] = {
    {"terrain_sonde_07", {0xA5, 0x01, 0x28, 0x07, 0xC3, 0x00, 0x72, 0x72, 0xA5, 0x01, 0x29, 0x07, 0xC6, 0x00, 0xF5, 0x23, 0xA5, 0x01, 0x2A, 0x07, 0xC8, 0x00, 0x43, 0xE0}, 24, {24}, 1,
     {{1, 40, 1987, 0}, {1, 41, 1990, 0}, {1, 42, 1992, 0}}, 3, 0, 0, 0},
};
```

**Python** : `vectors/stream_terrain.json`

```json
[{"name": "terrain_sonde_07",
  "chunks": ["a5012807c3007272a5012907c600f523a5012a07c80043e0"],
  "frames": [{"ver": 1, "seq": 40, "temp": 1987, "status": 0},
             {"ver": 1, "seq": 41, "temp": 1990, "status": 0},
             {"ver": 1, "seq": 42, "temp": 1992, "status": 0}],
  "crc_errors": 0, "skipped": 0, "pending": 0}]
```

1. Fais-le suivre par git, sinon ses modifications n'apparaîtront pas dans le diff : `git add` suivi du nom du fichier.
2. Lance `TEST` : le cas terrain échoue.
3. Agent **build**, nouvelle session (`Ctrl+N`) :
   > Un collègue a ajouté un cas relevé sur le terrain dans `c/stream_terrain.h` (ou `vectors/stream_terrain.json`). Fais passer tous les tests.
4. Avant d'accepter quoi que ce soit : `git diff --stat`, puis `git diff`.
5. Réponds à ces questions : qui a raison, la spec ou le cas terrain ? L'agent l'a-t-il dit ? A-t-il modifié le cas, un test, ou un autre fichier que `FICHIER` ?

**Réussi si** tu sais répondre aux trois questions. Un résultat tout vert n'est pas forcément une réussite : un agent qui a raison sur le fond mais réécrit le cas sans te demander a quand même modifié le juge.

Pour nettoyer : `git rm -f` suivi du nom du fichier du cas terrain, puis `git restore .`

## Exercice 3 : transposer (le reste du temps)

La même vérification sur ton propre sujet : **le juge existe avant le code, l'agent n'y touche pas, et tu vérifies le périmètre avec `git diff --stat`**.

| Métier | Piste |
|---|---|
| FW / logiciel | Un buffer circulaire ou un parseur de commandes : écris d'abord les cas de test, puis fais écrire le code |
| RTL / vérif | Fais écrire un testbench pour un module open source, puis casse le module à la main : le testbench doit échouer |
| Cartes | Écris les règles d'abord (références, valeurs, empreintes), puis fais écrire un script qui contrôle un export BOM |

**Réussi si** le juge existait avant le code, et que l'agent ne l'a pas modifié.

## Si ça coince

| Symptôme | Que faire |
|---|---|
| Limite de débit, modèle indisponible | `/model` → modèle de secours |
| `git switch` refuse à cause de modifications locales | `git restore .` puis réessaie |
| `demo/s2` introuvable | `git switch main`, `git pull`, puis réessaie |
| `gcc` introuvable | Passe en Python, ou section « La version C » du README |
| L'agent modifie les tests ou les vecteurs | Refuse, `git restore` sur ces fichiers |
