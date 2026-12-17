---
tags: [pea, agent, pilotage, methodes]
---
# 🛠️ Le manuel des méthodes

Règles de travail apprises en chemin, lues par tous les agents avant de commencer. Tenu par le chef
d'orchestre : une règle par ligne, datée, avec l'agent concerné et l'exemple qui l'a motivée.

## Toutes les tâches
- (06/11, tous) **Prix du jour seulement** : une source qui ne donne que le cours de la veille n'est
  pas prise en compte dans la comparaison des prix (règle du propriétaire ; `source_perimee()` dans
  `scripts/verif.py`). Exemple : Wealins publie la valeur des fonds le lendemain, il n'est donc pas
  une source de comparaison.
- (06/11, tous) **Vérifier avant d'ajouter un titre** : cours récents sur Yahoo **et** « éligible PEA »
  + ISIN sur Boursorama. Les foncières cotées (SIIC : Covivio, Gecina, Klépierre, Icade, Mercialys,
  Altarea) et les actions allemandes cotées sur Xetra ne sont pas indiquées éligibles : ne pas les
  ajouter.
- (06/11, tous) **Pas de doublon d'indice inutile** : un ETF coté en dollars (CW8U) qui copie un ETF
  déjà suivi en euros (CW8) n'est pas ajouté.
- (06/11, tous) Si `pip install` échoue (pypi.org bloqué), la tâche ne peut rien vérifier : le dire
  dans le rapport et s'arrêter, sans rien ajouter. Cause trouvée le 06/11 : routine créée dans un
  autre environnement cloud que les autres.

## Fiche du jour
- (06/11, fiche) Un cours daté d'un autre jour (ALPHA.AT) se signale dans « À garder en tête ».

## Agent de nuit
- (06/11, nuit) Une piste de nouveau titre va dans `pilotage/candidats.md`, jamais directement dans
  `univers.json`.
- (, nuit / nouveaux fonds) Une piste de fonds porte son ticker Yahoo, ouvert et vérifié, pas seulement
  l'ISIN : deux pistes du 06/11 (Ossiam) ont été écartées faute de cotation à Paris.
- (, nuit / lectures) Après une lecture, relire le PDF avant d'écrire chaque chiffre : le chef a retrouvé
  tous ceux des deux fiches du 06-07/11, garde cette méthode.
- (09/11, nuit / tous devoirs) Quand les pages sont bloquées deux nuits de suite, ne cherche pas à deviner une adresse : cherche-la avec WebSearch (`site:amundietf.fr …`), ouvre-la, et à défaut note « bloqué » et passe au devoir suivant. Exemple : adresse amundietf.fr devinée en 404 le 09/11.
- (08/11, nuit / nouveaux fonds) Une piste porte l'ISIN **lu** sur une page ouverte, jamais « à recouper » ; avant de proposer un émetteur « peu présent », compter ses fonds dans `univers.json`. Exemple : 4 pistes Amundi du 08/11 sans ISIN, alors que l'émetteur est déjà présent.
- (11/11, nuit) **Pas plus de deux nuits sur un même fonds** : si la page ouverte ne mentionne pas « éligible PEA », noter « non éligible probable » dans `candidats.md` et passer au suivant. Exemple : MWRD, trois jours de devoirs sans réponse.
- (11/11, nuit) **Une fiche de lecture cite des pages lisibles** : le chef relit chaque chiffre à la page indiquée ; garde cette précision (exemple : fiche arXiv du 11/11, tous les chiffres exacts).
- (12/11, nuit) **Presse d'abord** : `data/presse/` n'a que 2 jours ; la nuit du 12/11 l'a sautée « faute de temps ». Fais la presse (5 sources, estimations attribuées) avant l'amélioration, ou écris pourquoi elle est impossible.
- (12/11, chef) **Un lien Yahoo en 404 n'est pas un symbole faux** : la page HTML de Yahoo refuse les adresses du cloud (FOO.PA, CD8.PA) ; le symbole est bon si la collecte a des cours. L'API de Yahoo est interdite par robots.txt : ne l'appelle pas.
- (13/11, design) **Écris l'identifiant de décision tel quel** (D-20261113-1) et place l'entrée de `CHANGELOG.md` sous l'en-tête du fichier ; regarde les captures `rendre` avant de pousser. Exemple : entrée collée au-dessus de l'en-tête, identifiant « D-2026-11-13 sans tirets-1 ».
- (13/11, nuit / presse) **Quand un site est bloqué, WebSearch `site:` avant d'abandonner** : 2 sources sur 5 le 13/11 alors que Les Echos, BFM et MarketWatch se retrouvent par recherche.
- (14/11, nuit) **Une amélioration qui touche `data/presse/` reste dans le rôle** quand la consigne la demande ; écris-le dans le journal pour que le contrôle n'ait pas à le signaler. Exemple : alerte « hors du rôle » sur la revue de presse du 14/11, levée par le chef.
- (14/11, nuit) **Nouveaux fonds : pars des fonds écartés par la tâche du samedi**, pas d'une recherche libre par émetteur : deux nuits sans piste confirmée (CEU, Ossiam).
- (14/11, tous) **Un cours Boursorama vide n'est pas un écart de prix** : la page FF55-IBE (Espagne) renvoie `last` nul ; Yahoo et FT donnent 23,70 €. Regarde les deux autres sources avant de conclure.
- (2026-11-15) Agent de nuit et design : une décision provisoire se note dans le **tableau** de `pilotage/decisions.md` (ligne `| D-… |` à 12 colonnes), pas en liste à puces : sinon le contrôle la voit comme absente (exemple : D-20261115-2).
- (2026-11-16, design) **Une décision du design va dans le tableau de `pilotage/decisions.md`** (ligne `| D-… |`), pas en puces ; regarde le graphique à **360 px** comme demandé, pas 390 px. Exemple : D-20261116-1 écrite en puces, devoir 360 px fait à 390 px.
- (2026-11-16, nuit) **Une revue de presse demandée par `ecole.md` se déclare dans le journal** (« fichier demandé par le chef ») ; la nuit l'a fait, l'alerte reste mais est vérifiable.
- (17/11, chef et tous) **Pas d'API de Yahoo, même pour vérifier un prix** : le chef l'a appelée par erreur le 17/11 ; pour confirmer un cours, ouvre la page FT (`markets.ft.com`, déjà lue par la collecte) ou celle de l'émetteur. Une page Boursorama d'une place étrangère (FF55-IBE) peut afficher un vieux cours : compare à FT avant de conclure.
- (17/11, chef) **Un devoir de vérification reporté 5 fois est abandonné** et devient une règle prudente (exemple : l'heure d'ouverture d'Euronext, aucune source officielle en ligne : idée n° 52).

- (18/11, nuit) **Un devoir « lire » demande un PDF avec du texte** : une infographie (AMF, 4 pages) est presque vide ; ouvre-le d'abord, et prends-en un autre s'il n'a pas de paragraphes. Le chef ne peut lui-même relire qu'un PDF lisible depuis le cloud (la FAQ AMF s'y ouvre mal : confirme par la page web).
- (18/11, nuit) **Une presse « une source » compte deux chiffres du corps d'un article**, pas un titre de liste ; sinon le devoir est 🔁.
- (19/11, nuit) **Citer l'étude au mot près** : « la meilleure règle bat la détention » n'est pas « les règles battent la détention ». Exemple : note du signal de tendance corrigée par le chef.
- (20/11, nuit et design) **Identifiant de décision unique** : avant de numéroter, lis les dernières lignes de `pilotage/decisions.md` ; le 20/11 la nuit et le design ont tous deux pris D-20261120-1 (le chef a renuméroté celle du design en D-20261120-2).
- (21/11, nuit) Écris toi-même la ligne de ta décision dans `pilotage/decisions.md` avant de pousser ; si le système refuse, réessaie en ajoutant la ligne en fin de tableau, sinon note-le pour le chef (exemple : D-20261121-2 manquait).
- (22/11, design et nuit) **Une décision va dans le tableau de `pilotage/decisions.md`** (ligne `| D-… |` à 12 colonnes), pas en puce ; le 22/11 la nuit n'avait écrit aucune ligne pour D-20261122-2 (le contrôle l'a signalée) et le design l'avait écrite en puce. Écris-la toi-même avant de pousser.
- (22/11, nuit) **Une revue de presse = 2 chiffres du corps de 2 articles de 2 sources entières** : Zonebourse seule (+ titres Boursorama) reste 🔁, comme le 18/11.
- (23/11, design) **Même défaut que le 22/11 : sa décision est en puce, sans ligne dans le tableau** de `pilotage/decisions.md` (D-20261123-1 design, D-20261123-1 propriétaire : même identifiant deux fois). Avant de numéroter, `grep D-AAAAMMJJ pilotage/decisions.md`, prends le numéro suivant et écris la ligne à 12 colonnes dans le tableau. Le chef reporte la ligne si elle manque.
- (23/11, tous) **Un rendu qui ne change que la date `releve` de `data/taux_bce.json` n'est plus une alerte** (permis au design, D-20261123-3) ; `data/presse/*` est permis à la nuit. Toute autre donnée touchée par un agent reste hors rôle.
- (24/11, design) **Troisième fois : décision en puce.** Le design écrit sa décision en puce et pas dans le tableau (D-20261122-1, D-20261123-1, D-20261124-1). Avant de pousser, `grep "^| D-AAAAMMJJ" pilotage/decisions.md` doit montrer ta ligne ; le chef a dû la recopier.
- (24/11, nuit / presse) **Un chiffre d'une page de liste n'est pas un chiffre de presse** : VIX 26,62 et Brent 88,87 $ du 24/11 viennent de la page d'actualités Boursorama ; ouvre l'article avant de les écrire.
- (25/11, design) **4e fois : décision en puce** (D-20261125-1) ; le contrôle « Méthode de décision » la signale désormais (D-20261125-3). Écris la ligne `| D-… |` du tableau avant de pousser, 12 colonnes.
- (25/11, nuit) **Le tableau a 12 colonnes** : ta ligne D-20261125-2 mettait la date dans la colonne « Bilan » (13e cellule) ; le bilan reste vide jusqu'au passage du chef. `data/taux_bce.json` est un cache écrit par `scripts/taux.py` : si tu y changes quelque chose, écris-le dans le journal pour qu'il soit vérifié.
- (26/11, nuit) **Deux extraits de recherche ne valent pas deux pages ouvertes** : ne change aucun statut d'éligibilité sans page ouverte ; tu as bien fait de laisser le chef trancher. Écris « ❔ bloqué » et passe au titre suivant après un seul essai.
- (26/11, chef et code) **Une fiche prise Wall Street ouverte (17 h 59) s'écarte du cours du lendemain matin** : ^IXIC et ^DJI du 25/11 (-3 % en séance, -0,6 % à la clôture). Avant de crier à l'erreur de prix, compare à la clôture de la veille dans `courbe` et à un article de clôture (idée n° 86).
- (26/11, code) **Tu ne modifies pas les rapports du chef**, sauf 🔴 confidentialité (prénom retiré le 26/11 : bien) ; écris-le alors dans ton rapport pour que le chef lève l'alerte « hors du rôle ». Publier avec un test en échec (idée n° 85) : les tests d'abord, puis le commit.
- (26/11, tous) **Rubrique « Erreurs et leçons »** (consigne du propriétaire, 25/11) : méthode suivie, fausses pistes, correction, leçon. Les journaux de la nuit et du code la tiennent déjà ; garde le même niveau de précision.

- (27/11, nuit) **Une date dont l'année est déduite n'est pas une date lue** : Danone (« February, 24 » sans année) ; garde la mention « année déduite » dans la note et revérifie-la avant la date (idée n° 90). Cherche l'adresse d'une page par WebSearch, ne la devine pas (4 pages en 404 le 27/11).

- (28/11, nuit) **Un chiffre de presse non recoupé reste ❔** : le CAC 40 du 27/11 (8 156,09) vient de deux articles du même flux et n'a pas de confirmation indépendante ; note la source et écris « non recoupé ». Lis la date de l'article, pas celle du bandeau (leçon de la nuit du 28/11).

- (29/11, chef) **Avant de donner une idée en priorité, le chef cherche son mot-clé dans `scripts/` et `ARCHITECTURE.md`** : l'idée n° 91 était déjà faite (carte d'inflation, D-20261117-2) et a coûté une nuit de revue. Un chiffre d'un PDF absent du résumé de l'auteur reste ❔ (GT-Score 0,12 / 0,18).

- (30/11, nuit) **L'année se lit dans l'article** : deux articles « de clôture du 30 novembre » étaient de 2025 ; rien ne se reprend sans l'année lue. Exemple : la recherche « clôture du CAC 40 30 novembre » du 30/11.

- (01/12, nuit / presse) **Une liste n'est pas un article, deux nuits de suite** : le devoir presse est 🔁 (seule la liste Boursorama ouverte). Ouvre l'article lui-même ; si c'est bloqué, écris « ❔ » et passe à l'éligibilité.
- (01/12, nuit) **Teste un nouveau contrôle sur les vraies données avant de le brancher** : la version trop large de `idees_doublons` signalait `innerHTML` ; restreinte aux fonctions. Garde ce réflexe.

- (02/12, code) **Lance `controle.py` avec `timeout 300`** : lancé sans délai, il est resté bloqué plus de 5 min chez le vérificateur ; chez le chef il dure 2 min. Un contrôle bloqué se note dans le rapport, il ne s'attend pas.
- (02/12, nuit) **Deux fois 🔁 = on réduit le devoir** : DTE.DE ❔ deux jours de suite ; cherche une page HTML de la loi ou du registre avant de rouvrir le site de l'émetteur.

- (03/12, chef / nuit) **Numérote une idée après avoir lu la dernière ligne de `idees.md`** : le n° 105 a été écrit deux fois (chef et vérificateur du code, le même jour). Exemple : deux lignes « 105 » du 02-03/12 ; la suite commence à 110.
- (03/12, chef) **Un test qui provoque un refus doit couper son affichage** : « ✗ i3 » dans le contrôle faisait croire à une panne alors que 68/68 réussissaient (D-20261203-2).
- (04/12, chef / nuit) **Écris dans ton journal le résultat du contrôle d'éligibilité, même sans changement** : le 04/12 aucune ligne « 242 oui, 13 à vérifier » n'est venue de la nuit et le contrôle est resté sur les données de la veille (idée n° 111).
- (04/12, chef) **Un chiffre de marché non recoupé s'écrit « ❔ »** : le CAC du 03/12 (8 365,59) n'a pas été retrouvé hors de l'article cité ; relis-le dans une seconde page ouverte, pas dans un extrait.
- (05/12, nuit / design) **Lis un script avant de le lancer, surtout s'il écrit dans `data/`** : l'agent design a lancé `eligibilite.py` sans le lire (aucun fichier modifié, interrompu à temps). Un script qui n'est pas dans ton rôle ne se lance pas.
- (05/12, nuit) **Une amélioration annoncée sans ligne dans `pilotage/decisions.md`** : la nuit n'a pas le droit d'y écrire ; elle l'annonce dans son journal avec note, coût, risque et indicateur, et le chef écrit la ligne (D-20261205-1). Un commit qui porte son `[D-…]` n'est donc pas une faute.
- (05/12, chef) **Page de place sans cotation (IBE.MC, Boursorama « Sibe » à 18,04)** : avant d'écrire une preuve dans `verifie.json`, rouvre la page et lis son titre ; écris que deux sources datées s'accordent.
- (06/12, nuit) **Un article « récent » se date dans son corps** : celui de Wall Street « records » datait de janvier 2026 ; la nuit l'a écarté, bonne règle à garder pour la presse.
- (06/12, tous) **Ne lance pas `controle.py` complet pour « voir l'état »** : il écrit `pilotage/etat.json`. Seul le chef le lance en entier (et seul, sans chaîner d'autres commandes lentes).
- (07/12, tous) **Un homonyme n'est pas une fuite, mais on ne l'efface pas au hasard** : le contrôle de confidentialité bloque un titre de presse qui cite un tiers de même prénom ; ouvre l'article, puis le chef l'ajoute à `homonymes_verifies` (extrait précis). Le vérificateur du code ne modifie ni `data/` ni les règles : il signale, comme ici.
- (07/12, nuit) **Un titre sans cotation se retire** : une liquidation à deux sources (BODACC + radiation Euronext) suffit ; ne laisse pas un titre mort dans l'univers.
- (08/12, chef / nuit) **Un « écart inexpliqué » se résout en lisant l'article jusqu'au bout** : le CAC +2,35 % (semaine du 4/12) et +2,9 % (semaine précédente) étaient deux semaines différentes, écrit dans le même article. Avant d'écrire « inexpliqué », relis la phrase entière.
- (08/12, chef) **Une alerte qui revient 3 fois se corrige dans le programme, pas dans `verifie.json`** : IBE.MC (page Boursorama figée) a coûté 5 preuves ; le tirage l'ignore maintenant (D-20261208-2). Cherche la cause avant d'écrire une 4e preuve.
- (09/12, chef) **Un ancien devoir se règle avec un fait du code** : l'agent design a rejeté l'idée n° 126 en lisant `modele.html` (étiquettes déjà présentes) au lieu de la reporter une 4e nuit ; le chef a relu les lignes citées. Fais pareil : prémisse d'abord, devoir ensuite.
- (09/12, chef) **Une recherche web qui ne trouve pas l'annonce s'écrit « ❔ », pas « ⏳ »** : « Euronext annonce le 10/12 la composition du CAC 40 » (MoneyVox) n'a pas de confirmation ; la revue suit le 3e vendredi de décembre. Recontrôle à la date annoncée.
- (10/12, chef / nuit) **Un devoir « ouvre une page » ne se valide pas en relançant seulement le script** : l'éligibilité reste à 4 « à vérifier » depuis 2 jours faute de page ouverte. Ouvre une page de registre ou de rapport, sinon écris « ❔ » avec le site essayé.
- (10/12, chef) **Une alerte « cours daté de la veille » sur un titre peu échangé ne se prouve pas si la source est bloquée** : CRI.PA le 10/12, Boursorama muet depuis le cloud ; laisse l'alerte orange et explique, n'écris pas de preuve non constatée (idée n° 133).
- (11/12, chef) **Un rapport du chef se relit avant commit pour le nom du propriétaire** : une ligne de mon rapport du 10/12 le contenait, corrigée par le vérificateur du code (fichier hors de son rôle, mais exception justifiée). Écris « le propriétaire » dès la première frappe, y compris en citant une règle ou un devoir.
- (11/12, nuit / chef) **Un devoir « ouvre une page » 4 jours de suite se découpe en un seul titre** : ALTXC.PA, ETE.AT, ALPHA.AT, EUROB.AT restent ❔ ; un seul titre par nuit, par la recherche du registre officiel (GEMI, AMF, Euronext), pas par le site de la banque (403).
- (12/12, agent de nuit) Un devoir « nouveaux fonds » resté sans résultat deux nuits de suite : cherche d'abord un seul ISIN et sa page émetteur, note-le, puis arrête (exemple : devoirs des 11 et 12/12).
- (16/12, chef) **Une preuve par l'arithmétique des données du jour ne remplace pas la source** : pour CRI.PA, 7,24/7,27 - 1 = la variation affichée m'a fait croire à la clôture du 15/12, alors que la ligne du 14/12 au matin (7,27) était celle du 11/12 et 7,24 celle du 14/12. Si la source est muette, laisse l'alerte ; ne déduis pas la date d'un cours de ses voisins.
- (17/12, nuit / chef) **Presse : une recherche web ne suffit pas, deux jours de ❌ de suite** : pars d'une page ou d'un flux « séance du jour » d'une source déjà ouverte avec succès, et relis la date dans le corps (exemples : devoirs des 16 et 17/12).
