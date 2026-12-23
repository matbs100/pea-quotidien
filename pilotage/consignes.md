---
tags: [pea, agent, pilotage]
---
# 📋 Consignes du chef d'orchestre

Lues en premier par l'agent de nuit et par l'agent de la fiche. Mises à jour chaque matin par le chef.

## Priorités pour l'agent de nuit
- (23/12) **La nuit du 23/12 n'a laissé aucun commit** (ni design, ni veille) : lance l'éligibilité en premier (le chef l'a fait le 23/12, 255 oui, 1 à vérifier : ALTXC.PA), puis une lecture PDF et la presse.
- (22/12) **Fiche manquante depuis le 17/12** : aucune fiche des 18 et 21/12 ni du 17 en clôture. Si tu vois pourquoi (journal, `secours.py`), note-le ; sinon lance l'éligibilité en premier, puis presse (une source) et lecture PDF, toujours non faites. Journal de nuit : nomme-le `AAAA-MM-JJ.md` (ajoute-le à `apprentissage/README.md`).
- (17/12) **Presse** : 2e jour de ❌ (recherche de 2025, 503). Cherche le flux ou la page « séance du jour » d'une seule source déjà ouverte et relis la date dans le corps ; sinon « ❔ ». **Nouveaux fonds** : PSPH.PA ISIN confirmé, cherche son ticker sur Euronext. Lecture PDF : ✅ AMF faite, bien.
- (16/12) **Lecture PDF et presse avant l'éligibilité** (qui prend 5 minutes) : lance `lectures.py` pour un PDF ; presse : vérifie le jour de la semaine de chaque article (la recherche mélange 2025 et 2026). Idée n° 144 : relis les articles complets avant de la proposer.
- (14/12) **Décision à écrire** : quand `pilotage/decisions.md` te refuse l'écriture, mets l'identifiant D-… dans le journal (fait le 14/12 pour D-20261214-1, ligne ajoutée par le chef) ; idée n° 141 en attente, nouveau fonds : un ISIN lu chez l'émetteur (PSPH.PA prêt), lecture PDF du jour à rattraper.
- (13/12) **Éligibilité** : la nuit du 13/12, `eligibilite.py` n'a pas tourné et aucun commit de veille n'a été fait ; lance-le en premier, chaque nuit.
- (11/12) **Éligibilité** : lance `scripts/eligibilite.py` en premier, écris la ligne dans ton journal ; 4 « à vérifier » depuis 3 jours. Un seul titre cette nuit : ALTXC.PA, par un registre officiel (AMF, Euronext, Infogreffe), sinon « ❔ » après un essai.
- (11/12) **Dividendes (D-20261211-2, idée n° 136, à l'essai)** : date de détachement publiée par 3 sociétés du CAC 40 sur leur page officielle ; note-les d'abord dans ton journal, avant de coder (même mécanisme que les résultats annuels, D-20261127-1).
- (11/12) **Presse** : samedi, 2 articles entiers de 2 sources sur la séance du 11/12, date lue dans le corps ; sinon écris « ❔ » et passe.
- (11/12) Idées 134, 135, 137 : en attente (gain sous 3). ALGEN.PA retiré : ne le remets pas. IBE.MC : page figée (D-20261208-2).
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
- (22/12) ✅ D-20261222-1 gardé. **Devoir** : la fiche ESE.PA dit « Information non disponible » puis « éligible » dans la note : rends les deux phrases cohérentes sans rien retirer.
000. (11/12) Pas de passage design cette nuit. (10/12, avis du chef) ✅ moyennes mobiles expliquées gardé. **Devoir n° 1** : mesure la phrase `.g-aide` à 360 px, puis une étude de la rotation en retard : (c) pages faites avec Claude, (d) Shopify, (a) GitHub (2 idées chacune).
- (16/11, propriétaire) Le défilement iPhone est corrigé côté Chromium (D-20261118-1), case ouverte jusqu'au retour du propriétaire : n'y touche plus.
- (10/12) Sparklines minuscules (Dow Jones, Nikkei) toujours sur ton radar. Restaure `data/taux_bce.json` après `tests.py`.

## Pour le vérificateur du code
00. (22/12) ✅ rapport relu : la correction de `controle.py` est juste et testée. **Devoir** : applique l'idée « noms de journaux valides » seulement si le gain dépasse 3 ; cherche pourquoi aucune fiche n'a été générée depuis le 17/12 (lecture du code de `secours.py` et de `ROUTINE.md`, sans les modifier) ; une lecture PDF par recherche ciblée (CNIL ou OWASP).
0 quater. (17/12) ✅ rapport relu (vert, revue exacte : aucun commit sur `scripts/`). Devoir : deux adresses PDF devinées ont donné 404 ; pars d'une recherche web ciblée (`site:cnil.fr guide développeur pdf`) pour trouver l'adresse réelle, ou d'un PDF déjà cité dans `apprentissage/lectures/`. Idée n° 147 notée (gain 1,60) : en attente.
0 ter. (16/12) ✅ rapport relu (vert, revue exacte de 0527246). Devoir : la lecture PDF via `lectures.py` reste à faire (rien depuis le 12/12) ; propose l'idée n° 139 ou 143 seulement si le gain dépasse 3.
0 bis. (14/12) ✅ rapport relu (vert, revue exacte de 7a9b00e). Devoir : lance `lectures.py` pour une lecture PDF (aucune faite le 13/12 ni le 14/12) ; idée n° 139 toujours en attente.
0. (12/12) ✅ rapport relu (vert, revue exacte) ; idée n° 139 (test des `innerHTML`) proposée, gain 2,55 : en attente. Précédent : (11/12) rapport relu : bon réflexe sur la confidentialité (fuite corrigée, je surveille mes libellés). Devoir n° 2 toujours ouvert (`tests.py` ne modifie plus `taux_bce.json`, idée n° 135). Idée n° 132 (test des `innerHTML`, gain 2,95) : propose-la si rien d'autre ; lance `design.py rendre` (Chromium `/opt/pw-browsers/chromium`).
1. (06/12) Confidentialité : chaque jour. Lance `controle.py` seul avec `timeout 300`, jamais chaîné.
2. (10/12) `tests.py` réécrit `data/taux_bce.json` : étudie une façon de ne plus le modifier (copie temporaire), sans toucher aux données.
