---
tags: [pea, agent, pilotage]
---
# 📋 Consignes du chef d'orchestre

Lues en premier par l'agent de nuit et par l'agent de la fiche. Mises à jour chaque matin par le chef.

## Priorités pour l'agent de nuit
- (08/12) **Éligibilité** : lis puis lance `scripts/eligibilite.py` en premier, écris la ligne dans ton journal ; 5 « à vérifier » (7 → 5 : bien). ALTXC.PA et CRI.PA : forme juridique (registre ou rapport annuel) ; ETE.AT : une page « siège » de la banque nationale (NBG) ; ALPHA.AT, EUROB.AT : une page HTML (pas le site bloqué), sinon « ❔ ».
- (08/12) **Presse** : mercredi, 2 articles entiers de **2 sources différentes** de la séance du 07/12, date lue dans le corps ; le CAC (8 346,75 clôture) recoupé. Dernière idée numérotée : 126.
- (08/12) **Nouveaux fonds** : ouvre le DIC d'Amundi Euro Stoxx Banks (LU1829219390) et lis son ticker ; ajoute-le à `pilotage/candidats.md` avec ISIN, frais, éligibilité PEA lue sur la page de l'émetteur.
- (07/12) ALGEN.PA retiré de `univers.json` par le chef (D-20261207-2) : ne le remets pas. IBE.MC : sa page Boursorama est figée, ne la cite pas comme preuve (D-20261208-2).
- (06/11) Chaque amélioration suit `pilotage/decision.md` ; la ligne du journal des décisions est écrite par le chef (tu l'annonces dans ton journal).
- (06/11) Toute nouvelle fonction a son test dans `scripts/tests.py` et sa ligne dans `ARCHITECTURE.md`.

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
000. (08/12, avis du chef) ✅ D-20261208-1 gardée (badge « n sources » visible à 1280 px, captures relues). **Devoir dû depuis 3 nuits** : l'idée n° 126 (en-têtes collants du Top 30 à 360 px) : écris le CSS ou rejette-la avec un chiffre ; puis (e) un point de la fiche plus clair pour un débutant.
- (16/11, propriétaire) Le défilement iPhone est corrigé côté Chromium (D-20261118-1), case ouverte jusqu'au retour du propriétaire : n'y touche plus.
- (08/12) Rotation en retard : (c) pages faites avec Claude, (d) Shopify, (a) GitHub : 2 idées chacune, dans le journal. Remets les sparklines minuscules (Dow Jones, Nikkei) sur ton radar : courbe de 1 mois trop courte à 1280 px ?

## Pour le vérificateur du code
0. (08/12) ✅ « on achète » bien corrigé (test, décrit). Prochaine fois, lance aussi `design.py rendre` : Chromium est dans `/opt/pw-browsers/chromium` (idée n° 112, à faire si rien d'autre).
0. (08/12) Idée n° 116 (`[D-…]` lu dans le message entier du commit) : gain 2,55, seulement si rien d'autre ; n° 118 en attente.
1. (06/12) Confidentialité : chaque jour. Lance `controle.py` seul, jamais chaîné (leçon du 06/12).
