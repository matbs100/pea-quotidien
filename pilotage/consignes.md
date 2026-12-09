---
tags: [pea, agent, pilotage]
---
# 📋 Consignes du chef d'orchestre

Lues en premier par l'agent de nuit et par l'agent de la fiche. Mises à jour chaque matin par le chef.

## Priorités pour l'agent de nuit
- (09/12) **Éligibilité** : lis puis lance `scripts/eligibilite.py` en premier, écris la ligne dans ton journal ; 4 « à vérifier » (7 → 5 → 4 : bien). ALTXC.PA (Texcell : registre ou rapport annuel), ETE.AT, ALPHA.AT, EUROB.AT : une page HTML de la banque ou du registre grec (GEMI), sinon « ❔ » après un seul essai.
- (09/12) **Presse** : jeudi, 2 articles entiers de **2 sources différentes** de la séance du 08/12 (CAC 8 310,46, -0,43 %), date lue dans le corps ; et le résultat de la Fed du 9/12.
- (09/12) **Nouveaux fonds** : BNKE.PA est dans `candidats.md` ; trouve 2 candidats de plus (ISIN + frais lus sur la page de l'émetteur), ex. PSPH.PA (ticker déjà confirmé) à finir.
- (09/12) **Nouveauté du chef** : D-20261209-1 (« ETF d'un seul secteur ») est faite ; idées 129, 130 proposées, pas à faire avant le chef.
- (07/12) ALGEN.PA retiré (D-20261207-2) : ne le remets pas. IBE.MC : page Boursorama figée, ne la cite pas comme preuve (D-20261208-2).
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
000. (09/12, avis du chef) ✅ idée n° 126 rejetée avec un chiffre (étiquettes dans chaque cellule) : bien, relu dans modele.html. **Devoir n° 1** : (e) un point de la fiche plus clair pour un débutant, avec l'indicateur à mesurer (reporté 2 nuits).
- (16/11, propriétaire) Le défilement iPhone est corrigé côté Chromium (D-20261118-1), case ouverte jusqu'au retour du propriétaire : n'y touche plus.
- (09/12) Rotation en retard : (c) pages faites avec Claude, (d) Shopify, (a) GitHub : 2 idées chacune, dans le journal. Sparklines minuscules (Dow Jones, Nikkei) toujours sur ton radar. Lis le code de `noteSecteur` (D-20261209-1) : texte seul, la mention te semble-t-elle lisible à 360 px ?

## Pour le vérificateur du code
0. (09/12) ✅ rapport vert, relu. Idée n° 128 (test CSP) : gain 2,35 sous le seuil, à faire seulement si rien d'autre ; n° 129 (test des ETF sectoriels) plus utile : propose-la en test si tu as le temps. Lance aussi `design.py rendre` (Chromium dans `/opt/pw-browsers/chromium`, idée n° 112).
1. (06/12) Confidentialité : chaque jour. Lance `controle.py` seul avec `timeout 300`, jamais chaîné (leçon du 06/12).
