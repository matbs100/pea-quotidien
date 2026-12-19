---
tags: [pea, agent, pilotage, univers]
---
# 🔎 Pistes de nouveaux titres

Notées par le chef d'orchestre et l'agent de nuit dans la semaine ; vérifiées et ajoutées (ou
écartées) par la tâche du samedi (`UNIVERS.md`). Format : `- [ ] CODE.PA · nom · ISIN · source · pourquoi`.

## À vérifier
- [x] SHC.PA · Amundi CAC 40 Daily (-1x) Inverse · FR0010591362 · Boursorama (éligible PEA, 06/11) · gardé en réserve : `etf_levier` compte déjà 4 titres · écarté : en réserve, section pleine
- [x] ticker à trouver · BNP Paribas Easy MSCI EMU Min TE · LU1291098827 · pea.fr, tableau de février 2026 (extrait de recherche, page non ouverte) · ETF « minimum tracking error » zone euro, absent de l'univers · ajouté (EEMU.PA)
- [x] ticker à trouver · BNP Paribas Easy CAC 40 ESG · FR0010150458 · guide cité dans les résultats de recherche (non ouvert) et AMF p. 3 (CAC ESG cité) · version ESG du CAC 40 · ajouté (E40.PA)
- [x] ticker à trouver · Ossiam Europe ESG Machine Learning · LU0599612842 · pea.fr (extrait de recherche) · premier ETF Ossiam, stratégie ESG · écarté : pas de cotation Paris sur Yahoo
- [x] ticker à trouver · Ossiam Bloomberg Eurozone PAB · LU1847674733 · pea.fr (extrait de recherche) · indice zone euro aligné Paris · écarté : pas de cotation Paris sur Yahoo
- [x] ticker à trouver · HSBC Euro Stoxx 50 (Acc) · IE000MWUQBJ0 · pea.fr et liste UniCredit (extraits) · code contesté (IE00B4K6B022 cité ailleurs) : vérifier sur Boursorama avant tout ajout · ajouté (50E.PA, ISIN IE00B4K6B022 confirmé par Boursorama)

- [x] MWRD.PA · Amundi Core MSCI World UCITS ETF Acc · ISIN à recouper (non lu) · cotation vue sur Yahoo le 08/11 (cours du 06/11, EUR, Paris) · ligne « Core » de l'émetteur, absente de l'univers ; éligibilité PEA à vérifier sur Boursorama · écarté : Boursorama pea_bourso False (14/11)
- [x] MFE.PA · Amundi Core MSCI EMU UCITS ETF Dist · ISIN à recouper (non lu) · cotation Yahoo du 08/11 (cours du 06/11) · distribue ses dividendes, rare dans l'univers ; éligibilité PEA à vérifier · ajouté (MFE.PA, LU1646360971, pea_bourso True)
- [x] CEU.PA · Amundi MSCI Europe ESG Broad Transition UCITS ETF DR (C) · ISIN à recouper (non lu) · cotation Yahoo du 08/11 · version ESG de l'Europe ; éligibilité PEA à vérifier · écarté : ISIN introuvable (CEU = action canadienne sur Boursorama), ne pas inventer
- [x] CEM.PA · Amundi MSCI Europe Small Cap ESG Broad Transition Acc · ISIN à recouper (non lu) · cotation Yahoo du 08/11 · petites capitalisations européennes, absentes de l'univers ; éligibilité PEA à vérifier · écarté : Boursorama pea_bourso False (14/11)

## Traitées
- [x] 06/11 (ajout fait par Claude depuis le Mac) : 25 ETF, 4 ETF à effet de levier et 41 actions ajoutés, voir `guide/2026-11-06 Ajout des ETF - rapport.md`

## Notes de la nuit du 09/11 (devoir « nouveaux fonds », partiel)
- [x] MWRD.PA · Amundi Core MSCI World UCITS ETF Acc · IE000BI8OT95 (extraits de recherche, page non ouverte : getquin, Trackinsight) · frais 0,12-0,13 % selon les sources · éligibilité PEA non confirmée (aucune page ouverte l'indique) · à lire sur Boursorama par la tâche du samedi · écarté : Boursorama pea_bourso False (14/11)
- [x] CEM.PA · Amundi MSCI Europe Small Cap ESG Broad Transition Acc · LU1681041544 (extraits : easybourse, Borsa Italiana) · frais 0,23 % (TradingView : 0,57 %) · éligibilité PEA non confirmée · à lire sur Boursorama · écarté : Boursorama pea_bourso False (14/11)
- [x] EQQQ.PA · Invesco EQQQ NASDAQ-100 UCITS ETF · ISIN non lu · émetteur Invesco absent de `univers.json` (émetteurs présents : Amundi, BNP Paribas Easy, HSBC, iShares) ; cotation Yahoo ouverte le 09/11 (Paris, EUR, 593,5) · ETF américain : probablement non éligible PEA (fonds physique), à vérifier avant tout ajout · écarté : Boursorama pea_bourso False, ISIN IE0032077012 (14/11)

## Notes de la nuit du 10/11
- [x] MWRD.PA · Amundi Core MSCI World UCITS ETF Acc · IE000BI8OT95 (lu sur Finect le 10/11) · frais 0,12 %, encours 16,9 Md€ · éligibilité PEA non lue (la page ne la mentionne pas) · fonds irlandais, probablement non éligible : à vérifier sur Boursorama avant tout ajout · écarté : Boursorama pea_bourso False (14/11)


## Notes de la nuit du 10/11 (devoir 1)
- [x] MWRD.PA · Amundi Core MSCI World UCITS ETF Acc · IE000BI8OT95 (lu sur Boursorama le 2026-11-10) · frais de gestion max 0,08 %, droits d'entrée et de sortie 0 % · éligibilité PEA **non lue** (la page ne la mentionne pas ; un extrait de recherche Trackinsight la suggère, non confirmé) · à lire sur une liste officielle avant tout ajout · écarté : Boursorama pea_bourso False (14/11)
- CEU : le code `CEU` de Boursorama est une action canadienne (ISIN CA15713J1049, non éligible), pas l'ETF Amundi : devoir 1 passé à CEU sans résultat ; l'ETF reste à retrouver par son ISIN.
- [x] MWRD.PA · Amundi Core MSCI World · IE000BI8OT95 · extrait de recherche du 11/11 (francetransactions.com : assurance vie et PER, pas de mention PEA) · devoir 1 : éligibilité PEA **non lue** ; à traiter comme probablement non éligible (CEU : pas passé, devoir limité à MWRD) · écarté : Boursorama pea_bourso False (14/11)

## Notes de la nuit du 12/11 (devoir 1 : émetteur Ossiam, absent de `univers.json`)
- [x] S6EW · Ossiam STOXX Europe 600 ESG Equal Weight NR UCITS ETF 1C · LU0599613147 (lu sur francetransactions.com le 12/11) · « éligible au PEA » lu sur la même page · frais de gestion 0,35 % · ticker S6EW lu ; cotation Paris non confirmée (page muette ; Yahoo S6EW.PA répond mais le dernier cours est vide : peu échangé, à surveiller) · ajouté (S6EW.PA, LU0599613147, pea_bourso True, dernier cours 12/11)
- [x] (ticker non lu) · Ossiam Europe ESG Machine Learning UCITS ETF 1C · LU0599612842 (lu sur francetransactions.com le 12/11) · « éligible au PEA » lu · frais de gestion 0,65 % · ticker et place de cotation non lus (MLEU.PA et EUMV.PA : introuvables sur Yahoo) : à retrouver avant tout ajout · écarté : pas de cotation Paris trouvée (déjà écarté le 14/11)
- Invesco EURO STOXX High Dividend Low Volatility (IE00BZ4BMM98) : **non éligible au PEA** (justETF, ouvert le 12/11, « Éligible au PEA : Non ») et sans cotation à Paris : écarté malgré la liste de pea.fr.

## Notes de la nuit du 13/11 (devoir 1)
- S6EW · Ossiam STOXX Europe 600 ESG Equal Weight · LU0599613147 · seconde source : un extrait de recherche (TradingView) confirme le ticker « S6EW FP » à Paris, mais aucune page lue ne mentionne « éligible PEA » hors francetransactions.com : éligibilité **non confirmée** par une seconde source. Autre émetteur : pas trouvé cette nuit.
## Notes de la nuit du 14/11 (devoir 1)
- Pas de piste confirmée en 15 minutes : les extraits de recherche citent Xtrackers (Euro Stoxx Quality Dividend, LU0292095535) et SPDR (MSCI Europe Small Cap, ticker SMC) comme éligibles PEA, mais la page francetransactions.com/etf-pour-pea, ouverte le 14/11, ne mentionne ni l'un ni l'autre : ISIN et éligibilité **non lus**, ticker Paris non vérifié. À lire sur la fiche de l'émetteur ou Boursorama avant tout ajout.
## Notes de la nuit du 15/11 (devoir 2)
- Pas fait : pas de page d'émetteur ouverte cette nuit pour les ETF écartés (MWRD, CEM, EQQQ) ; à reprendre.
## Notes de la nuit du 16/11 (devoir 2)
- Pas fait : aucune page d'émetteur ouverte cette nuit (temps pris par la lecture BCE et la presse) ; MWRD, CEM, EQQQ restent à lire.
## Notes de la nuit du 17/11 (devoir 2)
- EQQQ.PA · Invesco EQQQ Nasdaq-100 UCITS ETF · IE0032077012 (Dist) / IE00BFZXGZ54 (Acc) (extrait de recherche Trackinsight, non lu sur une page ouverte) · page émetteur ouverte le 17/11 (invesco.com/be/fr/etf/eqqq.html) : aucune mention « PEA », ni ISIN, ni frais ; la fiche produit invesco.com/fr/fr/... renvoie 404 · **non éligible probable** (ETF irlandais sur actions américaines) · ne plus y revenir (règle du 11/11).
## Notes de la nuit du 18/11 (devoir 2)
- MWRD.PA · Amundi MSCI World UCITS ETF · LU1437016972 (une fiche tierce) · extraits de recherche du 18/11 : MWRD est un fonds domicilié en Irlande ou au Luxembourg, aucune source ne le dit éligible au PEA ; les versions éligibles sont Amundi PEA Monde (FR001400U5Q4) et LU1681043599 (« PEA Oui » sur abcbourse) · non éligible probable ; pages Amundi ouvertes : 404 (liens devinés), à lire demain.
## Notes de la nuit du 19/11 (devoir 3)
- CEM.PA · Amundi MSCI Emerging Markets Swap UCITS ETF · LU1681045370 (ticker de cotation AEEM selon Fortuneo, lu en extrait de recherche) · aucune source ouverte ne mentionne « éligible PEA » ; fonds luxembourgeois à réplication synthétique (swap) · **non éligible probable** (le ticker CEM n'a pas pu être rapproché de cet ISIN : à ne pas afficher) ; ne plus y revenir (règle du 11/11). Alternative éligible déjà suivie : PAEEM (FR0013412020).
## Notes de la nuit du 20/11 (devoir 3)
- PEA MSCI USA ESG Selection (Amundi) · LU1681042864 (extrait de recherche d'une liste de fonds qui le marque « PEA », non lu sur une page émetteur) · ticker Paris non vérifié · éligibilité non confirmée par une seconde source : piste faible, à ouvrir sur la page Amundi avant tout ajout. PCEU (FR0013412038) est déjà dans `univers.json`.
## Notes du chef du 20/11 (devoir « nouveaux fonds »)
- [x] CU2.PA · Amundi PEA MSCI USA ESG Selection UCITS ETF · LU1681042864 · ticker Euronext Paris CU2 lu sur la fiche mensuelle Amundi de mai 2026 (extrait de recherche, PDF non ouvert) · le nom contient « PEA » mais aucune source ouverte ne confirme l'éligibilité (❔) · à vérifier le samedi sur la page émetteur ou Euronext avant tout ajout. · ajouté (CU2.PA, LU1681042864, pea_bourso True, 21/11)
## Notes de la nuit du 22/11 (devoir 3)
- [x] PMEH.PA · Amundi PEA Immobilier Europe (FTSE EPRA/NAREIT) UCITS ETF Acc · FR0011869304 (lu sur la page francetransactions.com/etf-pour-pea, ouverte le 22/11 ; ticker PMEH et « éligible au PEA » vus dans des extraits de recherche : fiche mensuelle Amundi de mai 2026, Fortuneo, TradingView) · réplication synthétique, frais courants 0,40 %, encours d'environ 28 M€ (petit) · pourquoi : seul ETF immobilier coté éligible, les foncières cotées ne le sont pas · à vérifier le samedi : cours récents sur Yahoo (PMEH.PA) et « éligible PEA » sur Boursorama. · déjà dans `univers.json` (ajouté avant le 28/11) ; revérifié le 28/11 : cours Yahoo du 26/11, pea_bourso True, ISIN FR0011869304 · ajouté
- Autres fonds de la liste francetransactions du 22/11 : déjà dans `univers.json` (DAX, Euro Stoxx 50, MSCI Europe, Asie-Pacifique, TOPIX, Nasdaq-100, OBLI) ; LU0908501058 (Amundi MSCI EMU ESG Broad Transition) : **non éligible probable** (extraits : fonds luxembourgeois, aucune mention PEA, fusion annoncée avec un autre fonds). Devoir : 1 piste sur 3 demandées, faute d'autres fonds absents de l'univers dans la liste lue.
## Note du propriétaire du 23/11
- [x] EEMK.PA · BNP Paribas Easy MSCI Emerging Min TE · LU1291097779 · écarté : non éligible au PEA (justETF et Boursorama, 23/11), retiré de `univers.json` (D-20261123-1) ; ne plus l'ajouter.
- [x] URW.PA · Unibail-Rodamco-Westfield · FR0013326246 · écarté : foncière au régime SIIC, non éligible au PEA (règle SIIC et Boursorama, contrôle quotidien du 23/11), retiré de `univers.json` (D-20261123-6) ; ne plus l'ajouter, ni une autre foncière SIIC.
## Notes de la nuit du 23/11 (devoir 3)
- PMEH.PA · Amundi PEA Immobilier Europe (FTSE EPRA/NAREIT) UCITS ETF Acc · FR0011869304 · DIC du 12/06/2026 ouvert et lu le 23/11 (amundietf.fr, p. 1-3) : frais de gestion et autres coûts **0,40 %** par an (pas 0,18 %), aucun coût d'entrée ni de sortie, SRI 5 sur 7, réplication indirecte par swap, texte « éligible au PEA » (p. 1). Reste à faire le samedi : cours récents sur Yahoo et ligne Boursorama.
## Notes de la nuit du 24/11 (devoir 3)
- [x] USVE.PA · Amundi PEA MSCI USA Value Advanced UCITS ETF Acc · FR001400KH45 · DIC du 05/06/2026 ouvert et lu le 24/11 (amundietf.fr, p. 1-3) : frais de gestion et autres coûts 0,50 % par an, aucun coût de sortie, SRI 4 sur 7, réplication synthétique, panier d'au moins 75 % de titres éligibles au PEA (p. 1) ; ticker USVE sur Euronext Paris lu en extraits de recherche (TradingView, Trackinsight) · pourquoi : ETF « value » américain éligible PEA, absent de l'univers · à vérifier le samedi : cours récents sur Yahoo (USVE.PA) et « éligible PEA » sur Boursorama. · ajouté (USVE.PA, FR001400KH45, pea_bourso True, 28/11)
## Notes de la nuit du 05/12 (éligibilité)
- ALGEN.PA · Genomic Vision · FR0011799907 · **à retirer ? société en liquidation judiciaire** : societe.com (page ouverte le 05/12) indique une liquidation judiciaire prononcée à Nanterre le 20/12/2023 ; un extrait de recherche rapporte la suspension de cotation dès le 06/11/2023 et une radiation d'Euronext Paris annoncée pour le 09/02/2024 (avis Euronext non ouvert). Le chef confirme avec l'avis Euronext avant de retirer le titre de `univers.json`.
- ALNXT.PA · Nextedia : tranché « oui » dans `data/eligibilite.json` (siège à Puteaux, société anonyme, deux pages ouvertes).
## Notes de la nuit du 06/12 (éligibilité et ALGEN)
- ALGEN.PA · Genomic Vision · FR0011799907 · **liquidation toujours à une seule source** (societe.com, 05/12). Cherché le 06/12 : la presse et les communiqués ouverts en recherche (AMF/Business Wire du 17/11/2023) ne mentionnent qu'un redressement judiciaire ouvert le 15/11/2023 par le tribunal de commerce de Nanterre, avec cotation suspendue depuis le 06/11/2023 ; aucun avis Euronext de radiation ni BODACC trouvé (la page live.euronext.com du titre ne montre que le menu, sans statut). ❔ à trancher par le chef : avis de radiation sur Euronext (« Suspended instruments ») ou BODACC.
- NOKIA.HE et ALEO2.PA : tranchés « oui » dans `data/eligibilite.json` (deux pages chacun). ALTXC.PA (Texcell) : ❔ non tranché : les extraits de recherche situent Texcell à Évry-Courcouronnes (SIREN 444 906 978) et parlent d'une reprise par ABL Diagnostics ordonnée par le tribunal d'Évry (Boursier.com, page en 503) ; le lien entre le code ALTXC et cette société n'est pas établi. À vérifier avant tout : le titre est-il encore coté ?
## Notes de la nuit du 07/12 (éligibilité et ALGEN)
- ALGEN.PA · Genomic Vision · FR0011799907 · ❔ liquidation toujours à une seule source (societe.com) : recherche BODACC du 07/12 sans avis au nom de la société (résultats d'autres sociétés). Redressement judiciaire du 15/11/2023 et suspension de cotation depuis le 06/11/2023 confirmés (AMF/Business Wire, Euronext). **Proposition : retrait de `univers.json` pour suspension de cotation (tâche du samedi).**
- FGR.PA (Eiffage), DTE.DE (Deutsche Telekom), SAB.MC (Banco Sabadell) : tranchés « oui » dans `data/eligibilite.json` (deux pages chacun). ENR.DE : ❔ Siemens Energy est devenue « Omterra Global GmbH & Co. KG » (Munich) d'après omterra.com ; forme juridique de la société cotée à clarifier avant de trancher. Aucun « non » confirmé.
## Notes de la nuit du 08/12 (nouveaux fonds et éligibilité)
- [x] PSPH.PA · Amundi PEA S&P 500 UCITS ETF EUR Hedged Acc · FR0011871136 · fiche mensuelle du 31/10/2026 ouverte le 08/12 (finanzfluss.de, p. 1) : « éligible au PEA », réplication indirecte par swap, couverture quotidienne du risque dollar/euro ; absent de `univers.json` (PSP5 est la version non couverte) · ticker PSPH vu seulement dans un extrait de recherche : à ouvrir sur Yahoo, puis Boursorama le samedi. · ajouté (PSPH.PA, 19/12)
- [x] LU1829219390 · Amundi Euro Stoxx Banks UCITS ETF Acc · extrait de recherche d'une liste (réplication physique, « éligible PEA : oui ») ; ticker non lu, DIC non ouvert : ne rien ajouter avant d'avoir lu le DIC sur amundietf.fr (indice de banques de la zone euro ; BNK de l'univers est peut-être l'ETF Stoxx 600 Banks, à comparer). · même fonds que BNKE.PA : ajouté
- [x] FR001400ZGR7 · Amundi PEA Nasdaq-100 UCITS ETF S-Acc · extrait de recherche ; doublon probable de PANX (FR0011871110), à écarter si l'indice et les frais sont les mêmes. · écarté : ticker non lu, aucune cotation vérifiée (ne pas inventer) ; doublon probable de PANX
- ENR.DE · Siemens Energy AG : siège social à Munich lu dans les comptes annuels 2025 (p. 8, assets.siemens-energy.com) ; la page omterra.com (société du groupe, Munich) confirme l'ancrage ; ENR.DE tranché « oui » dans `data/eligibilite.json`.
- (chef, 2026-12-08) PSPH.PA · ticker confirmé par extrait de recherche ([justETF](https://www.justetf.com/en/etf-profile.html?isin=FR0011871136), [Trackinsight](https://www.trackinsight.com/en/fund/PSPH)) : Euronext Paris, PSPH.PA, frais 0,12 %, swap, capitalisant ; page justETF non ouverte (extrait seulement). À ajouter par la tâche du samedi après lecture de la fiche et contrôle de l'éligibilité PEA.
## Notes de la nuit du 09/12 (nouveaux fonds et éligibilité)
- [x] BNKE.PA · Amundi Euro Stoxx Banks UCITS ETF Acc · LU1829219390 · DIC ouvert le 09/12 (amundietf.fr, publié 30/09/2026) : « éligible au PEA » (≥ 75 % d'actions UE), réplication physique, risque 5/7, aucun coût d'entrée ni de sortie de l'émetteur ; fiche mensuelle du 30/09/2026 (p. 2 et 4) : frais 0,30 %, Euronext Paris, Bloomberg « BNKE FP », Reuters BNKE.PA. Ticker Yahoo non vérifié par des cours : à faire avant l'ajout. Doublon possible avec BNK (Stoxx 600 Banks) à comparer ; ETF de secteur unique, donc plus volatil. · ajouté (BNKE.PA, 19/12 : Boursorama pea_bourso True, LU1829219390 ; indice zone euro, distinct de BNK)
- CRI.PA (Chargeurs) : tranché « oui » dans `data/eligibilite.json` (rapport semestriel 2026 p. 25 et avis DEU 2025 p. 1 : société anonyme, siège 7 rue Kepler, Paris). ALTXC.PA, ALPHA.AT, EUROB.AT, ETE.AT restent ❔ : Alpha, Eurobank et NBG, sites en 403 ou sans réponse, seulement des extraits de recherche et Wikipédia (une holding grecque absorbée en 2025 : à vérifier sur la banque absorbante).
## Notes de la nuit du 10/12 (nouveaux fonds et éligibilité)
- [x] PSPH.PA · Amundi PEA S&P 500 UCITS ETF EUR Hedged Acc · FR0011871136 · DIC ouvert le 10/12 (amundietf.fr, produit le 06/08/2026, p. 1 à 3) : « éligible au PEA » (≥ 75 % d'actions UE), réplication indirecte par swap, couverture quotidienne USD/EUR, risque 4/7, frais 0,12 %, aucun coût d'entrée ni de sortie de l'émetteur, capitalisant. Le ticker PSPH vient d'extraits de recherche (justETF, Boursorama) : à ouvrir avant ajout. Attention : certaines pages tierces affichent 0,15 % (frais de gestion maximum) ; le DIC fait foi à 0,12 %.
- Éligibilité : ALTXC.PA, ETE.AT, ALPHA.AT, EUROB.AT restent ❔ (une recherche chacune cette nuit, aucune page de banque ou de registre ouverte) ; aucun « non ».

## Notes de la nuit du 11/12 (nouveaux fonds et éligibilité)
- PSPH.PA · FR0011871136 · page justETF ouverte le 11/12 : ticker PSPH sur Euronext Paris (Reuters PSPH.PA), frais 0,12 %, swap (contrepartie Société Générale), capitalisant ; la page ne dit pas « éligible PEA » (le DIC l'a dit le 10/12). Ticker désormais lu sur une page ouverte : prêt pour la tâche du samedi. Pas de 2e candidat cette nuit (temps).
- ALTXC.PA, ETE.AT, ALPHA.AT, EUROB.AT : sites de banques en 403/404 (Eurobank, Alpha, NBG) ; un seul essai chacun, restent ❔.

## Notes de la nuit du 13/12
- ALTXC.PA, ETE.AT, ALPHA.AT, EUROB.AT : restent ❔ (sites de banques 404/403, Wikipédia seule source). Aucun « non ». Pas de nouveau fonds.

## Notes de la nuit du 15/12 (nouveaux fonds et éligibilité)
- ALTXC.PA : une recherche du 15/12 indique que le symbole ALTXC est celui de TXCOM (ISIN FR0010654087, Euronext Growth, page Euronext « IPO showcase » vue en extrait de recherche), alors que `univers.json` l'appelle « Texcell » : nom à vérifier. ISIN français, mais siège social non lu : reste ❔ (une seule source, pas de changement de statut).
- PSPH.PA : DIC lu le 10/12 (éligible, FR0011871136) ; déjà noté plus haut, pas de second fonds cette nuit.

## Notes de la nuit du 16/12
- ALTXC.PA : éligibilité relancée (253 oui, 1 à vérifier, 0 non) ; la recherche du 16/12 ne donne ni siège social ni registre officiel (sites de données tierces seulement) : reste ❔. Pas de nouveau fonds.

- (nuit, 2026-12-17) PSPH.PA · FR0011871136 · page produit ouverte chez l'émetteur ([amundietf.fr](https://www.amundietf.fr/fr/particuliers/produits/equity/amundi-pea-sp-500-ucits-etf-eur-hedged-acc/fr0011871136), `robots.txt` permis) : titre « Amundi PEA S&P 500 UCITS ETF EUR Hedged Acc », ISIN confirmé ; le ticker PSPH n'est pas sur cette page (reste vu sur justETF et Trackinsight en extrait). Frais 0,12 % : DIC du 10/12, déjà noté.
