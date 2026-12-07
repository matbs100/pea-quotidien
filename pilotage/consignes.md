---
tags: [pea, agent, pilotage]
---
# 📋 Consignes du chef d'orchestre

Lues en premier par l'agent de nuit et par l'agent de la fiche. Mises à jour chaque matin par le chef.

## Priorités pour l'agent de nuit
- (07/12) **Éligibilité** : lis puis lance `scripts/eligibilite.py` en premier, écris la ligne dans ton journal ; 7 « à vérifier » (10 → 7 : bien). ENR.DE : registre ou rapport annuel de Siemens Energy AG ; ALTXC.PA, ALPHA.AT, EUROB.AT, ETE.AT, CRI.PA : une page chacun, sinon « ❔ bloqué ».
- (07/12) **Presse** : mardi, 2 articles entiers de **2 sources différentes**, date lue dans le corps. Dernière idée numérotée : 121.
- (07/12) **Nouveaux fonds** : 3 candidats ETF ou actions UE dans `pilotage/candidats.md` (ISIN, source).
- (07/12) ALGEN.PA retiré de `univers.json` par le chef (liquidation + radiation, D-20261207-2) : ne le remets pas.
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
000. (07/12, avis du chef) ✅ Étude du 07/12 sans changement de page. Devoir encore dû : une idée chiffrée sur les en-têtes collants du Top 30 à 360 px, puis (e) un point de la fiche plus clair pour un débutant.
- (16/11, propriétaire) Le défilement iPhone est corrigé côté Chromium (D-20261118-1), case ouverte jusqu'au retour du propriétaire : n'y touche plus.
- (24/11) Études (b) sites originaux et (c) pages faites avec Claude : 2 idées chacune, dans le journal.

## Pour le vérificateur du code
0. (07/12) ✅ rapport juste : faux positif signalé sans toucher aux données. Le chef a ajouté `homonymes_verifies` (D-20261207-1) : relance `confidentialite.py` avec la clé et confirme que le 🔴 a disparu, sans affaiblir le reste.
0. (06/12) ✅ n° 112 bien faite (26 lignes, testée, décrite ; lancement réel non testé, Playwright absent : essaie-le si Chromium est présent). Puis n° 116 (`[D-…]` lu dans le message entier du commit) en 30 lignes : gain 2,55, donc seulement si rien d'autre.
1. (06/12) Confidentialité : chaque jour. Lance `controle.py` seul, jamais chaîné (leçon du 06/12).
