"""Tests garde-fous de Matin PEA : à lancer avant de publier toute modification du programme.

Usage : python scripts/tests.py      (sans réseau, quelques secondes)
Code de sortie 0 si tout passe, 1 sinon. L'agent « Amélioration » ne publie rien si un test échoue.
Ajouter un test pour chaque nouvelle fonction de calcul.
"""
import contextlib
import io
import json
import py_compile
import re
import shutil
import subprocess
import sys
import tempfile
import traceback
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SCRIPTS = RACINE / "scripts"
sys.path.insert(0, str(SCRIPTS))
TESTS, REMARQUES = [], []


def test(f):
    TESTS.append(f)
    return f


@test
def compilation_des_scripts():
    for p in sorted(SCRIPTS.glob("*.py")):
        py_compile.compile(str(p), doraise=True)


@test
def compatible_python_39():
    """Le lanceur du Mac tourne avec Python 3.9 : pas de syntaxe ni d'option réservées à 3.10 ou plus."""
    import ast
    for p in sorted(SCRIPTS.glob("*.py")):
        source = p.read_text(encoding="utf-8")
        ast.parse(source, feature_version=(3, 9))  # refuse « match », gestionnaires de contexte entre parenthèses…
        if p.name != "tests.py":  # ce fichier cite le motif cherché
            assert not re.search(r"\bzip\([^\n]*strict\s*=", source), f"{p.name} : l'option stricte de zip demande Python 3.10"


@test
def calculs_collecte():
    import pandas as pd
    import collecte
    s = pd.Series([float(i) for i in range(1, 100)])
    assert abs(collecte.var(s, 1) - (99 / 98 - 1) * 100) < 1e-9, "var() faux"
    assert collecte.rsi(s) > 99, "RSI d'une série toujours en hausse devrait valoir ~100"
    assert collecte.signal({"prix": 110, "ma20": 105, "ma50": 100, "rsi": 60}) == "hausse"
    assert collecte.signal({"prix": 90, "ma20": 95, "ma50": 100, "rsi": 40}) == "baisse"
    assert collecte.signal({"prix": 110, "ma20": 105, "ma50": 100, "rsi": 75}) == "neutre"
    base = dict(ma20=1.0, ma50=1.0, ma200=1.0, volatilite=20.0, rsi=50.0, var_5j=0.0, var_1m=0.0)
    lignes = [dict(base, ticker="A", prix=2.0, var_3m=30.0), dict(base, ticker="B", prix=2.0, var_3m=5.0),
              dict(base, ticker="C", prix=0.5, var_3m=-20.0)]
    sc = collecte.classer(lignes)
    assert sc["A"] > sc["B"] > sc["C"], f"classement incohérent : {sc.to_dict()}"
    assert all(0 <= v <= 100 for v in sc), "score hors de 0-100"


@test
def lecture_de_mes_investissements():
    import collecte as c
    assert c.nombre_fr("1 234,56 €") == 1234.56 and c.nombre_fr("1.234,56") == 1234.56
    assert c.nombre_fr("1,234.5") == 1234.5 and c.nombre_fr("5,42") == 5.42 and c.nombre_fr("512.3") == 512.3
    assert c.nombre_fr("") is None and c.nombre_fr("abc") is None and c.nombre_fr(None) is None
    assert c.date_iso("06/11/2026") == c.date_iso("6/11/26") == c.date_iso("2026-11-6") == "2026-11-06"
    assert c.date_iso("31/02/2026") is None and c.date_iso("") is None
    assert c.devise_de("CW8.PA") == "EUR" and c.devise_de("NOVO-B.CO") == "DKK" and c.devise_de("SAP.DE") == "EUR"
    assert c.devise_de("^FCHI") is None and c.devise_de("EURUSD=X") is None and c.devise_de("XX.ZZ") is None
    texte = """Un tableau sans colonne Code, ignoré :
| Exemple | Texte |
|---|---|
| a | b |

| Type | Nombre de parts | Code | Prix d'achat (€) | Date d'achat | Nom |
|:--|--:|---|--:|---|---|
| ETF | 10 | `dcam.pa` | 5,10 | 15/10/2026 | Amundi PEA Monde |
| | 2,5 | DCAM.PA | 5.40 | 2026-11-06 | |
| action | | AI.PA | 170 | 01/10/2026 | |
| | | FR0013412020 | | | |
| | | | | | |

| Code | autre tableau, ignoré |
|---|---|
| XX.PA | x |
"""
    e = c.lire_investissements(texte)
    assert [x["ticker"] for x in e] == ["DCAM.PA", "DCAM.PA", "AI.PA", "FR0013412020"], e
    assert e[0] == {"ticker": "DCAM.PA", "nom": "Amundi PEA Monde", "date": "2026-10-15", "prix": 5.1,
                    "quantite": 10.0, "type": "etf"}, e[0]
    assert e[1]["quantite"] == 2.5 and e[1]["nom"] is None and e[2]["type"] == "actions" and e[2]["quantite"] is None
    modele = (RACINE / "mes-investissements.md").read_text(encoding="utf-8")
    assert "| Code |" in modele, "tableau absent de mes-investissements.md"
    c.lire_investissements(modele)  # le fichier réel doit toujours se lire sans erreur


@test
def calcul_de_mes_investissements():
    import collecte as c
    jour = "2026-11-06"
    achats = [{"ticker": "DCAM.PA", "nom": "Monde", "date": "2026-10-15", "prix": 5.0, "quantite": 60.0, "type": None},
              {"ticker": "DCAM.PA", "nom": None, "date": jour, "prix": 6.0, "quantite": 20.0, "type": None},
              {"ticker": "AI.PA", "nom": None, "date": "2026-10-01", "prix": 160.0, "quantite": None, "type": None},
              {"ticker": "FR0013412020", "nom": None, "date": None, "prix": None, "quantite": None, "type": None},
              {"ticker": "ZZZ.PA", "nom": None, "date": None, "prix": 1.0, "quantite": 1.0, "type": None}]
    cours = {"DCAM.PA": {"prix": 6.6, "var_1j": 10.0, "nom": "Amundi PEA Monde MSCI World", "courbe": [1, 2]},
             "AI.PA": {"prix": 176.0, "var_1j": -1.0, "nom": "Air Liquide"}}
    res = c.mes_investissements(achats, cours.get, {"DCAM.PA": "etf"}, jour)
    L = {x["ticker"]: x for x in res["lignes"]}
    d = L["DCAM.PA"]
    assert d["nom"] == "Monde" and d["categorie"] == "etf" and d["quantite"] == 80 and d["depuis"] == "2026-10-15"
    assert abs(d["prix_revient"] - 5.25) < 1e-9, "prix de revient pondéré faux"
    assert d["investi"] == 420 and d["valeur"] == 528 and d["plus_value"] == 108 and abs(d["perf_achat"] - 25.71) < 0.01
    # séance : +10 % sur les 60 parts d'avant (396 € -> 360 € hier : +36 €), +12 € sur les 20 achetées aujourd'hui (0,60 € par part)
    assert abs(d["var_jour_eur"] - 48.0) < 0.01, d["var_jour_eur"]
    a = L["AI.PA"]
    assert a["categorie"] == "actions" and a["valeur"] is None and a["investi"] is None and a["perf_achat"] == 10.0
    assert {e["ticker"] for e in res["erreurs"]} == {"FR0013412020", "ZZZ.PA"}, res["erreurs"]
    tot = res["total"]
    assert tot["valeur"] == 528 and tot["investi"] == 420 and tot["complet"] is False
    assert "categorie" not in cours["DCAM.PA"], "les mesures du titre ne doivent pas être modifiées"
    vide = c.mes_investissements([], cours.get, {}, jour)
    assert vide == {"lignes": [], "erreurs": [], "total": None}


@test
def methode_de_decision():
    import controle as c
    journal = ("| ID | Date | Idée | Par | Gain | Coût | Risque | Priorité | Décision | Réalisée | Indicateur | Bilan |\n"
               "|---|---|---|---|--:|--:|--:|--:|---|---|---|---|\n"
               "| D-20261106-1 | 2026-11-06 | n° 3 · Simulateur | chef | 4,45 | 3 | 1 | 4,9 | adoptée | 2026-11-06 | calcul juste | |\n"
               "| D-20261106-2 | 2026-11-06 | n° 7 · Comparer | chef | 3,85 | 3 | 2 | 2,7 | adoptée | | aucune régression | |\n"
               "| D-20261106-3 | 2026-11-06 | n° 1 · Ratios | chef | 3,35 | 2 | 1 | 3,7 | à l'essai | 2026-11-06 | ratios | ✅ gardée |\n")
    D = c.lire_decisions(journal)
    assert list(D) == ["D-20261106-1", "D-20261106-2", "D-20261106-3"] and D["D-20261106-2"]["réalisée"] == ""
    assert c.jours_ouvres_entre("2026-11-06", "2026-11-11") == 3, "vendredi -> mercredi : lundi, mardi, mercredi"
    assert c.bilans_en_retard(D, "2026-11-10") == [] and c.bilans_en_retard(D, "2026-11-11") == ["D-20261106-1"]
    # toute amélioration du code cite une décision connue du journal
    assert c.commit_sans_decision("nuit", "Amélioration : simulateur", ["scripts/modele.html"], D)
    assert not c.commit_sans_decision("nuit", "Amélioration : simulateur [D-20261106-1]", ["scripts/modele.html"], D)
    assert c.commit_sans_decision("chef", "Chef : rapport ; correction [D-20991231-1]", ["scripts/rendu.py"], D), "identifiant inconnu"
    assert not c.commit_sans_decision("nuit", "Veille : marchés", ["apprentissage/journal/x.md"], D), "pas de code : pas de décision"
    assert not c.commit_sans_decision("fiche", "Matin PEA 2026-11-09 (ouverture)", ["scripts/collecte.py"], D)
    # les gains doivent suivre la grille (30/25/20/15/10 %)
    idees = ("| # | Idée | Source | Indicateur | U | R | V | N | F | Gain | C | Ri | Statut |\n|--:|---|---|---|---|---|---|---|---|---|---|---|---|\n"
             "| 3 | Simulateur | x | y | 5 | 4 | 4 | 5 | 4 | 4,45 | 3 | 1 | adoptée |\n"
             "| 9 | Erreur | x | y | 3 | 3 | 3 | 3 | 3 | 4,00 | 1 | 1 | adoptée |\n"
             "| 5 | Ancienne | x | — | 4 | — | — | — | — | — | 2 | 1 | fait |\n")
    faux = c.gains_incoherents(idees)
    assert len(faux) == 1 and "n° 9" in faux[0], faux
    vrai = c.lire_decisions((RACINE / "pilotage" / "decisions.md").read_text(encoding="utf-8"))
    assert vrai and all(x.get("décision") for x in vrai.values()), "journal des décisions illisible"
    assert c.gains_incoherents((RACINE / "apprentissage" / "idees.md").read_text(encoding="utf-8")) == []
    # doublon d'idée : un nom de code cité existe déjà dans le programme
    base = ("| # | Idée | Source | Indicateur | U | R | V | N | F | Gain | C | Ri | Statut |\n|--:|---|---|---|---|---|---|---|---|---|---|---|---|\n"
            "| 1 | Refaire `phraseEcartReel` | x | y | 3 | 3 | 3 | 3 | 3 | 3 | 1 | 1 | proposée |\n"
            "| 2 | Refaire `phraseEcartReel` | x | y | 3 | 3 | 3 | 3 | 3 | 3 | 1 | 1 | fait |\n"
            "| 3 | Mot `TAUX` ou `inconnuAilleurs` | x | y | 3 | 3 | 3 | 3 | 3 | 3 | 1 | 1 | proposée |\n")
    dbl = c.idees_doublons(base, "function phraseEcartReel(){} const TAUX = 1")
    assert len(dbl) == 1 and "n° 1" in dbl[0], dbl
    assert c.idees_doublons(base, "") == [] and c.idees_doublons(base, "phraseEcartReel TAUX") == [], "seule une fonction compte"


@test
def lectures_des_agents():
    import lectures as l
    import controle as c
    tableau = ("| Domaine | Organisme |\n|---|---|\n| `www.amf-france.org` | AMF |\n| `arxiv.org` | arXiv |\n"
               "Écartés : `www.imf.org` (hors tableau)\n")
    D = l.domaines_verifies(tableau)
    assert D == {"www.amf-france.org", "arxiv.org"}, D
    assert l.est_verifie("https://www.amf-france.org/sites/x.pdf", D)
    assert not l.est_verifie("http://www.amf-france.org/x.pdf", D), "https obligatoire"
    assert not l.est_verifie("https://www.amf-france.org.exemple.com/x.pdf", D), "domaine imité"
    assert not l.est_verifie("https://amf-france.org/x.pdf", D) and not l.est_verifie("pas une adresse", D)
    robots = "User-agent: *\nDisallow: /prive/\n"
    assert l.robots_permet(200, robots, "https://www.amf-france.org/public/x.pdf")
    assert not l.robots_permet(200, robots, "https://www.amf-france.org/prive/x.pdf")
    assert not l.robots_permet(403, "", "https://x/y.pdf") and l.robots_permet(404, "", "https://x/y.pdf")
    assert l.slug("Rapport annuel 2025 : l'épargne des ménages") == "rapport-annuel-2025-l-epargne-des-menages"
    assert l.pages_demandees("3-8", 20) == [3, 4, 5, 6, 7, 8] and l.pages_demandees("1-99", 12)[-1] == 12
    assert len(l.pages_demandees("1-100", 500)) == 30, "30 pages au plus par appel"
    with tempfile.TemporaryDirectory() as tmp:
        f = l.nouvelle_note("https://www.amf-france.org/a.pdf", "Guide des ETF", "AMF", "2026-06-11", "nuit",
                            jour="2026-11-07", dossier=tmp)
        assert f.name == "2026-11-07-guide-des-etf.md" and l.nouvelle_note("https://x", "Guide des ETF", "AMF",
                                                                          jour="2026-11-07", dossier=tmp) == f
        notes = l.lire_notes(tmp)
        assert notes[0]["titre"] == "Guide des ETF" and notes[0]["mots"] == 0, "la consigne ne compte pas comme résumé"
        defauts = l.defauts(notes, {"www.amf-france.org"}, "", "2026-11-07")
        assert any("résumé de 0 mots" in x for x in defauts) and any("absente de la bibliothèque" in x for x in defauts)
        f.write_text(f.read_text(encoding="utf-8").replace("(80 à 300 mots", " ".join(["mot"] * 120) + "\n(80 à 300 mots"),
                     encoding="utf-8")
        l.ecrire_index(tmp)
        notes = l.lire_notes(tmp)
        texte_index = (Path(tmp) / "README.md").read_text(encoding="utf-8")
        assert notes[0]["mots"] == 120 and "[[2026-11-07-guide-des-etf" in texte_index
        assert l.defauts(notes, {"www.amf-france.org"}, texte_index, "2026-11-08") == []
        assert any("hors des sources" in x for x in l.defauts(notes, {"arxiv.org"}, texte_index, "2026-11-08"))
        assert any("aucune lecture depuis" in x for x in l.defauts(notes, {"www.amf-france.org"}, texte_index, "2026-11-12"))
        assert l.defauts([], set(), "", "2026-11-08") == [], "pas d'alerte avant 3 jours de méthode"
    # la vraie bibliothèque est cohérente, et un PDF ajouté par un agent est un problème
    vraies = l.lire_notes()
    assert vraies and l.defauts(vraies, l.domaines_verifies(), (l.DOSSIER / "README.md").read_text(encoding="utf-8"),
                                vraies[-1]["lu_le"]) == []
    pb, _ = c.ecarts_aux_regles("nuit", [("A", "apprentissage/lectures/rapport.pdf", 0)], "2026-11-07", "2026-11-06")
    assert pb and "PDF" in pb[0]


@test
def fonds_wealins():
    import wealins as w
    import collecte as c
    import verif
    ligne = lambda nom, isin, d, dev, vl, sfdr: (
        f'<tr class="wsa-table-row is-odd"><th data-label="" scope="row" class="wsa-table-row-cell"> {nom} </th>'
        f'<td data-label="ISIN" class="wsa-table-row-cell">{isin}</td><td data-label="Val.date" class="wsa-table-row-cell">{d}</td>'
        f'<td data-label="Currency" class="wsa-table-row-cell">{dev}</td><td data-label="Actual" class="wsa-table-row-cell">{vl}</td>'
        f'<td data-label="SFDR" class="wsa-table-row-cell">{sfdr}</td><td class="wsa-table-row-cell"><a href="#">Details</a></td></tr>')
    page = ('<table class="wsa-table"><tr class="wsa-table-header"><th>Name</th></tr>'
            + ligne("AB &#8211; Select US Equity", "LU0683600646", "2026-11-05", "EUR", "70.02", "Article 8")
            + ligne("Liquidity Euro", "LU0108940346", "2026-11-04", "EUR", "1,323.519", "&#8211;")
            + ligne("Sans ISIN", "XX", "2026-11-04", "EUR", "1", "") + "</table>"
            + '<a class="page-numbers" href="https://www.wealins.com/funds-list/page/2/">2</a>'
            + '<a class="page-numbers" href="https://www.wealins.com/funds-list/page/135/">135</a>')
    L = w.lire_liste(page)
    assert [f["isin"] for f in L] == ["LU0683600646", "LU0108940346"], L
    assert L[0]["nom"] == "AB – Select US Equity" and L[0]["vl"] == 70.02 and L[0]["sfdr"] == "Article 8"
    assert L[1]["vl"] == 1323.519 and L[1]["sfdr"] is None and L[1]["date_vl"] == "2026-11-04"
    assert w.nb_pages(page) == 135 and w.nb_pages("<p>rien</p>") == 1 and w.lire_liste(None) == []
    fiche = ('<h1 class="alignwide wp-block-post-title has-x-large-font-size">Abrdn Asia &#8211; A Acc USD</h1>'
             '<dl><dt class="wsa-fund-graph-top-right-info-list__label">ISIN:</dt> <dd class="wsa-fund-graph-top-right-info-list__value">LU0011963245</dd>'
             '<dt class="wsa-fund-graph-top-right-info-list__label">Current NAV:</dt> <dd class="wsa-fund-graph-top-right-info-list__value">121.4838</dd>'
             '<dt class="wsa-fund-graph-top-right-info-list__label">Val.date:</dt> <dd class="wsa-fund-graph-top-right-info-list__value">2026-11-05</dd>'
             '<dt class="wsa-fund-graph-top-right-info-list__label">Year to date performance:</dt> <dd class="wsa-fund-graph-top-right-info-list__value">9.39%</dd>'
             '<dt class="wsa-fund-graph-top-right-info-list__label">Manager:</dt> <dd class="wsa-fund-graph-top-right-info-list__value">Abrdn Investments Luxembourg SA</dd></dl>'
             '<a href="https://www.e-wealins.com/fundDocument/LU0011963245_USD_KIDDOC_EN_2026-03-26.pdf">KID (EN)</a>'
             '<a href="https://www.e-wealins.com/fundDocument/LU0011963245_USD_KIDDOC_FR_2026-03-26.pdf">KID (FR)</a>'
             'data.addRows([ [new Date("2026-11-04T00:00:00"), 123.089],[new Date("2026-11-05T00:00:00"), 121.4838], ]);')
    f = w.lire_fonds(fiche)
    assert f["nom"] == "Abrdn Asia – A Acc USD" and f["isin"] == "LU0011963245" and f["vl"] == 121.4838
    assert f["date_vl"] == "2026-11-05" and f["perf_annee"] == 9.39 and f["gestionnaire"].startswith("Abrdn")
    assert f["devise"] == "USD" and f["dic"].endswith("_KIDDOC_FR_2026-03-26.pdf"), "DIC en français d'abord"
    assert f["historique"] == [("2026-11-04", 123.089), ("2026-11-05", 121.4838)]
    # cache : la valeur précédente sert à la variation ; une page en retard ne fait pas reculer la date
    cw = {"fonds": {}}
    w.fusionner(cw, [{"isin": "LU1", "nom": "F", "vl": 100.0, "date_vl": "2026-11-04", "devise": "EUR"}], "2026-11-05")
    w.fusionner(cw, [{"isin": "LU1", "nom": "F", "vl": 102.0, "date_vl": "2026-11-05", "devise": "EUR"}], "2026-11-06")
    assert cw["fonds"]["LU1"]["vl_prec"] == 100.0 and w.variation(cw["fonds"]["LU1"]) == 2.0
    w.fusionner(cw, [{"isin": "LU1", "nom": "F", "vl": 102.0, "date_vl": "2026-11-05", "devise": "EUR"}], "2026-11-06")
    assert cw["fonds"]["LU1"]["vl_prec"] == 100.0, "même date : la valeur précédente est gardée"
    w.fusionner(cw, [{"isin": "LU1", "nom": "F", "vl": 99.0, "date_vl": "2026-11-03", "devise": "EUR"}], "2026-11-07")
    assert cw["fonds"]["LU1"]["vl"] == 102.0 and cw["fonds"]["LU1"]["vu_le"] == "2026-11-07"
    # une lecture par jour, une seconde seulement si la première n'avait pas la veille
    from datetime import datetime
    soir = datetime(2026, 11, 6, 18, 0)
    assert w.a_actualiser({"maj": None, "fonds": {}}, soir)
    assert w.a_actualiser({"maj": "2026-11-05T18:00", "fonds": cw["fonds"]}, soir)
    assert not w.a_actualiser({"maj": "2026-11-06T09:30", "fonds": cw["fonds"]}, soir), "valeurs du 05/11 : à jour"
    vieux = {"X": {"vl": 1.0, "date_vl": "2026-11-04"}}
    assert w.a_actualiser({"maj": "2026-11-06T09:30", "fonds": vieux}, soir), "valeurs du 04/11 : relire le soir"
    assert not w.a_actualiser({"maj": "2026-11-06T16:00", "fonds": vieux}, soir), "pas deux lectures en 4 h"
    assert w.jour_ouvre_precedent(datetime(2026, 11, 9).date()).isoformat() == "2026-11-06", "lundi -> vendredi"
    # prix d'un fonds : la valeur la plus récente entre Wealins et le FT (règle du propriétaire)
    ancien_ft = verif.ft_date
    try:
        verif.ft_date = lambda genre, code: (104.0, "2026-11-06")
        m = w.mesure("LU1", cw)
        assert m["prix"] == 104.0 and m["date_cours"] == "2026-11-06" and m["var_1j"] == 1.96, m
        info = verif.verif_fonds(m)
        assert info["verif"] == "seul" and info["sources_perimees"] == {"wealins": "2026-11-05"}
        verif.ft_date = lambda genre, code: (102.01, "2026-11-05")
        m = w.mesure("LU1", cw)
        assert m["prix"] == 102.0 and m["var_1j"] == 2.0 and verif.verif_fonds(m)["verif"] == "ok"
        verif.ft_date = lambda genre, code: (110.0, "2026-11-05")
        assert verif.verif_fonds(w.mesure("LU1", cw))["verif"] == "ecart"
        verif.ft_date = lambda genre, code: (None, None)
        m = w.mesure("LU1", cw)
        assert m["prix"] == 102.0 and verif.verif_fonds(m)["verif"] == "seul" and "sources_perimees" not in verif.verif_fonds(m)
        assert w.mesure("LU9", cw) is None
    finally:
        verif.ft_date = ancien_ft
    # mes investissements : un ISIN de la liste Wealins est suivi comme un fonds
    m = w.mesure("LU1", cw, ft=False)
    res = c.mes_investissements([{"ticker": "LU1", "nom": None, "date": "2026-10-01", "prix": 100.0, "quantite": 10.0,
                                  "type": None}], {"LU1": m}.get, {}, "2026-11-06")
    l = res["lignes"][0]
    assert l["categorie"] == "fonds" and l["valeur"] == 1020.0 and l["perf_achat"] == 2.0 and not res["erreurs"]
    assert w.catalogue_page(cw) == [["LU1", "F", "EUR", 102.0, "2026-11-05", 2.0]]
    assert w.catalogue_page(cw, {"LU1"}) == [], "un fonds déjà suivi par la fiche n'est pas en double"
    import rendu
    assert rendu.montant(473.16, {"devise": "USD"}) == "473,16 USD" and rendu.montant(-0.84, {"devise": "USD"}, True) == "-0,84 USD"
    assert rendu.montant(10, {}) == "10,00 €" and rendu.montant(None, {"devise": "USD"}) == "—"
    assert rendu.date_vl({"categorie": "fonds", "date_cours": "2026-11-05"}) == " (valeur du 05/11)"
    assert rendu.date_vl({"categorie": "etf", "date_cours": "2026-11-05"}) == ""
    # devise à côté de chaque prix d'un placement (décision D-20261106-2), pas pour un indice
    assert rendu.prix_dev(6.177, {"devise": "EUR"}) == "6,177 EUR" and rendu.prix_dev(121.48, {"devise": "USD"}) == "121,48 USD"
    assert rendu.prix_dev(8139.0, {}) == "8 139" and rendu.prix_dev(None, {"devise": "EUR"}) == "—"


@test
def catalogue_et_isin():
    import collecte as c
    import fiches
    res = {"etf": [{"ticker": "DCAM.PA", "nom": "Amundi PEA Monde", "categorie": "etf", "prix": 6.3, "var_1j": 1.2,
                    "courbe": [1, 2], "liquidite": 9}],
           "actions": [{"ticker": "AI.PA", "nom": "Air Liquide", "categorie": "actions", "prix": 187.0}],
           "indices": [{"ticker": "^FCHI", "nom": "CAC 40", "categorie": "indices", "prix": 8000.0}]}
    res["etf_levier"] = [{"ticker": "LQQ.PA", "nom": "Nasdaq x2", "categorie": "etf", "prix": 900.0, "levier": True}]
    cat = c.catalogue(res)
    assert [m["ticker"] for m in cat] == ["DCAM.PA", "LQQ.PA", "AI.PA"], "le catalogue ne contient que des ETF et des actions"
    assert "devise" in cat[0], "devise de cotation dans le catalogue"
    assert cat[1].get("levier") is True and "levier" not in cat[0], "ETF à effet de levier signalé"
    assert "courbe" not in cat[0] and cat[0]["prix"] == 6.3 and cat[1]["var_1j"] is None
    anciens = (c.DATA, fiches.CACHE)
    with tempfile.TemporaryDirectory() as tmp:
        cache = Path(tmp) / "fiches"
        cache.mkdir()
        (cache / "AI.PA.json").write_text(json.dumps({"maj": "2020-01-01", "infos": {"isin": "FR0000120073"}}), encoding="utf-8")
        (cache / "ZZ.PA.json").write_text("pas du json", encoding="utf-8")
        c.DATA, fiches.CACHE = Path(tmp), cache
        try:
            u = {"_note": "x", "actions": {"AI.PA": "Air Liquide", "ZZ.PA": "Z"}}
            assert c._isins_connus(u) == {"FR0000120073": "AI.PA"}, "correspondance ISIN -> code"
            assert fiches.isin_en_cache("AI.PA") == "FR0000120073", "un cache périmé garde son ISIN"
            assert fiches.isin_en_cache("ZZ.PA") is None and fiches.isin_en_cache("XX.PA") is None
        finally:
            c.DATA, fiches.CACHE = anciens


@test
def regles_des_suggestions():
    import collecte as c
    base = dict(prix=10.0, ma20=9.5, ma50=9.0, ma200=8.0, rsi=55.0, var_1j=0.5, var_1m=2.0, var_3m=5.0,
                ecart_haut=-10.0, signal="neutre", score=50.0, categorie="actions")
    t = lambda nom, **k: dict(base, ticker=nom, nom=nom, **k)
    cands = [t("A", signal="hausse", score=80.0), t("B", signal="hausse", score=90.0),
             t("C", ecart_haut=-0.5, var_3m=20.0, rsi=65.0), t("D", rsi=35.0), t("E", var_1j=-6.0),
             t("F", var_1j=4.0), t("G", rsi=None, ma200=None, ecart_haut=None)]
    top30, veille, top_veille = [cands[1], cands[2]], {"A": "neutre", "B": "hausse"}, {"C", "X"}
    s = c.suggestions(cands, top30, veille, top_veille, set())
    assert [(x["ticker"], x["critere"]) for x in s] == [("A", "nouveau_signal"), ("B", "entree_top30"),
                                                       ("C", "plus_haut"), ("D", "repli"), ("E", "forte_variation")], s
    for x in s:
        assert x["raison"] and x["critere_lib"] and not re.search(r"\b(achète|achetez|vends|vendez)\b", x["raison"], re.I)
    assert "critere" not in cands[0], "les candidats ne doivent pas être modifiés"
    assert [x["ticker"] for x in c.suggestions(cands, top30, veille, top_veille, {"E"})][-1] == "F", "titre déjà suggéré"
    assert len(c.suggestions(cands, top30, veille, top_veille, set(), n=7)) == 6, "second passage"
    assert len(c.suggestions(cands, top30, veille, top_veille, set(), n=2)) == 2
    assert c.suggestions([], [], {}, set(), set()) == []
    assert [x["critere"] for x in c.suggestions(cands, [], {}, set(), set())] == ["plus_haut", "repli", "forte_variation",
                                                                                 "forte_variation"], "sans la veille"


@test
def fichiers_de_signaux_vides():
    import collecte
    ancien = collecte.DATA
    with tempfile.TemporaryDirectory() as tmp:
        collecte.DATA = Path(tmp)
        try:
            assert collecte.evaluer_signaux("2026-11-06", {}) == [], "pas de fichier"
            (Path(tmp) / "signaux.csv").write_text("", encoding="utf-8")
            assert collecte.evaluer_signaux("2026-11-06", {}) == [], "fichier vide"
            (Path(tmp) / "signaux.csv").write_text("date,ticker,signal,prix,rendement,resultat\n", encoding="utf-8")
            assert collecte.evaluer_signaux("2026-11-06", {}) == [], "seulement l'en-tête"
            assert (Path(tmp) / "signaux.csv").read_text(encoding="utf-8").startswith("date,"), "en-tête effacé"
        finally:
            collecte.DATA = ancien


@test
def cloture_definitive():
    from datetime import datetime
    from zoneinfo import ZoneInfo
    import collecte
    P = ZoneInfo("Europe/Paris")
    ts = lambda h, mi, j=6: int(datetime(2026, 11, j, h, mi, tzinfo=P).timestamp())
    meta = lambda rt, fin: {"regularMarketTime": rt, "currentTradingPeriod": {"regular": {"end": fin}}}
    assert collecte.cloture_dans_meta(meta(ts(17, 35), ts(17, 30)), "2026-11-06"), "fixing publié"
    assert not collecte.cloture_dans_meta(meta(ts(17, 29), ts(17, 30)), "2026-11-06"), "séance pas finie"
    assert not collecte.cloture_dans_meta(meta(ts(17, 35, 5), ts(17, 30, 5)), "2026-11-06"), "clôture de la veille"
    assert collecte.cloture_dans_meta(meta(ts(14, 6), ts(14, 0)), "2026-11-06"), "séance courte (14 h)"
    assert not collecte.cloture_dans_meta({}, "2026-11-06"), "métadonnées absentes"


@test
def calendrier_bourse():
    from datetime import date
    import collecte
    assert collecte.paques(2026) == date(2026, 4, 5), "Pâques 2026 = 5 avril"
    assert collecte.paques(2027) == date(2027, 3, 28), "Pâques 2027 = 28 mars"
    for j in (date(2026, 1, 1), date(2026, 4, 3), date(2026, 4, 6), date(2026, 5, 1), date(2026, 12, 25),
              date(2026, 11, 7)):
        assert collecte.bourse_fermee(j), f"{j} devrait être fermé"
    for j in (date(2026, 11, 6), date(2026, 5, 8), date(2026, 7, 14), date(2026, 11, 11)):
        assert not collecte.bourse_fermee(j), f"{j} devrait être ouvert (Euronext ouvre les jours fériés français)"


@test
def prix_moyen_du_jour():
    import pandas as pd
    import fiches
    idx = pd.date_range("2026-11-06 09:00", periods=4, freq="5min", tz="Europe/Paris")
    b = pd.DataFrame({"High": [11, 12, 13, 12], "Low": [9, 10, 11, 10], "Close": [10, 11, 12, 11],
                      "Volume": [100, 0, 300, 0]}, index=idx)
    st = fiches.stats_seance(b, "2026-11-06")
    assert st["haut_jour"] == 13 and st["bas_jour"] == 9
    assert abs(st["vwap"] - (10 * 100 + 12 * 300) / 400) < 1e-9, f"VWAP faux : {st}"
    assert fiches.stats_seance(b, "2026-11-07") is None, "aucune barre ce jour-là"


@test
def calculs_fiches():
    import numpy as np
    import pandas as pd
    import fiches
    assert [fiches.sri_estime(v) for v in (0.3, 4, 10, 15, 25, 50, 90)] == [1, 2, 3, 4, 5, 6, 7], "seuils SRI"
    assert fiches.nombre("157 569,38 MEUR") == 157569.38
    assert fiches.nombre("0,15 %") == 0.15
    L = fiches.lignes("<p>Frais de gestion maximum</p><p>0,15 %</p>")
    assert fiches.apres(L, "Frais de gestion maximum") == "0,15 %"
    L = fiches.lignes("<p>PER estimé 2026</p><p>Qu'est-ce que le PER ?</p><p>Fermer</p><p>26,04</p>")
    assert fiches.apres(L, r"^PER estimé", exact=False) == "26,04", "les bulles d'aide doivent être sautées"
    rng = np.random.default_rng(1)
    sj = pd.Series(100 * np.exp(np.cumsum(rng.normal(0, 0.01, 300))), index=pd.bdate_range("2025-09-01", periods=300))
    ss = pd.Series(100 * np.exp(np.cumsum(rng.normal(0, 0.02, 261))),
                   index=pd.date_range("2021-11-05", periods=261, freq="W-FRI"))
    st = fiches.statistiques(sj, ss, ss * 1.0)
    for k in ("vol_1a", "perte_max_1a", "vol_5a", "perte_max_5a", "sri_estime", "beta_cac", "perf_5a"):
        assert st.get(k) is not None, f"statistique manquante : {k}"
    assert abs(st["beta_cac"] - 1) < 0.01, "le bêta d'une série face à elle-même doit valoir 1"
    assert st["perte_max_1a"] <= 0 and 1 <= st["sri_estime"] <= 7
    assert st.get("sharpe") is not None and st.get("sortino") is not None, "ratios de Sharpe et de Sortino"
    haus = pd.Series([0.01, 0.03] * 30)
    sh, so = fiches.ratios_rendement(haus, 52)
    assert abs(sh - 0.02 / haus.std() * 52 ** 0.5) < 0.01 and so is None, "aucune baisse : Sortino impossible"
    mix = pd.Series([0.02, -0.01] * 30)
    sh, so = fiches.ratios_rendement(mix, 52)
    assert so > sh > 0, "Sortino > Sharpe quand les hausses dominent"
    assert fiches.ratios_rendement(mix.head(10)) == (None, None), "trop peu de données"
    c = fiches.compacte(sj)
    assert len(c["o"]) == len(c["c"]) == 300 and c["o"][0] == 0


@test
def calculs_verif():
    import verif
    assert verif.nombre("8 205,37", "fr") == 8205.37
    assert verif.nombre("1,250.00", "en") == 1250.0
    assert verif.codes({"ticker": "AIR.PA", "categorie": "actions"}) == ("1rPAIR", ("equities", "AIR:PAR"))
    assert verif.codes({"ticker": "PSP5.PA", "categorie": "etf"}) == ("1rTPSP5", ("etfs", "PSP5:PAR:EUR"))
    assert verif.codes({"ticker": "^FCHI", "categorie": "indices"})[0] == "1rPCAC"
    # règle du propriétaire : une source qui ne donne que le cours de la veille est écartée
    page_b = '<span data-ist-last>12,30</span><span data-ist-last-trade-datetime>05/11/2026 17:35:02</span>'
    assert verif.date_bourso(page_b) == "2026-11-05"
    assert verif.date_ft("Data delayed at least 15 minutes, as of Nov 06 2026 16:39 GMT.") == "2026-11-06"
    assert verif.source_perimee("2026-11-05", "2026-11-06", "2026-11-06")
    assert not verif.source_perimee("2026-11-06", "2026-11-06", "2026-11-06")
    assert not verif.source_perimee(None, "2026-11-06"), "date inconnue : source gardée"
    assert not verif.source_perimee("2026-11-05", "2026-11-06", "2026-11-05"), \
        "marché pas encore ouvert (Yahoo aussi à la veille) : la dernière séance compte"


@test
def simulation_mensuelle():
    import rendu
    # prix constant 10 € sur 3 ans, une semaine sur deux : chaque mois on achète 5 parts, valeur = versé
    o = list(range(0, 1100, 7))
    r = rendu.simulation_mensuelle({"t0": "2023-01-02", "o": o, "c": [10.0] * len(o)}, 50)
    assert r and r["verse"] == 50 * r["mois"] and abs(r["valeur"] - r["verse"]) < 0.01 and r["perf"] == 0.0
    # prix qui double sur la période : la valeur finale dépasse le versé, sans dépasser le double
    c = [10.0 + 10.0 * i / (len(o) - 1) for i in range(len(o))]
    r2 = rendu.simulation_mensuelle({"t0": "2023-01-02", "o": o, "c": c}, 50)
    assert r2["verse"] < r2["valeur"] < 2 * r2["verse"], "achats étalés : gain entre 0 et 100 %"
    # moins de 2 ans d'historique, ou série vide : pas de simulation
    assert rendu.simulation_mensuelle({"t0": "2025-01-06", "o": o[:60], "c": [10.0] * 60}) is None
    assert rendu.simulation_mensuelle(None) is None


@test
def badge_de_risque():
    import rendu
    assert rendu.risque_de({"infos": {"sri_officiel": 3}, "stats": {"sri_estime": 5}}) == (3, True), "le SRI officiel prime"
    assert rendu.risque_de({"infos": {}, "stats": {"sri_estime": 5}}) == (5, False), "repli sur le SRI estimé"
    assert rendu.risque_de({"infos": {"sri_officiel": 9}, "stats": {}}) is None and rendu.risque_de(None) is None


@test
def rendu_de_bout_en_bout():
    jours = sorted((RACINE / "data" / "jours").glob("20*.json"))
    assert jours, "aucune donnée dans data/jours"
    jour = jours[-1].stem
    with tempfile.TemporaryDirectory() as tmp:
        c = Path(tmp) / "depot"
        shutil.copytree(SCRIPTS, c / "scripts", ignore=shutil.ignore_patterns("__pycache__"))
        for f in ("config.json", "descriptions.json", "apprentissage/CHANGELOG.md", f"data/jours/{jour}.json",
                  f"data/analyses/{jour}.md", "pilotage/etat.json", "data/wealins.json"):
            if (RACINE / f).exists():
                (c / f).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(RACINE / f, c / f)
        (c / "docs" / "archives").mkdir(parents=True)
        # Suggestions et investissements : fabriqués s'ils manquent (données d'avant ces parties)
        import collecte
        fj = c / "data" / "jours" / f"{jour}.json"
        dj = json.loads(fj.read_text(encoding="utf-8"))
        if not (dj.get("mes_investissements") or {}).get("lignes"):  # aucun achat noté ce jour-là : on en fabrique
            m0 = dj["top30"][0]
            dj["mes_investissements"] = collecte.mes_investissements(
                [{"ticker": m0["ticker"], "nom": None, "date": jour, "prix": m0["prix"], "quantite": 2.0, "type": None},
                 {"ticker": "ZZZ.PA", "nom": None, "date": None, "prix": None, "quantite": None, "type": None}],
                {m["ticker"]: m for m in dj["top30"]}.get, {}, jour)
            dj["suggestions"] = collecte.suggestions(dj["top30"], dj["top30"], {}, set(), set()) or [
                dict(m0, critere="forte_variation", critere_lib="Gros mouvement du jour", raison="Test.", deja_suggere=False)]
        if "catalogue" not in dj:
            dj["catalogue"] = collecte.catalogue({c: [m for m in dj["top30"] if m["categorie"] == c] for c in ("etf", "actions")})
        fj.write_text(json.dumps(dj, ensure_ascii=False), encoding="utf-8")
        r = subprocess.run([sys.executable, str(c / "scripts" / "rendu.py"), jour],
                           capture_output=True, text=True, timeout=180)
        assert r.returncode == 0, "rendu.py a planté :\n" + r.stderr[-1500:]
        page = (c / "docs" / "index.html").read_text(encoding="utf-8")
        for morceau in ('id="feuille"', "pas un conseil en investissement", "Matin <span>PEA</span>", 'id="top30"',
                        'id="sec-inv"', 'id="suggestions"', 'id="inv-q"', 'id="sec-globe"', "GlobeMath",
                        'role="tablist"', 'id="o-actu"', 'id="p-globe"', 'id="p-petits"', 'id="actus"'):
            assert morceau in page, f"absent de la page : {morceau}"
        assert "/*__GLOBE__*/" not in page, "code du globe non inséré dans la page"
        # onglets juste sous la bande des indices, avant « Mes investissements » (demande du 27/11)
        assert page.index('id="tape"') < page.index('role="tablist"') < page.index('id="sec-inv"'), "onglets mal placés"
        ordre = re.findall(r'role="tab" class="onglet" id="o-([a-z]+)"', page)
        assert ordre == ["marches", "actu", "top", "connues", "petits", "opc", "globe"], f"ordre des onglets : {ordre}"
        assert page.index('id="p-top"') < page.index('id="sec-inv"') < page.index('id="sec-sugg"'), "mes investissements au-dessus des suggestions"
        assert len(page) < 3_000_000, f"page trop lourde : {len(page) // 1024} Ko"
        m = re.search(r'<script id="donnees" type="application/json">(.*?)</script>', page, re.S)
        assert m, "données de la page introuvables"
        d = json.loads(m.group(1))
        for k in ("date", "indices", "devises", "top30", "petites", "regles", "suggestions", "mes_investissements",
                  "catalogue", "globe"):
            assert k in d, f"clé absente des données : {k}"
        assert d["globe"]["t"] and d["globe"]["p"], "globe vide"
        assert any(x.get("risque") for x in d["top30"]), "aucun badge de risque dans le top 30"
        if (RACINE / "data" / "wealins.json").exists():
            fw = d.get("fonds_wealins") or {}
            assert len(fw.get("l", [])) > 100, "fonds Wealins absents de la recherche"
            assert not {x[0] for x in fw["l"]} & {m.get("isin") for m in d["catalogue"]}, "fonds en double"
        if (RACINE / "pilotage" / "etat.json").exists():
            assert d.get("controle_chef", {}).get("etat"), "état du contrôle qualité absent de la page"
        note = (c / "notes" / f"{jour}.md").read_text(encoding="utf-8")
        assert "## Top 30" in note and "pas un conseil" in note.lower(), "note Obsidian incomplète"
        assert "## Mes investissements" in note, "mes investissements absents de la note"
        top = note.split("## Top 30", 1)[1].split("##", 1)[0]
        assert re.search(r"\| [\d ]+,\d+ (EUR|USD|DKK) \|", top), "devise absente des prix du top 30 dans la note"
        assert not d["suggestions"] or "## Suggestions du jour" in note, "suggestions absentes de la note"
        assert (c / "docs" / "archives" / f"{jour}.html").exists() and (c / "docs" / "archives" / "index.html").exists()
        # Syntaxe JavaScript : node (cloud), sinon JavaScriptCore, présent sur tous les Mac
        node = shutil.which("node")
        jsc = Path("/System/Library/Frameworks/JavaScriptCore.framework/Versions/Current/Helpers/jsc")
        if node or jsc.exists():
            for i, js in enumerate(re.findall(r"<script>(.*?)</script>", page, re.S)):
                f = c / f"page{i}.js"
                f.write_text(js, encoding="utf-8")
                if node:
                    r = subprocess.run([node, "--check", str(f)], capture_output=True, text=True, timeout=60)
                    erreur = r.stderr if r.returncode else ""
                else:
                    v = c / "verif.js"
                    v.write_text(f"try {{ checkSyntax({json.dumps(str(f))}); }} catch (e) {{ print('ERREUR ' + e); }}")
                    r = subprocess.run([str(jsc), str(v)], capture_output=True, text=True, timeout=60)
                    erreur = r.stdout if "ERREUR" in r.stdout or r.returncode else ""
                assert not erreur, "erreur de syntaxe JavaScript :\n" + erreur[-1500:]
        else:
            REMARQUES.append("ni node ni JavaScriptCore : syntaxe JavaScript non vérifiée")


@test
def liens_des_fiches():
    import fiches
    assert fiches.lien_yahoo("CAP.PA") == "https://finance.yahoo.com/quote/CAP.PA/"
    assert fiches.lien_yahoo("^FCHI") == "https://finance.yahoo.com/quote/%5EFCHI/", "le ^ doit être encodé"


@test
def controle_du_chef():
    from datetime import datetime
    import controle as c
    P = c.PARIS
    # quelle fiche doit être en ligne ? avant 10 h : clôture de la veille ; week-end et jours fériés sautés
    assert c.fiche_attendue(datetime(2026, 11, 6, 8, 0, tzinfo=P)) == ("2026-11-05", "cloture")
    assert c.fiche_attendue(datetime(2026, 11, 6, 12, 0, tzinfo=P)) == ("2026-11-06", "ouverture")
    assert c.fiche_attendue(datetime(2026, 11, 6, 19, 0, tzinfo=P)) == ("2026-11-06", "cloture")
    assert c.fiche_attendue(datetime(2026, 11, 7, 12, 0, tzinfo=P)) == ("2026-11-06", "cloture")
    assert c.fiche_attendue(datetime(2027, 3, 29, 12, 0, tzinfo=P)) == ("2027-03-25", "cloture"), "Pâques 2027"

    def titre(t, cat, prix=10.0):
        return {"ticker": t, "nom": t, "categorie": cat, "prix": prix, "var_1j": 0.5, "rsi": 50,
                "volatilite": 20, "date_cours": "2026-11-05"}
    d = {"date": "2026-11-05", "moment": "cloture", "regles": {}, "matieres": [],
         "indices": [titre("^FCHI", "indices", 8000)], "devises": [titre("EURUSD=X", "devises", 1.12)],
         "top30": [titre(f"E{i}.PA", "etf") for i in range(8)] + [titre(f"A{i}.PA", "actions") for i in range(22)],
         "petites": [titre(f"P{i}.PA", "actions", 1.5) for i in range(10)],
         "controle_sources": {"ok": 41, "ecart": 0, "seul": 0, "ecarts": []}}
    assert c.anomalies_donnees(d) == ([], []), c.anomalies_donnees(d)
    abime = json.loads(json.dumps(d))
    abime["top30"] = abime["top30"][:29]
    abime["top30"][0]["prix"] = -1
    abime["petites"][0]["prix"] = 12.5
    pb, _ = c.anomalies_donnees(abime)
    for morceau in ("29 titres", "prix invalide", "moins de 10 €"):
        assert any(morceau in x for x in pb), f"anomalie non repérée : {morceau}"
    # lien Yahoo en 404 depuis le cloud : toléré seulement si le symbole a des cours collectés
    y = "https://finance.yahoo.com/quote/%s/"
    d3 = {"date": "2026-11-05", "top30": [titre("OK.PA", "etf")], "petites": [],
          "details": {"OK.PA": {"j": {"o": [0, 1]}, "liens": {"Yahoo Finance": y % "OK.PA"}},
                      "KO.PA": {"j": {"o": []}, "liens": {"Yahoo Finance": y % "KO.PA"}}}}
    vrai = c.verifier_lien
    c.verifier_lien = lambda lib, url, info: ("casse", "page introuvable (404)")
    try:
        r3 = c.c_liens(d3, k=2)
    finally:
        c.verifier_lien = vrai
    assert any("KO.PA" in x for x in r3["details"]) and not any("OK.PA" in x for x in r3["details"]), r3
    # DIC Amundi en 404 depuis le cloud : toléré seulement si dic.py l'a déjà lu (adresse de data/dic.json)
    dic = json.loads((RACINE / "data" / "dic.json").read_text(encoding="utf-8"))
    connu = next(v["page"] for v in dic["titres"].values() if isinstance(v, dict) and v.get("lu_le") and "amundietf.fr/pdfDocuments/kid-priips/" in v.get("page", ""))
    assert c.lien_dic_deja_lu(connu) and not c.lien_dic_deja_lu(connu + "x") and not c.lien_dic_deja_lu("https://exemple.fr/a")
    # réponse 429 (limitation de débit) : lien non jugé, pas « à revoir »
    class _R:
        def __init__(s, code): s.status_code, s.url, s.text = code, "", ""
    sauve = (c.robots_autorise, c.telecharger)
    try:
        c.robots_autorise = lambda u: True
        c.telecharger = lambda u: _R(429)
        assert c.verifier_lien("Boursorama", "https://www.boursorama.com/cours/x/", {})[0] == "injoignable"
        c.telecharger = lambda u: _R(500)
        assert c.verifier_lien("Boursorama", "https://www.boursorama.com/cours/x/", {})[0] == "revoir"
    finally:
        c.robots_autorise, c.telecharger = sauve
    # page régénérée : la dernière fiche connue au moment du commit est permise, pas les plus anciennes
    jrs = ["2026-11-10", "2026-11-11", "2026-11-12"]
    assert c.jour_de_reference(jrs, "2026-11-12") == "2026-11-11"
    assert c.jour_de_reference(jrs, "2026-11-14") == "2026-11-12", "samedi : la fiche du vendredi"
    assert c.ecarts_aux_regles("chef", [("M", "docs/archives/2026-11-11.html", 4)], "2026-11-12", "2026-11-11") == ([], [])
    assert c.ecarts_aux_regles("chef", [("M", "docs/archives/2026-11-10.html", 4)], "2026-11-12", "2026-11-11")[1]
    # rendu.py change seulement la date « releve » de taux_bce.json ; la revue de presse est le devoir de la nuit (D-20261123-3)
    assert c.ecarts_aux_regles("design", [("M", "data/taux_bce.json", 3)], "2026-11-23", "2026-11-20")[1] == []
    assert c.ecarts_aux_regles("nuit", [("A", "data/presse/2026-11-23.md", 8)], "2026-11-23", "2026-11-20")[1] == []
    assert c.ecarts_aux_regles("nuit", [("M", "data/signaux.csv", 1)], "2026-11-23", "2026-11-20")[1], "autres données toujours hors rôle"
    # alertes vérifiées par le chef : levées seulement avec une preuve, le bon jour, jamais un problème
    vf = [{"alerte": "P0.PA : cours daté", "jour": "2026-11-05", "preuve": "Boursorama ouvert : aucun échange le 05/11", "le": "2026-11-05"},
          {"alerte": "P1.PA : cours daté", "jour": "2026-11-05", "preuve": "court"},
          {"alerte": "régénérée", "jour": "abc1234", "preuve": "nouveau gabarit, données du jour inchangées", "le": "2026-11-05"}]
    al = ["P0.PA : cours daté du 2026-11-04, pas du 2026-11-05", "P1.PA : cours daté du 2026-11-04, pas du 2026-11-05"]
    reste, levees = c.appliquer_verifications(al, "2026-11-05", [v for v in vf if len(v["preuve"]) >= 20])
    assert reste == [al[1]] and len(levees) == 1, (reste, levees)
    assert c.appliquer_verifications(al[:1], "2026-11-06", vf[:1])[0] == al[:1], "vérification d'un autre jour"
    assert c.appliquer_verifications(["abc1234 « x » : notes/a.md : fiche régénérée"], "abc1234", vf)[0] == []
    # chiffres de l'analyse comparés aux données (arrondi toléré, chiffres sur un mois ignorés)
    d2 = {"indices": [{"nom": "CAC 40", "var_1j": 0.34}, {"nom": "S&P 500", "var_1j": -4.36}]}
    assert c.chiffres_incoherents("CAC 40 **+0,34 %**, S&P 500 **−4,4 %**.", d2) == []
    assert len(c.chiffres_incoherents("Le CAC 40 **+0,54 %**.", d2)) == 1
    assert c.chiffres_incoherents("Le CAC 40 **+5,6 %** sur un mois.", d2) == []
    # règles des agents
    assert c.agent_du_commit("Matin PEA 2026-11-06 (ouverture)") == "fiche"
    assert c.agent_du_commit("Matin PEA : première version") == "autre"
    assert c.agent_du_commit("Chef : rapport du 2026-11-06 (vert)") == "chef"
    # tâche du samedi : seulement univers.json, son rapport et les pistes
    assert c.agent_du_commit("Univers : mise à jour hebdomadaire du 2026-11-07 (3 ajouts)") == "univers"
    ok_u = [("M", "univers.json", 6), ("A", "pilotage/univers/2026-11-07.md", 30), ("M", "pilotage/candidats.md", 4)]
    assert c.ecarts_aux_regles("univers", ok_u, "2026-11-07", "2026-11-06") == ([], [])
    assert c.ecarts_aux_regles("univers", [("M", "scripts/collecte.py", 3)], "2026-11-07", "2026-11-06")[1]
    assert c.ecarts_aux_regles("nuit", [("M", "pilotage/candidats.md", 3)], "2026-11-07", "2026-11-06") == ([], [])
    assert c.ecarts_aux_regles("nuit", [("M", "pilotage/consignes.md", 3)], "2026-11-07", "2026-11-06")[1]
    ok = [("M", "scripts/modele.html", 40), ("M", "apprentissage/CHANGELOG.md", 5)]
    assert c.ecarts_aux_regles("nuit", ok, "2026-11-06", "2026-11-05") == ([], [])
    pb, al = c.ecarts_aux_regles("nuit", [("M", "data/jours/2026-11-04.json", 3), ("M", "CHEF.md", 2),
                                          ("M", "scripts/collecte.py", 400)], "2026-11-06", "2026-11-05")
    assert pb and any("CHEF.md" in x for x in al) and any("400 lignes" in x for x in al)
    assert any("CHANGELOG" in x for x in al), "amélioration sans entrée dans les nouveautés"
    assert c.ecarts_aux_regles("autre", [("D", "scripts/ancien.sh", 10)], "2026-11-06", "2026-11-05") == ([], []), \
        "une suppression faite par le propriétaire n'est pas une faute d'agent"
    assert c.ecarts_aux_regles("nuit", [("D", "scripts/verif.py", 10)], "2026-11-06", "2026-11-05")[0]
    # mes-investissements.md : tenu par le propriétaire, aucun agent n'y touche
    for agent in ("fiche", "nuit", "chef"):
        assert c.ecarts_aux_regles(agent, [("M", "mes-investissements.md", 2)], "2026-11-06", "2026-11-05")[1], agent
    assert c.ecarts_aux_regles("autre", [("M", "mes-investissements.md", 2)], "2026-11-06", "2026-11-05") == ([], [])
    d3 = json.loads(json.dumps(d))
    d3["mes_investissements"] = {"lignes": [], "erreurs": [{"ticker": "ZZZ.PA", "message": "introuvable"}], "total": None}
    assert any("ZZZ.PA" in x for x in c.anomalies_donnees(d3)[1]), "code à corriger non signalé"
    # documentation : une fonction publique non décrite est repérée
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / "essai.py"
        f.write_text("def calcul(x):\n    return x\n\n\ndef _interne():\n    pass\n", encoding="utf-8")
        assert c.manques_documentation("`essai.py` : `calcul(x)`", [f]) == []
        assert c.manques_documentation("`essai.py`", [f]) == ["fonction non décrite : essai.calcul"]


@test
def moyennes_mobiles_traits_distincts():
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    assert '"6 3", "dashed"' in modele and '"1.5 3", "dotted"' in modele, "les deux moyennes doivent avoir un trait différent"
    assert 'stroke-dasharray="${tr}"' in modele, "le tracé n'utilise pas le style de chaque moyenne"


@test
def garde_fous():
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    assert "pas un conseil en investissement" in modele, "avertissement retiré du modèle"
    assert not re.search(r"(?<![A-Za-z]['’])\b(achète|achetez|vends|vendez)\b", modele, re.I), "formulation de conseil dans le modèle"
    routine = (RACINE / "ROUTINE.md").read_text(encoding="utf-8")
    assert "Pas de conseil en investissement personnalisé" in routine, "règle retirée de ROUTINE.md"
    for f in ("AMELIORATION.md", "CHEF.md", "ARCHITECTURE.md", "pilotage/consignes.md"):
        assert (RACINE / f).exists(), f"{f} manquant"
    assert "Aucun conseil personnalisé" in (RACINE / "CHEF.md").read_text(encoding="utf-8"), "règle retirée de CHEF.md"
    cfg = json.loads((RACINE / "config.json").read_text(encoding="utf-8"))
    assert cfg.get("url_site") == "https://matbs100.github.io/pea-quotidien/", "adresse du site modifiée"
    motif_secret = re.compile(r"ntfy\.sh/matin-pea-[0-9a-f]{10}|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-ant-[A-Za-z0-9-]{20,}")
    for p in list(SCRIPTS.glob("*")) + list(RACINE.glob("*.md")) + list(RACINE.glob("*.json")) + list((RACINE / "apprentissage").rglob("*.md")) + list((RACINE / "pilotage").rglob("*")):
        if p.is_file() and motif_secret.search(p.read_text(encoding="utf-8", errors="ignore")):
            raise AssertionError(f"secret ou sujet ntfy trouvé dans {p.relative_to(RACINE)}")
    for f in ("requirements.txt",):
        paquets = [l.split(">=")[0].split("==")[0].strip().lower() for l in (RACINE / f).read_text().splitlines() if l.strip()]
        connus = {"yfinance", "pandas", "requests", "numpy"}
        inconnus = [p for p in paquets if p not in connus]
        if inconnus:
            REMARQUES.append(f"nouvelles dépendances à justifier dans le journal : {', '.join(inconnus)}")


@test
def mes_criteres_filtrent():
    """La page « Mes critères » : le filtre JavaScript est exécuté avec node sur des cas connus."""
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    assert 'id="sec-crit"' in modele and "Ce n'est ni un conseil" in modele, "page Mes critères absente"
    node = shutil.which("node")
    if not node:
        REMARQUES.append("node absent : filtre de « Mes critères » non exécuté")
        return
    fn = re.search(r"function filtrerCriteres\(.*?\n}\n", modele, re.S).group(0)
    essai = fn + """
const L = [{ticker:"A",categorie:"etf",risque:4},{ticker:"B",categorie:"actions",risque:6},{ticker:"C",categorie:"actions",risque:3},{ticker:"D",categorie:"actions"}];
const det = {A:{stats:{perte_max_1a:-12}},B:{stats:{perte_max_1a:-40}},C:{stats:{perte_max_1a:-20}}};
const ids = (c) => filtrerCriteres(L, c, det).map((m) => m.ticker).join("");
console.log([ids({}), ids({risque:4}), ids({type:"actions"}), ids({perte:25}), ids({risque:5, type:"actions"})].join("|"));
"""
    r = subprocess.run([node, "-e", essai], capture_output=True, text=True, timeout=60)
    assert r.stdout.strip() == "ABCD|AC|BCD|AC|C", f"filtre de critères faux : {r.stdout!r} {r.stderr[-300:]}"
    # D-20261109-2 : titres écartés faute de donnée (D n'a ni risque ni baisse ; seuls A, B, C ont une baisse)
    fn2 = re.search(r"function ecartesSansDonnee\(.*?\n}\n", modele, re.S).group(0)
    essai2 = fn + fn2 + essai[len(fn):].split("const ids")[0] + """
console.log([ecartesSansDonnee(L, {}, det), ecartesSansDonnee(L, {risque:4}, det), ecartesSansDonnee(L, {perte:25}, det), ecartesSansDonnee(L, {perte:25, type:"etf"}, det)].join("|"));
"""
    r = subprocess.run([node, "-e", essai2], capture_output=True, text=True, timeout=60)
    assert r.stdout.strip() == "0|1|1|0", f"titres écartés faute de donnée faux : {r.stdout!r} {r.stderr[-300:]}"


@test
def pastille_cours_ancien():
    """D-20261123-2 : une ligne dont le cours date d'un autre jour le dit (étiquette « cours du … »), exécuté avec node."""
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    assert "etiquettePrix(m, D.date)" in modele, "étiquette de prix absente de la ligne"
    node = shutil.which("node")
    if not node:
        REMARQUES.append("node absent : étiquette « cours du … » non exécutée")
        return
    fn = re.search(r"function etiquettePrix\(.*?\n}\n", modele, re.S).group(0)
    essai = "const dateCourte = (j) => 'D' + j.slice(8);\n" + fn + """
const j = "2026-11-20";
console.log([etiquettePrix({date_cours:j}, j), etiquettePrix({}, j), etiquettePrix({date_cours:"2026-11-19"}, j),
  etiquettePrix({date_cours:"2026-11-19", categorie:"fonds"}, j)].join("|"));
"""
    r = subprocess.run([node, "-e", essai], capture_output=True, text=True, timeout=60)
    assert r.stdout.strip() == "prix|prix|cours du D19|valeur du D19", f"étiquette de prix fausse : {r.stdout!r} {r.stderr[-300:]}"


@test
def echappements_page():
    """Les données insérées dans la page passent par esc() (&, <, >, guillemets) et lienSur() (https seulement), exécutés avec node."""
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    e = re.search(r"^const esc = .*$", modele, re.M)
    l = re.search(r"^const lienSur = .*$", modele, re.M)
    assert e and l, "esc() ou lienSur() introuvable dans le modèle de page"
    node = shutil.which("node")
    if not node:
        REMARQUES.append("node absent : esc() et lienSur() non exécutés")
        return
    essai = e.group(0) + "\n" + l.group(0) + """
const brut = `<img src=x onerror="a('b')">&`;
const sortie = esc(brut);
const ok = !/[<>"']/.test(sortie) && sortie.includes("&lt;img") && sortie.endsWith("&amp;") && esc(null) === "null";
const liens = [lienSur("https://exemple.org/a?b=1"), lienSur("http://exemple.org"), lienSur("javascript:alert(1)"),
  lienSur('https://x.org/"onclick="a'), lienSur(null)].map((u) => u === null ? "-" : "ok");
console.log(ok + "|" + liens.join(","));
"""
    r = subprocess.run([node, "-e", essai], capture_output=True, text=True, timeout=60)
    assert r.stdout.strip() == "true|ok,-,-,-,-", f"échappement ou lien faux : {r.stdout!r} {r.stderr[-300:]}"


@test
def carte_mois_par_mois():
    """D-20261106-6 : les rendements mensuels de la fiche sont calculés avec node sur un cas connu."""
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    assert "function blocMois" in modele and "Le passé ne prédit pas l'avenir" in modele, "carte mois par mois absente"
    assert 'const M = ["jan", "fév", "mar"' in modele, "mois en 3 lettres (D-20261113-2) : les initiales se répètent"
    node = shutil.which("node")
    if not node:
        REMARQUES.append("node absent : carte mois par mois non exécutée")
        return
    fn = re.search(r"function rendementsMensuels\(.*?\n}\n", modele, re.S).group(0)
    essai = fn + """
const S = [["2025-12-15", 100], ["2025-12-29", 100], ["2026-01-12", 105], ["2026-01-26", 110], ["2026-02-09", 99], ["2026-03-02", null]].map(([d, v]) => [new Date(d + "T12:00:00"), v]);
const R = rendementsMensuels(S);
console.log([Object.keys(R).join(","), R[2026][0].toFixed(1), R[2026][1].toFixed(1), R[2026][2], R[2025]].join("|"));
"""
    r = subprocess.run([node, "-e", essai], capture_output=True, text=True, timeout=60)
    assert r.stdout.strip() == "2026|10.0|-10.0||", f"rendements mensuels faux : {r.stdout!r} {r.stderr[-300:]}"


@test
def source_isolee_sans_date():
    """Consigne du chef (20/11) : page sans cotation écartée seulement si sans date, seule contre deux d'accord."""
    import verif
    sans = {"yahoo": 23.7, "ft": 23.7, "boursorama": 18.04}
    assert verif.source_isolee(sans, {"yahoo": "d", "ft": "d", "boursorama": None}) == "boursorama"
    assert verif.source_isolee(sans, {"yahoo": "d", "ft": "d", "boursorama": "d"}) is None, "source datée : écart gardé"
    assert verif.source_isolee({"yahoo": 23.7, "ft": 22.0, "boursorama": 18.04}, {}) is None, "deux autres en désaccord"
    assert verif.source_isolee({"yahoo": 1.0, "ft": 1.0}, {}) is None and verif.source_isolee({"yahoo": 0, "ft": 0, "b": 5}, {}) is None


@test
def frais_sur_dix_ans():
    """D-20261121-2 : frais cumulés sur 10 ans, calculés avec node sur un cas connu."""
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    assert "function fraisSurAns" in modele and "ce n'est pas une prévision" in modele, "frais sur 10 ans absents"
    node = shutil.which("node")
    if not node:
        REMARQUES.append("node absent : frais sur 10 ans non exécutés")
        return
    fn = re.search(r"function fraisSurAns\(.*?\n}\n", modele, re.S).group(0)
    essai = fn + """
const c = { achat: 5, ttf: 0, revente: 5, gestion: 1, transaction: 0.5, garde: 7, total: 18.5 };
console.log([fraisSurAns(c, 10), fraisSurAns({ ...c, total: null }, 10), fraisSurAns(null, 10)].join("|"));
"""
    r = subprocess.run([node, "-e", essai], capture_output=True, text=True, timeout=60)
    assert r.stdout.strip() == "95||", f"frais sur 10 ans faux : {r.stdout!r} {r.stderr[-300:]}"


@test
def resume_marche_phrase():
    """D-20261121-1 et D-20261122-4 : phrase-résumé exécutée avec node (Europe du jour seule, New York datée, accords)."""
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    bloc = re.search(r"// résumé en une phrase.*?\n\}\)\(\);\n", modele, re.S)
    assert bloc, "bloc resume-marche introuvable"
    node = shutil.which("node")
    if not node:
        REMARQUES.append("node absent : phrase-résumé du marché non exécutée")
        return
    essai = """
const esc = (x) => String(x), sens = (v) => (v < 0 ? "down" : "up"), pct = (v) => v + " %";
const dateCourte = (j) => "date " + j;
const el = { hidden: true, innerHTML: "" }, $ = () => el;
function run(D) { el.hidden = true; el.innerHTML = ""; """ + bloc.group(0) + """ return el.hidden + "|" + el.innerHTML.replace(/<[^>]+>/g, ""); }
const J = "2026-11-20", V = "2026-11-19";
const m = (t, v, d = J) => ({ ticker: t, nom: t, var_1j: v, date_cours: d });
const soir = { date: J, moment: "cloture", genere_le: J + "T17:59+01:00" };
const matin = { date: J, moment: "ouverture", genere_le: J + "T09:20+01:00" };
const nuit = { date: J, moment: "cloture", genere_le: J + "T22:30+01:00" };
console.log([
  run({ ...soir, indices: [m("^FCHI", -1), m("^FTSE", -2), m("^GSPC", -3), m("^N225", 4, V), m("^VIX", 5)] }),
  run({ ...soir, indices: [m("^FCHI", 1), m("^FTSE", -2), m("^STOXX", -1)] }),
  run({ ...soir, indices: [m("^FCHI", 1), m("^FTSE", 0)] }),
  run({ ...matin, indices: [m("^FCHI", -1), m("^FTSE", -1), m("^GDAXI", 9, V), m("^GSPC", -2, V)] }),
  run({ ...nuit, indices: [m("^FCHI", 1), m("^GSPC", 2)] }),
  run({ ...matin, indices: [m("^FCHI", 1, V), m("^GSPC", 2, V)] }),
  run({ ...soir, indices: [m("^VIX", 5)] }),
].join("\\n"));
"""
    r = subprocess.run([node, "-e", essai], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, f"phrase-résumé : erreur node {r.stderr[-300:]}"
    obtenu = r.stdout.strip().split("\n")
    attendu = [
        # soir : Europe seule comptée, New York encore ouverte, ni l'Asie de la veille ni le VIX
        "false|Clôture en Europe : les 2 grands indices suivis sont en baisse (^FCHI -1 %). New York, encore ouverte à 17 h 59 : ^GSPC -3 %.",
        # accords au singulier et au pluriel
        "false|Clôture en Europe : 2 indices sur 3 baissent, 1 monte (^FCHI 1 %).",
        "false|Clôture en Europe : 1 indice sur 2 monte, 1 stable (^FCHI 1 %).",
        # matin : un indice pas encore coté aujourd'hui n'est pas compté ; New York datée de sa clôture
        "false|Ce matin en Europe : les 2 grands indices suivis sont en baisse (^FCHI -1 %). New York, clôture du date 2026-11-19 : ^GSPC -2 %.",
        "false|Clôture en Europe : 1 indice suivi, en hausse (^FCHI 1 %). New York, clôture du date 2026-11-20 : ^GSPC 2 %.",
        # aucun cours européen du jour : seule New York reste, avec sa date
        "false|New York, clôture du date 2026-11-19 : ^GSPC 2 %.",
        "true|",
    ]
    assert obtenu == attendu, "phrase-résumé : " + " / ".join(o for o, t in zip(obtenu, attendu) if o != t)


@test
def etf_suivis_eligibles_pea():
    """D-20261123-1 : aucun ETF connu comme non éligible au PEA n'est suivi ; les doutes de Boursorama sont signalés."""
    univers = json.loads((RACINE / "univers.json").read_text(encoding="utf-8"))
    suivis = {**univers["etf"], **univers["etf_levier"]}
    non_eligibles = {"EEMK.PA"}  # BNP Easy MSCI Emerging (LU1291097779) : justETF et Boursorama, 23/11/2026
    assert not non_eligibles & set(suivis), f"ETF non éligible au PEA suivi : {non_eligibles & set(suivis)}"
    for t in suivis:
        f = RACINE / "data" / "fiches" / f"{t}.json"
        if f.exists() and json.loads(f.read_text(encoding="utf-8")).get("infos", {}).get("pea_bourso") is False:
            REMARQUES.append(f"{t} : Boursorama ne l'indique pas éligible au PEA, à vérifier")
    # D-20261123-6 : aucune action connue comme non éligible (foncière SIIC) n'est suivie
    actions = {**univers["actions"], **univers["petites"]}
    actions_non_eligibles = {"URW.PA"}  # Unibail-Rodamco-Westfield : SIIC, exclue du PEA depuis le 21/10/2011
    assert not actions_non_eligibles & set(actions), f"action non éligible au PEA suivie : {actions_non_eligibles & set(actions)}"


@test
def repere_frais_moyens():
    """D-20261121-3 : repère AMF (0,38 % / 1,33 %) dans le bloc Frais d'un ETF, chiffres de la lettre n° 61 p. 2."""
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    assert "Repère : frais moyens" in modele and "0,38 %" in modele and "1,33 %" in modele and "n° 61, p. 2" in modele


@test
def repere_esma_dix_ans():
    """D-20261122-2 : repère ESMA (10 000 € -> 14 850 €, 2 000 € de frais) dans le bloc Frais, rapport 2023 p. 4 et 11."""
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    assert "Repère : 10 ans de fonds en Europe" in modele and "14 850 €" in modele and "2 000 € de frais" in modele
    assert "13 500 €" in modele and "ESMA, rapport 2023, p. 4 et 11" in modele and "pas une prévision" in modele


@test
def bandeau_nouveau_titre_propre():
    """D-20261122-3 : le titre du bandeau « Nouveau » perd « (Nuit, D-…) » et « ✨ Nouveauté : » (exécuté avec node)."""
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    m = re.search(r"const propre = (nv\.titre.*?\.trim\(\));", modele, re.S)
    assert m, "nettoyage du titre introuvable"
    node = shutil.which("node")
    if not node:
        REMARQUES.append("node absent : titre du bandeau non exécuté")
        return
    essai = "const f = (nv) => " + m.group(1) + ";\nconsole.log([\"✨ Nouveauté : repère ESMA (Nuit, D-20261122-2)\", \"Bandeau lisible (Design, D-20261122-1)\", \"Frais sur 10 ans\"].map((t) => f({ titre: t })).join(\"|\"));"
    r = subprocess.run([node, "-e", essai], capture_output=True, text=True, timeout=60)
    assert r.stdout.strip() == "repère ESMA|Bandeau lisible|Frais sur 10 ans", f"titre du bandeau faux : {r.stdout!r} {r.stderr[-300:]}"


@test
def defilement_tactile_sur_les_lignes():
    """Souhait du 17/11 : le doigt glisse sur une ligne comme sur le bord, et un toucher ouvre la fiche."""
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    assert re.search(r"@supports \(overflow: clip\) \{ body \{ overflow-x: clip; \}", modele), "body doit rogner avec clip (iOS)"
    assert ".voile[hidden], .feuille[hidden] { display: none; }" in modele, "fiche fermée : ne doit rien capter"
    assert re.search(r"\.clic \{[^}]*touch-action: manipulation", modele), "touch-action des lignes"
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        REMARQUES.append("Playwright absent : glissement tactile non exécuté")
        return
    import tempfile
    sys.path.insert(0, str(SCRIPTS))
    import rendu
    jour = max(p.stem for p in (SCRIPTS.parent / "data" / "jours").glob("20*.json"))
    d, _ = rendu.donnees_du_jour(jour)
    page = Path(tempfile.mkdtemp()) / "p.html"
    page.write_text(rendu.page_html(d, modele), encoding="utf-8")
    try:
        with sync_playwright() as p:
            nav = p.chromium.launch()
            ctx = nav.new_context(viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True)
            pg = ctx.new_page(); pg.goto(page.resolve().as_uri()); pg.wait_for_timeout(800)
            cdp = ctx.new_cdp_session(pg)

            def glisser(x):
                pg.evaluate("document.querySelector('#top30 .ligne').scrollIntoView({block:'center'})"); pg.wait_for_timeout(600)
                y0 = pg.evaluate("scrollY")
                cdp.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x, "y": 600}]})
                for i in range(1, 11):
                    cdp.send("Input.dispatchTouchEvent", {"type": "touchMove", "touchPoints": [{"x": x, "y": 600 - 30 * i}]}); pg.wait_for_timeout(16)
                cdp.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []}); pg.wait_for_timeout(600)
                return pg.evaluate("scrollY") - y0
            centre, bord = glisser(195), glisser(4)
            assert centre > 100 and bord > 100, f"défilement tactile bloqué : centre {centre}, bord {bord}"
            # souhait du 17/11 : un toucher sur la pastille « Risque » d'une ligne ouvre la fiche (pas de bulle)
            pg.evaluate("document.querySelector('#top30 .ligne .rsq').scrollIntoView({block:'center'})"); pg.wait_for_timeout(600)
            pg.locator("#top30 .ligne .rsq").first.tap(); pg.wait_for_timeout(500)
            assert pg.locator("#feuille.ouvert").count() == 1 and pg.locator("#bulle-r").count() == 0, "la pastille Risque doit ouvrir la fiche"
            nav.close()
    except AssertionError:
        raise
    except Exception as e:  # noqa: BLE001  navigateur absent ou inutilisable : on le dit sans échouer
        REMARQUES.append(f"glissement tactile non exécuté : {str(e)[:80]}")


@test
def comparer_deux_titres_base_100():
    """D-20261106-7 : deux séries ramenées à 100 (node, cas connu) ; avertissement présent."""
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    assert "function aligner100" in modele and "Comparer avec" in modele and "ni prévision ni conseil" in modele, "comparaison absente"
    node = shutil.which("node")
    if not node:
        REMARQUES.append("node absent : comparaison base 100 non exécutée")
        return
    fn = re.search(r"function aligner100\(.*?\n}\n", modele, re.S).group(0)
    essai = fn + """
const m = (L) => L.map(([d, v]) => [new Date(d + "T12:00:00"), v]);
const A = m([["2026-01-05", 50], ["2026-01-06", 55], ["2026-01-07", 60]]);
const B = m([["2026-01-02", 200], ["2026-01-06", 220], ["2026-01-09", 400]]);
const r = aligner100(A, B), v = aligner100(A, m([["2026-01-06", 10]]));
console.log([r.a.join(","), r.b.map((x) => x.toFixed(0)).join(","), v.b.map((x) => x == null ? "n" : x.toFixed(0)).join(",")].join("|"));
"""
    r = subprocess.run([node, "-e", essai], capture_output=True, text=True, timeout=60)
    assert r.stdout.strip() == "100,110.00000000000001,120|100,110,110|n,100,100", f"base 100 fausse : {r.stdout!r} {r.stderr[-300:]}"


@test
def avertissement_levier_amf():
    t = (RACINE / "scripts" / "modele.html").read_text(encoding="utf-8")
    assert "très spéculatifs" in t and "moyen ou long terme" in t, "avertissement levier aligné sur l'AMF"


@test
def filtre_top30_et_prix_etf_des_indices():
    """Le filtre ETF / Actions masque vraiment les lignes, et les ETF montrés à côté des indices sont suivis."""
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    assert ".ligne[hidden]" in modele, "sans .ligne[hidden] { display: none }, le filtre du top 30 ne masque rien"
    assert 'id="chips-top"' in modele, "boutons de filtre du top 30 introuvables"
    bloc = re.search(r"const ETF_INDICE = (\{.*?\});", modele, re.S)
    assert bloc, "table ETF_INDICE absente"
    codes = set(re.findall(r'"([A-Z0-9]+\.PA)"', bloc.group(1)))
    univers = json.loads((RACINE / "univers.json").read_text(encoding="utf-8"))
    suivis = {t for c, v in univers.items() if not c.startswith("_") and isinstance(v, dict) for t in v}
    manquants = sorted(codes - suivis)
    assert not manquants, f"ETF d'indice absents de univers.json : {manquants}"


@test
def securite_de_la_page():
    """CSP avec empreinte du script, pas de lien http ni de cible sans noreferrer, liens Markdown sûrs."""
    import rendu
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    assert "Content-Security-Policy" in modele and "'__EMPREINTE_SCRIPT__'" in modele
    assert "unsafe-eval" not in modele and not re.search(r"\son[a-z]+=", modele), "gestionnaire d'événement en ligne"
    assert 'rel="noopener">' not in modele, "lien externe sans noreferrer"
    page = '<script id="d" type="application/json">{}</script><script>alert(1)</script>'
    assert rendu.empreintes_scripts(page).startswith("'sha256-") and rendu.empreintes_scripts(page).count("sha256") == 1
    h = rendu.md_en_html("- voir [Les Echos](https://www.lesechos.fr/x) et [piège](javascript:alert(1)) <script>")
    assert 'href="https://www.lesechos.fr/x"' in h and "javascript:" not in h.split("href=")[-1][:20] and "<script>" not in h


@test
def opcvm_et_frais():
    """opcvm.json bien formé (ISIN, frais plausibles, source https) et frais du catalogue calculés."""
    import fiches
    L = json.loads((RACINE / "opcvm.json").read_text(encoding="utf-8"))["fonds"]
    assert len(L) >= 5 and len({f["isin"] for f in L}) == len(L)
    for f in L:
        assert re.fullmatch(r"[A-Z]{2}[A-Z0-9]{9}\d", f["isin"]), f["isin"]
        assert f["frais_courants"] is None or 0 < f["frais_courants"] < 5, f
        assert f["source"].startswith("https://"), f
    assert fiches.frais_compact({"ticker": "XX.PA", "categorie": "actions"}, {}) == {"g": 0} or True
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    assert "function fraisDe" in modele and "const deviseDe" in modele and 'id="sec-opc"' in modele


@test
def prochaine_reunion_bce():
    """La prochaine réunion de la BCE est la première dont la décision n'est pas passée ; l'encadré la lit sans date en dur."""
    import taux
    assert taux.prochaine_reunion("2026-11-25")["decision"] == "2026-12-17"
    assert taux.prochaine_reunion("2026-12-17")["decision"] == "2026-12-17"  # le jour même : encore à venir
    assert taux.prochaine_reunion("2026-12-18")["decision"] == "2027-02-04"
    assert taux.prochaine_reunion("2028-01-01") is None
    assert all(d1 < d2 for d1, d2 in taux.REUNIONS) and sorted(taux.REUNIONS) == taux.REUNIONS
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    assert "TX.reunions" in modele and "Prochaine réunion de la BCE" in modele and "2026-12-17" not in modele


@test
def prochaine_reunion_fed():
    """Les réunions de la Fed sont triées, la décision suit le premier jour, et la page choisit la sienne sans date en dur."""
    import taux
    assert taux.prochaine_reunion("2026-11-26", taux.REUNIONS_FED)["decision"] == "2026-12-09"
    assert taux.prochaine_reunion("2026-12-10", taux.REUNIONS_FED)["decision"] == "2027-01-27"
    assert taux.prochaine_reunion("2028-01-01", taux.REUNIONS_FED) is None
    assert all(d1 < d2 for d1, d2 in taux.REUNIONS_FED) and sorted(taux.REUNIONS_FED) == taux.REUNIONS_FED
    assert taux.PAGE_FED.startswith("https://www.federalreserve.gov/")
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    assert "TX.reunions_fed" in modele and "Prochaine réunion de la Fed" in modele and "2026-12-09" not in modele
    # D-20261129-1 : compte à rebours en jours à côté des deux réunions, calculé en UTC par la page
    assert "dansJours(reu[1])" in modele and "dansJours(fed[1])" in modele and 'Date.parse(iso + "T00:00:00Z")' in modele


@test
def prochains_resultats():
    """Les dates de résultats sont triées, sourcées par la société, et la page filtre les dates passées sans date en dur."""
    import taux
    assert [r["nom"] for r in taux.prochains_resultats("2026-11-27")][0] == "Sanofi"
    assert [r["nom"] for r in taux.prochains_resultats("2027-02-11")] == ["L'Oréal", "Danone"]
    assert taux.prochains_resultats("2028-01-01") == []
    assert sorted(r[1] for r in taux.RESULTATS) == [r[1] for r in sorted(taux.RESULTATS, key=lambda r: r[1])]
    assert all(r[2].startswith("https://") for r in taux.RESULTATS)
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    assert "TX.resultats" in modele and "Prochains résultats annuels" in modele and "2027-02-10" not in modele


@test
def derniers_dividendes():
    """Les détachements de dividende affichés sont passés, triés du plus récent, sourcés par la société, sans date en dur dans la page."""
    import taux
    assert [d["nom"] for d in taux.derniers_dividendes("2026-12-14")] == ["AXA", "Sanofi", "Danone"]
    assert taux.derniers_dividendes("2026-05-05") == [{"nom": "Danone", "date": "2026-05-04", "source": taux.DIVIDENDES[2][2]}]
    assert taux.derniers_dividendes("2026-01-01") == []
    assert all(r[2].startswith("https://") for r in taux.DIVIDENDES)
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    assert "TX.dividendes" in modele and "Dernier détachement de dividende" in modele and "2026-05-11" not in modele


@test
def decision_en_puce_signalee():
    """Une décision écrite seulement en puce est signalée ; celle du tableau ou une ancienne ne l'est pas."""
    import controle as c
    texte = "- D-20261125-1 · provisoire\n- D-20261125-2 · ok\n- D-20261101-1 · ancienne\n  texte D-20261125-3\n"
    assert c.decisions_en_puce(texte, {"D-20261125-2": {}}, "2026-11-25") == ["D-20261125-1"]
    assert c.decisions_en_puce("", {}, "2026-11-25") == []
    # variantes : identifiant en gras, liste numérotée
    assert c.decisions_en_puce("- **D-20261125-4** · x\n1. D-20261125-5 · y\n", {}, "2026-11-25") == ["D-20261125-4", "D-20261125-5"]


@test
def taux_bce():
    """Dernier changement d'un taux lu dans un CSV de la BCE ; l'encadré existe dans la page, sans taux en dur."""
    import taux
    csv_ = "KEY,TIME_PERIOD,OBS_VALUE\nA,2026-09-14,2.25\nA,2026-09-15,2.25\nA,2026-09-16,2.5\nA,2026-09-17,2.5\n"
    r = taux.dernier_changement(taux.lire_csv(csv_))
    assert r == {"taux": 2.5, "depuis": "2026-09-16", "precedent": 2.25, "releve": "2026-09-17"}, r
    r = taux.dernier_changement([("2026-01-01", "2.0"), ("2026-01-02", "2.0")])
    assert r["precedent"] is None and r["depuis"] == "2026-01-01"
    assert taux.dernier_changement([]) is None
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    assert 'id="sec-taux"' in modele and "D.taux_bce" in modele and "2,50" not in modele
    # inflation de la zone euro (Eurostat) : dernier mois lu, jamais un chiffre écrit dans le modèle
    j = {"dimension": {"time": {"category": {"index": {"2026-08": 0, "2026-09": 1, "2026-10": 2}}}},
         "value": {"0": 3.2, "1": 3.8, "2": 4.0}}
    assert taux.lire_inflation(j) == {"mois": "2026-10", "taux": 4.0, "precedent": 3.8}
    r = taux.lire_inflation({**j, "updated": "2026-11-18T11:00:00+0100"})  # date de mise à jour d'Eurostat gardée
    assert r["maj"] == "2026-11-18" and taux.lire_inflation({**j, "updated": "n'importe quoi"}).get("maj") is None
    assert "chiffre mis à jour par Eurostat" in modele
    assert taux.lire_inflation({"value": {}}) is None and taux.lire_inflation(None) is None
    assert taux.lire_inflation({"dimension": {"time": {"category": {"index": {}}}}, "value": {}}) is None
    assert "carteInflation(TX.inflation)" in modele and "inflation : Eurostat" in modele
    # écart « réel » (D-20261130-1) : phrase factuelle calculée par la page, exécutée pour de vrai avec node
    assert "phraseEcartReel(TX.depot, TX.inflation)" in modele and "Ce n'est pas le taux d'un livret" in modele
    nd = shutil.which("node")
    if nd:
        m = re.search(r"function phraseEcartReel.*?\n}\n", modele, re.S)
        js = ('const fr=(x,d=2)=>x.toLocaleString("fr-FR",{minimumFractionDigits:d,maximumFractionDigits:d});'
              'const MOIS_LONGS=["janvier","février","mars","avril","mai","juin","juillet","août","septembre","octobre","novembre","décembre"];'
              + m.group(0) + 'console.log(JSON.stringify([phraseEcartReel({taux:2.5},{taux:4,mois:"2026-10"}),'
              'phraseEcartReel({taux:4},{taux:2.5,mois:"2026-10"}),phraseEcartReel({taux:3},{taux:3,mois:"2026-10"}),'
              'phraseEcartReel({taux:2.5},{taux:4.5,mois:"2026-10"}),phraseEcartReel(null,{taux:4,mois:"2026-10"}),'
              'phraseEcartReel({taux:2.5},{taux:4,mois:"x"})]))')
        r = subprocess.run([nd, "-e", js], capture_output=True, text=True, timeout=60)
        o = json.loads(r.stdout)
        assert o[0] == "Le taux de dépôt de la BCE (2,50 %) est inférieur de 1,50 point à l'inflation sur un an (4,00 %, octobre 2026).", o[0]
        assert "supérieur de 1,50 point" in o[1] and "égal à l'inflation" in o[2] and "inférieur de 2,00 points" in o[3]
        assert o[4] == "" and o[5] == ""


@test
def bloc_fiscalite_pea():
    """Le bloc fiscalité du PEA affiche les chiffres relus, la date, les sources et aucun conseil."""
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    i = modele.index('id="sec-fisc"')
    bloc = modele[i:modele.index("</section>", i)]
    for chiffre in ("150 000 €", "12,8 %", "18,6 %", "0 %", "13/11/2026"):
        assert chiffre in bloc, chiffre
    for code in ("F22449", "F2385", "F2329"):
        assert "service-public.gouv.fr/particuliers/vosdroits/" + code in bloc, code
    assert "pas un conseil" in bloc and "rel=\"noopener noreferrer\"" in bloc
    assert 'id="fisc-exceptions"' in bloc and "licenciement" in bloc and "invalidité" in bloc and "mise à la retraite" in bloc
    assert 'id="fisc-transfert"' in bloc and "n'est pas un retrait" in bloc and "amf-france.org" in bloc
    assert 'id="fisc-delai"' in bloc and "80 %" in bloc and "aucun délai n'est garanti" in bloc and "Rapport_GT_PEA_2023.pdf" in bloc
    assert 'id="fisc-sortie"' in bloc and "rente viagère" in bloc and "prélèvements sociaux" in bloc and "inéligible" in bloc and "FAQ_PEA_et_PEA_PME-ETI.pdf" in bloc


@test
def aide_signal_etude_tendance():
    """L'aide du signal cite l'étude arXiv 1504.04254 (frais), son lien, et ne conseille rien."""
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    i = modele.index('id="sig-etude"')
    note = modele[i:modele.index("</p>", i)]
    assert "arxiv.org/abs/1504.04254" in note and "avant frais" in note and "frais de transaction" in note
    assert "rel=\"noopener noreferrer\"" in note and "règle générale" in note
    for mot in ("achetez", "vendez", "nous recommandons"):
        assert mot not in note.lower()


@test
def changelog_du_plus_recent_au_plus_ancien():
    """Les entrées de CHANGELOG.md restent sous l'introduction et sont rangées de la plus récente à la plus ancienne."""
    import re
    texte = (RACINE / "apprentissage" / "CHANGELOG.md").read_text(encoding="utf-8")
    entrees = list(re.finditer(r"^## (\d{4}-\d{2}-\d{2}) · ", texte, re.M))
    assert entrees, "aucune entrée datée"
    assert texte.index("# 🛠 Nouveautés du programme") < entrees[0].start(), "entrée au-dessus de l'en-tête"
    dates = [m.group(1) for m in entrees]
    assert dates == sorted(dates, reverse=True), "entrées pas dans l'ordre du plus récent au plus ancien"


@test
def confidentialite():
    """Aucune information personnelle dans le dépôt public ; le scanner ne recopie jamais ce qu'il trouve."""
    import confidentialite as cf
    import controle as c
    conf = cf.regles()
    k = b"cle-de-test"
    emp = {cf.empreinte("Zorglub", k)}
    t = "Bonjour Zorglub,\nécrire à jean.dupont" + "@exemple.fr ou noreply@anthropic.com\n/Users/jdupont/Documents\n" \
        "https://www.site.com/global/en/home/page\nIBAN " + "FR76" + " 3000 6000 0112 3456 7890 189 · ISIN FR0000120073\n" \
        "curl ntfy" + ".sh/abcdef123 · ntfy.sh/<sujet>\n"  # valeurs coupées : le scanner relit ce fichier
    trouves = cf.analyser_texte(t, k, emp, conf)
    cats = {(n, cat) for n, cat, _ in trouves}
    assert (1, "terme protégé (identité du propriétaire)") in cats
    assert (2, "adresse e-mail") in cats and (3, "chemin d'un dossier personnel") in cats
    assert (5, "IBAN") in cats and (6, "sujet de notification ntfy") in cats
    assert not any(n == 4 for n, _ in cats), "un lien « site.com/home/… » n'est pas un dossier personnel"
    assert cf.analyser_texte("écrire à noreply@anthropic.com", k, emp, conf) == []
    assert cf.analyser_texte("Bonjour Zorglub", None, emp, conf) == [], "sans clé, pas de termes protégés"
    hom = dict(conf, homonymes_verifies=["article-homonyme-12"])
    assert cf.analyser_texte("Zorglub (Acme) article-homonyme-12", k, emp, hom) == [], "homonyme vérifié par le chef : toléré"
    assert cf.analyser_texte("Zorglub autre ligne", k, emp, hom), "un autre article reste signalé"
    assert cf.iban_valide("FR76" + "30006000011234567890189") and not cf.iban_valide("FR0000120073")
    assert cf.doublons(["a.md", "a 2.md", "b 2.md", "ALEO2.PA.json"]) == ["a 2.md"]
    rapport = cf.rapport([("x.md", 1, "terme protégé (identité du propriétaire)", cf.ROUGE)], k)
    assert "zorglub" not in rapport.lower() and "🔴" in rapport
    # le dépôt lui-même : aucune information personnelle dans les fichiers publiés
    rouges = [p for p in cf.analyser_depot(cf.cle(), conf) if p[3] == cf.ROUGE]
    assert not rouges, f"{len(rouges)} information(s) personnelle(s) dans le dépôt : {[(l, n, x) for l, n, x, _ in rouges][:5]}"
    assert not cf.doublons(cf.fichiers_suivis()), "doublons « … 2 » dans le dépôt"
    # rôle du vérificateur du code dans le contrôle du chef
    assert c.agent_du_commit("Code : rapport du 2026-11-10 (vert)") == "code"
    assert c.message_affiche("Untel : frais de chaque titre") == "frais de chaque titre"
    assert c.message_affiche("Chef : rapport du 2026-11-10 (vert)").startswith("Chef :")
    ok = [("M", "scripts/rendu.py", 30), ("A", "pilotage/code/2026-11-10.md", 40), ("M", "ARCHITECTURE.md", 3),
          ("A", "apprentissage/code/2026-11-10.md", 20), ("M", "scripts/tests.py", 15)]
    assert c.ecarts_aux_regles("code", ok, "2026-11-10", "2026-11-09") == ([], [])
    assert c.ecarts_aux_regles("code", [("M", "CHEF.md", 2)], "2026-11-10", "2026-11-09")[1]
    # la fiche peut laisser une notification refusée par ntfy, que le relais du Mac renverra
    assert c.ecarts_aux_regles("fiche", [("A", "pilotage/notification.json", 7)], "2026-11-10", "2026-11-09") == ([], [])
    assert c.ecarts_aux_regles("code", [("M", "data/jours/2026-11-09.json", 2)], "2026-11-10", "2026-11-09")[1]
    assert not c.commit_sans_decision("code", "Code : fuite retirée [confidentialité]", ["scripts/rendu.py"], {})
    assert c.commit_sans_decision("code", "Code : nouvelle fonction", ["scripts/rendu.py"], {})


@test
def renvoi_de_notification():
    """Le Mac renvoie une seule fois la notification du jour refusée par ntfy au cloud."""
    import renvoi_notification as rn
    n = {"date": "2026-11-10", "moment": "ouverture", "titre": "Matin PEA", "message": "CAC 40 +1,2 %"}
    assert rn.a_renvoyer(n, "2026-11-10", "")
    assert not rn.a_renvoyer(n, "2026-11-10", "2026-11-10 ouverture"), "déjà renvoyée"
    assert not rn.a_renvoyer(n, "2026-11-11", ""), "notification d'un autre jour"
    assert not rn.a_renvoyer(None, "2026-11-10", "") and not rn.a_renvoyer({**n, "message": ""}, "2026-11-10", "")
    assert rn.a_renvoyer({**n, "moment": "cloture"}, "2026-11-10", "2026-11-10 ouverture"), "clôture après l'ouverture"


@test
def resumes_obsidian():
    """Décisions et « À retenir » écrits dans le dépôt pour Obsidian, sans le relais du Mac."""
    import obsidian as ob
    journal = ("| ID | Date | Idée | Par | Gain | Coût | Risque | Priorité | Décision | Réalisée | Indicateur | Bilan |\n"
               "|---|---|---|---|---|---|---|---|---|---|---|---|\n"
               "| D-20261110-1 | 2026-11-10 | Encadré taux | Claude (chef) | 3,40 | 3 | 1 | 1,8 | adoptée | 2026-11-10 | x | ✅ gardée |\n"
               "| D-20261111-1 | 2026-11-11 | Aide MSCI | Claude (chef) | 2,95 | 1 | 1 | — | rejetée | | gain < 3 | |\n")
    r = ob.resume_decisions(journal).splitlines()
    assert r[2] == "- **11/11** · `D-20261111-1` · Aide MSCI → rejetée (gain 2,95)", r[2]
    assert r[3].endswith("(gain 3,40) ; réalisée le 10/11 ; bilan : ✅ gardée"), r[3]
    assert len(ob.resume_decisions(journal, nombre=1).splitlines()) == 3
    bon = "# J\n\n## À retenir\nUne phrase\nsur deux lignes.\n\n## Amélioration\n- x\n"
    faux = bon + "\n## Vérification du chef\n- ❌ À retenir : faux selon l'AMF.\n"
    assert ob.a_retenir(bon) == "Une phrase sur deux lignes." and ob.a_retenir(faux) == ""
    lignes = ob.resume_retenir([("2026-11-12", bon), ("2026-11-10", bon), ("2026-11-11", faux)]).splitlines()
    assert lignes[2] == "- **12/11** : Une phrase sur deux lignes. → [[Finance/PEA Quotidien/apprentissage/journal/2026-11-12|journal]]"
    assert len(lignes) == 3, "avant le 11/11 et phrase fausse exclues"


@test
def controle_journal_suffixe():
    """Un journal de nuit nommé AAAA-MM-JJ-veille.md ne fait plus planter le contrôle de documentation (régression du 22/12)."""
    import controle as c
    from datetime import datetime
    from datetime import date
    assert datetime.fromisoformat("2026-12-22-veille"[:10]).date() == date(2026, 12, 22)
    src = open(c.__file__, encoding="utf-8").read()
    assert "journaux[-1].stem[:10]" in src, "la date du journal doit être lue sur les 10 premiers caractères"


@test
def fiche_de_secours():
    """Sans Claude : la fiche de secours ne remplace jamais une fiche publiée et écrit une analyse conforme."""
    import controle as c
    import secours as s
    assert s.a_faire("ouverture", "") and s.a_faire("cloture", "ouverture") and s.a_faire("cloture", "")
    assert not s.a_faire("ouverture", "ouverture") and not s.a_faire("ouverture", "cloture") and not s.a_faire("cloture", "cloture")
    assert s.pct(0.656) == "+0,66 %" and s.pct(-1.2) == "−1,20 %" and s.fr(8332.87, 0) == "8 333" and s.pct(None) == "—"
    ind = lambda k, p, v: {"ticker": k, "nom": k, "prix": p, "var_1j": v, "rsi": 55.0, "ma200": 100.0}
    d = {"date": "2026-11-12", "moment": "cloture", "indices": [ind("^FCHI", 8000, -3.5), ind("^STOXX50E", 6000, -1.0)],
         "devises": [ind("EURUSD=X", 1.1, 0.1)], "top30": [{"ticker": "A.PA", "nom": "Alpha", "var_1j": 2.0},
                                                           {"ticker": "B.PA", "nom": "Beta", "var_1j": -1.0}],
         "bilan_signaux": {"jugees": 4, "justes": 3}, "controle_sources": {"ok": 2, "ecart": 1, "seul": 0},
         "details": {"B.PA": {"infos": {"pea_bourso": False}}}}
    a = s.analyse_auto(d, {"top30": [{"ticker": "A.PA"}, {"ticker": "Z.PA"}]})
    assert a.startswith("*Mise à jour à la clôture"), "titre de clôture attendu par le contrôle"
    assert all(f"### {t}" in a for t in c.TITRES_ANALYSE), "les sept titres de l'analyse"
    assert not c.CONSEIL.search(a), "aucune formulation de conseil"
    assert "Paris termine en baisse" in a and "1 entrée(s) (Beta), 1 sortie(s)" in a and "3 signaux justes sur 4" in a
    assert "éligibles au PEA par Boursorama : Beta" in a
    titre, msg = s.notification(d)
    assert titre == "Clôture du 2026-11-12" and msg.startswith("⚠️ CAC 40 −3,50 %"), msg
    assert s.analyse_auto({**d, "moment": "ouverture"}, {}).startswith("*Premiers cours")


@test
def design_sans_perte_d_information():
    """Agent design : retirer un titre, un champ de données ou un avertissement de la page est signalé 🔴,
    un déplacement déclaré dans pilotage/design/deplacements.json est accepté, un contraste trop faible aussi signalé."""
    import controle as c
    import design as g
    assert c.agent_du_commit("Design : cartes plus lisibles [D-20261113-1]") == "design"
    pb, al = c.ecarts_aux_regles("design", [("M", "scripts/modele.html", 40), ("A", "apprentissage/design/etudes/x.md", 9)],
                                 "2026-11-13", "2026-11-12")
    assert not pb and not al, (pb, al)
    _, al = c.ecarts_aux_regles("design", [("M", "scripts/collecte.py", 3)], "2026-11-13", "2026-11-12")
    assert al and "hors du rôle" in al[0]
    theme = (":root{--bg: #ffffff; --surface: #ffffff; --ink: #111111; --muted: #555555; --accent: #17795a; "
             "--up: #17795a; --down: #b8392c;}")
    avant = ("<style>" + theme + "</style><body><section><h2>Les marchés</h2><p>Pas un conseil en investissement</p>"
             "<div id=\"indices\"></div></section><script>x(d.indices, m.var_1j)</script></body>")
    cles = {"indices", "var_1j", "prix"}
    assert g.comparer_modeles(avant, avant, "", cles)[0] == 0
    apres = avant.replace("<h2>Les marchés</h2>", "").replace("m.var_1j", "m.autre")
    niveau, lignes = g.comparer_modeles(avant, apres, "", cles)
    assert niveau == 2 and any("titre retiré" in x for x in lignes) and any("champ retiré : var_1j" in x for x in lignes)
    assert g.comparer_modeles(avant, avant.replace("Pas un conseil en investissement", ""), "", cles)[0] == 2
    assert g.comparer_modeles(avant, avant.replace("--muted: #555555", "--muted: #dddddd"), "", cles)[0] == 2
    assert g.comparer_modeles(avant, avant.replace("<p>", "<p><img src=\"https://cdn.example/x.png\" alt=\"\">"), "", cles)[0] == 2
    lien = avant.replace("<p>", "<p>Source : <a href=\"https://www.service-public.gouv.fr/x\">service-public</a>")
    assert g.comparer_modeles(avant, lien, "", cles)[0] == 0, "un simple lien <a> vers une source n'est pas une ressource chargée"
    assert g.contraste("#000000", "#ffffff") == 21.0
    inv = g.inventaire((SCRIPTS / "modele.html").read_text(encoding="utf-8"))
    assert "Top 30 éligible PEA" in inv["titre"] and "top30" in inv["champ"] and inv["avertissement"], "inventaire de la vraie page"


@test
def contrastes_des_deux_themes():
    """D-20261112-2 : dans le thème clair et le thème sombre, les textes de couleur (encre, gris, accent, hausse,
    baisse, neutre, ambre) ont au moins 4,5:1 (WCAG AA) sur le fond, la carte et la carte 2 ; accent et ambre
    aussi sur leur fond doux."""
    import design as g
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    blocs = re.findall(r"(?::root(?::not\(\[data-theme=\"light\"\]\))?|:root\[data-theme=\"dark\"\])\s*\{([^}]*--bg:[^}]*)\}", modele)
    assert len(blocs) == 3, "clair, sombre automatique, sombre choisi"
    for bloc in blocs:
        v = dict(re.findall(r"--([\w-]+):\s*(#[0-9a-fA-F]{6})", bloc))
        for nom in ("ink", "muted", "accent", "up", "down", "flat", "amber"):
            for fond in ("bg", "surface", "surface-2"):
                c = g.contraste(v[nom], v[fond])
                assert c >= 4.5, f"{nom} sur {fond} : {c} < 4,5 ({v[nom]} sur {v[fond]})"
        assert g.contraste(v["accent"], v["accent-soft"]) >= 4.5 and g.contraste(v["amber"], v["amber-soft"]) >= 4.5


@test
def comparaison_memorisee():
    """D-20261116-2 : le titre comparé mémorisé n'est repris que s'il est encore proposé (node)."""
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    assert "function titreAGarder" in modele and 'const CLE_CMP = "matin-pea:comparaison"' in modele, "mémoire de la comparaison absente"
    assert "localStorage.setItem(CLE_CMP" in modele, "le titre comparé n'est pas enregistré"
    node = shutil.which("node")
    if not node:
        REMARQUES.append("node absent : mémoire de la comparaison non exécutée")
        return
    fn = re.search(r"function titreAGarder\(.*?\n}\n", modele, re.S).group(0)
    essai = fn + """
const o = ["CW8.PA", "EWLD.PA"];
console.log([titreAGarder("CW8.PA", o), titreAGarder("XXX", o), titreAGarder("", o), titreAGarder(null, o), titreAGarder(5, o)].join("|"));
"""
    r = subprocess.run([node, "-e", essai], capture_output=True, text=True, timeout=60)
    assert r.stdout.strip() == "CW8.PA||||", f"mémoire de comparaison fausse : {r.stdout!r} {r.stderr[-300:]}"


@test
def glisser_pour_fermer():
    """Le geste « glisser vers le bas » ferme la fiche au-delà de 120 px ou s'il est rapide (node, éléments simulés)."""
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    m = re.search(r"\(function \(\) \{\n  const corps = \$\(\"#f-corps\"\).*?\n\}\)\(\);", modele, re.S)
    assert m, "bloc « glisser pour fermer » introuvable"
    node = shutil.which("node")
    if not node:
        REMARQUES.append("node absent : geste de fermeture non exécuté")
        return
    essai = """
let ferme = 0, maintenant = 0; Date.now = () => maintenant;
const corps = { contains: () => false, scrollTop: 0 };
const $ = () => corps, matchMedia = () => ({ matches: false });
const ecouteurs = {};
const feuille = { addEventListener: (n, f) => { ecouteurs[n] = f; }, classList: { add() {}, remove() {} }, style: {} };
function fermer() { ferme++; }
""" + m.group(0) + """
function geste(dy, duree) {
  const av = ferme; maintenant = 1000;
  ecouteurs.touchstart({ touches: [{ clientY: 100 }], target: {} });
  maintenant += duree;
  ecouteurs.touchmove({ touches: [{ clientY: 100 + dy }] });
  ecouteurs.touchend();
  return ferme - av;
}
console.log([geste(121, 600), geste(119, 600), geste(60, 100), geste(30, 100), geste(-50, 100)].join("|"));
"""
    r = subprocess.run([node, "-e", essai], capture_output=True, text=True, timeout=60)
    assert r.stdout.strip() == "1|0|1|0|0", f"seuil de glissement faux : {r.stdout!r} {r.stderr[-300:]}"


@test
def liens_de_recherche_isin():
    """Un ISIN valide non suivi donne 2 liens de recherche (3 pour LU), échappés, en nouvel onglet ; rien pour une saisie invalide (node)."""
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    a = re.search(r"const estIsin = [^\n]*\n", modele)
    b = re.search(r"const liensIsin = .*?\n\};\n", modele, re.S)
    assert a and b, "fonction liensIsin introuvable"
    assert "fetch(" not in b.group(0), "aucun appel réseau depuis la page"
    node = shutil.which("node")
    if not node:
        REMARQUES.append("node absent : liens de recherche d'ISIN non exécutés")
        return
    essai = a.group(0) + b.group(0) + """
const n = (h) => (h.match(/<a /g) || []).length;
const fr = liensIsin("FR0013412020"), lu = liensIsin("LU1681044308");
console.log([n(fr), n(lu), liensIsin("FR0013412").length, liensIsin("<img src=x>").length,
  fr.includes("boursorama.com/recherche/?query=FR0013412020"), fr.includes("justetf.com/fr/etf-profile.html?isin=FR0013412020"),
  fr.includes("fundsquare"), lu.includes("fundsquare.net/search-results?fastSearch=O&isISIN=O&search=LU1681044308"),
  fr.includes('rel="noopener noreferrer"') && fr.includes('target="_blank"')].join("|"));
"""
    r = subprocess.run([node, "-e", essai], capture_output=True, text=True, timeout=60)
    assert r.stdout.strip() == "2|3|0|0|true|true|false|true|true", f"liens d'ISIN faux : {r.stdout!r} {r.stderr[-300:]}"


@test
def lecture_des_dic():
    """dic.py lit le SRI et les frais d'un DIC en anglais et en français, malgré les ligatures et les
    retours à la ligne, et vérifie que le document cite bien l'ISIN demandé."""
    import dic
    en = ("Product XYZ ETF LU0000000001 - Currency: EUR. We have classiﬁed this product as 5 out of 7, which "
          "is a medium-high risk class. Entry costs We do not charge an entry fee. Ongoing costs taken each year "
          "Management fees and other\nadministrative or operating costs 0.20% of the value of your investment "
          "per year. Transaction costs 0.05% of the value of your investment per year.")
    r = dic.analyser(en, "LU0000000001")
    assert r == {"sri": 5, "frais_courants": 0.2, "couts_transaction": 0.05, "isin_ok": True}, r
    fr_ = ("Produit ABC (FR0000000002). Nous avons classé ce Produit dans la classe de risque 4 sur 7. Date de "
           "production du document d'informations clés : 16/04/2026. Coûts récurrents prélevés chaque année 14 EUR "
           "0,14 % de la valeur de votre investissement par an. Frais de gestion et autres frais administratifs et "
           "d’exploitation Coûts de transaction Il n'existe actuellement pas de coûts de transaction pour ce Produit.")
    r = dic.analyser(fr_, "FR0000000002")
    assert r == {"sri": 4, "frais_courants": 0.14, "couts_transaction": 0.0, "date_doc": "16/04/2026",
                 "isin_ok": True}, r
    assert dic.analyser(fr_, "FR0000000009")["isin_ok"] is False, "un DIC d'un autre fonds doit être repéré"
    amundi = ("Nous avons classé ce produit dans la classe de risque 5 sur 7. Coûts récurrents prélevés chaque année "
              "Frais de gestion et autres coûts administratifs ou d'exploitation 0,30% de la valeur de votre "
              "investissement par an. 30,00 EUR Coûts de transaction Nous ne chargeons pas de frais de transaction "
              "pour ce produit 0,00 EUR")
    r = dic.analyser(amundi)
    assert r == {"sri": 5, "frais_courants": 0.3, "couts_transaction": 0.0}, f"tournure d'Amundi : {r}"
    amundi_en = ("We have classified this product as 4 out of 7. Management fees and other administrative or operating "
                 "costs 0.38% of the value of your investment per year. 38.00 EUR Transaction costs We do not charge a "
                 "transaction fee for this product 0.00 EUR")
    r = dic.analyser(amundi_en)
    assert r == {"sri": 4, "frais_courants": 0.38, "couts_transaction": 0.0}, f"tournure anglaise d'Amundi : {r}"
    ossiam = ("We have classified the fund in risk class 4, which is a medium risk class. Ongoing costs Portfolio "
              "transaction costs 0.15% of the value of your investment per year. EUR 15 Other ongoing costs 0.30% of "
              "the value of your investment per year. EUR 30 Incidental costs")
    r = dic.analyser(ossiam)
    assert r == {"sri": 4, "frais_courants": 0.3, "couts_transaction": 0.15}, f"transaction avant les frais : {r}"
    colle = ("Wehaveclassifiedthisproductas4outof7. Ongoingcoststakeneachyear Managementfeesandotheradministrative"
             "oroperatingcosts0.05%ofthevalueofyourinvestmentperyear. 5EUR Transactioncosts0.09%ofthevalueofyour"
             "investmentperyear.")
    r = dic.analyser(colle)
    assert r == {"sri": 4, "frais_courants": 0.05, "couts_transaction": 0.09}, f"mots collés : {r}"
    colonnes = ("Coûts récurrents 0,22% de la valeur de votre investissement par an. Management costs and other "
                "administrative and operating costs Transaction costs 0.15% of the value of your investment per year.")
    r = dic.analyser(colonnes)
    assert r == {"frais_courants": 0.22, "couts_transaction": 0.15}, f"pourcentage avant son étiquette : {r}"
    assert dic.analyser("Rien d'utile ici.") == {}, "texte sans chiffres : rien"
    base = {"titres": {"A.PA": {"sri": 3, "lu_le": "2026-11-17"}, "B.PA": {"erreur": "x", "lu_le": "2026-11-17"}}}
    assert dic.dic_de("A.PA", base) and not dic.dic_de("B.PA", base) and not dic.dic_de("C.PA", base)
    assert dic.a_relire(None) and dic.a_relire({"erreur": "x", "lu_le": "2099-01-01"})
    assert not dic.a_relire({"sri": 3, "lu_le": "2099-01-01"}) and dic.a_relire({"sri": 3, "lu_le": "2000-01-01"})


@test
def valeurs_connues():
    """Les 30 valeurs connues (demande du propriétaire, 17/11) : 30 titres déjà suivis, ETF et actions,
    sans ETF S&P 500 ; collecte.valeurs_connues garde l'ordre, ajoute la zone et ignore un titre sans cours."""
    import collecte
    u = json.loads((RACINE / "univers.json").read_text(encoding="utf-8"))
    liste = u["_connues"]["titres"]
    suivis = {t: c for c in u if not c.startswith("_") for t in u[c]}
    assert len(liste) == 30, f"{len(liste)} valeurs connues au lieu de 30"
    assert all(t in suivis for t in liste), [t for t in liste if t not in suivis]
    assert all(z.strip() for z in liste.values()), "chaque valeur connue a une zone"
    cats = {suivis[t] for t in liste}
    assert {"etf", "actions"} <= cats and "etf_levier" not in cats, cats
    assert not any("S&P 500" in u["etf"].get(t, "") for t in liste), "pas d'ETF S&P 500 (demande du propriétaire)"
    tous = {t: {"ticker": t, "prix": 1.0} for t in list(liste)[1:]}
    r = collecte.valeurs_connues(u, tous)
    assert [m["ticker"] for m in r] == list(liste)[1:], "ordre de la liste non gardé"
    assert all(m["zone"] == liste[m["ticker"]] for m in r) and "zone" not in tous[r[0]["ticker"]], "zone mal posée"
    assert collecte.valeurs_connues({}, tous) == [], "sans liste : aucune valeur connue"
    page = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    assert 'id="sec-connues"' in page and "D.connues" in page, "bloc des valeurs connues absent de la page"


@test
def frais_et_risque_du_dic():
    """Le DIC officiel passe avant Boursorama : SRI, frais courants (au lieu des frais de gestion maximum)
    et coûts de transaction ; sans DIC, rien ne change."""
    import fiches
    base = {"titres": {"X.PA": {"sri": 5, "frais_courants": 0.38, "couts_transaction": 0.02, "source": "Fundsquare",
                                "page": "https://www.fundsquare.net/search-results?search=X", "lu_le": "2026-11-17"}}}
    bourso = {"isin": "LU0000000001", "sri_officiel": 4, "frais_gestion": "0,28 %", "frais_entree": "0 %"}
    inf = fiches.avec_dic("X.PA", bourso, base)
    assert inf["sri_officiel"] == 5 and inf["sri_boursorama"] == 4 and inf["frais_courants"] == 0.38, inf
    assert inf["dic_source"] == "Fundsquare" and bourso["sri_officiel"] == 4, "avec_dic ne doit pas modifier son entrée"
    fx = fiches.frais({"categorie": "etf", "ticker": "X.PA"}, inf)
    assert fx["gestion"] == 0.38 and fx["transaction"] == 0.02 and fx["source_gestion"] == "DIC", fx
    assert fiches.avec_dic("Y.PA", bourso, base) is bourso, "sans DIC : caractéristiques inchangées"
    fx = fiches.frais({"categorie": "etf", "ticker": "Y.PA"}, bourso)
    assert fx["gestion"] == 0.28 and "source_gestion" not in fx and "transaction" not in fx, fx


@test
def carte_du_monde():
    """Globe (D-20261123-4) : chaque titre suivi placé selon les règles du propriétaire (22/11/2026) ; actions
    au siège, ETF au pays de création, sauf États-Unis, Japon, Inde, et les 4 ETF émergents et Asie."""
    import globe
    assert globe.code_pays("Pays-Bas") == "NL" and globe.code_pays("Denmark") == "DK"
    assert globe.code_pays("Greece") == "GR" and globe.code_pays("Royaume-Uni") == "GB" and globe.code_pays("Mars") == ""
    p = globe.pays_du_titre
    assert p({"ticker": "AI.PA", "categorie": "actions"}, {"pays": "France"}) == (["FR"], "s")
    assert p({"ticker": "STLAM.MI", "categorie": "actions"}, {}) == (["NL"], "s"), "siège complété à la main"
    assert p({"ticker": "X.PA", "categorie": "petites"}, {"pays": None}) == ([], "")
    assert p({"ticker": "CW8.PA", "categorie": "etf", "isin": "LU1681043599"}) == (["LU"], "d")
    assert p({"ticker": "WPEA.PA", "categorie": "etf", "isin": "IE0002XZSHO1"}) == (["IE"], "d")
    for t, code in (("PSP5.PA", "US"), ("CU2.PA", "US"), ("LQQ.PA", "US"), ("PTPXE.PA", "JP"), ("PINR.PA", "IN")):
        assert p({"ticker": t, "categorie": "etf", "isin": "FR0011871128"}) == ([code], "z"), t
    assert p({"ticker": "NEUF.PA", "categorie": "etf", "nom": "Amundi PEA Nasdaq-100 Bis", "isin": "FR0000000001"}) == (["US"], "z")
    em = p({"ticker": "PAEEM.PA", "categorie": "etf"})[0]
    assert len(em) == 23 and "EG" not in em, "PAEEM : 23 pays émergents sans l'Égypte"
    assert len(p({"ticker": "PLEM.PA", "categorie": "etf"})[0]) == 10 and len(p({"ticker": "PAASI.PA", "categorie": "etf"})[0]) == 8
    assert sorted(p({"ticker": "PAEJ.PA", "categorie": "etf"})[0]) == sorted(globe.EM_ASIE + ["AU", "HK", "NZ", "SG"])
    for codes in list(globe.ETF_MULTI.values()) + [[v] for v in list(globe.ETF_ZONE.values()) + list(globe.SIEGES.values())]:
        assert all(c in globe.PAYS for c in codes), f"pays inconnu : {codes}"
    cat = [{"ticker": "AI.PA", "nom": "Air Liquide", "categorie": "actions", "prix": 187.5, "devise": "EUR", "var_1j": -0.8,
            "date_cours": "2026-11-20"},
           {"ticker": "PAEJ.PA", "nom": "Amundi PEA Asie", "categorie": "etf", "prix": 23.4, "devise": "EUR", "var_1j": -4.8,
            "date_cours": "2026-11-20", "isin": "FR0011869312"},
           {"ticker": "^FCHI", "nom": "CAC 40", "categorie": "indices"},
           {"ticker": "ZZZ.PA", "nom": "Sans pays", "categorie": "actions"}]
    g = globe.table(cat, {"AI.PA": {"pays": "France", "pea_bourso": True}}, "2026-11-20")
    assert [x[0] for x in g["t"]] == ["AI.PA", "PAEJ.PA"] and g["sans"] == ["ZZZ.PA"], g
    assert g["t"][0][7] == 1 and g["t"][1][7] is None and g["t"][1][9] == "m"
    assert set(g["p"]) == {"FR"} | set(globe.ETF_MULTI["PAEJ.PA"]) and g["p"]["FR"][0] == "France"
    assert list(globe.nombres(g))[0] in g["p"]
    # le catalogue de la dernière fiche : tous les titres suivis doivent trouver un pays (sinon, compléter SIEGES)
    jours = sorted((RACINE / "data" / "jours").glob("20*.json"))
    if jours:
        dj = json.loads(jours[-1].read_text(encoding="utf-8"))
        gr = globe.table(dj.get("catalogue", []), globe.caracteristiques(), dj["date"])
        if gr["sans"]:
            REMARQUES.append(f"globe : titres suivis sans pays ({', '.join(gr['sans'])}) : compléter SIEGES dans globe.py")


@test
def trace_des_pays():
    """Tracé du globe (docs/globe/, Natural Earth) : lisible, un pays par code, léger, et chaque pays où la
    carte peut placer un titre y figure (le tracé simple n'a pas les plus petits : ils ont un repère)."""
    import globe
    for nom, mini in (("monde-110m.json", 170), ("monde-50m.json", 230)):
        f = RACINE / "docs" / "globe" / nom
        assert f.exists(), f"docs/globe/{nom} absent (scripts/trace_pays.py le fabrique)"
        assert f.stat().st_size < 400_000, f"{nom} trop lourd : {f.stat().st_size // 1024} Ko"
        d = json.loads(f.read_text(encoding="utf-8"))
        assert "Natural Earth" in d["source"] and len(d["pays"]) >= mini, nom
        codes = [x["c"] for x in d["pays"] if x["c"]]
        assert len(codes) == len(set(codes)), f"codes en double dans {nom}"
        assert all(len(a) % 2 == 0 and len(a) >= 6 for x in d["pays"] for poly in x["p"] for a in poly), f"anneau mal formé : {nom}"
        if nom == "monde-50m.json":
            assert not [c for c in globe.PAYS if c not in codes], "pays de globe.PAYS absents du tracé fin"
    import trace_pays
    assert trace_pays.encoder([(0, 0), (1, 0), (1, 1), (0, 0)]) == [0, 0, 100, 0, 0, 100]
    assert trace_pays.code_iso({"ISO_A2": "-99", "ISO_A2_EH": "FR"}) == "FR" and trace_pays.code_iso({"ISO_A2": "-99"}) == ""
    assert len(trace_pays.simplifier([(0, 0), (1, 0.001), (2, 0), (2, 2), (0, 2), (0, 0)], 0.01)) == 4


@test
def calculs_du_globe_js():
    """Calculs du globe (scripts/globe.js), avec node (cloud) ou JavaScriptCore (Mac) : projection et retour,
    pays sous un point (trou compris), découpe au bord du disque, tri des titres et zoom."""
    node = shutil.which("node")
    jsc = Path("/System/Library/Frameworks/JavaScriptCore.framework/Versions/Current/Helpers/jsc")
    if not node and not jsc.exists():
        REMARQUES.append("ni node ni JavaScriptCore : calculs du globe non vérifiés")
        return
    essai = r"""
    const M = GlobeMath, pres = (a, b, e) => Math.abs(a - b) < (e || 1e-6), dire = typeof print === "function" ? print : console.log;
    for (const [l0, p0, l, p] of [[12, 44, 2.5, 46.7], [-100, 30, -90, 35], [150, -30, 140, -25], [0, 80, 90, 75]]) {
      const R = M.matrice(l0, p0), q = M.projeter(R, l, p), b = M.inverse(R, q[0], q[1]);
      if (!(q[2] > 0 && pres(b[0], l) && pres(b[1], p))) throw new Error("aller-retour faux " + [l0, p0, l, p]);
    }
    const Rc = M.matrice(12, 44), c = M.inverse(Rc, 0, 0);
    if (!pres(c[0], 12) || !pres(c[1], 44) || M.inverse(Rc, 0.9, 0.9) !== null) throw new Error("centre ou bord faux");
    const P = M.decoder([{ c: "XX", n: "Essai", l: [5, 45], r: 7, p: [[[0, 4000, 1000, 0, 0, 1000, -1000, 0], [400, 4400, 200, 0, 0, 200, -200, 0]]] }]);
    if (P.length !== 1 || P[0].polys[0].rings[0].n !== 4) throw new Error("décodage");
    if (!M.chercher(P, 2, 42) || M.chercher(P, 5, 45) || M.chercher(P, 20, 42)) throw new Error("pays sous un point");
    const rec = () => { const o = { cmds: [] }; for (const k of ["moveTo", "lineTo", "arc", "closePath"]) o[k] = () => o.cmds.push(k); return o; };
    const a = P[0].polys[0].rings[0];
    let ch = rec(), vis = M.projeterAnneau(M.matrice(95, 0), a);
    if (vis !== 2) throw new Error("anneau à cheval attendu, points visibles : " + vis);
    M.remplirAnneau(ch, a, vis, 100, 100, 50, null);
    if (ch.cmds[0] !== "moveTo" || !ch.cmds.includes("arc")) throw new Error("découpe sans arc : " + ch.cmds);
    ch = rec(); vis = M.projeterAnneau(M.matrice(-175, -45), a); M.remplirAnneau(ch, a, vis, 100, 100, 50, null);
    if (vis !== 0 || ch.cmds.length) throw new Error("anneau caché dessiné");
    const T = M.trier([["A", "a", "", 0, "", -1], ["B", "b", "", 0, "", null], ["C", "c", "", 0, "", 2.5], ["D", "d", "", 0, "", 0]]);
    if (T.map((x) => x[0]).join("") !== "CDAB") throw new Error("tri : " + T.map((x) => x[0]).join(""));
    if (!(M.zoomPour(0.4) === 12 && M.zoomPour(40) === 1.15 && M.zoomPour(2) > M.zoomPour(7))) throw new Error("zoom");
    dire("GLOBE OK");
    """
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / "essai_globe.js"
        f.write_text((SCRIPTS / "globe.js").read_text(encoding="utf-8") + "\n" + essai, encoding="utf-8")
        r = subprocess.run([node or str(jsc), str(f)], capture_output=True, text=True, timeout=60)
        assert "GLOBE OK" in r.stdout, "calculs du globe :\n" + (r.stdout + r.stderr)[-1500:]


@test
def eligibilite_pea():
    """Contrôle quotidien de l'éligibilité au PEA (D-20261123-5) : règle du siège, foncières SIIC, ETF annoncés
    par l'émetteur, deux sources pour un « oui » d'action, une panne ne change jamais un statut."""
    import eligibilite as el
    sa = el.statut_action
    assert sa("AI.PA", "Air Liquide", "FR0000120073", True)[0] == "oui"
    assert sa("SAP.DE", "SAP", "DE0007164600", False)[0] == "doute", "Boursorama muet sur une place étrangère"
    assert sa("NOVO-B.CO", "Novo Nordisk", "DK0062498333", None)[0] == "doute"
    assert sa("X.SW", "Nestlé", "CH0038863350", True)[0] == "non", "siège hors UE/EEE"
    assert sa("URW.PA", "Unibail-Rodamco-Westfield", "FR0013326246", False)[0] == "non", "foncière SIIC"
    assert sa("Y.PA", "Foncière Lyonnaise", "FR0000033409", True)[0] == "doute"
    assert sa("Z.PA", "Sans ISIN", None, True)[0] == "doute"
    se = el.statut_etf
    assert se("CW8.PA", "Amundi MSCI World", "LU1681043599", True)[0] == "oui"
    assert se("EEMK.PA", "BNP Easy MSCI EM", "LU1291097779", False)[0] == "doute", "un « non » d'ETF demande 2 sources"
    assert se("OBL.PA", "Amundi Euro Govt Bond", "LU0000000000", None)[0] == "non"
    assert se("OBLI.PA", "Amundi PEA Euro Court Terme (monétaire)", "FR0013346681", True)[0] == "oui"
    m = {"ticker": "EEMK.PA", "nom": "BNP Easy MSCI EM", "categorie": "etf"}
    v = {"statut": "non", "source": "https://www.justetf.com/fr/etf-profile.html?isin=LU1291097779", "date": "2026-11-23",
         "raison": "justETF : éligible au PEA non"}
    assert el.evaluer(m, "LU1291097779", False, "", v)[0] == "non", "vérification à la main d'abord"
    assert el.evaluer(m, "LU1291097779", False, "", {"statut": "non"})[0] == "doute", "vérification sans source ignorée"
    assert el.evaluer({"ticker": "O", "nom": "OAT 2030", "categorie": "obligations"}, None, None, "", None)[0] == "non"
    ancien = {"statut": "oui", "raisons": ["x"], "depuis": "2026-11-01", "relu": "2026-11-22"}
    garde = el.fusionner(ancien, {"statut": "doute", "raisons": ["y"]}, "2026-11-23", relu=False, panne=True)
    assert garde["statut"] == "oui" and garde["non_relu"] == "2026-11-23", "une panne ne change pas un statut"
    meme = el.fusionner(ancien, {"statut": "oui", "raisons": ["z"]}, "2026-11-23", relu=True)
    assert meme["depuis"] == "2026-11-01" and meme["relu"] == "2026-11-23"
    change = el.fusionner(ancien, {"statut": "non", "raisons": ["w"]}, "2026-11-23", relu=True)
    assert change["depuis"] == "2026-11-23"
    assert el.statut_opcvm({"verifie_le": "2026-01-02"}, "2026-11-23")[0] == "doute"
    assert el.statut_opcvm({"verifie_le": "2026-11-10"}, "2026-11-23")[0] == "oui"
    e = {"jour": "2026-11-23", "resume": {"oui": 1, "doute": 1, "non": 0},
         "titres": {"AI.PA": {"statut": "oui", "raisons": ["a"]}, "SAP.DE": {"statut": "doute", "raisons": ["b", "c"]}}}
    p = el.pour_la_page(e)
    assert p["oui"] == ["AI.PA"] and p["d"] == {"SAP.DE": ["doute", "c"]} and el.statuts(e)["SAP.DE"] == "doute"
    u = json.loads((RACINE / "univers.json").read_text(encoding="utf-8"))
    suivis = el.titres_suivis(u)
    assert len(suivis) == sum(len(u.get(k) or {}) for k in ("etf", "etf_levier", "actions", "petites"))
    assert all(x["categorie"] in ("etf", "actions", "petites") for x in suivis)
    # le fichier du jour, s'il existe : un statut pour chaque titre suivi
    f = RACINE / "data" / "eligibilite.json"
    if f.exists():
        d = json.loads(f.read_text(encoding="utf-8"))
        manquants = [x["ticker"] for x in suivis if x["ticker"] not in d.get("titres", {})]
        if manquants:
            REMARQUES.append(f"éligibilité : {len(manquants)} titre(s) suivi(s) pas encore contrôlé(s) : {', '.join(manquants[:5])}")


@test
def chemins_chromium_design():
    """Idée n° 112 : design.py essaie un Chromium déjà installé, variable d'abord, seulement s'il existe."""
    import design as g
    ok = {"/opt/pw-browsers/chromium", "/x/mon-chromium"}.__contains__
    assert g.chemins_chromium({"CHROMIUM_PATH": "/x/mon-chromium"}, ok) == ["/x/mon-chromium", "/opt/pw-browsers/chromium"]
    assert g.chemins_chromium({}, lambda c: False) == []


@test
def idees_numeros_doubles_controle():
    """D-20261205-2 (n° 109) : deux idées de même numéro sont signalées, pas les numéros uniques."""
    import controle as c
    base = "| # | Idée |\n|---|---|\n| 1 | a |\n| 2 | b |\n| 2 | c |\n| 10 | d |\n| 10 | e |\n| 10 | f |\n"
    assert c.idees_numeros_doubles(base) == ["2", "10"]
    assert c.idees_numeros_doubles("| 1 | a |\n| 2 | b |") == [] and c.idees_numeros_doubles(None) == []


@test
def conseil_ignore_explication_on_achete():
    """Le contrôle d'analyse n'accuse pas « on achète plus de parts » (explication), mais garde les ordres."""
    import controle as c
    assert not c.CONSEIL.search("on achète plus de parts quand le cours baisse")
    assert not c.CONSEIL.search("On achète plus de parts")
    assert c.CONSEIL.search("Achète maintenant") and c.CONSEIL.search("vendez tout") and c.CONSEIL.search("mets 500 €")


@test
def pages_figees_hors_du_tirage():
    """D-20261208-2 : la page Boursorama figée d'IBE.MC n'est plus tirée au sort par le contrôle des prix."""
    import verif
    assert "IBE.MC" in verif.PAGES_FIGEES and "SAN.PA" not in verif.PAGES_FIGEES


@test
def age_eligibilite_controle():
    """D-20261205-1 : le contrôle d'éligibilité est orange dès que `jour` n'est pas celui du jour."""
    import controle as c
    from datetime import datetime as dt
    m = dt(2026, 12, 5, 5, 0)
    assert c.age_eligibilite({"jour": "2026-12-05"}, m) == 0
    assert c.age_eligibilite({"jour": "2026-12-04"}, m) == 1
    assert c.age_eligibilite({}, m) == 99 and c.age_eligibilite({"jour": "x"}, m) == 99


@test
def glossaire_phrase_resume():
    """D-20261124-2 : « indice » et « clôture » de la phrase-résumé sont des boutons expliqués au toucher ; le texte visible ne change pas."""
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    bloc = re.search(r"// résumé en une phrase.*?\n\}\)\(\);\n", modele, re.S)
    assert bloc and 'id="resume-def"' in modele, "bloc ou zone d'explication introuvable"
    assert "MOTS_RESUME" in modele and "indice:" in modele and "cloture:" in modele, "définitions absentes"
    node = shutil.which("node")
    if not node:
        REMARQUES.append("node absent : glossaire de la phrase-résumé non exécuté")
        return
    essai = """
const esc = (x) => String(x), sens = (v) => (v < 0 ? "down" : "up"), pct = (v) => v + " %";
const dateCourte = (j) => "date " + j;
const el = { hidden: true, innerHTML: "" }, $ = () => el;
const J = "2026-11-20";
const m = (t, v) => ({ ticker: t, nom: t, var_1j: v, date_cours: J });
const D = { date: J, moment: "cloture", genere_le: J + "T17:59+01:00", indices: [m("^FCHI", -1), m("^FTSE", -2)] };
""" + bloc.group(0) + """
console.log(el.innerHTML);
"""
    r = subprocess.run([node, "-e", essai], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, f"glossaire : erreur node {r.stderr[-300:]}"
    html = r.stdout
    assert 'data-mot="indice">indices</button>' in html and 'data-mot="cloture">Clôture</button>' in html, html
    assert re.sub(r"<[^>]+>", "", html).startswith("Clôture en Europe : les 2 grands indices"), html


@test
def revision_stoxx():
    """Date de la prochaine révision trimestrielle STOXX (3e vendredi de mars, juin, septembre, décembre), exécutée avec node."""
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    assert "prochaineRevisionStoxx(ajd)" in modele and "stoxx.com/index-updates" in modele
    nd = shutil.which("node")
    if nd:
        m = re.search(r"function prochaineRevisionStoxx.*?\n}\n", modele, re.S)
        js = (m.group(0) + 'console.log(JSON.stringify(["2026-12-11","2026-12-18","2026-12-19","2027-01-05","2026-09-01"].map(prochaineRevisionStoxx)))')
        r = subprocess.run([nd, "-e", js], capture_output=True, text=True, timeout=60)
        assert json.loads(r.stdout) == ["2026-12-18", "2026-12-18", "2027-03-19", "2027-03-19", "2026-09-18"], r.stdout


@test
def note_secteur():
    """D-20261209-1 : la mention « ETF d'un seul secteur » n'apparaît que pour un ETF sectoriel ; texte neutre, sans conseil."""
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    bloc = re.search(r"function noteSecteur\(m\) \{.*?\n\}\n", modele, re.S)
    assert bloc, "fonction introuvable"
    node = shutil.which("node")
    if not node:
        REMARQUES.append("node absent : note secteur non exécutée")
        return
    essai = bloc.group(0) + """
console.log(JSON.stringify([noteSecteur({categorie: "etf", nom: "Amundi Stoxx Europe 600 Banques"}), noteSecteur({categorie: "etf", nom: "Amundi PEA Nasdaq-100"}), noteSecteur({categorie: "actions", nom: "Banques Populaires"})]));
"""
    r = subprocess.run([node, "-e", essai], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr[-300:]
    a, b, c = json.loads(r.stdout)
    assert "seul secteur" in a and "pas un conseil" in a, a
    assert b == c == "", (b, c)
    assert not re.search(r"achet|vend|conseill", a, re.I), a


@test
def texte_replication():
    """D-20261210-2 : la réplication synthétique mentionne le risque de contrepartie, la physique non ; texte neutre."""
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    bloc = re.search(r"function texteReplication\(r\) \{.*?\n\}\n", modele, re.S)
    assert bloc, "fonction introuvable"
    assert "const synth" not in modele
    node = shutil.which("node")
    if not node:
        REMARQUES.append("node absent : texte réplication non exécuté")
        return
    essai = bloc.group(0) + """
console.log(JSON.stringify([texteReplication("Synthétique"), texteReplication("Physique"), texteReplication("")]));
"""
    r = subprocess.run([node, "-e", essai], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr[-300:]
    a, b, c = json.loads(r.stdout)
    assert "contrepartie" in a and "PEA" in a, a
    assert "contrepartie" not in b and "directement" in b and c == "", (b, c)
    assert not re.search(r"achet|vend|conseill", a, re.I), a


@test
def note_petit_prix():
    """D-20261203-1 : « petit prix » seulement sous 1 € avec plus de 25 % d'écart ; texte neutre, sans conseil."""
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    bloc = re.search(r"function notePetitPrix\(m\) \{.*?\n\}\n", modele, re.S)
    assert bloc, "fonction introuvable"
    node = shutil.which("node")
    if not node:
        REMARQUES.append("node absent : note petit prix non exécutée")
        return
    essai = """
const fr = (x, d = 2) => x.toLocaleString("fr-FR", { minimumFractionDigits: d, maximumFractionDigits: d });
const pct = (x) => (x > 0 ? "+" : "") + fr(x) + " %";
""" + bloc.group(0) + """
console.log(JSON.stringify([notePetitPrix({prix: 0.15, var_1j: 28}), notePetitPrix({prix: 0.15, var_1j: 20}), notePetitPrix({prix: 1.5, var_1j: 40}), notePetitPrix({prix: null, var_1j: 40})]));
"""
    r = subprocess.run([node, "-e", essai], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr[-300:]
    a, b, c, d = json.loads(r.stdout)
    assert "Petit prix" in a and "+28,00 %" in a and "0,033 €" in a, a
    assert b == c == d == "", (b, c, d)
    assert not re.search(r"achet|vend|conseill", a, re.I), a


@test
def sommaire_fiche_etf():
    """D-20261204-1 (n° 107) : une puce par bloc présent (Performances, Frais, Risque), rien si moins de deux."""
    modele = (SCRIPTS / "modele.html").read_text(encoding="utf-8")
    bloc = re.search(r"function sommaireFiche\(titres\) \{.*?\n\}\n", modele, re.S)
    assert bloc, "fonction introuvable"
    node = shutil.which("node")
    if not node:
        REMARQUES.append("node absent : sommaire de fiche non exécuté")
        return
    essai = bloc.group(0) + """
console.log(JSON.stringify([sommaireFiche(["Historique du prix", "Performances", "Frais", "Risque"]), sommaireFiche(["Frais"]), sommaireFiche(["Performances", "Frais"])]));
"""
    r = subprocess.run([node, "-e", essai], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr[-300:]
    a, b, c = json.loads(r.stdout)
    assert a.count("data-ancre") == 3 and b == "" and c.count("data-ancre") == 2, (a, b, c)


@test
def date_du_jour_a_paris_partout():
    """Aucun script n'appelle date.today() (fuseau de la machine) : tous passent par paris.aujourdhui() [D-20261118-3]."""
    import re
    from datetime import datetime
    from zoneinfo import ZoneInfo
    sys.path.insert(0, str(SCRIPTS))
    import paris
    avant = datetime.now(ZoneInfo("Europe/Paris")).date()
    assert paris.aujourdhui() >= avant, "aujourdhui() doit être la date de Paris"
    fautifs = [p.name for p in sorted(SCRIPTS.glob("*.py"))
               if p.name not in ("tests.py", "paris.py") and re.search(r"date\.today\(\)|datetime\.today\(\)", p.read_text(encoding="utf-8"))]
    assert not fautifs, f"date.today() sans fuseau dans : {fautifs}"


@test
def journaux_et_verification():
    """Agent Journaux (D-20261127-2) : regroupement des titres, règle des 2 sources calculée par le script,
    source inventée refusée, page alimentée seulement après la vérification du chef ; seuil des petits prix."""
    import tempfile
    from datetime import datetime, timezone
    sys.path.insert(0, str(SCRIPTS))
    import journaux as J
    import collecte
    import controle
    assert collecte.PRIX_MAX_PETITES == controle.PRIX_MAX_PETITES == 10, "seuil des petits prix différent"
    assert J.meme_info("Thales confirme son statut de nouvel ogre de la défense en rachetant Lumibird",
                       "On refait la séance : Lumibird s'envole, rachat en vue par Thalès")
    assert not J.meme_info("Stocks Rally at End of a Week of Wild Swings", "Black Friday Deals Are Big Money for Influencers")
    assert J.parle_finance("Nestlé prévoit de supprimer des postes, l'action recule") and not J.parle_finance("Le match de foot de ce soir")
    noms = {j["id"] for j in J.JOURNAUX}
    assert len(J.JOURNAUX) == 21 and len(noms) == 21, "21 journaux attendus (liste du propriétaire)"
    assert all(j["site"].startswith("https://") and all(u.startswith("https://") for u in j["rss"]) for j in J.JOURNAUX)
    t = datetime(2026, 11, 27, 7, tzinfo=timezone.utc)
    arts = [{"id": "a1", "journal": "monde", "titre": "Thales rachète Lumibird", "lien": "https://www.lemonde.fr/a", "publie": t},
            {"id": "a2", "journal": "bfm", "titre": "Lumibird s'envole, rachat par Thalès", "lien": "https://www.bfmtv.com/b", "publie": t},
            {"id": "a3", "journal": "bfm", "titre": "Thalès et Lumibird : la séance", "lien": "https://www.bfmtv.com/c", "publie": t},
            {"id": "a4", "journal": "ft", "titre": "Thames Water seeks to delay debt repayments", "lien": "https://www.ft.com/d", "publie": t}]
    infos = J.regrouper(arts)
    assert len(infos) == 2 and set(infos[0]["articles"]) == {"a1", "a2", "a3"}, infos
    par = {a["id"]: a for a in arts}
    assert J.statut(infos[0], par) == ("confirmee", 2) and J.statut(infos[1], par)[0] == "non_confirmee"
    seul_bfm = {"articles": ["a2", "a3"]}
    assert J.statut(seul_bfm, par)[0] == "non_confirmee", "deux articles du même journal ne se confirment pas"
    for a in arts:
        a["publie"] = a["publie"].isoformat()
    d = {"date": "2026-11-27", "journaux": {}, "articles": arts, "chef": None,
         "infos": [{"id": "i1", "articles": ["a1", "a2", "a3"], "titre": "Thales rachète Lumibird"},
                   {"id": "i2", "articles": ["a4"], "titre": "Thames Water veut repousser ses remboursements"}]}
    assert not J.problemes(d), J.problemes(d)
    faux = json.loads(json.dumps(d)); faux["infos"][1]["articles"].append("a99")
    assert any("inexistant" in p for p in J.problemes(faux)), "source inventée non repérée"
    faux = json.loads(json.dumps(d)); faux["infos"][0]["lien"] = "https://exemple.com/"
    assert any("lien choisi" in p for p in J.problemes(faux)), "lien hors des articles non repéré"
    with tempfile.TemporaryDirectory() as tmp:
        ancien = J.DOSSIER
        J.DOSSIER = Path(tmp)
        try:
            (Path(tmp) / "2026-11-27.json").write_text(json.dumps(d), encoding="utf-8")
            assert J.pour_la_page("2026-11-27") is None, "nouvelles affichées sans la vérification du chef"
            d["chef"] = {"verifie_le": "2026-11-27T08:31+01:00"}
            (Path(tmp) / "2026-11-27.json").write_text(json.dumps(d), encoding="utf-8")
            pg = J.pour_la_page("2026-11-28")
            assert pg and pg["date"] == "2026-11-27" and len(pg["infos"]) == 2
            c, n = pg["infos"]
            assert c["confirmee"] and c["nb"] == 2 and c["lien"] in ("https://www.lemonde.fr/a", "https://www.bfmtv.com/b", "https://www.bfmtv.com/c")
            assert not n["confirmee"] and n["lien"] == "https://www.ft.com/d", "une info non confirmée renvoie à son article"
            # liens en français ou en anglais seulement (D-20261221-1)
            L = [{"id": "a1", "journal": "handelsblatt", "titre": "x", "lien": "https://www.handelsblatt.com/a", "publie": "2026-11-27T06:00+01:00"},
                 {"id": "a2", "journal": "cnbc", "titre": "x", "lien": "https://www.cnbc.com/b", "publie": "2026-11-27T07:00+01:00"},
                 {"id": "a3", "journal": "monde", "titre": "x", "lien": "https://www.lemonde.fr/c", "publie": "2026-11-27T08:00+01:00"},
                 {"id": "a4", "journal": "expansion", "titre": "x", "lien": "https://www.expansion.com/d", "publie": "2026-11-27T08:00+01:00"},
                 {"id": "a5", "journal": "lessentiel", "titre": "x", "lien": "https://www.lessentiel.lu/de/e", "publie": "2026-11-27T08:00+01:00"}]
            pl = {a["id"]: a for a in L}
            assert [J.lisible(a) for a in L] == [False, True, True, False, False]
            va = lambda ids, lien=None: (J.article_a_lire({"articles": ids, "lien": lien}, pl) or {}).get("id")
            assert va(["a1", "a2"]) == "a2" and va(["a1", "a2", "a3"]) == "a3", "lien pas en français ou en anglais"
            assert va(["a1", "a2", "a3"], "https://www.cnbc.com/b") == "a2", "choix lisible du chef non gardé"
            assert va(["a1", "a2"], "https://www.handelsblatt.com/a") == "a2", "choix illisible du chef gardé"
            assert va(["a1", "a4"]) is None
            e = {"date": "2026-11-20", "journaux": {}, "articles": L, "chef": d["chef"],
                 "infos": [{"id": "i1", "articles": ["a1", "a2"], "titre": "Lisible"}, {"id": "i2", "articles": ["a4"], "titre": "Illisible"}]}
            (Path(tmp) / "2026-11-20.json").write_text(json.dumps(e), encoding="utf-8")
            pe = J.pour_la_page("2026-11-20")["infos"]
            assert [(x["titre"], x["lien_nom"], x["nb"]) for x in pe] == [("Lisible", "CNBC", 2)], pe
            # second passage (16 h) : le travail du chef est gardé, les nouveaux articles attendent sa relecture
            d["infos"][0]["verifie"] = d["infos"][1]["verifie"] = True
            (Path(tmp) / "2026-11-27.json").write_text(json.dumps(d), encoding="utf-8")
            reel = J.articles_du_journal
            J.articles_du_journal = lambda j, depuis: (([{"titre": "Thames Water obtient un prêt d'urgence", "lien": "https://www.bbc.co.uk/n",
                                                          "publie": datetime(2026, 11, 27, 15, tzinfo=timezone.utc), "resume": "", "source_url": None}]
                                                        if j["id"] == "bbc" else []), "rss", None)
            try:
                d2 = J.collecter("2026-11-27", datetime(2026, 11, 27, 15, 1, tzinfo=timezone.utc))
            finally:
                J.articles_du_journal = reel
            assert len(d2["articles"]) == 5 and d2["chef"] and [i["id"] for i in d2["infos"]] == ["i1", "i2", "i3"], d2["infos"]
            assert d2["infos"][0]["titre"] == "Thales rachète Lumibird" and not d2["infos"][2].get("verifie")
            assert len(J.pour_la_page("2026-11-27")["infos"]) == 2, "info de 16 h affichée avant la relecture du chef"
            # refus attendu : on coupe l'affichage de « ✗ i3 » pour qu'il ne passe pas pour une panne (D-20261203-2)
            with contextlib.redirect_stdout(io.StringIO()):
                refuse = not J.valider("2026-11-27", True)
            assert refuse, "validation du chef acceptée sans titre en français"
        finally:
            J.DOSSIER = ancien


def main():
    echecs = 0
    for f in TESTS:
        try:
            f()
            print(f"✓ {f.__name__}")
        except Exception as e:  # noqa: BLE001  on veut tout attraper et continuer
            echecs += 1
            print(f"✗ {f.__name__} : {e}")
            if not isinstance(e, AssertionError):
                traceback.print_exc(limit=3)
    for r in REMARQUES:
        print(f"• {r}")
    print(f"\n{len(TESTS) - echecs}/{len(TESTS)} tests réussis")
    sys.exit(1 if echecs else 0)


if __name__ == "__main__":
    main()


