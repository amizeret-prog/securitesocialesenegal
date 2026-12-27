# -*- coding: utf-8 -*-
"""Gabarits communs de securitesocialesenegal.com (même famille que droitdutravailsenegal.com)."""
import html, json, os, re, urllib.parse

DOMAINE = "https://securitesocialesenegal.com"
NOM = "Sécurité sociale Sénégal"
SOUS = "À jour du Code 2026"
MAJ = "14 décembre 2026"
MAJ_ISO = "2026-12-14"
WA_GROUPE = "https://chat.whatsapp.com/H7GpmYaBnXi3at58sfj9HP"
SORTIE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = "2026-12-27b"
SRC = "securitesocialesenegal"

def e(s):
    return html.escape(s, quote=True)

ICONES = {
    "calc": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="2" width="14" height="20" rx="2"/><path d="M8 6h8M8 11h.01M12 11h.01M16 11h.01M8 15h.01M12 15h.01M16 15h.01M8 19h8"/></svg>',
    "eclair": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M13 2L4 14h7l-1 8 9-12h-7z"/></svg>',
    "fleche": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "chapeau": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c0 1.5 3 3 6 3s6-1.5 6-3v-5"/><path d="M22 9v6"/></svg>',
    "cal": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
    "livre": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4h6a3 3 0 0 1 3 3v14a2 2 0 0 0-2-2H4z"/><path d="M20 4h-6a3 3 0 0 0-3 3v14a2 2 0 0 1 2-2h7z"/></svg>',
    "alerte": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18h.01"/></svg>',
    "ok": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M8 12l3 3 5-6"/></svg>',
    "cloche": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 8a6 6 0 1 1 12 0c0 7 3 8 3 8H3s3-1 3-8"/><path d="M10.3 21a1.9 1.9 0 0 0 3.4 0"/></svg>',
    "wa": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12a9 9 0 0 1-13.5 7.8L3 21l1.2-4.5A9 9 0 1 1 21 12z"/></svg>',
    "question": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6M12 17h.01"/></svg>',
    "partage": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg>',
    "ecran": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4"/><path d="M7 9h6M7 12h10"/></svg>',
    "bouclier": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg>',
    "blesse": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14"/><rect x="3" y="3" width="18" height="18" rx="4"/></svg>',
    "famille": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="8" cy="7" r="3"/><circle cx="17" cy="9" r="2"/><path d="M2 21a6 6 0 0 1 12 0M14 21a4 4 0 0 1 8 0"/></svg>',
    "retraite": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg>',
    "sante": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8L12 21l8.8-8.6a5.5 5.5 0 0 0 0-7.8z"/></svg>',
    "balance": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v18M7 21h10M5 7h14"/><path d="M5 7l-3 7a3 3 0 0 0 6 0zM19 7l-3 7a3 3 0 0 0 6 0z"/></svg>',
    "argent": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="6" width="20" height="12" rx="2"/><circle cx="12" cy="12" r="3"/><path d="M6 12h.01M18 12h.01"/></svg>',
    "loupe": '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/></svg>',
}

YOON_LOGO = '<svg class="yoon-logo" viewBox="0 0 512 512" aria-hidden="true"><rect width="512" height="512" rx="112" fill="#0B4A2C"/><path d="M150 120 L256 268 L362 120" fill="none" stroke="#FDEF42" stroke-width="54" stroke-linecap="round" stroke-linejoin="round"/><path d="M256 268 V400" fill="none" stroke="#FFFFFF" stroke-width="54" stroke-linecap="round"/><circle cx="256" cy="400" r="14" fill="#E31B23"/></svg>'


def utm(url, campagne, page, medium="site"):
    sep = "&" if "?" in url else "?"
    extra = "src=ssn&" if ("yoonrh.com" in url) else ""
    return url + sep + extra + "utm_source=" + SRC + "&utm_medium=" + medium + "&utm_campaign=" + campagne + "&utm_content=" + urllib.parse.quote(page.strip("/") or "accueil", safe="/-")


def a_ext(url, campagne, page, texte, cls=None):
    c = ' class="%s"' % cls if cls else ""
    return '<a%s href="%s" rel="noopener">%s</a>' % (c, e(utm(url, campagne, page)), texte)


def head(titre, desc, chemin, og="og.png", jsonld=None, type_og="website", index=True):
    url = DOMAINE + chemin
    lignes = [
        "<!doctype html>", '<html lang="fr-SN">', "<head>", '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">',
        "<title>%s</title>" % e(titre),
        '<meta name="description" content="%s">' % e(desc),
        '<link rel="canonical" href="%s">' % e(url),
        '<meta name="robots" content="%s">' % ("index, follow, max-image-preview:large" if index else "noindex, follow"),
        '<meta property="og:type" content="%s">' % type_og,
        '<meta property="og:locale" content="fr_SN">',
        '<meta property="og:site_name" content="%s">' % NOM,
        '<meta property="og:title" content="%s">' % e(titre),
        '<meta property="og:description" content="%s">' % e(desc),
        '<meta property="og:url" content="%s">' % e(url),
        '<meta property="og:image" content="%s/%s">' % (DOMAINE, og),
        '<meta property="og:image:width" content="1200">', '<meta property="og:image:height" content="630">',
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="theme-color" content="#0B2A45">',
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml">',
        '<link rel="apple-touch-icon" href="/apple-touch-icon.png">',
        '<link rel="manifest" href="/site.webmanifest">',
        '<link rel="preconnect" href="https://fonts.googleapis.com">',
        '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap">',
        '<link rel="stylesheet" href="/assets/style.css?v=%s">' % V,
    ]
    for j in (jsonld or []):
        lignes.append('<script type="application/ld+json">%s</script>' % json.dumps(j, ensure_ascii=False))
    lignes.append("</head>")
    return "\n".join(lignes)


NAV = [
    ("/fiches/", "Fiches"),
    ("/nouveau-code-securite-sociale-2026/", "Nouveau Code 2026"),
    ("/outils/", "Calculateurs"),
    ("/quiz/", "Quiz"),
    ("/code-securite-sociale/", "Texte du Code"),
    ("/annuaire-securite-sociale-sante/", "Annuaire"),
]


def entete(chemin):
    nav = "".join('<a href="%s"%s>%s</a>' % (u, ' aria-current="page"' if chemin.startswith(u) else "", t) for u, t in NAV)
    nav += '<a class="nav-yoon" href="%s" rel="noopener">Logiciel RH <span class="gratuit">30 j offerts</span></a>' % e(utm("https://yoonrh.com/", "menu", chemin))
    nav += '<a class="nav-studio" href="%s" rel="noopener">Droit du travail <span class="nouveau">Site frère</span></a>' % e(utm("https://droitdutravailsenegal.com/", "menu", chemin))
    nav += '<a class="btn-kj" href="%s" rel="noopener">%s Formations Keur Jàng</a>' % (e(utm("https://keur-jang.com/", "menu", chemin)), ICONES["chapeau"])
    return (
        '<a class="saut" href="#contenu">Aller au contenu</a>\n'
        '<div class="annonce"><div class="conteneur"><span>Nouveau Code de la sécurité sociale (loi n° 2026-19) publié au Journal officiel le 18 septembre 2026.</span>'
        '<a class="annonce-yoon" href="/nouveau-code-securite-sociale-2026/">Ce qui change pour vous, article par article</a></div></div>\n'
        '<header class="entete"><div class="conteneur">\n'
        '<a class="marque" href="/"><span class="marque-signe" aria-hidden="true">§</span><span>%s<small>%s</small></span></a>\n'
        '<nav id="nav" class="nav" aria-label="Navigation principale">%s</nav>\n'
        '<a class="btn-kj" href="%s" rel="noopener">%s Formations</a>\n'
        '<button class="btn-menu" aria-expanded="false" aria-controls="nav">Menu</button>\n'
        "</div></header>" % (NOM, SOUS, nav, e(utm("https://keur-jang.com/", "entete", chemin)), ICONES["chapeau"])
    )


THEMES = [
    ("cotisations-et-declarations", "Cotisations et déclarations", "argent", "Immatriculation, affiliation, assiette, taux, déclarations et paiement : les obligations de l'employeur."),
    ("accidents-du-travail", "Accidents du travail et maladies professionnelles", "blesse", "Déclaration en 48 heures, reconnaissance, indemnités journalières, rentes, faute inexcusable, reclassement."),
    ("famille-et-maternite", "Prestations familiales et maternité", "famille", "Allocations prénatales, de maternité et familiales, indemnités de congé de maternité, conditions et maintien des droits."),
    ("retraite-et-invalidite", "Retraite, invalidité et réversion", "retraite", "Âge, délai de stage, pension anticipée, régime cadres, pension d'invalidité, veuves, veufs et orphelins."),
    ("sante-et-assurance-maladie", "Soins de santé et assurance maladie", "sante", "IPM obligatoire pour tout employeur, soins couverts et exclus, travailleurs non permanents, indépendants, assistance médicale."),
    ("controle-et-litiges", "Contrôle, recouvrement et litiges", "balance", "Majorations de retard, taxation d'office, contrainte, tribunal du travail, prescription, droits du salarié non déclaré."),
]
THEME_NOM = {t[0]: t[1] for t in THEMES}


def pied(chemin):
    themes = "".join('<li><a href="/themes/%s/">%s</a></li>' % (s, n) for s, n, _, _ in THEMES)
    return (
        '<footer class="pied"><div class="conteneur">\n'
        '<div><a class="marque" href="/"><span class="marque-signe" aria-hidden="true">§</span><span>%s<small>%s</small></span></a>\n'
        "<p>Information juridique gratuite sur la sécurité sociale au Sénégal, à jour de la loi n° 2026-19, publiée par <a href=\"/qui-sommes-nous/\">Aurélien Mizeret</a>. Pour un cas précis, adressez-vous à votre institution de prévoyance sociale, à l'inspection du travail et de la sécurité sociale, à un syndicat ou à un avocat.</p>\n"
        '<div class="pied-actions"><a class="bouton bouton-wa" href="%s" rel="noopener" target="_blank">%s Rejoindre les alertes</a><a class="bouton bouton-soleil" href="/poser-une-question/">%s Poser une question</a><a class="btn-kj" href="%s" rel="noopener">%s Formations Keur Jàng</a></div></div>\n'
        "<div><h2>Thèmes</h2><ul>%s</ul></div>\n"
        '<div><h2>Outils</h2><ul><li><a href="/outils/">Calculateurs</a></li><!--sk:pied--><li><a href="/employe-de-maison/">Employé de maison</a></li><li><a href="/cabinets/">Trouver un cabinet</a></li><!--/sk:pied--><li><a href="/quiz/">Quiz</a></li><li><a href="/nouveau-code-securite-sociale-2026/">Nouveau Code 2026</a></li><li><a href="/code-securite-sociale/">Le Code article par article</a></li><li><a href="/textes-d-application/">Textes d\'application attendus</a></li><li><a href="/annuaire-securite-sociale-sante/">Annuaire CSS, IPRES et hôpitaux</a></li><li><a href="/fiches/">Toutes les fiches</a></li></ul></div>\n'
        "<div><h2>La même équipe</h2><ul><li>%s</li><li>%s</li><li>%s</li><li>%s</li><li>%s</li><li><a href=\"/qui-sommes-nous/\">Qui sommes-nous</a></li><li><a href=\"/methode-et-sources/\">Méthode et sources</a></li><li><a href=\"/mises-a-jour/\">Mises à jour</a></li><li><a href=\"/mentions-legales/\">Mentions légales</a></li></ul></div>\n"
        '</div><div class="pied-bas"><div class="conteneur">Éditeur et directeur de la publication : Aurélien Mizeret, consultant et formateur (Tournai, Belgique), avec un relais à Dakar. Contact : <a href="mailto:hello@aurelienmizeret.com">hello@aurelienmizeret.com</a>. Dernière mise à jour : %s. Mesure d\'audience Google Analytics, uniquement avec votre accord. <a href="#" data-cookies>Gérer les cookies</a>. Site indépendant : il n\'est ni la CSS, ni l\'IPRES, ni une IPM.</div></div></footer>\n'
        '<div class="barre-mobile"><a class="bouton bouton-soleil" href="/outils/">%s Calculateurs</a></div>\n'
        '<script src="/assets/index.js?v=%s" defer></script>\n'
        '<script src="/assets/app.js?v=%s" defer></script>\n'
        '<script src="/assets/affiliation.js?v=%s" defer></script>\n'
        '<script src="/assets/galaxie.js?v=2026-12-23b" data-site="securitesociale" defer></script>\n'
        '<script src="/assets/mesure.js?v=2026-12-24b" defer></script>\n'
        "</body>\n</html>\n"
    ) % (
        NOM, SOUS, WA_GROUPE, ICONES["wa"], ICONES["question"], e(utm("https://keur-jang.com/", "pied-bouton", chemin)), ICONES["chapeau"], themes,
        a_ext("https://droitdutravailsenegal.com/", "pied", chemin, "Droit du travail Sénégal"),
        a_ext("https://impotssenegal.com/", "pied", chemin, "Impôts Sénégal, le CGI expliqué"),
        a_ext("https://yoonrh.com/", "pied", chemin, "Yoon RH, logiciel RH"),
        a_ext("https://keur-jang.com/", "pied", chemin, "Formations Keur Jàng"),
        a_ext("https://keur-jang.com/studio/", "pied", chemin, "Keur Jàng Studio RH"),
        MAJ, ICONES["calc"], V, V, V,
    )


def bandeau(fil, h1, etiquettes="", chapo=""):
    f = '<a href="/">Accueil</a>'
    for u, t in fil[:-1]:
        f += ' › <a href="%s">%s</a>' % (u, t)
    f += ' › <span aria-current="page">%s</span>' % fil[-1][1]
    return '<section class="bandeau"><div class="conteneur"><nav class="fil" aria-label="Fil d\'Ariane">%s</nav><h1>%s</h1>%s%s</div></section>' % (
        f, h1, ('<div class="etiquettes">%s</div>' % etiquettes) if etiquettes else "", ('<p class="chapo">%s</p>' % chapo) if chapo else "")


def etiquette(texte, genre=""):
    ic = {"ok": ICONES["ok"] + " ", "attente": ICONES["alerte"] + " ", "art": "", "cal": ICONES["cal"] + " ", "livre": ICONES["livre"] + " "}.get(genre, "")
    cls = {"ok": " etiquette-ok", "attente": " etiquette-attente", "art": " etiquette-art"}.get(genre, "")
    return '<span class="etiquette%s">%s%s</span>' % (cls, ic, texte)


def yoon_aside(chemin):
    return (
        '<aside class="yoon" id="yoon-rh" aria-label="Yoon RH"><div class="yoon-texte"><p class="yoon-sur">%sYoon RH · SIRH à IA intégrée, pensé pour le Sénégal</p>'
        "<p class=\"yoon-titre\">Des dossiers salariés justes avant chaque paie.</p>"
        "<p class=\"yoon-sous\">Contrats, catégories, entrées, sorties, absences et congés validés : les informations dont dépendent vos déclarations sociales restent exactes, au même endroit.</p>"
        "<ul class=\"yoon-points\"><li>Xam xam, l'IA de Yoon RH, rédige annonce, grille d'entretien et onboarding à partir d'une phrase</li><li>Contrat et classification dans chaque dossier</li><li>Absences et congés validés, soldes à jour</li><li>Registre du personnel tenu à l'écran</li></ul>"
        '<div class="yoon-actions"><a class="yoon-btn" href="%s" rel="noopener">Essayer 30 jours gratuitement %s</a><a class="yoon-lien" href="%s" rel="noopener">Faire le diagnostic de conformité gratuit %s</a></div>'
        "<p class=\"yoon-mention\">Essai complet de 30 jours, sans carte ni engagement. Ensuite, gratuit jusqu'à 5 salariés, ou offre complète à 1 500 FCFA par salarié et par mois (15 000 FCFA minimum), Xam xam compris.</p></div></aside>"
    ) % (YOON_LOGO, e(utm("https://yoonrh.com/gestion?espace=reel", "yoon-contenu", chemin)), ICONES["fleche"], e(utm("https://yoonrh.com/diagnostic", "yoon-outil", chemin)), ICONES["fleche"])


def yoon_bande(chemin, titre="Employeur : des dossiers propres avant chaque déclaration"):
    return '<a class="yoon-bande" href="#yoon-rh">%s<span><b>%s</b>Yoon RH, le SIRH à IA intégrée, garde à jour embauches, contrats, absences et sorties. Essai complet de 30 jours, sans carte.</span></a>' % (YOON_LOGO, titre)


def studio_aside(chemin):
    return (
        '<aside class="studio" aria-label="Keur Jàng Studio"><div class="studio-texte"><p class="studio-sur">%s Keur Jàng Studio · pour les RH</p>'
        "<p class=\"studio-titre\">Votre masse salariale mérite mieux qu'un tableau illisible.</p>"
        "<p class=\"studio-sous\">Vos chiffres de paie et de charges sociales transformés en présentation claire pour la direction, une idée forte par slide.</p>"
        '<a class="studio-carte-lien" href="%s" rel="noopener">Voir toute la carte du Studio %s</a></div>'
        '<div class="studio-offre"><span class="studio-offre-nom">Présentation CODIR ou bilan social</span><span class="studio-offre-prix">120 000 FCFA</span><span class="studio-offre-delai">5 jours ouvrés · devis sous 48 h</span><a class="studio-btn" href="%s" rel="noopener">Commander %s</a></div></aside>'
    ) % (ICONES["ecran"], e(utm("https://keur-jang.com/studio/", "carte", chemin)), ICONES["fleche"], e(utm("https://keur-jang.com/studio/?offre=codir", "contenu", chemin)), ICONES["fleche"])


def kj_aside(chemin):
    return (
        '<aside class="kj" aria-label="Formations Keur Jàng"><div class="rond">%s</div>'
        "<div><p class=\"kj-sur\">Keur Jàng, formations à distance</p><p class=\"kj-titre\">Formez vos managers aux Codes 2026</p><p class=\"kj-sous\">Atelier Code du travail 2026 pour les managers, certification pour les RH, formations courtes en IA, management et prise de parole, en FCFA.</p></div>"
        '<a class="bouton bouton-sombre" href="%s" rel="noopener">Voir les formations %s</a></aside>'
    ) % (ICONES["chapeau"], e(utm("https://keur-jang.com/programme-managers-code-du-travail-2026", "contenu", chemin)), ICONES["fleche"])


def alertes(depuis, titre="Les décrets d'application du Code arrivent : soyez prévenu le jour même."):
    return (
        '<aside class="alertes" aria-label="Alertes et questions"><div><p class="alertes-sur">%s Restez à jour</p><p class="alertes-titre">%s</p>'
        "<p class=\"alertes-sous\">Le Code de la sécurité sociale renvoie plus de soixante points à des décrets et arrêtés. Rejoignez le groupe WhatsApp des alertes. Une question que ce site ne traite pas ? Posez-la : les plus fréquentes deviennent de nouvelles fiches.</p></div>"
        '<div class="alertes-actions"><a class="bouton bouton-wa" href="%s" rel="noopener" target="_blank">%s Rejoindre les alertes</a><a class="bouton bouton-clair" href="/poser-une-question/?depuis=%s">%s Poser une question</a></div></aside>'
    ) % (ICONES["cloche"], titre, WA_GROUPE, ICONES["wa"], e(depuis), ICONES["question"])


def partage(titre, chemin, depuis):
    txt = urllib.parse.quote(titre + " " + DOMAINE + chemin, safe="")
    return '<div class="partage"><a class="bouton bouton-wa" href="https://wa.me/?text=%s" rel="noopener">%s Partager sur WhatsApp</a><a class="bouton bouton-clair" href="/poser-une-question/?depuis=%s">%s Poser une question</a></div>' % (txt, ICONES["partage"], e(depuis), ICONES["question"])


def avertissement():
    return "<p class=\"avertissement\">Information juridique générale, à jour au %s. Elle ne remplace pas l'analyse d'une situation particulière ni la réponse de votre institution de prévoyance sociale. <a href=\"/methode-et-sources/\">Notre méthode de vérification</a>.</p>" % MAJ


def ecrire(chemin, contenu):
    dossier = os.path.join(SORTIE, chemin.strip("/"))
    os.makedirs(dossier, exist_ok=True)
    with open(os.path.join(dossier, "index.html"), "w", encoding="utf-8") as f:
        f.write(contenu)


def page(chemin, titre, desc, main, og="og.png", jsonld=None, type_og="website", index=True):
    contenu = head(titre, desc, chemin, og, jsonld, type_og, index) + "\n<body>\n" + entete(chemin) + '\n<main id="contenu">\n' + main + "\n</main>\n" + pied(chemin)
    ecrire(chemin, contenu)


ORG = {"@type": "Organization", "name": NOM, "url": DOMAINE}


def fil_jsonld(fil):
    items = [{"@type": "ListItem", "position": 1, "name": "Accueil", "item": DOMAINE + "/"}]
    for i, (u, t) in enumerate(fil, start=2):
        items.append({"@type": "ListItem", "position": i, "name": re.sub("<[^>]+>", "", t), "item": DOMAINE + u})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}


def art(n, texte=None):
    """Lien vers un article du Code."""
    from code_plan import page_de
    return '<a href="/code-securite-sociale/%s/#article-%d">%s</a>' % (page_de(n), n, texte or ("art. %d" % n))
