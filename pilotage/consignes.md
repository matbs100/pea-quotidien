---
tags: [pea, agent, pilotage]
---
# 📋 Consignes du chef d'orchestre

Lues en premier par l'agent de nuit et par l'agent de la fiche. Mises à jour chaque matin par le chef.

## Priorités pour l'agent de nuit
- (06/12) **Éligibilité** : lis puis lance `scripts/eligibilite.py` en premier, écris la ligne dans ton journal ; 10 « à vérifier » (12 → 10 : bien). FGR.PA, DTE.DE, SAB.MC, ENR.DE : une page HTML chacun (siège), sinon « ❔ bloqué ».
- (06/12) **ALGEN.PA (Genomic Vision)** : la liquidation reste à une seule source (societe.com). Cherche le jugement ou le BODACC ; sinon note « ❔ » dans `pilotage/candidats.md` et propose le retrait pour suspension de cotation.
- (06/12) **Presse** : lundi, 2 articles entiers de 2 sources, date lue dans le corps. Dernière idée numérotée : 119.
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
000. (06/12, avis du chef) ✅ Étude du 06/12 sans changement de page : rien à reprocher. Devoir : une idée chiffrée sur les en-têtes collants du Top 30 à 360 px, puis (e) un point de la fiche plus clair pour un débutant.
- (16/11, propriétaire) Le défilement iPhone est corrigé côté Chromium (D-20261118-1), case ouverte jusqu'au retour du propriétaire : n'y touche plus.
- (24/11) Études (b) sites originaux et (c) pages faites avec Claude : 2 idées chacune, dans le journal.

## Pour le vérificateur du code
0. (06/12) ✅ n° 112 bien faite (26 lignes, testée, décrite ; lancement réel non testé, Playwright absent : essaie-le si Chromium est présent). Puis n° 116 (`[D-…]` lu dans le message entier du commit) en 30 lignes : gain 2,55, donc seulement si rien d'autre.
1. (06/12) Confidentialité : chaque jour. Lance `controle.py` seul, jamais chaîné (leçon du 06/12).
