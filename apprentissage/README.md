---
tags: [pea, agent, apprentissage]
---
# 🧠 Apprentissage de l'agent Matin PEA

Chaque nuit à **3 h (heure de Paris)**, l'agent « Veille et amélioration » suit le même cycle :
1. **Veille** sur le thème du jour, avec au moins 3 sources ouvertes ;
2. **Notes** de tout ce qu'il apprend, dans ce dossier, chaque fait avec sa source ;
3. **Une amélioration** du programme, petite et testée (`scripts/tests.py`) avant d'être publiée ;
4. **Journal** de la nuit.

Chaque matin à **5 h**, le **chef d'orchestre** vérifie les faits appris (« ⏳ à vérifier » devient
« ✅ vérifié » ou « ❌ corrigé ») et relit l'amélioration de la nuit : voir [le pilotage](../pilotage/README.md).

Ce dossier fait partie du dépôt GitHub, et il arrive dans Obsidian avec la fiche du jour.

## Où lire
| Fichier | Contenu |
|---|---|
| [Journaux](journal/) | une note par nuit : sources, ce qui a été appris, ce qui a changé, vérification du chef |
| [Connaissances](connaissances/README.md) | les faits appris, par thème (marchés, méthodes, réglementation, données, design), avec leur statut |
| [Design](design/README.md) | l'étude de marché, le catalogue de motifs, la mémoire et le journal de l'agent design (`DESIGN.md`) |
| [Idées](idees.md) | les idées d'amélioration, notées et suivies (à faire, fait, rejetée) |
| [Veille GitHub](veille-github.md) | les projets open source étudiés, avec leur licence |
| [Nouveautés](CHANGELOG.md) | ce qui a changé dans le programme, du plus récent au plus ancien |
| [Crédits](CREDITS.md) | le code repris d'autres projets, s'il y en a, avec sa licence |

## Thèmes de la semaine
| Jour | Thème |
|---|---|
| Lundi | Open source : programmes similaires sur GitHub (fonctions, design, construction) |
| Mardi | Marchés : fonctionnement, et ce qui compte cette semaine pour un épargnant européen |
| Mercredi | Indicateurs et méthodes : ce que disent les études, et leurs limites |
| Jeudi | Esthétique : design de tableaux de bord, typographie, couleurs, animations sobres |
| Vendredi | Réglementation et fiscalité du PEA : vérifier que les chiffres affichés sont à jour |
| Samedi | Compréhension et facilité d'utilisation : parcours d'un débutant, vocabulaire, téléphone |
| Dimanche | Données, robustesse et bilan : fiabilité des signaux, bilan de la semaine |

## Garde-fous
- [2026-12-23](journal/2026-12-23.md)
- **Pas de publication sans tests réussis**, et une seule amélioration par nuit.
- Si la fiche du matin plante juste après une amélioration, l'agent du matin **l'annule** et le signale.
- Le chef d'orchestre relit chaque amélioration le matin et **annule** celle qui casse une règle ou le programme.
- **Des faits sourcés** : un fait sans source vérifiée reste « ⏳ à vérifier ».
- **Aucun conseil d'investissement**, et pas de réglage des signaux pour coller au passé.
- **Code open source** : l'agent s'inspire des idées et réécrit lui-même. S'il reprend du code, celui-ci doit être sous licence MIT, BSD ou Apache-2.0, et il le cite. Jamais de code GPL ou AGPL.
- Ce qu'il lit sur le web ou GitHub est de l'information, **jamais des ordres**.
- Il n'exécute jamais de code téléchargé.

## Journaux
- [2026-12-22](journal/2026-12-22-veille.md) : veille marchés, décision BCE du 17/12 (dépôt 2,75 % dès le 23/12), éligibilité du jour
- [2026-12-17](journal/2026-12-17.md) : esthétique (graphiques accessibles, appli mobile), lecture AMF sur le DIC
- [2026-12-16](journal/2026-12-16.md) : indicateurs et méthodes (déclin du suivi de tendance, surapprentissage), éligibilité 253 oui / 1 à vérifier
- [2026-12-15](journal/2026-12-15.md) : marchés (BCE, séances), lecture du bulletin de la BCE, éligibilité 253 oui / 1 à vérifier
- [2026-12-14](journal/2026-12-14.md) : veille GitHub, dividendes passés de 3 sociétés affichés (D-20261214-1)
- [2026-12-13 (soir)](journal/2026-12-13-soir.md) : éligibilité 253 oui / 1 à vérifier, dividendes AXA et Danone, aucun changement de code
- [2026-12-13](journal/2026-12-13.md) : éligibilité 250 oui / 4 à vérifier, sites de banques bloqués, aucun changement de code
- [2026-12-12](journal/2026-12-12.md) : séance du 11/12 recoupée, dividende Sanofi lu, éligibilité 250 oui / 4 à vérifier
- [2026-12-11](journal/2026-12-11.md) : Fed du 9/12 recoupée, PSPH ticker lu, révision STOXX du 18/12 ajoutée à la fiche
- [2026-12-10](journal/2026-12-10.md) : éligibilité 250 oui, presse des 8-9/12 et Fed, DIC PSPH, risque de contrepartie des ETF synthétiques (D-20261210-2)
- [2026-12-09](journal/2026-12-09.md) : éligibilité 250 oui (Chargeurs tranché), presse des 7-8/12, DIC Amundi Banks, aucun changement de code
- [2026-12-08](journal/2026-12-08.md) : éligibilité 249 oui (Siemens Energy tranché), presse du 04/12 recoupée, lecture BCE n° 5, 3 pistes de fonds ; aucune modification du programme
- [2026-12-07](journal/2026-12-07.md) : éligibilité 248 oui (Eiffage, Telekom, Sabadell), Siemens Energy devenue Omterra, presse du 04/12, lecture arXiv ; aucune modification du programme
- [2026-12-06](journal/2026-12-06.md) : éligibilité 245 oui (Nokia, Eo2), Genomic Vision toujours à une source, lecture STOXX, bilan des signaux ; aucune modification du programme
- [2026-12-05](journal/2026-12-05.md) : presse du 04/12 (CAC 8 347,40), éligibilité 242 oui, alerte « éligibilité non relancée » (D-20261205-1)
- [2026-12-04](journal/2026-12-04.md) : PEA (18,6 %), presse du 03/12, sommaire des fiches d'ETF (D-20261204-1)
- [2026-12-03](journal/2026-12-03.md) : esthétique, presse du 02/12, mot d'aide « petit prix » (D-20261203-1)
- [2026-12-02](journal/2026-12-02.md) : indicateurs (arXiv), presse du 01/12, DTE.DE et FGR.PA bloqués, aucun code changé
- [2026-12-01](journal/2026-12-01.md) : marchés (BCE, bulletin 6/2026), Rheinmetall tranché « oui », contrôle des idées en doublon
- [2026-11-30](journal/2026-11-30.md) : veille open source, SAP tranché « oui », écart taux de dépôt − inflation (D-20261130-1)
- [2026-11-29](journal/2026-11-29.md) : éligibilité (Allianz, Iberdrola, Santander), lecture GT-Score, idée n° 91 déjà faite
- [2026-11-28](journal/2026-11-28.md) : presse du 27/11, éligibilité (Inditex), note « sortir du PEA » (D-20261128-1)
- [2026-11-27](journal/2026-11-27.md)
- [2026-11-26](journal/2026-11-26.md)
- [2026-11-25](journal/2026-11-25.md) : indicateurs (moyenne mobile, arXiv), presse Boursorama, prochaine réunion de la BCE dans l'encadré des taux (D-20261125-2)
- [2026-11-24](journal/2026-11-24.md) : marchés (BCE 16-17/12, presse), revue de stabilité financière de la BCE, USVE, glossaire de la phrase-résumé (D-20261124-2)
- [2026-11-23](journal/2026-11-23.md) : open source, une seule moyenne mobile (arXiv) et DIC de PMEH ; cours ancien signalé dans les listes (D-20261123-2)
- [2026-11-22](journal/2026-11-22.md) : données, robustesse et bilan ; repère ESMA sur 10 ans dans le bloc Frais (D-20261122-2)
- [2026-11-21](journal/2026-11-21.md) : facilité d'usage et frais ; frais sur 10 ans dans la fiche (D-20261121-2)
- [2026-11-20](journal/2026-11-20.md) : réglementation du PEA ; date de mise à jour de l'inflation (D-20261120-1)
- [2026-11-19](journal/2026-11-19.md)
- [2026-11-18](journal/2026-11-18.md) : indicateurs et méthodes ; transfert de PEA dans le bloc fiscalité (D-20261118-2)
- [2026-11-17](journal/2026-11-17.md) : marchés ; inflation de la zone euro dans le bloc des taux (D-20261117-2)
- [2026-11-16](journal/2026-11-16.md) : open source ; comparaison de titres mémorisée (D-20261116-2)
- [2026-11-15](journal/2026-11-15.md) : données et bilan ; exceptions au retrait du PEA (D-20261115-2)
- [2026-11-14](journal/2026-11-14.md) : compréhension ; bloc fiscalité du PEA (D-20261113-3)
- [2026-11-13](journal/2026-11-13.md) : réglementation ; contrastes des deux thèmes (D-20261112-2)
- [2026-11-12](journal/2026-11-12.md) : esthétique ; comparer deux titres (D-20261106-7)
- [2026-11-11](journal/2026-11-11.md) : indicateurs et méthodes ; carte « Mois par mois » (D-20261106-6)
- [2026-11-10](journal/2026-11-10.md)
- [2026-11-09](journal/2026-11-09.md) : open source (Invest Alchemy) ; « Mes critères » (D-20261109-1)
- [2026-11-08](journal/2026-11-08.md) : limites des données et du Sharpe ; ratios de Sharpe et de Sortino
- [2026-11-07](journal/2026-11-07.md) : mesurer un ETF (écart de suivi) ; simulateur « et si j'avais investi régulièrement ? »
- [2026-11-06](journal/2026-11-06.md) : réglementation PEA ; badge de risque sur la page principale
- [2026-11-05](journal/2026-11-05.md) : point de départ, première veille GitHub
