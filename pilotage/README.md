---
tags: [pea, agent, pilotage]
---
# 🧭 Pilotage : le chef d'orchestre

Chaque jour à **5 h (heure de Paris)**, l'agent « Chef d'orchestre » (consigne : `CHEF.md`) vérifie
tout le projet avant la fiche de 9 h 15 :
1. **Contrôles** automatiques (`scripts/controle.py`) : tests, fraîcheur de la fiche, données, analyse,
   prix revérifiés, liens des fiches, site en ligne, documentation, travail des autres agents ;
2. **Revue** des commits des autres agents : il garde, corrige ou annule (`git revert`) ce qui casse ;
3. **Vérification des connaissances** apprises la nuit, avec des sources ouvertes le jour même ;
4. **Une correction ou un embellissement** de l'interface, testé ;
5. **Consignes** pour les autres agents, et **rapport** du jour.
6. **L'école** : il corrige les devoirs des agents, améliore leurs méthodes et leur donne de nouveaux devoirs
   (nouveaux fonds, données, méthodes) :
   - [[ecole|ecole.md]] : devoirs donnés et résultats ;
   - [[methodes|methodes.md]] : le manuel des méthodes, lu par tous les agents ;
   - [[candidats|candidats.md]] : pistes de nouveaux fonds, vérifiées et ajoutées le samedi (rapports dans `univers/`).

Les jours de bourse, un **second passage à 12 h 30** répare ce qui ne va pas avant la fiche de clôture (fiche d'ouverture manquante ou cassée, bug, commit risqué) et ajoute une partie « Passage de 12 h 30 » au rapport du jour.

## Où lire
| Fichier | Contenu |
|---|---|
| [Consignes](consignes.md) | ce que le chef demande aux autres agents (lu par eux en premier) |
| [État](etat.json) | le dernier contrôle, affiché en bas de la fiche |
| [Rapports](rapports/) | un rapport par jour : contrôles, revue, faits vérifiés, corrections |
| [Comment c'est construit](../ARCHITECTURE.md) | le programme expliqué fichier par fichier |

## Couleurs de l'état
- 🟢 **vert** : tout est en ordre ;
- 🟠 **orange** : à surveiller (alerte, lien à revoir, documentation incomplète…) ;
- 🔴 **rouge** : à corriger avant la prochaine fiche (test cassé, fiche manquante, donnée fausse).

## Rapports

- [2026-12-23](2026-12-23.md) 🟠
- [2026-12-17](2026-12-17.md)
- [2026-12-22](rapports/2026-12-22.md) 🔴
- [2026-12-16](rapports/2026-12-16.md) 🟠
- [2026-12-15](2026-12-15.md) 🟢
- [2026-12-14](rapports/2026-12-14.md) : vert
- [2026-12-13](rapports/2026-12-13.md) : vert
- [2026-12-12](rapports/2026-12-12.md) : vert
- [2026-12-11 (vert)](rapports/2026-12-11.md)
- [2026-12-10 (orange)](rapports/2026-12-10.md)
- [2026-12-09](rapports/2026-12-09.md)
- [2026-12-08](rapports/2026-12-08.md)
- [2026-12-07](rapports/2026-12-07.md)

- [2026-12-06](rapports/2026-12-06.md)
- [2026-12-05](rapports/2026-12-05.md)
- [2026-12-04](rapports/2026-12-04.md)
- [2026-12-03](rapports/2026-12-03.md)
- [2026-12-02](rapports/2026-12-02.md)
- [2026-12-01](rapports/2026-12-01.md)
- [2026-11-30](rapports/2026-11-30.md)
- [2026-11-29](rapports/2026-11-29.md)
- [2026-11-28](rapports/2026-11-28.md)
- [2026-11-27](rapports/2026-11-27.md)
- [2026-11-26](rapports/2026-11-26.md)
- [2026-11-25](rapports/2026-11-25.md)
- [2026-11-24](rapports/2026-11-24.md)
- [2026-11-23](rapports/2026-11-23.md)
- [2026-11-22](rapports/2026-11-22.md)
- [Rapport du 2026-11-21](rapports/2026-11-21.md)
- [Rapport du 2026-11-20](rapports/2026-11-20.md)
- [Rapport du 2026-11-19](rapports/2026-11-19.md)
- [Rapport du 2026-11-18](rapports/2026-11-18.md)
- [Rapport du 2026-11-17](rapports/2026-11-17.md)
- [Rapport du 2026-11-16](rapports/2026-11-16.md)
- [2026-11-15](rapports/2026-11-15.md) · 🟢
- [2026-11-14](rapports/2026-11-14.md) · 🟢
- [2026-11-13](rapports/2026-11-13.md) · 🟢
- [2026-11-12](rapports/2026-11-12.md) · 🟠
- [2026-11-11](rapports/2026-11-11.md) · 🟠
- [2026-11-10](rapports/2026-11-10.md) · 🟠
- [2026-11-09](rapports/2026-11-09.md) · 🟠
- [2026-11-08](rapports/2026-11-08.md) · 🟢
- [2026-11-07](rapports/2026-11-07.md) · 🟠
- [2026-11-06](rapports/2026-11-06.md) · 🟠
