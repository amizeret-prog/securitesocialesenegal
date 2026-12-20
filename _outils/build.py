# -*- coding: utf-8 -*-
"""Construit securitesocialesenegal.com."""
import json, os, re, shutil, html as H
from gabarit import *  # noqa
import gabarit as S
from code_plan import PAGES, ARTICLES, page_de, lien, autoliens
import fiches_cotisations, fiches_at, fiches_prestations
from outils_quiz import OUTILS, QUIZ
import annuaire

FICHES = fiches_cotisations.FICHES + fiches_at.FICHES + fiches_prestations.FICHES
PAR_SLUG = {f["slug"]: f for f in FICHES}
OUTIL_SLUG = {o["slug"]: o for o in OUTILS}
INDEX = []
SITEMAP = []

def refs(texte):
    """Numéros d'articles du Code cités dans un texte, plages comprises (hors Code du travail)."""
    out = set()
    for m in re.finditer(r"(?:art\.|articles?) ((?:\d+(?:\s?,\s?|\set\s|\sà\s)?)+)", texte):
        avant = texte[max(0, m.start() - 40):m.start()]
        if re.search(r"(Code du travail|CCNI|CGI)[^.;()]{0,30}$", avant):
            continue
        seg = m.group(1)
        for a, b in re.findall(r"(\d+)\sà\s(\d+)", seg):
            out.update(range(int(a), int(b) + 1))
        out.update(int(x) for x in re.findall(r"\d+", seg))
    return {x for x in out if 1 <= x <= 326}


REFS = {f["slug"]: refs(f["arts"] + " " + f["corps"] + " " + f["essentiel"] + " " + " ".join(r for _, r in f["faq"]) + " " + " ".join(t for t, _ in f["sources"])) for f in FICHES}
REFS_ARTS = {f["slug"]: refs(f["arts"]) for f in FICHES}



def plain(s):
    return re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def mots(s):
    return len(plain(s).split())


# Pages modifiées après la dernière mise à jour générale (MAJ_ISO) : leur date exacte part dans le sitemap pour que Google les revisite.
MODIFIEES = {"/": "2026-12-20", annuaire.CHEMIN: "2026-12-20", **{"/fiches/%s/" % x: "2026-12-20" for x in annuaire.FICHES_LIEES}}


def sm(chemin, prio="0.7"):
    SITEMAP.append((chemin, prio))


# ----------------------------------------------------------------- fiches
STATUT_SRC = {"jo": ("ok", "Texte du Journal officiel n° 7932, lu article par article"),
              "jo_ct": ("ok", "Texte du Journal officiel n° 7931, lu article par article"),
              "secondaire": ("attente", "Source secondaire, à confirmer sur le texte officiel")}


def statut_src(t, s):
    """Le Code du travail est publié au JO n° 7931, le Code de la sécurité sociale au JO n° 7932."""
    if s == "jo" and "Code du travail" in t:
        return "jo_ct"
    return s


def carte_fiche(f):
    return '<a href="/fiches/%s/"><small>%s</small>%s</a>' % (f["slug"], THEME_NOM[f["theme"]], e(f["court"]))


def fiche_page(f):
    chemin = "/fiches/%s/" % f["slug"]
    corps = autoliens(f["corps"])
    h2s = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', corps)
    minutes = max(2, round((mots(f["corps"]) + mots(f["essentiel"])) / 200))
    etq = etiquette(e(f["arts"]), "art")
    etq += etiquette("Lu au Journal officiel", "ok") if f["statut"] == "ok" else etiquette("Certains points attendent un texte d'application", "attente")
    etq += etiquette("Mis à jour le " + MAJ, "cal") + etiquette("%d min de lecture" % minutes, "livre")
    fil = [("/themes/%s/" % f["theme"], THEME_NOM[f["theme"]]), (chemin, e(f["court"]))]
    faq = "".join("<details><summary>%s</summary><p>%s</p></details>" % (e(q), autoliens(e(r))) for q, r in f["faq"])
    sources = "".join('<li><span>%s</span><span class="etiquette etiquette-%s">%s</span></li>' % (e(t), STATUT_SRC[statut_src(t, s)][0], STATUT_SRC[statut_src(t, s)][1]) for t, s in f["sources"])
    voir = "".join(carte_fiche(PAR_SLUG[v]) for v in f["voir"] if v in PAR_SLUG)
    outil = OUTIL_SLUG.get(f.get("outil"))
    outil_bloc = ('<div class="outil-lien"><p>%s %s</p><a class="bouton" href="/outils/%s/">Ouvrir le calculateur</a></div>' % (ICONES["calc"], e(outil["h1"]), outil["slug"])) if outil else ""
    mini = ('<a class="mini-outil" href="/outils/%s/"><span class="rond">%s</span>%s</a>' % (outil["slug"], ICONES["calc"], e(outil["court"]))) if outil else ""
    sommaire = "".join('<li><a href="#%s">%s</a></li>' % (i, t) for i, t in h2s) + '<li><a href="#faq">Questions fréquentes</a></li><li><a href="#sources">Sources</a></li>'
    depuis = "fiche-" + f["slug"]
    employeur = f["theme"] in ("cotisations-et-declarations", "controle-et-litiges", "accidents-du-travail")
    main = bandeau(fil, e(f["h1"]), etq)
    main += '\n<div class="conteneur grille-fiche">\n<article class="article">\n'
    main += '<section class="essentiel"><b>%s L\'essentiel en 30 secondes</b><p>%s</p></section>\n' % (ICONES["eclair"], autoliens(e(f["essentiel"])))
    if employeur:
        main += yoon_bande(chemin) + "\n"
    main += corps + "\n" + outil_bloc + "\n"
    if f["slug"] in annuaire.FICHES_LIEES:
        main += annuaire.lien_fiche() + "\n"
    main += (yoon_aside(chemin) if employeur else kj_aside(chemin)) + "\n"
    main += '<section class="faq"><h2 id="faq">Questions fréquentes</h2>%s</section>\n' % faq
    main += alertes(depuis) + "\n"
    main += '<section><h2 id="sources">Sources</h2><ul class="sources">%s</ul></section>\n' % sources
    main += '<section><h2>Voir aussi</h2><div class="voir">%s</div></section>\n' % voir
    main += partage(f["h1"], chemin, depuis) + "\n" + avertissement() + "\n</article>\n"
    main += '<aside class="cote"><div class="cote-colle"><nav class="sommaire" aria-label="Sommaire"><b>Dans cette fiche</b><ol>%s</ol></nav>%s' % (sommaire, mini)
    main += '<div class="yoon-cote"><p class="yoon-sur">%sYoon RH</p><strong>Des dossiers propres avant chaque déclaration</strong><p class="yoon-cote-prix">30 jours d\'essai complet, sans carte</p><a class="yoon-btn" href="%s" rel="noopener">Créer mon espace %s</a></div>' % (YOON_LOGO, e(utm("https://yoonrh.com/gestion?espace=reel", "yoon-cote", chemin)), ICONES["fleche"])
    main += "</div></aside>\n</div>"
    jsonld = [
        {"@context": "https://schema.org", "@type": "Article", "headline": f["h1"], "description": f["desc"], "dateModified": MAJ_ISO, "datePublished": MAJ_ISO,
         "inLanguage": "fr-SN", "mainEntityOfPage": DOMAINE + chemin, "image": DOMAINE + "/og/%s.png" % f["slug"], "author": ORG, "publisher": ORG,
         "about": {"@type": "Legislation", "name": "Code de la sécurité sociale (loi n° 2026-19 du 3 septembre 2026)", "legislationIdentifier": "Loi n° 2026-19"}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in f["faq"]]},
        fil_jsonld(fil),
    ]
    page(chemin, f["title"], f["desc"], main, og="og/%s.png" % f["slug"], jsonld=jsonld, type_og="article")
    INDEX.append({"t": f["court"] if len(f["court"]) > 30 else f["h1"], "u": chemin, "y": "fiche", "l": THEME_NOM[f["theme"]],
                  "k": f["title"] + " " + f["arts"] + " " + " ".join(q for q, _ in f["faq"]), "r": plain(f["essentiel"])[:260]})
    sm(chemin, "0.8")


# ----------------------------------------------------------------- thèmes
def theme_pages():
    for slug, nom, ic, intro in THEMES:
        chemin = "/themes/%s/" % slug
        fs = [f for f in FICHES if f["theme"] == slug]
        cartes = "".join('<a class="carte" href="/fiches/%s/"><span class="rond">%s</span><strong>%s</strong><span>%s</span><span class="plus">Lire la fiche</span></a>' % (f["slug"], ICONES[ic], e(f["h1"]), e(plain(f["essentiel"])[:150] + "…")) for f in fs)
        outs = [OUTIL_SLUG[f["outil"]] for f in fs if f.get("outil")]
        vus = []
        for o in outs:
            if o not in vus:
                vus.append(o)
        o_html = "".join('<a class="carte carte-outil" href="/outils/%s/"><span class="rond">%s</span><strong>%s</strong><span>%s</span><span class="plus">Calculer</span></a>' % (o["slug"], ICONES["calc"], e(o["court"]), e(o["desc"][:140] + "…")) for o in vus)
        main = bandeau([(chemin, nom)], nom, etiquette("%d fiches" % len(fs), "livre"), e(intro))
        main += '<div class="conteneur page-simple"><div class="cartes">%s</div>' % cartes
        if o_html:
            main += "<h2>Les calculateurs de ce thème</h2><div class=\"cartes\">%s</div>" % o_html
        main += yoon_aside(chemin) + (kj_aside(chemin) if slug in ("accidents-du-travail", "cotisations-et-declarations") else "") + alertes("theme-" + slug) + "</div>"
        page(chemin, nom + " : fiches pratiques à jour du Code de la sécurité sociale 2026", intro, main, jsonld=[fil_jsonld([(chemin, nom)])])
        INDEX.append({"t": nom, "u": chemin, "y": "theme", "l": "Thème", "k": intro, "r": intro})
        sm(chemin, "0.6")


def fiches_index():
    chemin = "/fiches/"
    blocs = ""
    for slug, nom, ic, intro in THEMES:
        fs = [f for f in FICHES if f["theme"] == slug]
        blocs += '<h2 id="%s">%s</h2><p>%s</p><div class="voir">%s</div>' % (slug, nom, e(intro), "".join(carte_fiche(f) for f in fs))
    main = bandeau([(chemin, "Fiches")], "Toutes les fiches pratiques", etiquette("%d fiches" % len(FICHES), "livre") + etiquette("Sourcées au Journal officiel", "ok"),
                   "Chaque fiche part du texte publié au Journal officiel n° 7932 et renvoie, pour chaque règle, à l'article du Code.")
    main += '<div class="conteneur page-simple">%s<div class="prose">%s</div>%s</div>' % (yoon_bande(chemin), blocs, yoon_aside(chemin))
    page(chemin, "Fiches pratiques sécurité sociale Sénégal : cotisations, accidents du travail, retraite, IPM", "Toutes les fiches pratiques sur le Code de la sécurité sociale 2026 au Sénégal, classées par thème.", main)
    sm(chemin, "0.8")


# ----------------------------------------------------------------- Code
def bloc_html(b):
    t = e(H.unescape(b[1])) if "<b>" not in b[1] else b[1]
    return t


def article_html(n):
    a = ARTICLES[n]
    out, liste = [], []
    for b in a["blocs"]:
        if b[0] in ("li", "li2"):
            liste.append("<li>%s</li>" % bloc_html(b))
        else:
            if liste:
                out.append("<ul>%s</ul>" % "".join(liste)); liste = []
            out.append("<p>%s</p>" % bloc_html(b))
    if liste:
        out.append("<ul>%s</ul>" % "".join(liste))
    corps = "".join(out)
    # renvois internes « article 139 du présent Code »
    corps = re.sub(r"(articles? )(\d+)( (?:à|et) )(\d+)( du présent Code)", lambda m: m.group(1) + lien(int(m.group(2)), m.group(2)) + m.group(3) + lien(int(m.group(4)), m.group(4)) + m.group(5), corps)
    corps = re.sub(r"(article )(\d+)( du présent Code)", lambda m: m.group(1) + lien(int(m.group(2)), m.group(2)) + m.group(3), corps)
    titre = "Article premier" if n == 1 else "Article %d" % n
    lie = sorted([f for f in FICHES if n in REFS[f["slug"]]], key=lambda f: (n not in REFS_ARTS[f["slug"]], f["slug"]))
    fiches = ""
    if lie:
        fiches = '<p class="art-fiches">Expliqué dans : %s</p>' % ", ".join('<a href="/fiches/%s/">%s</a>' % (f["slug"], e(f["court"])) for f in lie[:4])
    return '<section class="article-code" id="article-%d"><h3><a href="#article-%d">%s</a> <span>%s</span></h3>%s%s</section>' % (n, n, titre, e(a["titre"]), corps, fiches)


def code_pages():
    racine = "/code-securite-sociale/"
    liste = ""
    for p in PAGES:
        liste += '<a class="carte" href="%s%s/"><span class="rond">%s</span><strong>%s</strong><span>Articles %d à %d. %s</span><span class="plus">Lire</span></a>' % (racine, p[0], ICONES["livre"], e(p[1]), p[3], p[4], e(p[5]))
    main = bandeau([(racine, "Le Code article par article")], "Le Code de la sécurité sociale, article par article",
                   etiquette("Loi n° 2026-19 du 3 septembre 2026", "art") + etiquette("326 articles", "livre") + etiquette("JO n° 7932 du 18 septembre 2026", "ok"),
                   "Le texte intégral de la loi n° 2026-19 portant Code de la sécurité sociale, découpé par titre et chapitre, avec un lien direct vers chaque article et vers les fiches qui l'expliquent.")
    main += '<div class="conteneur page-simple"><form class="cherche cherche-code" action="/recherche/" method="get" role="search"><label for="q-code">Aller à un article ou chercher un mot</label><div class="cherche-ligne"><input id="q-code" name="q" type="search" placeholder="Ex. : article 90, contrainte, réversion"><button type="submit">Chercher</button></div></form>'
    main += '<p class="encart">Texte reproduit d\'après le Journal officiel n° 7932 du 18 septembre 2026 (numéro spécial, pages 1675 à 1719), extrait et relu par nos soins. Seule la version publiée au Journal officiel fait foi. Les intitulés des titres sont abrégés pour la lecture.</p>'
    main += '<div class="cartes">%s</div>' % liste
    main += yoon_aside(racine) + alertes("code") + "</div>"
    page(racine, "Code de la sécurité sociale du Sénégal 2026 : texte intégral article par article", "Texte intégral de la loi n° 2026-19 du 3 septembre 2026 portant Code de la sécurité sociale du Sénégal, 326 articles, avec liens vers les fiches pratiques.", main,
         jsonld=[{"@context": "https://schema.org", "@type": "Legislation", "name": "Code de la sécurité sociale", "legislationIdentifier": "Loi n° 2026-19", "legislationDate": "2026-09-03", "legislationJurisdiction": "SN", "inLanguage": "fr"}])
    sm(racine, "0.9")
    INDEX.append({"t": "Code de la sécurité sociale : texte intégral", "u": racine, "y": "code", "l": "Texte officiel", "k": "code loi 2026-19 texte integral articles journal officiel 7932", "r": "Les 326 articles de la loi n° 2026-19."})
    code_idx = []
    for i, p in enumerate(PAGES):
        chemin = racine + p[0] + "/"
        arts = "".join(article_html(n) for n in range(p[3], p[4] + 1))
        nav = '<nav class="code-nav">%s%s</nav>' % (
            ('<a href="%s%s/">‹ %s</a>' % (racine, PAGES[i - 1][0], e(PAGES[i - 1][1]))) if i else "<span></span>",
            ('<a href="%s%s/">%s ›</a>' % (racine, PAGES[i + 1][0], e(PAGES[i + 1][1]))) if i < len(PAGES) - 1 else "")
        sommaire = "".join('<li><a href="#article-%d"><b>%d</b> %s</a></li>' % (n, n, e(ARTICLES[n]["titre"])) for n in range(p[3], p[4] + 1))
        fil = [(racine, "Le Code"), (chemin, e(p[1]))]
        main = bandeau(fil, e(p[2]), etiquette("Articles %d à %d" % (p[3], p[4]), "art") + etiquette("Texte du JO n° 7932", "ok"), e(p[5]))
        main += '<div class="conteneur grille-fiche"><article class="article code-texte">%s%s%s%s<p class="avertissement">Texte reproduit d\'après le Journal officiel n° 7932 du 18 septembre 2026. Seule la version publiée fait foi. Une coquille ? <a href="/poser-une-question/?depuis=code-%s">Signalez-la</a>.</p>%s</article>' % (yoon_bande(chemin, "Employeur : ces règles s'appliquent à vos salariés"), nav, arts, nav, p[0], yoon_aside(chemin))
        main += '<aside class="cote"><div class="cote-colle"><nav class="sommaire sommaire-code" aria-label="Articles"><b>Articles de cette partie</b><ol>%s</ol></nav></div></aside></div>' % sommaire
        page(chemin, "Code de la sécurité sociale Sénégal, %s (art. %d à %d)" % (p[1], p[3], p[4]), "Texte intégral des articles %d à %d du Code de la sécurité sociale du Sénégal (loi n° 2026-19) : %s" % (p[3], p[4], p[5]), main,
             jsonld=[fil_jsonld(fil)])
        sm(chemin, "0.6")
        for n in range(p[3], p[4] + 1):
            a = ARTICLES[n]
            texte = plain(" ".join(b[1] for b in a["blocs"]))
            code_idx.append({"t": "Article %d : %s" % (n, a["titre"]), "u": "%s#article-%d" % (chemin, n), "y": "article", "n": n, "l": "Code, " + p[1], "k": a["titre"], "r": texte[:400]})
    with open(os.path.join(SORTIE, "assets", "code-index.js"), "w", encoding="utf-8") as fh:
        fh.write("window.SSN_CODE=" + json.dumps(code_idx, ensure_ascii=False, separators=(",", ":")) + ";")


# ----------------------------------------------------------------- textes d'application
TEXTES = [
 ("Cotisations et recouvrement", [
  (74, "Arrêté", "Taux maximaux et minimaux par catégorie de risque ; taux accidents du travail par secteur ; assiettes forfaitaires"),
  (75, "Arrêté", "Répartition employeur et salarié des cotisations non fixée par le Code, notamment soins médicaux (la retraite est déjà répartie à 60 % et 40 % par les art. 212 et 245)"),
  (19, "Décret", "Composition du conseil d'administration des institutions d'assurance maladie obligatoire (IPM)"),
  (91, "Arrêté", "Plafonds de cotisation, notamment pour les salariés à plusieurs employeurs"),
  (87, "Décret", "Seuils et modalités des mécanismes simplifiés pour les très petites entreprises"),
  (94, "Décret", "Prestations des travailleurs occasionnels"),
  (99, "Arrêté", "Base forfaitaire des cotisations accidents du travail des élèves et apprenants"),
  (96, "Arrêté conjoint", "Revalorisation des prestations du régime général"),
  (309, "Décret", "Liste des manquements passibles d'amende administrative et montants"),
 ]),
 ("Accidents du travail et maladies professionnelles", [
  (101, "Arrêté conjoint", "Tableau des maladies professionnelles"),
  (109, "Arrêté", "Prise en charge administrative et médicale de la maladie professionnelle"),
  (127, "Arrêté", "Taux de réduction de la rente en cas de faute de la victime"),
  (146, "Arrêté", "Règles de calcul et de liquidation des rentes, y compris apprentis et stagiaires"),
  (147, "Arrêté conjoint", "Revalorisation des rentes"),
  (151, "Arrêté", "Rentes des ayants droit : attribution, calcul, partage"),
  (153, "Arrêté", "Modalités de paiement des rentes"),
  (167, "Arrêté interministériel", "Tarifs de responsabilité des soins"),
  (175, "Décret", "Pourcentage d'emplois réservés aux mutilés du travail"),
  (183, "Arrêté", "Remboursement des frais de déplacement"),
  (191, "Décret", "Fonds de prévention des risques professionnels"),
  (192, "Décret", "Mesures de prévention des risques professionnels"),
 ]),
 ("Prestations familiales", [
  (198, "Décret", "Taux de base des prestations familiales"),
  (204, "Décret", "Attribution, suspension et extinction des prestations en espèces"),
  (205, "Décret", "Prestations en nature"),
  (206, "Décret", "Dotation du fonds d'action sanitaire, sociale et familiale"),
 ]),
 ("Retraite, invalidité, survivants", [
  (213, "Décret", "Âge d'ouverture du droit à pension, coefficient d'anticipation, report éventuel"),
  (214, "Décret", "Critères de pénibilité ouvrant la retraite anticipée sans abattement"),
  (215, "Décret", "Aménagements éventuels du délai de stage"),
  (211, "Décret", "Emplois exclus des points de bonification pour ajournement"),
  (216, "Décret", "Formalités de la demande et calcul de la pension"),
  (219, "Décret", "Montant de la pension minimale"),
  (220, "Décret", "Allocation unique de vieillesse"),
  (223, "Décret", "Attribution et montant de la pension d'invalidité"),
  (225, "Décret", "Majoration pour tierce personne de la pension d'invalidité"),
  (227, "Décret", "Attribution et niveau de la pension de réversion"),
  (229, "Décret", "Aménagement des âges d'ouverture de la pension de veuve"),
  (232, "Décret", "Aménagement des âges d'ouverture de la pension de veuf"),
  (230, "Décret", "Calcul des pensions de veuve, de veuf et d'orphelin"),
  (238, "Décret", "Réduction proportionnelle des pensions de survivants"),
  (249, "Décret", "Allocation unique complémentaire"),
  (69, "Décret", "Coordination avec les régimes des fonctionnaires pour totaliser les années de service"),
 ]),
 ("Indépendants, diaspora, assurance maladie", [
  (254, "Décret", "Prestations du régime des travailleurs indépendants"),
  (258, "Décret", "Affiliation et immatriculation des indépendants"),
  (257, "Décret", "Affiliation volontaire des Sénégalais de l'extérieur à la retraite"),
  (267, "Décret", "Seuils et gestion des mécanismes simplifiés de soins des très petites entreprises"),
  (284, "Décret", "Conditions d'admission à l'assistance médicale"),
  (268, "Décret", "Mise en œuvre de l'assurance maladie obligatoire des salariés"),
  (270, "Arrêté", "Institution interentreprises des travailleurs non permanents"),
  (271, "Décret", "Délai de stage de l'assurance maladie"),
  (273, "Décret", "Modalités de prise en charge des soins"),
  (274, "Arrêté", "Liste détaillée des exclusions"),
  (265, "Décret", "Conventionnement des prestataires de soins"),
  (276, "Décret", "Fonds de garantie des IPM"),
  (279, "Décret", "Assurance maladie des indépendants"),
  (286, "Décret", "Paquet de services de l'assistance médicale"),
 ]),
]


def textes_page():
    chemin = "/textes-d-application/"
    total = sum(len(l) for _, l in TEXTES)
    blocs = ""
    for cat, l in TEXTES:
        rows = "".join("<tr><td>%s</td><td>%s</td><td>%s</td><td><span class=\"etiquette etiquette-attente\">Attendu</span></td></tr>" % (lien(n, "Art. %d" % n), t, e(o)) for n, t, o in l)
        blocs += '<h2 id="%s">%s</h2><div class="table-defile"><table><thead><tr><th>Article</th><th>Texte</th><th>Ce qu\'il fixera</th><th>État</th></tr></thead><tbody>%s</tbody></table></div>' % (re.sub(r"[^a-z]+", "-", plain(cat).lower().encode("ascii", "ignore").decode()).strip("-"), cat, rows)
    main = bandeau([(chemin, "Textes d'application")], "Les textes d'application attendus du Code de la sécurité sociale",
                   etiquette("%d textes suivis" % total, "livre") + etiquette("Mis à jour le " + MAJ, "cal"),
                   "Le Code renvoie de nombreux points à des décrets et arrêtés. Voici ceux qui changeront la pratique, article par article. Chaque parution sera ajoutée ici le jour même.")
    main += '<div class="conteneur page-simple"><div class="prose">'
    main += "<p>À la date de mise à jour, nous n'avons identifié aucun décret ni arrêté pris en application de la loi n° 2026-19. Contrairement au Code du travail, le Code de la sécurité sociale ne contient pas de disposition générale maintenant les anciens règlements ; il préserve les procédures en cours et les droits acquis (art. 325). En pratique, les institutions continuent d'appliquer leurs taux, plafonds et barèmes en vigueur.</p>"
    main += autoliens(blocs)
    main += alertes("textes-application", "Soyez prévenu le jour où chacun de ces textes paraît.")
    main += '<div data-gx-alertes data-titre="Recevez chaque décret et arrêté du Code de la sécurité sociale, expliqué, le jour de sa parution"></div>'
    main += "</div></div>"
    page(chemin, "Décrets et arrêtés d'application du Code de la sécurité sociale 2026 (Sénégal)", "Liste des %d décrets et arrêtés attendus pour appliquer le Code de la sécurité sociale 2026 : taux, rentes, âge de la retraite, pénibilité, IPM, indépendants." % total, main)
    sm(chemin, "0.8")
    INDEX.append({"t": "Textes d'application attendus", "u": chemin, "y": "page", "l": "Veille", "k": "decret arrete application textes attendus veille", "r": "Les décrets et arrêtés attendus, article par article."})
    return total


# ----------------------------------------------------------------- outils
def outils_pages():
    racine = "/outils/"
    cartes = "".join('<a class="carte carte-outil" href="%s%s/"><span class="rond">%s</span><strong>%s</strong><span>%s</span><span class="plus">Calculer</span></a>' % (racine, o["slug"], ICONES.get(o["icone"], ICONES["calc"]), e(o["court"]), e(o["desc"][:150] + "…")) for o in OUTILS)
    main = bandeau([(racine, "Calculateurs")], "Calculateurs de la sécurité sociale", etiquette("%d calculateurs gratuits" % len(OUTILS), "ok") + etiquette("Aucune donnée enregistrée", "ok"),
                   "Cotisations, majorations, échéances, délais d'accident du travail, indemnités journalières, allocations familiales, retraite et réversion : chaque calcul cite l'article qu'il applique.")
    main += '<div class="conteneur page-simple"><div class="cartes">%s</div>%s%s</div>' % (cartes, yoon_aside(racine), alertes("outils"))
    page(racine, "Calculateurs sécurité sociale Sénégal : cotisations, accident du travail, retraite", "Calculateurs gratuits à jour du Code de la sécurité sociale 2026 : cotisations IPRES CSS IPM, majorations, indemnités journalières, retraite, réversion.", main)
    sm(racine, "0.8")
    for o in OUTILS:
        chemin = racine + o["slug"] + "/"
        fil = [(racine, "Calculateurs"), (chemin, e(o["court"]))]
        form = ('<form class="calc" data-calc="%s" novalidate><div class="calc-champs">%s<button class="bouton" type="submit">%s Calculer</button></div>'
                '<div class="calc-res"><div class="resultat" aria-live="polite"><div class="attente">%s<span>Remplissez les champs puis cliquez sur « Calculer ». Le résultat se met ensuite à jour en direct.</span></div></div></div></form>') % (o["calc"], o["champs"], ICONES["calc"], ICONES["calc"])
        autres = "".join('<a class="carte carte-outil" href="%s%s/"><span class="rond">%s</span><strong>%s</strong><span>%s</span><span class="plus">Calculer</span></a>' % (racine, x["slug"], ICONES.get(x["icone"], ICONES["calc"]), e(x["court"]), e(x["desc"][:110] + "…")) for x in OUTILS if x is not o)
        fiche = PAR_SLUG[o["fiche"]]
        main = bandeau(fil, e(o["h1"]), etiquette("Gratuit, aucune donnée enregistrée", "ok"), e(o["chapo"]))
        main += '<div class="conteneur page-simple">' + form
        main += (yoon_aside(chemin) if o["calc"] in ("cotisations", "majorations", "echeances", "delaisat", "ijat") else kj_aside(chemin) + yoon_aside(chemin))
        main += '<div class="prose"><h2>Ce qu\'il faut savoir</h2>%s<p><a class="lien-fleche" href="/fiches/%s/">Lire la fiche complète : %s %s</a></p><p class="avertissement">Base juridique : %s Estimation indicative, à jour au %s.</p></div>' % (autoliens(o["savoir"]), fiche["slug"], e(fiche["court"]), ICONES["fleche"], autoliens(e(o["base"])), MAJ)
        main += "<h2>Les autres calculateurs</h2><div class=\"cartes\">%s</div></div>" % autres
        jsonld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": o["h1"], "applicationCategory": "FinanceApplication", "operatingSystem": "Web", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "XOF"}, "description": o["desc"]}, fil_jsonld(fil)]
        page(chemin, o["title"], o["desc"], main, jsonld=jsonld)
        sm(chemin, "0.8")
        INDEX.append({"t": o["h1"], "u": chemin, "y": "outil", "l": "Calculateur", "k": o["title"] + " calcul calculer simulateur", "r": o["desc"]})


# ----------------------------------------------------------------- quiz
def quiz_pages():
    racine = "/quiz/"
    cartes = "".join('<a class="carte" href="%s%s/"><span class="rond">%s</span><strong>%s</strong><span>%s</span><span class="plus">Jouer</span></a>' % (racine, q["slug"], ICONES["question"], e(q["h1"]), "%d questions. %s" % (len(q["q"]), e(q["chapo"]))) for q in QUIZ)
    main = bandeau([(racine, "Quiz")], "Quiz sur la sécurité sociale", etiquette("%d quiz" % len(QUIZ), "livre") + etiquette("Réponses expliquées", "ok"), "Testez vos connaissances et celles de vos équipes. Chaque réponse cite l'article du Code et renvoie à la fiche.")
    main += '<div class="conteneur page-simple"><div class="cartes">%s</div>%s</div>' % (cartes, yoon_aside(racine))
    page(racine, "Quiz sécurité sociale Sénégal : Code 2026, accident du travail, obligations de l'employeur", "Quiz gratuits sur le Code de la sécurité sociale 2026 au Sénégal, réponses expliquées.", main)
    sm(racine, "0.6")
    for q in QUIZ:
        chemin = racine + q["slug"] + "/"
        fil = [(racine, "Quiz"), (chemin, e(q["court"]))]
        qs = ""
        for i, (question, choix, bonne, expl, fiche) in enumerate(q["q"], 1):
            qs += '<section class="quiz-q" data-bonne="%d"><h2><span>%d</span>%s</h2><ol>%s</ol>\n<p class="explication" hidden><strong>Réponse : %s.</strong> %s <a href="/fiches/%s/">Lire la fiche</a></p></section>' % (
                bonne, i, e(question), "".join('<li><button type="button">%s</button></li>' % e(c) for c in choix), e(choix[bonne]), autoliens(e(expl)), fiche)
        main = bandeau(fil, e(q["h1"]), etiquette("%d questions" % len(q["q"]), "livre") + etiquette("Réponses expliquées"), e(q["chapo"]))
        main += '<div class="conteneur page-simple"><div class="prose"><div data-quiz><div class="quiz-prog"><div class="rail"><i></i></div><p class="score" aria-live="polite"></p></div>%s</div>' % qs
        main += yoon_aside(chemin) + kj_aside(chemin) + alertes("quiz-" + q["slug"]) + partage(q["h1"], chemin, "quiz-" + q["slug"]) + "</div></div>"
        page(chemin, q["h1"], q["desc"], main, jsonld=[fil_jsonld(fil)])
        sm(chemin, "0.6")
        INDEX.append({"t": q["h1"], "u": chemin, "y": "quiz", "l": "Quiz", "k": q["desc"], "r": q["chapo"]})


# ----------------------------------------------------------------- nouveau Code
NOUVEAUTES = [
 ("Un Code unique pour toute la sécurité sociale", "La loi n° 2026-19 remplace la loi n° 73-37 du 31 juillet 1973 portant Code de la sécurité sociale et la loi n° 75-50 du 3 avril 1975 relative aux institutions de prévoyance sociale (art. 326). Elle réunit en 326 articles accidents du travail, prestations familiales, retraite, invalidité, survivants et assurance maladie.", "institutions-prevoyance-sociale-gouvernance"),
 ("L'assurance maladie obligatoire pour tout employeur", "L'affiliation des salariés à une institution d'assurance maladie est obligatoire quel que soit l'effectif ; à défaut, l'employeur paie tous les frais médicaux du salarié et de sa famille (art. 268). Une institution interentreprises couvre les non permanents (art. 270).", "ipm-assurance-maladie-obligatoire-salaries"),
 ("Un régime obligatoire pour les indépendants", "Commerçants, artisans, professions libérales, agriculteurs, transporteurs, pêcheurs, artistes et mandataires non salariés relèvent d'un régime obligatoire couvrant maladie, retraite, famille et accidents du travail (art. 254 et 256). Les conditions seront fixées par décret (art. 254 et 258) ; aucun n'est paru à la date de mise à jour.", "travailleurs-independants-securite-sociale"),
 ("La diaspora peut cotiser pour sa retraite", "Le Sénégalais établi à l'étranger sans couverture dans son pays d'accueil peut s'affilier volontairement à la branche retraite du régime des indépendants (art. 257). Les conditions seront fixées par décret (art. 257) ; aucun n'est paru à la date de mise à jour.", "senegalais-exterieur-etrangers-securite-sociale"),
 ("Stagiaires, élèves et apprentis couverts contre les accidents du travail", "La couverture s'étend aux apprentis, stagiaires, élèves de la formation professionnelle et détenus sous contrat ; la structure qui encadre l'activité les affilie (art. 99).", "apprentis-stagiaires-occasionnels-securite-sociale"),
 ("Le silence de la caisse vaut prise en charge", "Sans décision dans les soixante jours francs de la réception de la déclaration, la prise en charge de l'accident devient obligatoire (art. 112). Pour les soins complémentaires, le silence de quinze jours vaut accord (art. 117).", "reconnaissance-accident-enquete-60-jours"),
 ("Les maladies hors tableau peuvent être reconnues", "Une maladie non inscrite au tableau est présumée professionnelle si elle est essentiellement et directement causée par le travail habituel, après avis d'un comité médical en quatre-vingt-dix jours (art. 102).", "maladie-professionnelle-reconnaissance"),
 ("La faute inexcusable répartie entre utilisateur, intérim et sous-traitant", "La majoration due à la victime pèse sur l'entreprise responsable : utilisatrice, de travail temporaire ou extérieure (art. 128).", "faute-inexcusable-faute-victime-tiers"),
 ("Des règles de recouvrement complètes et datées", "Mise en demeure avec trente jours francs, contrainte, opposition en quinze jours francs avec caution de la moitié de la créance, taxation d'office sur la dernière déclaration majorée de 70 % (ou, à défaut de toute déclaration, sur les salaires de la profession), annulée si la caisse ne répond pas dans les trente jours francs à une contestation formée dans les quinze jours francs (art. 321 et 323), pénalité de 1 % par jour pour défaut de déclaration (art. 297 à 324).", "mise-en-demeure-contrainte-opposition"),
 ("Une gouvernance resserrée des caisses", "Conseil tripartite de quatorze membres, sauf pour les IPM dont la composition est fixée par décret (art. 19), directeur général nommé pour cinq ans après appel à candidatures et lié par un contrat de performance, études actuarielles tous les cinq ans, procédures dématérialisables (art. 19, 44, 45, 70 et 86).", "institutions-prevoyance-sociale-gouvernance"),
]


def nouveau_code_page():
    chemin = "/nouveau-code-securite-sociale-2026/"
    blocs = "".join('<h2 id="n%d">%d. %s</h2><p>%s</p><p><a class="lien-fleche" href="/fiches/%s/">Lire la fiche %s</a></p>' % (i, i, e(t), autoliens(e(x)), s, ICONES["fleche"]) for i, (t, x, s) in enumerate(NOUVEAUTES, 1))
    tableau = ""
    for slug, nom, ic, intro in THEMES:
        fs = [f for f in FICHES if f["theme"] == slug]
        tableau += "<tr><td><a href=\"/themes/%s/\">%s</a></td><td>%s</td></tr>" % (slug, nom, ", ".join('<a href="/fiches/%s/">%s</a>' % (f["slug"], e(f["court"])) for f in fs))
    main = bandeau([(chemin, "Nouveau Code 2026")], "Nouveau Code de la sécurité sociale 2026 : ce qui change",
                   etiquette("Loi n° 2026-19 du 3 septembre 2026", "art") + etiquette("JO n° 7932 du 18 septembre 2026", "ok") + etiquette("Mis à jour le " + MAJ, "cal"),
                   "Dix changements concrets pour les salariés, les employeurs et les indépendants, chacun relié à son article.")
    main += '<div class="conteneur page-simple"><div class="prose article">'
    main += '<section class="essentiel"><b>%s L\'essentiel</b><p>Adoptée par l\'Assemblée nationale le 18 août 2026, promulguée le 3 septembre 2026 et publiée au Journal officiel n° 7932 du 18 septembre 2026, la loi n° 2026-19 est le premier Code de la sécurité sociale refondu depuis un demi-siècle. Il ne fixe pas lui-même la plupart des montants : taux, rentes, âge de la retraite et prestations familiales relèvent de décrets et d\'arrêtés à venir. <a href="/textes-d-application/">Voir les textes attendus</a>.</p></section>' % ICONES["eclair"]
    main += blocs
    main += '<h2 id="ce-qui-ne-change-pas">Ce qui ne change pas tout de suite</h2><p>Les procédures engagées avant l\'entrée en vigueur restent soumises aux anciennes lois, et les droits acquis comme les prestations déjà attribuées sont préservés, notamment l\'allocation de solidarité et l\'allocation forfaitaire cadre (art. 325). Le Code ne prévoit pas expressément le maintien des anciens taux et plafonds. En pratique, à la date du 14 décembre 2026, les institutions continuent d\'appliquer ceux du 1er janvier 2026 (source secondaire : CLEISS), dans l\'attente des arrêtés prévus aux articles 74 et 91.</p>'
    main += '<h2 id="par-theme">Toutes les fiches par thème</h2><div class="table-defile"><table><thead><tr><th>Thème</th><th>Fiches</th></tr></thead><tbody>%s</tbody></table></div>' % tableau
    main += yoon_aside(chemin) + alertes("nouveau-code") + partage("Nouveau Code de la sécurité sociale 2026 : ce qui change", chemin, "nouveau-code")
    main += '<section><h2 id="sources">Sources</h2><ul class="sources"><li><span>Loi n° 2026-19 du 3 septembre 2026 portant Code de la sécurité sociale, Journal officiel n° 7932 du 18 septembre 2026</span><span class="etiquette etiquette-ok">Texte du Journal officiel</span></li><li><span>Dossier Vie-Publique.sn sur le projet de loi n° 16/2026 (adoption le 18 août 2026)</span><span class="etiquette etiquette-ok">Source officielle de présentation</span></li></ul></section>'
    main += avertissement() + "</div></div>"
    page(chemin, "Nouveau Code de la sécurité sociale 2026 au Sénégal : ce qui change (loi 2026-19)", "Loi n° 2026-19 : IPM obligatoire pour tout employeur, régime des indépendants, diaspora, stagiaires couverts, silence de la caisse, recouvrement. Les dix changements, article par article.", main,
         jsonld=[{"@context": "https://schema.org", "@type": "Article", "headline": "Nouveau Code de la sécurité sociale 2026 : ce qui change", "dateModified": MAJ_ISO, "author": ORG, "publisher": ORG, "inLanguage": "fr-SN"}])
    sm(chemin, "0.9")
    INDEX.append({"t": "Nouveau Code de la sécurité sociale 2026 : ce qui change", "u": chemin, "y": "page", "l": "Synthèse", "k": "nouveau code 2026 loi 2026-19 changements nouveautes reforme", "r": "Les dix changements concrets du Code."})


# ----------------------------------------------------------------- accueil
def accueil():
    chemin = "/"
    profils = (
        '<div class="profils">'
        '<div class="profil profil-salarie"><div class="profil-tete"><span class="rond">%s</span><div><h3>Je suis salarié</h3><p class="sous">Connaître mes droits</p></div></div><ul>'
        '<li><a href="/fiches/salarie-non-declare-cotisations-non-versees/">Mon employeur verse-t-il mes cotisations ?</a></li>'
        '<li><a href="/fiches/declaration-accident-du-travail-48-heures/">J\'ai eu un accident du travail</a></li>'
        '<li><a href="/outils/droit-allocations-familiales/">Ai-je droit aux allocations familiales ?</a></li>'
        '<li><a href="/outils/droit-pension-retraite/">Quand pourrai-je partir à la retraite ?</a></li>'
        '<li><a href="/fiches/pension-de-reversion-veuve-veuf/">Pension de réversion après un décès</a></li></ul></div>'
        '<div class="profil profil-rh"><div class="profil-tete"><span class="rond">%s</span><div><h3>Je suis RH ou employeur</h3><p class="sous">Être en règle avec les caisses</p></div></div><ul>'
        '<li><a href="%s" rel="noopener"><b>Tenir des dossiers du personnel à jour avec Yoon RH, 30 jours offerts</b></a></li>'
        '<li><a href="/outils/calcul-cotisations-sociales/">Calculer les cotisations d\'un salaire</a></li>'
        '<li><a href="/outils/echeances-cotisations-affiliation/">Mes échéances de paiement et d\'affiliation</a></li>'
        '<li><a href="/fiches/majorations-retard-penalites-cotisations/">J\'ai payé en retard : combien ?</a></li>'
        '<li><a href="/fiches/taxation-office-contestation/">Contester une taxation d\'office</a></li><li><a href="/annuaire-securite-sociale-sante/">Trouver mon agence CSS ou IPRES</a></li></ul></div></div>'
    ) % (ICONES["bouclier"], ICONES["argent"], e(utm("https://yoonrh.com/gestion?espace=reel", "yoon-accueil-profil-rh", "accueil")))
    themes = "".join('<a class="carte" href="/themes/%s/"><span class="rond">%s</span><strong>%s</strong><span>%s</span><span class="plus">%d fiches</span></a>' % (s, ICONES[ic], n, e(i), len([f for f in FICHES if f["theme"] == s])) for s, n, ic, i in THEMES)
    outils = "".join('<a class="carte carte-outil" href="/outils/%s/"><span class="rond">%s</span><strong>%s</strong><span>%s</span><span class="plus">Calculer</span></a>' % (o["slug"], ICONES.get(o["icone"], ICONES["calc"]), e(o["court"]), e(o["desc"][:110] + "…")) for o in OUTILS[:6])
    main = (
        '<section class="hero"><div class="conteneur"><div><span class="pastille"><i></i>À jour de la loi n° 2026-19</span>'
        '<h1>La sécurité sociale sénégalaise, <em>enfin claire.</em></h1>'
        '<p class="chapo">Cotisations, accidents du travail, allocations familiales, retraite, IPM : le nouveau Code de la sécurité sociale expliqué en fiches pratiques et calculateurs, chaque règle reliée à son article du Journal officiel.</p>'
        '<form class="cherche" action="/recherche/" method="get" role="search" data-recherche="r-accueil"><label for="q-r-accueil">Posez votre question</label><div class="cherche-ligne"><input id="q-r-accueil" name="q" type="search" autocomplete="off" placeholder="Ex. : délai pour déclarer un accident du travail"><button type="submit">Chercher</button></div><ul class="resultats" id="r-accueil" aria-live="polite"></ul></form>'
        '<ul class="pistes" aria-label="Recherches fréquentes"><li><a href="/fiches/taux-cotisations-sociales-ipres-css-ipm/">Taux IPRES et CSS</a></li><li><a href="/fiches/declaration-accident-du-travail-48-heures/">Accident du travail</a></li><li><a href="/fiches/retraite-ipres-age-delai-de-stage/">Retraite IPRES</a></li><li><a href="/fiches/ipm-assurance-maladie-obligatoire-salaries/">IPM obligatoire</a></li><li><a href="/code-securite-sociale/">Texte du Code</a></li></ul></div>'
        '<div class="demo" aria-hidden="true"><div class="demo-tete"><span class="rond"></span>Cotisations d\'un salaire</div>'
        '<div class="demo-ligne"><span>Salaire brut</span><b>350 000 FCFA</b></div><div class="demo-ligne"><span>Part salariale IPRES</span><b>19 600 FCFA</b></div>'
        '<div class="demo-ligne"><span>Charges patronales</span><b>34 440 FCFA</b></div><div class="demo-total"><small>Répartition retraite</small><strong>60 %% / 40 %%</strong></div>'
        '<a href="/outils/calcul-cotisations-sociales/" tabindex="-1">Faire mon calcul</a></div></div></section>'
        '<div class="conteneur"><div class="chiffres">'
        '<div class="chiffre"><b>2 mois</b><span>Pour affilier chaque nouveau salarié, IPM comprise, quel que soit l\'effectif</span><small>Art. 90 et 268</small></div>'
        '<div class="chiffre"><b>48 heures</b><span>Pour déclarer un accident du travail ; la caisse a ensuite soixante jours francs, à compter de la réception de la déclaration, pour se prononcer</span><small>Art. 108 et 112</small></div>'
        '<div class="chiffre"><b>10 %% par mois</b><span>De majoration sur les cotisations payées en retard, plafonnée à 50 %%</span><small>Art. 320</small></div>'
        '</div></div>'
        '<div class="accueil-alertes"><div class="conteneur">%s<div data-gx-alertes data-titre="Recevez chaque décret du Code de la sécurité sociale, expliqué, le jour de sa parution"></div><p class="gx-lien-journal" style="margin:.6rem 0 0;font-weight:700"><a href="/textes-d-application/">Voir les textes d\'application attendus, article par article</a></p></div></div>'
        '<section class="section"><div class="conteneur"><div class="section-tete"><div><h2>Par où commencer ?</h2><p>Choisissez votre situation.</p></div></div>%s</div></section>'
        '<section class="section section-teinte"><div class="conteneur"><div class="section-tete"><div><h2>Calculer en deux minutes</h2><p>%d calculateurs gratuits. Aucune donnée n\'est enregistrée.</p></div><a class="lien-fleche" href="/outils/">Tous les calculateurs %s</a></div><div class="cartes cartes-3">%s</div></div></section>'
        '<section class="section"><div class="conteneur"><div class="section-tete"><div><h2>Les six grands thèmes</h2><p>%d fiches pratiques, sourcées au Journal officiel.</p></div><a class="lien-fleche" href="/fiches/">Toutes les fiches %s</a></div><div class="cartes cartes-3">%s</div></div></section>'
        '<section class="section section-teinte"><div class="conteneur"><div class="section-tete"><div><h2>Le Code, article par article</h2><p>Les 326 articles de la loi n° 2026-19, avec un lien vers chaque fiche qui les explique.</p></div><a class="lien-fleche" href="/code-securite-sociale/">Lire le Code %s</a></div>'
        '<div class="cartes cartes-3"><a class="carte" href="/nouveau-code-securite-sociale-2026/"><span class="rond">%s</span><strong>Ce qui change en 2026</strong><span>Dix nouveautés concrètes, article par article.</span><span class="plus">Lire</span></a>'
        '<a class="carte" href="/textes-d-application/"><span class="rond">%s</span><strong>Les textes attendus</strong><span>Les décrets et arrêtés qui fixeront taux, rentes, âge et prestations.</span><span class="plus">Suivre</span></a>'
        '<a class="carte" href="/quiz/"><span class="rond">%s</span><strong>Les quiz</strong><span>Testez vos connaissances et celles de vos équipes.</span><span class="plus">Jouer</span></a>'
        '<a class="carte" href="/annuaire-securite-sociale-sante/"><span class="rond">%s</span><strong>L\'annuaire</strong><span>Agences CSS et IPRES, SEN-CSU et hôpitaux publics, par région, avec la source de chaque adresse.</span><span class="plus">Trouver</span></a></div></div></section>'
        '<div class="conteneur">%s%s</div>'
    ) % (alertes("accueil"), profils, len(OUTILS), ICONES["fleche"], outils, len(FICHES), ICONES["fleche"], themes, ICONES["fleche"], ICONES["eclair"], ICONES["cloche"], ICONES["question"], ICONES["question"], yoon_aside("/"), kj_aside("/"))
    jsonld = [{"@context": "https://schema.org", "@type": "WebSite", "name": NOM, "url": DOMAINE + "/", "inLanguage": "fr-SN", "potentialAction": {"@type": "SearchAction", "target": DOMAINE + "/recherche/?q={q}", "query-input": "required name=q"}},
              {"@context": "https://schema.org", "@type": "Organization", "name": NOM, "url": DOMAINE, "logo": DOMAINE + "/icon-512.png", "founder": {"@type": "Person", "name": "Aurélien Mizeret"}}]
    page(chemin, "Sécurité sociale Sénégal : le Code 2026 expliqué, cotisations, accident du travail, retraite", "Fiches pratiques, calculateurs et texte intégral du nouveau Code de la sécurité sociale du Sénégal (loi n° 2026-19) : cotisations IPRES et CSS, IPM, accidents du travail, retraite.", main, jsonld=jsonld)
    sm(chemin, "1.0")


# ----------------------------------------------------------------- pages simples
def simple(chemin, titre, h1, desc, contenu, fil=None, index=True, prio="0.4"):
    fil = fil or [(chemin, h1)]
    main = bandeau(fil, h1) + '<div class="conteneur page-simple"><div class="prose article">%s</div></div>' % contenu
    page(chemin, titre, desc, main, index=index)
    if index:
        sm(chemin, prio)


def pages_simples(nb_textes):
    simple("/recherche/", "Rechercher : sécurité sociale au Sénégal", "Rechercher", "Recherchez une fiche, un calculateur ou un article du Code de la sécurité sociale 2026.",
           '<form class="cherche" action="/recherche/" method="get" role="search" data-recherche="r-page"><label for="q-r-page">Votre question, un mot ou un numéro d\'article</label><div class="cherche-ligne"><input id="q-r-page" name="q" type="search" autocomplete="off" placeholder="Ex. : article 320, réversion, IPM"><button type="submit">Chercher</button></div><ul class="resultats" id="r-page" aria-live="polite"></ul></form><script src="/assets/code-index.js?v=%s"></script>' % V, index=False)
    simple("/poser-une-question/", "Poser une question sur la sécurité sociale au Sénégal", "Poser une question sur la sécurité sociale", "Posez votre question sur le Code de la sécurité sociale 2026 : les plus fréquentes deviennent des fiches.",
           "<p>Une question sur le Code de la sécurité sociale que nos fiches ne traitent pas encore ? Écrivez-la ci-dessous. Nous lisons chaque question : les plus fréquentes deviennent de nouvelles fiches, sourcées article par article.</p>"
           "<p class=\"note-question\">Nous ne donnons pas de consultation sur un cas personnel et nous ne sommes ni la CSS, ni l'IPRES, ni une IPM. Pour un dossier, adressez-vous à votre caisse ou à l'inspection du travail et de la sécurité sociale.</p>"
           '<form class="formulaire" name="question" method="POST" action="/poser-une-question/merci/" data-netlify="true" netlify-honeypot="adresse-web">'
           '<input type="hidden" name="form-name" value="question"><input type="hidden" name="depuis" id="q-depuis" value="">'
           '<p class="piege"><label>Ne pas remplir <input name="adresse-web"></label></p>'
           '<label for="q-profil">Vous êtes</label><select id="q-profil" name="profil" required><option value="">Choisir…</option><option>Salarié ou salariée</option><option>RH ou responsable du personnel</option><option>Dirigeant ou dirigeante d\'entreprise</option><option>Travailleur indépendant</option><option>Retraité ou ayant droit</option><option>Consultant ou comptable</option><option>Autre</option></select>'
           '<label for="q-question">Votre question<small>Restez général : pas de nom d\'entreprise ni de personne.</small></label><textarea id="q-question" name="question" required maxlength="1500" placeholder="Ex. : Un stagiaire doit-il être affilié à l\'IPM ?"></textarea>'
           '<label for="q-prenom">Prénom<small>Facultatif.</small></label><input type="text" id="q-prenom" name="prenom" autocomplete="given-name" maxlength="60">'
           '<label for="q-contact">WhatsApp ou e-mail<small>Facultatif : pour être prévenu quand la réponse est publiée.</small></label><input type="text" id="q-contact" name="contact" autocomplete="email" maxlength="120" placeholder="+221 … ou vous@exemple.com">'
           '<button class="bouton" type="submit">%s Envoyer ma question</button></form>'
           "<p class=\"note-question\">Vos coordonnées servent uniquement à vous prévenir de la publication de la réponse, ou aux alertes si vous cochez la case prévue. <a href=\"/mentions-legales/#confidentialite\">Confidentialité</a>.</p>"
           "<script>(function(){var d=new URLSearchParams(location.search).get('depuis');if(d){document.getElementById('q-depuis').value=d.slice(0,80)}})();</script>" % ICONES["question"])
    simple("/poser-une-question/merci/", "Question envoyée", "Merci, votre question est bien arrivée", "", "<p>Nous la lisons. Si elle revient souvent, elle deviendra une fiche. En attendant, <a href=\"/fiches/\">parcourez les fiches</a> ou <a href=\"/recherche/\">cherchez dans le Code</a>.</p>" + alertes("merci"), fil=[("/poser-une-question/", "Poser une question"), ("/poser-une-question/merci/", "Merci")], index=False)
    simple("/methode-et-sources/", "Méthode et sources : comment nous vérifions chaque règle", "Méthode et sources", "Comment securitesocialesenegal.com vérifie chaque règle : texte du Journal officiel, niveaux de vérification, sources secondaires signalées.",
           "<p>Chaque règle publiée sur ce site part d'un texte officiel et renvoie à son article. Quand une information vient d'une autre source, nous le disons.</p>"
           "<h2>Nos sources</h2><ul><li><strong>Le Code de la sécurité sociale</strong> : loi n° 2026-19 du 3 septembre 2026, Journal officiel n° 7932 du 18 septembre 2026 (numéro spécial, pages 1675 à 1719). Nous avons extrait le texte du PDF officiel publié par Vie-Publique.sn et l'avons relu article par article ; il est reproduit intégralement dans <a href=\"/code-securite-sociale/\">Le Code article par article</a>.</li>"
           "<li><strong>Le Code du travail</strong> : loi n° 2026-18, Journal officiel n° 7931 du 17 septembre 2026, pour les règles qui s'y rattachent (congé de maternité notamment).</li>"
           "<li><strong>Les taux et plafonds de cotisation</strong> au 1er janvier 2026 publiés par le CLEISS, en attendant les arrêtés prévus par le nouveau Code. Ils sont toujours signalés comme source secondaire.</li>"
           "<li><strong>Le dossier de Vie-Publique.sn</strong> sur le projet de loi n° 16/2026, pour le contexte de la réforme.</li></ul>"
           "<h2>Les niveaux de vérification</h2><ul class=\"sources\"><li><span>Règle lue dans le texte publié au Journal officiel</span><span class=\"etiquette etiquette-ok\">Texte du Journal officiel n° 7932</span></li><li><span>Règle issue d'une source secondaire</span><span class=\"etiquette etiquette-attente\">Source secondaire, à confirmer</span></li><li><span>Point renvoyé par le Code à un décret ou un arrêté non publié</span><span class=\"etiquette etiquette-attente\">Attendu</span></li></ul>"
           "<p>Le Code renvoie %d points importants à des textes d'application que nous suivons sur la page <a href=\"/textes-d-application/\">textes d'application attendus</a>.</p>"
           "<h2>Ce que nous ne faisons pas</h2><p>Nous ne donnons pas de consultation juridique individuelle et nous ne représentons aucune caisse. Pour un dossier précis, adressez-vous à votre institution de prévoyance sociale (CSS, IPRES, IPM), à l'inspection du travail et de la sécurité sociale, à un syndicat ou à un avocat.</p>"
           "<p>Une erreur ? Signalez-la : elle sera vérifiée et corrigée en priorité. <a href=\"/poser-une-question/?depuis=signalement\">Écrire</a> ou <a href=\"mailto:hello@aurelienmizeret.com\">hello@aurelienmizeret.com</a>.</p>" % nb_textes)
    simple("/qui-sommes-nous/", "Qui sommes-nous : Sécurité sociale Sénégal", "Qui sommes-nous", "Sécurité sociale Sénégal est édité par Aurélien Mizeret, éditeur de droitdutravailsenegal.com, de Yoon RH et de Keur Jàng.",
           "<p>Sécurité sociale Sénégal est le site frère de <a href=\"%s\" rel=\"noopener\">droitdutravailsenegal.com</a>. Les deux Codes ont été promulgués le même jour : les comprendre ensemble, c'est comprendre toute la relation de travail, de l'embauche à la retraite.</p>"
           "<p>Il est édité par <strong>Aurélien Mizeret</strong>, consultant et formateur, qui accompagne depuis plus de dix ans les professionnels des ressources humaines, en France, en Belgique et en Afrique de l'Ouest. Il dirige aussi <a href=\"%s\" rel=\"noopener\">Keur Jàng</a>, plateforme de formations à distance pour le Sénégal et l'Afrique de l'Ouest, et <a href=\"%s\" rel=\"noopener\">Yoon RH</a>, logiciel RH pensé pour le Code du travail 2026.</p>"
           "<h2>Notre engagement</h2><ul><li>Une information gratuite, accessible sans inscription.</li><li>Chaque règle reliée à son article et à sa source.</li><li>Les incertitudes dites clairement, jamais masquées.</li><li>Une indépendance totale vis-à-vis des caisses de sécurité sociale.</li></ul>" % (e(utm("https://droitdutravailsenegal.com/", "qui", "qui")), e(utm("https://keur-jang.com/", "qui", "qui")), e(utm("https://yoonrh.com/", "qui", "qui"))))
    simple("/mises-a-jour/", "Mises à jour du site", "Mises à jour", "Journal des mises à jour de securitesocialesenegal.com.",
           "<h2>14 décembre 2026</h2><ul><li>Audit juridique complet : chaque fiche, chaque calculateur et chaque quiz a été confronté au texte du Code de la sécurité sociale (Journal officiel n° 7932), renvois compris.</li><li>Principales corrections : régime complémentaire de retraite (critère de l'article 243, pratique de l'IPRES et assiette présentés avec leurs réserves), maintien du salaire après un accident du travail (art. 108 et 139) et plafond du salaire journalier (art. 138), accident pendant le trajet vers le lieu des repas (art. 100), validation des périodes du salarié non déclaré, sanctions de l'entrave aux contrôles, âge retenu pour l'abattement de la pension de réversion.</li><li>Les montants qui dépendent d'un arrêté ou de la pratique d'une institution sont signalés comme tels, avec leur date de vérification.</li></ul><h2>13 décembre 2026</h2><ul><li>Ouverture du site : %d fiches pratiques, %d calculateurs, %d quiz.</li><li>Publication du texte intégral du Code de la sécurité sociale (loi n° 2026-19), 326 articles, relu d'après le Journal officiel n° 7932.</li><li>Ouverture de la page des %d textes d'application attendus.</li></ul>" % (len(FICHES), len(OUTILS), len(QUIZ), nb_textes))
    simple("/mentions-legales/", "Mentions légales et confidentialité", "Mentions légales et confidentialité", "Mentions légales, données personnelles et cookies de securitesocialesenegal.com.",
           "<h2>Éditeur</h2><p>Aurélien Mizeret, consultant et formateur, Rue du Nord 25 boîte E, 7500 Tournai (Belgique), numéro d'entreprise 1004.769.352. Contact : <a href=\"mailto:hello@aurelienmizeret.com\">hello@aurelienmizeret.com</a>. Directeur de la publication : Aurélien Mizeret.</p>"
           "<h2>Hébergement</h2><p>Netlify, Inc., 512 2nd Street, Suite 200, San Francisco, CA 94107, États-Unis.</p>"
           "<h2>Nature des informations</h2><p>Les contenus sont des informations juridiques générales. Ils ne constituent pas une consultation et n'engagent ni la CSS, ni l'IPRES, ni aucune IPM, dont ce site est indépendant. Le texte du Code est reproduit d'après le Journal officiel n° 7932 ; seule la version publiée fait foi.</p>"
           "<h2 id=\"confidentialite\">Données personnelles et cookies</h2><p><strong>Mesure d'audience.</strong> Avec votre accord seulement, ce site utilise Google Analytics 4 pour savoir quelles pages sont lues, d'où viennent les visiteurs et quels liens sont utilisés. Sans accord, aucun script Google n'est chargé et aucun cookie de mesure n'est déposé. Vous pouvez changer d'avis à tout moment avec le lien « Gérer les cookies » en bas de chaque page ; en cas de refus, les cookies de mesure sont effacés.</p><p><strong>Cookies déposés après accord.</strong> <code>_ga</code> et <code>_ga_&lt;identifiant&gt;</code>, qui distinguent les visiteurs de façon pseudonyme, pour 13 mois au plus. Les fonctions publicitaires et les « signaux Google » sont désactivés. Le prestataire est Google ; des données peuvent être traitées hors de l'Union européenne, notamment aux États-Unis. Votre choix est mémorisé 6 mois dans votre navigateur, puis redemandé.</p><p>Les montants saisis dans les calculateurs restent dans votre navigateur et ne sont jamais transmis.</p>"
           "<p><strong>Questions</strong> : le formulaire « Poser une question » est traité par Netlify Forms. Vos coordonnées, facultatives, servent uniquement à vous prévenir de la réponse.</p>"
           "<p><strong>Contacts laissés pour un document, une attestation ou des alertes</strong> : quand vous demandez un calcul en PDF, une attestation de quiz ou les alertes des décrets, et que vous cochez la case d'accord, votre prénom, votre numéro WhatsApp ou votre e-mail, votre profil et, si vous les indiquez, votre entreprise et son effectif sont enregistrés dans une base commune à droitdutravailsenegal.com, securitesocialesenegal.com, Yoon RH et Keur Jàng, hébergée par Supabase dans l'Union européenne (Paris). Ils servent à vous envoyer ce que vous avez demandé et à vous recontacter au sujet de ces services. Ils sont conservés trois ans après votre dernier contact. Les montants de vos calculs ne sont jamais transmis.</p>"
           "<p>Vous pouvez à tout moment demander l'accès, la rectification ou la suppression de vos données, ou vous désinscrire, en écrivant à <a href=\"mailto:hello@aurelienmizeret.com\">hello@aurelienmizeret.com</a>. Vous pouvez aussi saisir la Commission de protection des données personnelles (CDP) du Sénégal.</p>")


def page_404():
    contenu = head("Page introuvable", "Cette page n'existe pas.", "/404.html", index=False) + "\n<body>\n" + entete("/404") + '\n<main id="contenu">' + bandeau([("/404", "Page introuvable")], "Cette page n'existe pas ou a changé d'adresse") + '<div class="conteneur page-simple"><div class="prose"><form class="cherche" action="/recherche/" method="get" role="search"><label for="q404">Chercher une fiche ou un article</label><div class="cherche-ligne"><input id="q404" name="q" type="search"><button type="submit">Chercher</button></div></form><p><a href="/">Retour à l\'accueil</a> · <a href="/fiches/">Toutes les fiches</a> · <a href="/code-securite-sociale/">Le Code</a></p></div></div></main>\n' + pied("/404")
    open(os.path.join(SORTIE, "404.html"), "w", encoding="utf-8").write(contenu)


def fichiers_racine():
    open(os.path.join(SORTIE, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join("<url><loc>%s%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>\n" % (DOMAINE, c, MODIFIEES.get(c, MAJ_ISO), p) for c, p in SITEMAP) + "</urlset>\n")
    open(os.path.join(SORTIE, "robots.txt"), "w").write("User-agent: *\nAllow: /\nDisallow: /recherche/\n\nSitemap: %s/sitemap.xml\n" % DOMAINE)
    json.dump({"name": NOM, "short_name": "Sécu sociale SN", "description": "Fiches, calculateurs et texte intégral du Code de la sécurité sociale du Sénégal (2026).", "lang": "fr-SN", "start_url": "/", "display": "standalone", "background_color": "#0B2A45", "theme_color": "#0B2A45",
               "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}, {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]},
              open(os.path.join(SORTIE, "site.webmanifest"), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(SORTIE, "traffic-advice.json"), "w").write('[{\n  "user_agent": "prefetch-proxy",\n  "google_prefetch_proxy_eap": {\n    "fraction": 1.0\n  }\n}]\n')
    open(os.path.join(SORTIE, "favicon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="10" fill="#0B2A45"/><text x="32" y="47" font-family="Arial,Helvetica,sans-serif" font-size="44" font-weight="700" text-anchor="middle" fill="#F5B800">§</text></svg>\n')
    with open(os.path.join(SORTIE, "assets", "index.js"), "w", encoding="utf-8") as fh:
        fh.write("window.SSN_INDEX=" + json.dumps(INDEX, ensure_ascii=False, separators=(",", ":")) + ";")


if __name__ == "__main__":
    for f in FICHES:
        fiche_page(f)
    theme_pages(); fiches_index(); code_pages()
    n = textes_page()
    outils_pages(); quiz_pages(); nouveau_code_page(); accueil(); pages_simples(n); annuaire.page_annuaire(sm); page_404(); fichiers_racine()
    print("fiches", len(FICHES), "outils", len(OUTILS), "quiz", len(QUIZ), "textes", n, "pages", len(SITEMAP))
