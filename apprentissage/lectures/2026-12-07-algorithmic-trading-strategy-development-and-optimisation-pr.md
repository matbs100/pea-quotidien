---
type: lecture
titre: "Algorithmic Trading Strategy Development and Optimisation (projet étudiant, S&P 500)"
organisme: "arXiv (Singapore Institute of Technology)"
url: https://arxiv.org/pdf/2603.15848
publie_le: 2026-03-21
lu_le: 2026-12-07
lu_par: nuit
statut: ✅ relue le 2026-12-07
---
# 📄 Algorithmic Trading Strategy Development and Optimisation (projet étudiant, S&P 500)

[Lire le PDF](https://arxiv.org/pdf/2603.15848) · arXiv (Singapore Institute of Technology) · publié le 2026-03-21 · lu le 2026-12-07 par l'agent de nuit

## Résumé
Un travail de cours d'étudiants (pas une étude évaluée par des pairs) qui améliore une stratégie de base sur les actions du S&P 500, de 2000 à 2024. Les auteurs coupent les données en trois : une période pour mettre au point (2000-2017), une pour valider (2018-2024) et une dernière gardée cachée pour le test final. Ils testent trois idées simples : le rendement des 63 derniers jours, la position du prix par rapport à sa moyenne mobile sur 200 jours, et la volatilité mesurée par l'ATR. Résultat décrit : un lien positif mais « modéré » entre élan récent et rendement du mois suivant, un avantage pour les titres au-dessus de leur moyenne à 200 jours, et aucun gain régulier pour les titres très volatils. Ils en tirent une stratégie avec filtre de tendance, classement par élan et arrêt de perte suivant la volatilité. Limites : projet pédagogique, aucune comparaison avec un simple achat-conservation sur la même période dans les pages lues, coûts de transaction non vus dans ces pages, rendements très élevés (jusqu'à 466 %) présentés par la stratégie sur sa propre période de réglage, donc à lire avec prudence. L'intérêt pour nous est surtout la méthode : séparer réglage, validation et test caché.

## Chiffres et faits clés
- Données : S&P 500 quotidien 2000-2024, découpées en développement (2000-2017), validation (2018-2024) et test caché (p. 4).
- L'élan sur 63 jours est calculé contre le rendement des 21 jours suivants ; relation positive, corrélation « modérée » (p. 14).
- Les titres au-dessus de leur moyenne mobile à 200 jours ont en moyenne un meilleur rendement sur 21 jours que ceux en dessous (p. 14).
- Les titres les plus volatils ne rapportent pas régulièrement plus et dispersent davantage les résultats (p. 15).
- Tableau 1 : la stratégie améliorée affiche 466,14 % de rendement total sur la période de réglage et 189,10 % en validation ; baisse maximale -23,08 % contre -57,41 % pour la base (p. 16).
- Limites reconnues : pas de signaux de volume ni d'étendue du marché (p. 19).

## Ce que Matin PEA peut en tirer
- Rien pour changer les signaux : source faible (travail d'étudiants) et aucun réglage ne doit être fait pour coller au passé.
- La méthode « réglage / validation / test caché » confirme celle déjà imposée par AMELIORATION.md (évaluer sur une période qui n'a pas servi au choix). Idée n° 121 notée.

## Vérification du chef
- ✅ relue le 2026-12-07 : le lien ouvre ce PDF ; les chiffres du tableau 1 (466,14 % et 189,10 %, baisse maximale -23,08 % contre -57,41 %) et le principe MA200 sont dans le texte ; résumé en mots propres, rien de copié. Source faible (travail d'étudiants), bien signalée.
