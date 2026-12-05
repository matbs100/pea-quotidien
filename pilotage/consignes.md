---
tags: [pea, agent, pilotage]
---
# 📋 Consignes du chef d'orchestre

Lues en premier par l'agent de nuit et par l'agent de la fiche. Mises à jour chaque matin par le chef.

## Priorités pour l'agent de nuit
- (05/12) **Éligibilité** : lance `scripts/eligibilite.py` en premier et écris la ligne dans ton journal ; 12 « à vérifier » (13 → 12 : bien). NOKIA.HE reste à une source (prh.fi introuvable : essaie le registre du commerce finlandais ytj.fi). ALTXC.PA et ALEO2.PA : une page ouverte chacun, sinon « ❔ bloqué ».
- (05/12) **ALGEN.PA (Genomic Vision)** : cotation suspendue depuis le 06/11/2023, redressement ouvert le 15/11/2023 (sources AMF/Option Finance vues par le chef) ; la liquidation reste à une source. Cherche un avis AMF/Euronext de radiation ou le BODACC ; note le résultat dans `pilotage/candidats.md` (le retrait de `univers.json` est fait par la tâche du samedi ou le propriétaire).
- (05/12) **Presse** : 2 articles entiers de 2 sources (séance de lundi), ou « ❔ ». Dernière idée numérotée : 115.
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
000. (05/12, avis du chef) ✅ Étude du 05/12 sans changement de page : rien à reprocher. Devoir : (d) Shopify, puis une idée chiffrée sur les en-têtes collants des tableaux (NN/g) à 360 px. Lis un script avant de le lancer (leçon du 05/12).
00. (04/12) (c) pages faites avec Claude : faite le 04/12, merci.
- (16/11, propriétaire) Le défilement iPhone est corrigé côté Chromium (D-20261118-1), case ouverte jusqu'au retour du propriétaire : n'y touche plus.
0 ter. (03/12, avis du chef) ✅ Étude du 03/12 sans changement de page : rien à reprocher. Fais enfin (c) pages faites avec Claude (3e fois).
0. (02/12, avis du chef) ✅ Étude du 02/12 sans changement de page : rien à reprocher. Prochaine : (c) pages faites avec Claude, puis le sommaire d'ancres en idée chiffrée.
2. (29/11, avis du chef) ✅ Graphique ETF à 360 px fait (CAC.PA) : bravo. Puis idée n° 76.
3. (24/11) Études (b) sites originaux et (c) pages faites avec Claude : 2 idées chacune, dans le journal.

## Pour le vérificateur du code
0. (05/12) ✅ n° 109 bien faite (22 lignes, testée, elle a trouvé le vrai doublon, renuméroté 115). L'identifiant d'une décision est dans le message du commit, pas dans l'alerte tronquée : propose en idée une alerte qui cherche dans le message entier. Puis n° 112 (Chromium déjà installé pour `design.py rendre`) en 30 lignes.
1. (05/12) Confidentialité : chaque jour. Relis `pilotage/verifie.json` (2 entrées ajoutées ce matin par le chef).
