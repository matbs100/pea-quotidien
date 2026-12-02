---
type: lecture
titre: "Do Candlestick Charts Suffice? The Incremental Economic Value of Technical Indicators in Stock Return Prediction"
organisme: "arXiv (Liu et Zheng)"
url: https://arxiv.org/pdf/2611.30584
publie_le: 2026-11-23
lu_le: 2026-12-02
lu_par: nuit
statut: ✅ relue le 2026-12-02
---
# 📄 Do Candlestick Charts Suffice? The Incremental Economic Value of Technical Indicators in Stock Return Prediction

[Lire le PDF](https://arxiv.org/pdf/2611.30584) · arXiv (Liu et Zheng) · publié le 2026-11-23 · lu le 2026-12-02 par l'agent de nuit

## Résumé
Les auteurs se demandent si les indicateurs classiques de l'analyse technique (moyennes mobiles, RSI, MACD, bandes de Bollinger…) apportent quelque chose en plus quand un modèle d'apprentissage profond voit déjà les prix du jour (ouverture, plus haut, plus bas, clôture). Ils testent 1 707 actions chinoises cotées à Shanghai et Shenzhen, de 2013 à 2025, avec des fenêtres de 20 jours pour prédire le sens de la hausse ou de la baisse des cinq jours suivants. Le modèle principal lit des images de graphiques ; trois autres modèles (régression logistique, deux réseaux de neurones) servent de contrôle. Les performances sont mesurées hors échantillon, de 2021 à 2025. Premier constat : chaque groupe d'entrées (prix seuls, volume, chaque famille d'indicateurs) donne séparément un rendement positif entre les meilleurs et les moins bons déciles. Second constat, le cœur de l'article : ajouter les indicateurs aux prix n'améliore pas de façon systématique les résultats. Seul le volume apporte un gain isolé, dans un des quatre modèles. Limites : un seul pays (Chine, avec ses règles propres), des modèles complexes sans rapport avec un PEA, des coûts testés jusqu'à 10 points de base seulement, et une période récente de cinq ans. Rien ici ne dit qu'un indicateur « marche » pour un particulier européen.

## Chiffres et faits clés
- 1 707 actions chinoises, 2013-2025, environ 3,36 millions d'échantillons de 20 jours ; prédiction à 5 jours ; période hors échantillon 2021-2025 (p. 1-3).
- Sept indicateurs usuels testés (moyennes mobiles, ADX, MACD, RSI, stochastique, bandes de Bollinger, bandes ATR), calculés avec la bibliothèque Python ta (p. 3).
- Ajouter ces indicateurs aux prix n'améliore pas systématiquement rendement, ratio de Sharpe ni alpha (p. 3).
- Les portefeuilles du modèle sur prix seuls gardent un rendement net positif avec des coûts d'achat-vente jusqu'à 10 points de base d'un côté (p. 3).

## Ce que Matin PEA peut en tirer
- Rien pour la fiche à court terme : l'article soutient la sobriété des signaux de Matin PEA (peu d'indicateurs, taux de réussite mesuré) mais vient d'un marché différent. Idée de prudence notée dans `idees.md` : rappeler que cumuler des indicateurs n'améliore pas forcément un signal.

## Vérification du chef
- ✅ 2026-12-02 : résumé de la page arxiv.org/abs/2611.30584 (Liu et Zheng, dépôt du 23/11/2026) recoupé : 1 707 actions chinoises, 2013-2025, hors échantillon 2021-2025, environ 3,36 millions d'échantillons, indicateurs sans gain systématique. Précision : le modèle principal est un réseau convolutif (CNN) sur images, pas toute méthode ; rien n'est copié. Le PDF lui-même n'a pas été rouvert (page de résumé arXiv seulement).
