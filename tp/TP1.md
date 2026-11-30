# TP 1 : du chat à l'agent

Outil : OpenCode avec un modèle gratuit.

> **Règle** : aucun code client ni donnée Elsys dans un modèle gratuit. Ce dépôt est public : ne pousse rien.

## Avant de commencer (10 min)

1. Dépôt cloné et `make test` vert sur `main` (voir le [README](../README.md), section Windows).
2. **App de bureau** OpenCode installée : https://opencode.ai/download. Lance-la normalement. Sous Windows, l'étape 4 du README (PATH, puis redémarrage) doit être faite, sinon l'agent ne trouvera ni `make` ni `gcc`.
3. Dans OpenCode : ouvre le dossier `thermolink-demo` (`Ctrl+O`), tape `/connect` pour te connecter, puis `/model` pour choisir le modèle.
   - Principal : **DeepSeek V4.1 Flash Free**. Secours : **Hy4 flash Free**.

Raccourcis utiles : `/agent` change d'agent (plan ↔ build), `Ctrl+N` ouvre une nouvelle session, `Ctrl+Shift+R` affiche le diff.

Les commandes `git` et `make` se tapent dans un terminal (PowerShell ou celui intégré à l'app).

## Exercice 1 : refaire la démo (30 min)

```sh
git switch demo/s1
make test          # échec volontaire côté C
```

1. Dans OpenCode, passe sur l'agent **plan**, puis :
   > `make test` échoue. Trouve la cause en t'appuyant sur `spec/frame.md`.
2. Lis son raisonnement : quels fichiers ouvre-t-il, dans quel ordre ? Le correctif proposé est-il justifié par la spec ?
3. Passe sur l'agent **build** :
   > Applique ce correctif, puis relance `make test`.
4. Relis le diff (`git diff` dans un terminal).

**Réussi si** `make test` affiche `C : OK` et `8 passed`, **et** le diff ne touche qu'une ligne de `c/thermolink.c`. Si l'agent modifie la spec, les tests ou les vecteurs, c'est un échec, même si tout est vert.

Pour recommencer : `git restore c/thermolink.c`.

## Exercice 2 : écrire l'AGENTS.md (20 min)

1. `git restore c/thermolink.c`, puis dans OpenCode : `/init`.
2. Relis le fichier généré et coupe tout ce que l'agent trouverait seul en lisant le code.
3. Vérifie : nouvelle session (`Ctrl+N`), puis demande « Comment lance-t-on les tests ici, et qu'as-tu interdiction de modifier ? »

**Réussi si** le fichier fait moins de 30 lignes, contient `make test`, interdit de modifier `spec/` et `vectors/`, et si l'agent répond juste à la question 3.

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
| `make` ou `gcc` introuvable | Refais l'étape 4 du README si besoin, puis redémarre Windows |
| L'agent tourne en rond | Nouvelle session (`Ctrl+N`) et un prompt plus précis : « Compare les paramètres CRC de la spec avec le code C. » |
| Il veut modifier un test ou un vecteur | Refuse. C'est le sujet de la séance 2. |
