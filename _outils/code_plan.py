# -*- coding: utf-8 -*-
"""Découpage du Code de la sécurité sociale (loi n° 2026-19) en pages."""
import json, re, os

ICI = os.path.dirname(os.path.abspath(__file__))
ARTICLES = {int(k): v for k, v in json.load(open(os.path.join(ICI, "articles.json"), encoding="utf-8")).items()}


def _nettoyer(texte):
    """Retire les artefacts d'extraction du Journal officiel (en-têtes de page, mention de l'imprimerie, coquilles)."""
    texte = re.sub(r"\s*EPUBLIQUEDUSENEGAL \d{1,2} \w+ \d{4}\s*", " ", texte)
    texte = texte.replace(" RUFISQUE - Imprimerie e nationale DL n° 7885", "")
    texte = texte.replace("1e r ", "1er ").replace("médecin- conseil", "médecin-conseil")
    return texte.strip()


for _a in ARTICLES.values():
    _a["blocs"] = [[b[0], _nettoyer(b[1])] + list(b[2:]) for b in _a["blocs"] if _nettoyer(b[1])]

# slug, titre de page, titre du Code, premier article, dernier article, résumé
PAGES = [
    ("titre-1-dispositions-generales", "Titre I : dispositions générales", "Titre premier. Des dispositions générales", 1, 6,
     "Objet, champ d'application, définitions, principes directeurs (universalité, territorialité, affiliation obligatoire, solidarité, tripartisme) et régimes."),
    ("titre-2-cadre-institutionnel", "Titre II : cadre institutionnel", "Titre II. Du cadre institutionnel de la sécurité sociale", 7, 71,
     "Institutions de prévoyance sociale, conseil d'administration, direction générale, tutelle, contrôle, dissolution, organe d'orientation, dématérialisation."),
    ("titre-3-financement", "Titre III : financement des régimes", "Titre III. Dispositions communes relatives au financement des régimes de sécurité sociale", 72, 86,
     "Ressources, assiette, taux, répartition employeur et salarié, comptes cotisants, réserves et études actuarielles."),
    ("titre-4-chapitre-1-regime-general", "Titre IV, chapitre I : régime général", "Titre IV. Du régime général de sécurité sociale. Chapitre premier. Dispositions générales", 87, 98,
     "Immatriculation de l'employeur, affiliation en deux mois, déclaration et paiement des cotisations, travailleurs occasionnels, revalorisation."),
    ("titre-4-chapitre-2-accidents-du-travail", "Titre IV, chapitre II : accidents du travail et maladies professionnelles", "Titre IV. Chapitre II. Accidents du travail et maladies professionnelles", 99, 185,
     "Définitions, déclaration en 48 heures, enquête, contrôle médical, indemnités journalières, rentes, prestations en nature, réadaptation, rechute."),
    ("titre-4-chapitre-3-prevention", "Titre IV, chapitre III : prévention des risques professionnels", "Titre IV. Chapitre III. Prévention des risques professionnels", 186, 192,
     "Politique nationale de sécurité et santé au travail, programme annuel, majoration de cotisation, fonds de prévention."),
    ("titre-4-chapitre-4-prestations-familiales", "Titre IV, chapitre IV : prestations familiales", "Titre IV. Chapitre IV. Prestations familiales", 193, 207,
     "Conditions d'ouverture, maintien des droits, allocations prénatales, de maternité et familiales, indemnités de congé de maternité, action sanitaire et sociale."),
    ("titre-4-chapitre-5-retraite-invalidite-survivants", "Titre IV, chapitre V : vieillesse, invalidité, survivants", "Titre IV. Chapitre V. Vieillesse, invalidité, survivants", 208, 253,
     "Régime général et régime complémentaire de retraite, délai de stage, anticipation, invalidité, réversion, remboursement des cotisations."),
    ("titre-5-travailleurs-independants", "Titre V : travailleurs indépendants", "Titre V. Du régime de sécurité sociale des travailleurs indépendants", 254, 261,
     "Régime obligatoire des indépendants, assurance retraite volontaire des Sénégalais de l'extérieur, affiliation, cotisations."),
    ("titre-6-assurance-maladie-universelle", "Titre VI : assurance maladie universelle", "Titre VI. Des régimes d'assurance maladie universelle", 262, 289,
     "Assurance maladie obligatoire des salariés (IPM), travailleurs non permanents, indépendants, assistance médicale, prestations et exclusions."),
    ("titre-7-contentieux-et-sanctions", "Titre VII : contentieux et sanctions", "Titre VII. Du contentieux et des sanctions", 290, 324,
     "Tribunal du travail, mise en demeure, contrainte, opposition, prescription, privilège, amendes, majorations de retard, taxation d'office."),
    ("titre-8-dispositions-transitoires-et-finales", "Titre VIII : dispositions transitoires et finales", "Titre VIII. Des dispositions transitoires et finales", 325, 326,
     "Procédures en cours, droits acquis, abrogation des lois de 1973 et de 1975."),
]


def page_de(n):
    for p in PAGES:
        if p[3] <= n <= p[4]:
            return p[0]
    raise ValueError(n)


def lien(n, texte=None):
    return '<a href="/code-securite-sociale/%s/#article-%d">%s</a>' % (page_de(n), n, texte or ("art. %d" % n))


_AUTRES = re.compile(r"(Code du travail|CCNI|CGI|Code général des impôts|Code de la famille|convention|décret n°|loi n°|Code pénal)[^.;()]{0,40}$", re.I)


def autoliens(html):
    """Transforme « art. 90 », « art. 90 et 93 », « art. 297 à 299 » en liens vers le Code,
    sauf quand la référence vise un autre texte (Code du travail, CCNI, CGI...)."""
    def remp(m):
        avant = html_courant[max(0, m.start() - 60):m.start()]
        if _AUTRES.search(avant):
            return m.group(0)
        bloc = m.group(0)
        def num(mm):
            n = int(mm.group(0))
            if 1 <= n <= 326:
                return lien(n, mm.group(0))
            return mm.group(0)
        tete = m.group(1)
        reste = bloc[len(tete):]
        return tete + re.sub(r"\d+", num, reste)
    # on ne touche pas aux zones déjà en lien
    morceaux = re.split(r"(<a\b.*?</a>)", html, flags=re.S)
    sortie = []
    for mo in morceaux:
        if mo.startswith("<a"):
            sortie.append(mo)
            continue
        global html_courant
        html_courant = mo
        sortie.append(re.sub(r"(\b(?:art\.|articles?)\s)(\d+(?:(?:\s?,\s?|\set\s|\sà\s)\d+)*)", remp, mo))
    return "".join(sortie)


html_courant = ""
