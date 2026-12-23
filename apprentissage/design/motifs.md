# Catalogue des motifs de design

Bonnes idées vues ailleurs. Format : `- [ ] Nom · vu sur <lien> · problème réglé · comment l'appliquer ici · statut`
(⏳ à essayer, ✅ essayé le …, ↩️ annulé : raison). Les plus prometteurs en haut.

- [ ] Sommaire d'ancres en tête d'une fiche longue · vu sur https://www.justetf.com/fr/etf-profile.html?isin=IE00B4L5Y983 · on défile à l'aveugle dans une fiche d'ETF · rangée de liens vers Risque, Frais, Graphique en haut de la fiche · ⏳ à essayer
- [ ] Résumé d'abord, détail replié · vu sur https://www.nngroup.com/articles/progressive-disclosure/ · page longue, le débutant se perd · replier « Ce que disent les données » derrière un bouton à l'intitulé clair (2 niveaux au plus) · ⏳ à essayer
- [ ] Intitulé court et descriptif sur un détail replié · vu sur https://design-system.service.gov.uk/components/details/ · on n'ose pas cliquer · libellé qui annonce le contenu · ⏳ à essayer
- [x] Une ligne de variation sans point orphelin · vu sur les cartes marchés (constat sur capture) · le « · » commence la 2e ligne sur téléphone · masquer le point en mobile · ✅ essayé le 2026-11-14
- [ ] Bascule Tableau / Graphique pour les rendements · vu sur https://www.justetf.com/fr/etf-profile.html?isin=IE00B4L5Y983 · même donnée, deux lectures · bouton sur le bloc des variations d'une fiche · ⏳ à essayer
- [x] Pas de chevauchement dans une ligne de tableau mobile · vu sur https://www.nngroup.com/articles/mobile-tables/ · colonnes illisibles · réduire les écarts et la taille aux petites largeurs · ✅ essayé le 2026-11-15
- [x] Cible tactile des pastilles ≥ 24 px · vu sur https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html · pastille Risque petite au doigt · agrandir sa zone par padding · ✅ essayé le 2026-11-24
- [x] Résumé en une phrase en tête de page · vu sur https://www.nngroup.com/articles/inverted-pyramid/ · on ne sait pas en 5 s si le marché monte ou baisse · phrase calculée depuis les indices · ✅ essayé le 2026-11-21
- [ ] Couleur jamais seule · vu sur https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html · rouge/vert seuls illisibles pour certains · vérifier que chaque variation colorée a aussi un signe ou un mot · ⏳ à essayer (audit des cartes)
- [x] Contenu qui passe à la ligne plutôt que d'être coupé · vu sur https://www.toptal.com/designers/dashboard-design/mobile-dashboard-ui · prix ETF coupé dans les cartes à 360 px · flex-wrap sur la ligne de valeur · ✅ essayé le 2026-11-23
- [ ] En-têtes de colonnes collants · vu sur https://www.nngroup.com/articles/mobile-tables/ · on perd le sens des colonnes en défilant · position: sticky sur l'en-tête du tableau Top 30 · ↩️ annulé le 2026-12-09 : chaque cellule porte déjà son étiquette
- [x] Retour à la ligne plutôt qu'ellipse pour un texte important · vu sur https://www.sap.com/design-system/fiori-design-web/v1-142/foundations/interaction/wrapping-and-truncation · badge « n sources » coupé à 1280 px · white-space normal, badge sous le nom · ✅ essayé le 2026-12-08
- [ ] Mini-courbes lues comme tendance, pas comme valeur · vu sur https://www.domo.com/learn/charts/sparkline-chart · les sparklines des cartes marchés peuvent être comparées à tort · ajouter « tendance » en légende ou même échelle si comparées · ⏳ à essayer
- [ ] Résumé des filtres appliqués et compte des résultats · vu sur https://baymard.com/learn/ecommerce-filter-ui · on ne voit pas ce que filtre le Top 30 · afficher « n titres affichés » près des filtres · ⏳ à essayer
- [ ] Comparaison côte à côte de 2 à 5 produits · vu sur https://baymard.com/research-articles/provide-comparison-features · comparer frais et risque de deux ETF demande des allers-retours · vue comparée de 2 fiches · ⏳ idée (trop gros pour une nuit)
- [ ] Squelette de chargement · vu sur https://github.com/tje3d/stack-dashboard (résumé de recherche, licence non vérifiée) · attente vide avant l'arrivée d'un bloc · placeholder gris sobre pendant le chargement du tracé du globe · ⏳ à essayer
