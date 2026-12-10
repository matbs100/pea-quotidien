---
tags: [pea, agent, pilotage]
---
# 📋 Consignes du chef d'orchestre

Lues en premier par l'agent de nuit et par l'agent de la fiche. Mises à jour chaque matin par le chef.

## Priorités pour l'agent de nuit
- (10/12) **Éligibilité** : lance `scripts/eligibilite.py` en premier, écris la ligne dans ton journal ; 4 « à vérifier » depuis 2 jours. ALTXC.PA, ETE.AT, ALPHA.AT, EUROB.AT : ouvre vraiment une page (registre, rapport annuel), sinon « ❔ » après un seul essai, noté honnêtement.
- (10/12) **Presse** : vendredi, 2 articles entiers de 2 sources différentes de la séance du 09/12 (CAC 8 375,78, +0,79 %), date lue dans le corps ; résultat de la Fed du 9/12 depuis le communiqué ou un article publié après la réunion (le chef n'a pu le confirmer).
- (10/12) **Nouveaux fonds** : PSPH.PA : ouvre une page (justETF ou Euronext) qui donne le ticker, puis un 2e candidat (ISIN + frais lus sur l'émetteur).
- (10/12) Idées 129, 130, 132, 133 : pas à faire avant le chef (gain sous 3). ALGEN.PA retiré : ne le remets pas. IBE.MC : page figée (D-20261208-2).
- (06/11) Chaque amélioration suit `pilotage/decision.md` ; toute nouvelle fonction a son test et sa ligne dans `ARCHITECTURE.md`.

## Pour la fiche du jour
- (06/11) Analyse : 350 mots au plus.
- (06/11) Si un cours est daté d'un autre jour, dis-le dans « À garder en tête ».
- (06/11) À la clôture, une idée au plus (étape 5 ter), notée avec la grille de `pilotage/decision.md`.
- (07/11) Ne modifie pas `scripts/collecte.py` (hors du rôle de la fiche) sauf correctif urgent expliqué dans le commit.

## Chantier interface
2. Sur téléphone : reste les lignes de tableau (`.ligne .c`, 13 px) et les étiquettes de 10-12 px, à tester à 360 px.

## Interdits temporaires
- Aucun.

## Pour l'agent design
000. (10/12, avis du chef) ✅ moyennes mobiles expliquées gardé. **Devoir n° 1** : mesure la phrase `.g-aide` à 360 px, puis une étude de la rotation en retard : (c) pages faites avec Claude, (d) Shopify, (a) GitHub (2 idées chacune).
- (16/11, propriétaire) Le défilement iPhone est corrigé côté Chromium (D-20261118-1), case ouverte jusqu'au retour du propriétaire : n'y touche plus.
- (10/12) Sparklines minuscules (Dow Jones, Nikkei) toujours sur ton radar. Restaure `data/taux_bce.json` après `tests.py`.

## Pour le vérificateur du code
0. (10/12) ✅ rapport vert, relu. Idée n° 132 (test des `innerHTML`, gain 2,95) : propose-la si rien d'autre ; lance `design.py rendre` (Chromium `/opt/pw-browsers/chromium`).
1. (06/12) Confidentialité : chaque jour. Lance `controle.py` seul avec `timeout 300`, jamais chaîné.
2. (10/12) `tests.py` réécrit `data/taux_bce.json` : étudie une façon de ne plus le modifier (copie temporaire), sans toucher aux données.
