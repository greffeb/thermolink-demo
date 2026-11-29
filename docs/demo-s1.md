# Démo séance 1 : le test CRC échoue

Durée : 12 à 15 min. Outil : Claude Code. Branche : `demo/s1`.

## Ce que la démo montre

Le même problème traité deux fois :

1. dans un chat, où l'ingénieur fait tout le travail autour du modèle ;
2. avec un agent, qui lit le dépôt, propose un correctif, l'applique et relance les tests.

## Le bug

Sur `demo/s1`, le commit « optim CRC » remplace la valeur initiale du CRC `0xFFFF` par `0x0000` dans `c/thermolink.c`. Le résultat est un autre CRC qui existe (CRC-16/XMODEM) : valeur fausse mais plausible. La spec impose `init 0xFFFF` et la valeur de contrôle `0x29B1`.

Le Python n'a pas le bug : seuls les tests C échouent.

## Préparation (la veille)

- [ ] Claude Code ≥ 2.1.277 (`claude --version`)
- [ ] Aucun `CLAUDE.md` dans le dépôt ni dans un dossier parent
- [ ] `git checkout demo/s1 && make test` : 6 tests KO côté C
- [ ] Un chat ouvert dans le navigateur (claude.ai ou autre), conversation vide
- [ ] Police du terminal agrandie, assez pour le fond de la salle
- [ ] Enregistrer une exécution complète en vidéo (plan B)

## Acte 1 : le chat (3 min)

Lancer `make test`, copier la sortie, la coller dans le chat avec :

> Mon test C échoue avec cette sortie. Quelle est la cause ?

**Attendu :** le chat peut reconnaître `0x31C3` (valeur de contrôle de CRC-16/XMODEM) et suggérer un problème de valeur initiale. Il peut aussi proposer plusieurs pistes.

**Message, dans les deux cas :** il ne voit ni le code ni la spec. C'est l'ingénieur qui ouvre le fichier, trouve la ligne, corrige, relance et recopie le résultat si ça échoue encore.

## Acte 2 : l'agent en mode plan (5 min)

```sh
claude
```

Passer en mode plan : `Shift+Tab` jusqu'à afficher le mode plan, ou taper `/plan`.

Prompt :

> `make test` échoue avec ce message : [coller la sortie]. Trouve la cause en t'appuyant sur `spec/frame.md`. Ne modifie rien.

En mode plan, Claude Code ne modifie pas de fichier et ne lance pas de commande : d'où la sortie collée dans le prompt.

**Attendu :** l'agent lit `spec/frame.md`, puis `c/thermolink.c`, repère `crc = 0x0000u` face à `init 0xFFFF`, et propose de corriger une ligne.

**À commenter pendant qu'il travaille :** chaque lecture de fichier est un tour de boucle (slide 4). Il décide seul du fichier suivant.

## Acte 3 : exécution (3 min)

Accepter le plan. L'agent modifie la ligne, puis lance `make test` (accepter la demande de permission).

**Attendu :** `C : OK` et `8 passed`.

Puis, dans un autre terminal :

```sh
git diff
```

Une ligne change. Message : le diff se relit, toujours.

## Remise à zéro

```sh
git restore c/thermolink.c
make test   # de nouveau rouge
```

## Plan B

| Si… | Alors |
|---|---|
| Le chat trouve tout de suite | Très bien : le montrer, puis insister sur le travail qui reste à l'ingénieur |
| L'agent propose de modifier le test ou les vecteurs | Le refuser et l'expliquer : c'est le risque n°2, sujet de la séance 2 |
| L'agent hésite ou part loin | Préciser : « Compare les paramètres CRC de la spec avec `tl_crc16`. » |
| Quota, réseau ou API en panne | Passer la vidéo enregistrée la veille |
| `make test` ne tourne pas sur le poste | Lancer la démo dans WSL |

## Vérifié / supposé

- **Vérifié (docs Claude Code, 28/11/2026) :** `Shift+Tab` fait défiler les modes jusqu'au mode plan ; `/plan` y entre directement ; en mode plan, Claude explore et propose sans modifier de fichier ni lancer de commande.
- **Supposé, à confirmer en répétition :** l'agent lit `git log` de lui-même. Sans importance pour la démo s'il ne le fait pas.
