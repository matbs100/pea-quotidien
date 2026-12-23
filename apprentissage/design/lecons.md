# Leçons de l'agent design (sa mémoire)

Une leçon par ligne, datée, 60 lignes au plus. Relue chaque nuit avant de travailler.

## Ce que le propriétaire veut
- 2026-11-13 · Plus clair, plus simple, plus attirant, **sans jamais retirer d'information** (voir `pilotage/design/souhaits.md`).

## Ce qui a marché
- 2026-11-13 · Glisser pour fermer : touch-action none sur poignée et en-tête, overscroll-behavior contain sur le corps (à confirmer par le chef).

- 2026-11-14 · Masquer un séparateur « · » en mobile règle l'orphelin sans retirer d'information.

- 2026-11-15 · Mesurer un chevauchement avec getBoundingClientRect à 320/360/390 px ; garder les textes ≥ 12 px (sinon 🟠).

- 2026-11-16 · Une unité (devise) doit figurer près de chaque graphique, pas seulement dans le prix de l'en-tête.
- 2026-11-16 · Captures lisibles : fenêtre 390×844, pas la page entière (18 000 px) ; playwright==1.63.0 avec le Chromium préinstallé.

- 2026-11-17 · Verre dépoli : base opaque, flou ≤ 14 px dans @supports, repli reduced-transparency ; l'effet est discret sans contenu dessous.

- 2026-11-20 · Pastille Risque : toucher = fiche (D-20261120-1) ; une bulle au survol n'a pas d'équivalent tactile (NN/g). Reste à mesurer sa cible (24 px, WCAG 2.5.8).

- 2026-11-21 · Phrase-résumé du marché en tête (D-20261121-1) : une phrase calculée depuis les données déjà affichées ne retire rien et règle la compréhension en 5 s.

- 2026-11-22 · Bandeau « Nouveau » : nettoyer le titre à l'affichage en JS (D-20261122-1) ; ne pas oublier l'étude de marché, reportée deux nuits.

- 2026-11-24 · Pastille Risque ≥ 24 px (D-20261124-1) : min-height + inline-flex suffit ; mesurer toutes les pastilles à 320/390 px. Devoirs restants : fiche ETF 360 px, idée 74.
- 2026-11-25 · Encadré vide compact en mobile (D-20261125-1) : réduire padding/taille (≥ 13 px) fait remonter le contenu utile sans rien retirer. Ne pas sauter l'étude de marché : reportée, à faire en premier demain.
- 2026-11-26 · Nuit sans changement : rien ne gênait, étude faite ; ne pas forcer. Une recherche web donne peu : préférer WebFetch d'une page précise.
- 2026-11-27 · Deuxième nuit sans changement ; une adresse GitHub devinée donne 404 : ne fetch que des adresses déjà vues. Details (GOV.UK) : replier seulement le secondaire.
- 2026-11-28 · Troisième nuit sans changement ; la capture de rendre est pleine page : ouvrir à part une fenêtre 390×844. Études (a) et (e) en retard.
- 2026-11-29 · Graphique ETF à 360 px vérifié (CAC.PA) ✅ ; choisir un ETF qui a une courbe ; nuit sans changement.
- 2026-11-30 · Nuit sans changement ; GOV.UK et NN/g : replier seulement le secondaire, 2 niveaux. Études (b), (c), (e) à faire en premier demain.
- 2026-12-01 · Nuit sans changement ; études (b),(f),(e) faites, (c) pages Claude, (a) GitHub, (d) Shopify à faire demain. Motif ajouté : sommaire d'ancres dans une fiche.
- 2026-12-02 · Nuit sans changement ; adresse GitHub devinée = 404 encore : ne plus deviner. Études (c) et (e) à faire en premier demain.
- 2026-12-03 · Nuit sans changement ; installer d'emblée playwright==1.63.0. Études (c), (a), (d) à faire en premier demain.
- 2026-12-04 · Nuit sans changement ; étude (c) enfin faite (accent unique, titres en questions). Études (a) GitHub et (d) Shopify à faire demain.

- 2026-12-05 · Nuit sans changement ; (a) GitHub : dépôt hors sujet, vérifier la description avant ; lire un script avant de le lancer (eligibilite.py écrit dans data/). (d) Shopify, (b) à faire demain.

- 2026-12-06 · Nuit sans changement ; Shopify : adresse devinée = 404 de nouveau, ne lire que des adresses vues en recherche. (c), (a) à faire demain.

- 2026-12-07 · Nuit sans changement ; études (a) GitHub et (b) AdminLTE faites sur liens vus en recherche (pas de 404). (c) pages Claude et (d) Shopify à faire demain.
- 2026-12-08 · Regarder aussi 1280 px : une ellipse coupait le badge « n sources » (D-20261208-1) ; retour à la ligne plutôt que troncature. Devoirs : en-têtes collants Top 30, (c)(d)(a).

- 2026-12-09 · Nuit sans changement ; devoir 126 rejeté avec preuve dans le code. Études (c), (d), (a) à faire en premier demain.
- 2026-12-10 · Moyennes mobiles expliquées sous la légende (D-20261210-1) ; rendu.py modifie data/ et archives : les restaurer avant de commiter. (a) GitHub en retard.

- 2026-12-11 · Phrase d'aide des moyennes mobiles vérifiée à 360 px ✅ ; nuit sans changement. (c), (d) à faire demain.
- 2026-12-12 · Nuit sans changement ; (c), (d) faites par recherche (Baymard : nombre de résultats près des filtres). Photographier une fenêtre 390×844, pas la page entière.
- 2026-12-13 · Nuit sans changement ; WebFetch indisponible : études par recherche seulement. (c), (d), (a) à rouvrir.
- 2026-12-14 · Nuit sans changement ; (d) Shopify et (a) GitHub faites par recherche. (c) pages Claude et fiche « doute » en capture à faire demain.
- 2026-12-15 · Nuit sans changement ; fiche « doute » vue (note « à vérifier » présente), (c) faite. Installer playwright==1.63.0 avant rendre. Piste : libellé « PEA à vérifier » dans la fiche.

- 2026-12-16 · Nuit sans changement ; (d), (a), (f) faites par recherche. Photographier une fenêtre 390×844.
- 2026-12-17 · Nuit sans changement ; études (f), (a), (e) par recherche. Rien de nouveau : les sources confirment la page.
- 2026-12-23 · Nuit sans changement ; études (c), (b), (a) par recherche ; devoir ESE.PA sans objet (chef). Session reprise après erreur : rien n'était commité.

## Ce qui a été annulé, et pourquoi
- 2026-12-09 · En-têtes collants Top 30 rejetés : cellules déjà étiquetées (« 1 mois »…), aucune colonne sans nom.

## Erreurs à ne plus refaire
- 2026-11-15 · Ma capture cliquait sur la bulle de risque au lieu d'ouvrir la fiche : ouvrir une fiche par l'adresse #code.
- 2026-11-13 · Ne jamais charger une police, une image ou un script depuis un autre site : la politique de sécurité de la page (CSP) le bloque et `design.py` le signale 🔴.
- 2026-11-14 · Captures : défiler avant de photographier (blocs `.rv`) ; installer Chromium via `python3 -m playwright install chromium`.
- 2026-11-18 · Tester un glissement tactile avec Input.dispatchTouchEvent par petits pas (synthesizeScrollGesture ne défile pas en headless) ; pas de WebKit ici : un bug iOS reste à confirmer par le propriétaire.
- 2026-11-21 · Installer playwright==1.63.0 avant `design.py rendre` ; photographier une fenêtre 390×844 (la page entière fait 24 000 px).
- 2026-11-23 · Mesurer le bord droit de chaque élément contre sa carte (overflow:hidden cache les coupures, scrollWidth ne les voit pas) ; flex-wrap règle sans retirer d'information.
- 2026-12-22 · Fiche « doute » : libellé « PEA à vérifier » ajouté (D-20261222-1) ; lire le texte de .feuille, pas de la page. Signaler au chef : ESE.PA « Information non disponible » malgré éligible. Étude de marché à refaire demain.
