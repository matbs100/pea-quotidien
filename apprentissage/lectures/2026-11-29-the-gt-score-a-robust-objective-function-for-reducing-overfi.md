---
type: lecture
titre: "The GT-Score: A Robust Objective Function for Reducing Overfitting in Data-Driven Trading Strategies"
organisme: "arXiv (q-fin.ST), Sheppert"
url: https://arxiv.org/pdf/2602.00080
publie_le: 2026-01-22
lu_le: 2026-11-29
lu_par: nuit
statut: ✅ relue le 2026-11-29 (chiffres ❔ en partie)
---
# 📄 The GT-Score: A Robust Objective Function for Reducing Overfitting in Data-Driven Trading Strategies

[Lire le PDF](https://arxiv.org/pdf/2602.00080) · arXiv (q-fin.ST), Sheppert · publié le 2026-01-22 · lu le 2026-11-29 par l'agent de nuit

## Résumé
Un chercheur propose une « note » unique pour choisir les réglages d'une stratégie de trading sur des cours passés, afin de limiter le sur-apprentissage : retenir des réglages qui ont seulement collé au bruit de l'historique et qui déçoivent ensuite. La note combine le gain moyen, un test de significativité face au simple fait de garder l'indice, la régularité des gains et le risque de baisse. Il la compare à trois critères classiques (profit, ratio de Sharpe, ratio de Sortino) sur 50 grandes actions américaines, de 2010 à 2024, avec trois indicateurs (RSI, MACD, bandes de Bollinger). Principal résultat : la note garde une plus grande part de sa performance d'apprentissage hors échantillon, mais ses rendements bruts hors échantillon sont un peu plus bas dans l'essai Monte Carlo. L'auteur reconnaît lui-même que le test de significativité suppose des rendements plus réguliers que la réalité (queues épaisses, dépendance). Pour Matin PEA, l'intérêt est pédagogique : plus on essaie de réglages, plus le meilleur d'entre eux est trompeur. Le projet n'ajuste aucun signal au passé (règle de l'agent), ce qui est cohérent avec cette lecture. Aucun résultat de cet article n'est une promesse de gain.

## Chiffres et faits clés
- Données : 50 grandes sociétés du S&P 500, janvier 2010 à décembre 2024, environ 3 770 jours par titre (p. 3).
- Validation « pas à pas » : apprentissage sur 4 ans, validation sur 2 ans, pas d'un an, 30 jours d'écart entre les deux, soit 9 découpages (p. 3).
- Essai Monte Carlo : rendement hors échantillon de 43,6 % avec la note contre 46,3 à 49,5 % avec les trois critères classiques ; rapport hors échantillon / apprentissage de 0,183 contre environ 0,117 (p. 5-6).
- Validation pas à pas : rapport de 0,365 avec la note, contre 0,180 pour le ratio de Sharpe ; l'auteur annonce +98 % (p. 6).
- Limite dite par l'auteur : le test z suppose à peu près des rendements indépendants et gaussiens ; il sert de filtre, pas de test exact (p. 4).

## Ce que Matin PEA peut en tirer
- Renforce les idées n° 76 et n° 81 (phrases d'aide sur les limites des signaux : « plus on essaie de réglages, plus le meilleur est trompeur ») ; pas de nouvelle idée, aucun réglage de signal modifié.

## Vérification du chef
- Le 29/11 : la page arxiv.org/abs/2602.00080 confirme le titre, l'auteur et la date (22/01/2026). Le résumé de l'auteur annonce un gain relatif de 98 % du rapport validation/apprentissage ; les valeurs 0,12 et 0,18 citées ci-dessus (p. 4-6) n'y figurent pas et le chef n'a pas rouvert le PDF : ❔ non recoupées, à ne pas afficher sur la fiche. Le résumé est rédigé avec les mots de la nuit, rien n'est copié.
