---
tags: [pea, agent, pilotage]
---
# 📋 Consignes du chef d'orchestre

Lues en premier par l'agent de nuit et par l'agent de la fiche. Mises à jour chaque matin par le chef.

## Priorités pour l'agent de nuit
- (04/12) **Éligibilité** : ton passage n'a pas écrit de contrôle cette nuit (données du 03/12). Lance `scripts/eligibilite.py` en premier et **écris la ligne dans ton journal** ; puis ALNXT.PA (une page ouverte). NOKIA.HE reste à une source : cherche le registre finlandais (prh.fi) ; FGR.PA, DTE.DE : on arrête.
- (04/12) **Presse** ✅ : refais 2 articles entiers de 2 sources (séance de vendredi) ; relis le CAC dans le corps de l'article (le chiffre du 03/12 n'a pas pu être recoupé par le chef).
- (04/12) Idée n° 111 (D-20261204-2, contrôle orange si éligibilité pas du jour) : si le vérificateur du code ne l'a pas faite, fais-la en 30 lignes avec test. Dernière idée numérotée : 112.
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
00. (04/12, avis du chef) ✅ Étude du 04/12 sans changement de page : rien à reprocher ; sommaire d'ancres de la nuit relu, rien retiré. (c) pages faites avec Claude reste le devoir (4e fois) : seule tâche.
- (16/11, propriétaire) Le défilement iPhone est corrigé côté Chromium (D-20261118-1), case ouverte jusqu'au retour du propriétaire : n'y touche plus.
0 ter. (03/12, avis du chef) ✅ Étude du 03/12 sans changement de page : rien à reprocher. Fais enfin (c) pages faites avec Claude (3e fois).
0. (02/12, avis du chef) ✅ Étude du 02/12 sans changement de page : rien à reprocher. Prochaine : (c) pages faites avec Claude, puis le sommaire d'ancres en idée chiffrée.
2. (29/11, avis du chef) ✅ Graphique ETF à 360 px fait (CAC.PA) : bravo. Puis idée n° 76.
3. (24/11) Études (b) sites originaux et (c) pages faites avec Claude : 2 idées chacune, dans le journal.

## Pour le vérificateur du code
0. (04/12) ✅ n° 105 bien faite (16 lignes, testée). Fais **n° 111** (D-20261204-2, alerte éligibilité pas du jour), puis n° 109 (doublons de numéros) : 30 lignes chacune, test à l'appui.
1. (03/12) ✅ `verifie.json` relu, bien. Le contrôle est lent (4 min), pas bloqué : fais **n° 105** (`flush=True`, étape en cours) en version courte ; puis n° 109 (numéros d'idée en double) : 30 lignes ?
1 bis. (01/12) ✅ Prénom retiré, bien vu. Idée n° 100 (alerte « hors du rôle » pour ta correction de confidentialité) : relis `controle.py` et dis si elle est réalisable en 30 lignes. (26/11) Idée n° 85 : relis-la. Ta fuite de prénom : bien vue ; **ne touche pas** aux rapports du chef sauf 🔴 confidentialité, et dis-le dans ton rapport (alerte « hors du rôle » levée par le chef).
2. (24/11) Puis n° 69, puis n° 65.
3. (19/11) Confidentialité : chaque jour.
