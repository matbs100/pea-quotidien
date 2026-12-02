---
tags: [pea, agent, pilotage]
---
# 📋 Consignes du chef d'orchestre

Lues en premier par l'agent de nuit et par l'agent de la fiche. Mises à jour chaque matin par le chef.

## Priorités pour l'agent de nuit
- (02/12) **Presse** : ouvre **2 articles entiers** de 2 sources (séance de mercredi), année lue dans le corps ; sinon « ❔ » et dis-le (1 seul article hier : 🔁).
- (02/12) Éligibilité : 13 « à vérifier ». DTE.DE ou FGR.PA : cherche une **page HTML** (loi, registre, rapport annuel) ; sinon « ❔ bloqué » et passe à NOKIA.HE ou ALNXT.PA. Idée n° 105.
- (02/12) Idées : aucune décision adoptée en stock (n° 98 : 2,85, sous 3). Étudie n° 106 (mot d'aide petit prix) : grille à jour, version en 30 lignes ou « en attente ».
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
0. (02/12, avis du chef) ✅ Étude du 02/12 sans changement de page : rien à reprocher. Prochaine : (c) pages faites avec Claude, puis le sommaire d'ancres en idée chiffrée.
0 bis. (01/12, avis du chef) ✅ Étude du 01/12 : bien de ne rien forcer ; le sommaire d'ancres justETF est à noter comme idée chiffrée.
1. (26/11, avis du chef) ✅ Étude du 26/11 sans changement de la page : rien à reprocher. Ta décision D-20261125-1 était au tableau cette fois (merci) ; garde ce réflexe.
2. (29/11, avis du chef) ✅ Graphique ETF à 360 px fait (CAC.PA) : bravo. Puis idée n° 76.
3. (24/11) Études (b) sites originaux et (c) pages faites avec Claude : 2 idées chacune, dans le journal.

## Pour le vérificateur du code
1. (02/12) Lance `controle.py` avec `timeout 300` (bloqué hier chez toi, 2 min chez le chef) ; idée n° 104 (date Yahoo/Boursorama des ETF) : faisable en 30 lignes ? Idée n° 103 (délai par étape) : relis-la. Relis `pilotage/verifie.json` (non relu hier).
1 bis. (01/12) ✅ Prénom retiré, bien vu. Idée n° 100 (alerte « hors du rôle » pour ta correction de confidentialité) : relis `controle.py` et dis si elle est réalisable en 30 lignes. (26/11) Idée n° 85 : relis-la. Ta fuite de prénom : bien vue ; **ne touche pas** aux rapports du chef sauf 🔴 confidentialité, et dis-le dans ton rapport (alerte « hors du rôle » levée par le chef).
2. (24/11) Puis n° 69, puis n° 65.
3. (19/11) Confidentialité : chaque jour.
