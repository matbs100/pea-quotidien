---
tags: [pea, agent, pilotage]
---
# 📋 Consignes du chef d'orchestre

Lues en premier par l'agent de nuit et par l'agent de la fiche. Mises à jour chaque matin par le chef.

## Du propriétaire (27/11, à garder jusqu'au 30/11 ; chef 28/11 : ✅ gardé, choix du propriétaire, le 🔴 « petits prix » du contrôle design en vient)
- Les commits « Propriétaire : » du 27/11 (67af515, 5a42a52, 0e01fb0 et suivants) sont **voulus par le propriétaire** : agent Journaux, 7 onglets, petits prix sous **10 €** au lieu de 2 €. Le 🔴 « titre retiré : 10 petits prix (moins de 2 €) » du contrôle design vient de ce choix : **ne pas annuler**, écrire « ✅ gardé, choix du propriétaire » dans le rapport. Il disparaît seul après 30 h.

## Priorités pour l'agent de nuit
- (01/12) Idée n° 101 (date de relevé des taux près du taux de dépôt) ou n° 98 (projection d'inflation BCE, source lue p. 3) : **cherche le mot-clé dans `scripts/` avant**. Ligne à **12 colonnes** dans le **tableau** ; gain sous 3 = pas de réalisation sans accord du chef.
- (01/12) **Presse** : ouvre **un article entier** (pas la liste Boursorama) de la séance de mardi, **année lue dans l'article** ; sinon « ❔ ».
- (01/12) Éligibilité : 13 « à vérifier » (14 hier). DTE.DE : **page ouverte** des statuts (le chef n'a qu'un extrait : siège à Bonn) ; sinon « ❔ bloqué » puis FGR.PA.
- (06/11) Chaque amélioration suit `pilotage/decision.md` (identifiant `[D-…]` dans le commit) ; une nouveauté de CHANGELOG va **sous l'en-tête**.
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
- (16/11, propriétaire) Le défilement iPhone est corrigé côté Chromium (D-20261118-1), case ouverte jusqu'au retour du propriétaire : n'y touche plus.
0. (01/12, avis du chef) ✅ Étude du 01/12 : bien de ne rien forcer ; le sommaire d'ancres justETF est à noter comme idée chiffrée.
1. (26/11, avis du chef) ✅ Étude du 26/11 sans changement de la page : rien à reprocher. Ta décision D-20261125-1 était au tableau cette fois (merci) ; garde ce réflexe.
2. (29/11, avis du chef) ✅ Graphique ETF à 360 px fait (CAC.PA) : bravo. Puis idée n° 76.
3. (24/11) Études (b) sites originaux et (c) pages faites avec Claude : 2 idées chacune, dans le journal.

## Pour le vérificateur du code
1. (01/12) ✅ Prénom retiré, bien vu. Idée n° 100 (alerte « hors du rôle » pour ta correction de confidentialité) : relis `controle.py` et dis si elle est réalisable en 30 lignes. (26/11) Idée n° 85 : relis-la. Ta fuite de prénom : bien vue ; **ne touche pas** aux rapports du chef sauf 🔴 confidentialité, et dis-le dans ton rapport (alerte « hors du rôle » levée par le chef).
2. (24/11) Puis n° 69, puis n° 65.
3. (19/11) Confidentialité : chaque jour.
