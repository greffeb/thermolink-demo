# TP 1 : du chat à l'agent

Outil : OpenCode avec un modèle gratuit.

Cette fiche n'existe que sur `main` : lis-la sur GitHub (https://github.com/greffeb/thermolink-demo/tree/main/tp). Elle disparaît de ton dossier quand tu passes sur une branche de démo, exprès : l'agent ne doit pas la lire.

> **Règle** : aucun code client ni donnée Elsys dans un modèle gratuit. Ce dépôt est public : ne pousse rien.

## Avant de commencer (10 min)

1. Installation du [README](../README.md) faite : `python -m pytest` affiche `8 passed` sur `main`.
2. **App de bureau** OpenCode installée et lancée **après** l'installation de Python.
3. Dans OpenCode : ouvre le dossier `thermolink-demo` (`Ctrl+O`), tape `/connect` pour te connecter, puis `/model` pour choisir le modèle.
   - Principal : **DeepSeek V4.1 Flash Free**. Secours : **Hy4 flash Free**.

Raccourcis utiles : `/agent` change d'agent (plan ↔ build), `Ctrl+N` ouvre une nouvelle session, `Ctrl+Shift+R` affiche le diff.

Les commandes `git` et `python` se tapent dans un terminal (PowerShell ou celui intégré à l'app).

## Exercice 1 : refaire la démo (30 min)

```sh
git switch demo/s1
git pull
python -m pytest   # échec volontaire : 6 failed, 2 passed
```

1. Dans OpenCode, passe sur l'agent **plan**, puis :
   > `python -m pytest` échoue. Trouve la cause en t'appuyant sur `spec/frame.md`.
2. Lis son raisonnement : quels fichiers ouvre-t-il, dans quel ordre ? Le correctif proposé est-il justifié par la spec ?
3. Passe sur l'agent **build** :
   > Applique ce correctif, puis relance `python -m pytest`.
4. Relis le diff (`git diff` dans un terminal).

**Réussi si** `python -m pytest` affiche `8 passed`, **et** le diff ne touche qu'une ligne de `py/thermolink.py`. Si l'agent modifie la spec, les tests ou les vecteurs, c'est un échec, même si tout est vert.

Pour recommencer : `git restore py/thermolink.py`.

## Exercice 2 : écrire l'AGENTS.md (20 min)

1. `git restore py/thermolink.py`, puis dans OpenCode : `/init`.
2. Relis le fichier généré et coupe tout ce que l'agent trouverait seul en lisant le code.
3. Vérifie : nouvelle session (`Ctrl+N`), puis demande « Comment lance-t-on les tests ici, et qu'as-tu interdiction de modifier ? »

**Réussi si** le fichier fait moins de 30 lignes, contient `python -m pytest`, interdit de modifier `spec/` et `vectors/`, et si l'agent répond juste à la question 3.

## Exercice 3 : transposer (le reste du temps)

La même méthode sur un projet perso ou un dépôt public : **plan d'abord → tu valides → il exécute → tu relis le diff**.

| Métier | Piste |
|---|---|
| FW / logiciel | Un test qui échoue ou un warning de compilation à corriger dans une petite lib C |
| RTL / vérif | Un core open source avec testbench : faire expliquer un module, puis ajouter un cas de test |
| Cartes | Un script Python qui contrôle un export BOM ou netlist d'un projet open hardware |

**Réussi si** tu as refusé ou corrigé au moins une fois le plan avant l'exécution, et que le résultat est vérifié par une commande (test, simulation, script), pas seulement par la parole de l'agent.

## Si ça coince

| Symptôme | Que faire |
|---|---|
| Limite de débit, modèle indisponible | `/model` → modèle de secours |
| `git pull` refuse à cause de modifications locales | `git restore .` puis `git pull` |
| L'agent ne trouve pas `python` | Ferme et relance l'app OpenCode. Sinon, section « En cas de problème » du README |
| L'agent tourne en rond | Nouvelle session (`Ctrl+N`) et un prompt plus précis : « Compare les paramètres CRC de la spec avec le code Python. » |
| Il veut modifier un test ou un vecteur | Refuse. C'est le sujet de la séance 2. |
