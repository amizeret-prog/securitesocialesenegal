# Annuaire : organismes de sécurité sociale et structures publiques de santé (relevé du 20 décembre 2026)
from gabarit import e, bandeau, page, avertissement, fil_jsonld

CHEMIN = "/annuaire-securite-sociale-sante/"
VERIF = "20 décembre 2026"
FICHES_LIEES = {"immatriculation-employeur-affiliation-salaries", "ipm-assurance-maladie-obligatoire-salaries", "soins-couverts-exclusions-ipm",
                "prestations-familiales-conditions", "retraite-ipres-age-delai-de-stage", "declaration-accident-du-travail-48-heures",
                "assistance-medicale-personnes-sans-ressources", "maternite-allocations-prenatales-indemnites", "declaration-nominative-paiement-cotisations",
                "travailleurs-independants-securite-sociale"}

NDAMLI = ("Portail commun CSS-IPRES (Ndamli), page Contact", "https://online.secusociale.sn/cssipreslanding/contact")
SNSERV = ("Sénégal Services, portail de l'État (page ancienne, consultée via un moteur de recherche)", "https://senegalservices.sn/")
PJ = ("Pages Jaunes du Sénégal (annuaire privé)", "http://pagesjaunesdusenegal.com/pages/resultat.php?quoi=CAISSE+DE+SECURITE+SOCIALE")
GOA = ("Go Africa Online (annuaire privé)", "https://www.goafricaonline.com/sn/385202-css-securite-sociale-dakar-senegal")
SENLOCAL = ("Senlocal (annuaire privé)", "https://senlocal.com/entreprises/sen-csu-agence-senegalaise-couverture-sanitaire-universelle")
DECRET = ("Décret n° 2025-1431 du 6 septembre 2025 portant répartition des services de l'État, article 2 (texte reproduit par GMS)", "https://www.gms.sn/senegal-le-decret-portant-repartition-des-services-de-letat-et-du-controle-des-etablissements-publics-publie/")

# (nom, type, région, adresse, contact, source, vérifié: True = lu sur la source officielle le 20/12/2026)
ORGANISMES = [
    ("Caisse de Sécurité sociale (CSS), siège", "CSS", "Dakar", "Place de l'OIT, BP 102, Dakar", "33 889 19 89 · caisse@secusociale.sn", NDAMLI, True),
    ("IPRES, siège", "IPRES", "Dakar", "22, avenue Léopold Sédar Senghor, BP 161, Dakar", "33 839 91 91 · cellulecom@ipres.sn", NDAMLI, True),
    ("Agence Dakar-Plateau", "CSS-IPRES", "Dakar", "2, boulevard Canal VI, Dakar (code postal 21830)", "33 889 19 89", NDAMLI, True),
    ("Agence Dakar-Port", "CSS-IPRES", "Dakar", "20, boulevard Djily Mbaye, Dakar (code postal 4101)", "33 823 83 01", NDAMLI, True),
    ("Agence Dakar Point E", "CSS-IPRES", "Dakar", "Rue Kaolack x Rue Fatick, Point E, Dakar", "33 839 68 00", NDAMLI, True),
    ("Agence Pikine-Guédiawaye", "CSS-IPRES", "Dakar", "Quartier Médina Gounass (code postal 100)", "33 837 03 01", NDAMLI, True),
    ("Agence Pikine", "CSS-IPRES", "Dakar", "Rue Dominique angle Tally Boumack, Pikine", "33 879 12 31", NDAMLI, True),
    ("Agence Rufisque (rue Kounoune)", "CSS-IPRES", "Dakar", "Rue Kounoune, Rufisque (code postal 145)", "33 836 33 90", NDAMLI, True),
    ("Agence Rufisque (Keury Kao)", "CSS-IPRES", "Dakar", "Keury Kao, Rufisque Est, angle Adama Lo", "33 879 20 01", NDAMLI, True),
    ("Agence Thiès", "CSS-IPRES", "Thiès", "Quartier Escale, Thiès", "33 939 78 00", NDAMLI, True),
    ("CSS, agence VDN (agence Mansour Kama)", "CSS", "Dakar", "Bande Verte, Cité Mourtada 2, VDN, Dakar", "", GOA, False),
    ("CSS, agence de Kaolack", "CSS", "Kaolack", "Rue Cheikh Ibra Fall, BP 52, Kaolack", "33 941 13 13", SNSERV, False),
    ("CSS, agence de Ziguinchor", "CSS", "Ziguinchor", "Rue de la Poste, BP 70, Ziguinchor", "33 991 12 82", PJ, False),
    ("CSS, agence de Richard-Toll", "CSS", "Saint-Louis", "Route nationale, BP 69, Richard-Toll", "33 963 34 68", SNSERV, False),
    ("CSS, agence de Saint-Louis", "CSS", "Saint-Louis", "Rue de France, Nord, BP 253, Saint-Louis", "", GOA, False),
    ("CSS, agence de Louga", "CSS", "Louga", "Boulevard de la Gouvernance, Grand Louga, BP 312, Louga", "", GOA, False),
    ("CSS, agence de Diourbel", "CSS", "Diourbel", "Lot n° 293, Square Établissement, Quartier Escale, BP 48, Diourbel", "", GOA, False),
    ("CSS, agence de Mbour", "CSS", "Thiès", "Quartier Escale, BP 1416, Mbour", "", GOA, False),
    ("CSS, agence de Kolda", "CSS", "Kolda", "Quartier Escale, BP 165, Kolda", "", GOA, False),
    ("CSS, agence de Tambacounda", "CSS", "Tambacounda", "Adresse non publiée dans la source", "33 981 11 29", PJ, False),
    ("IPRES, agence de Thiès", "IPRES", "Thiès", "BP 241, Thiès", "33 951 14 98", SNSERV, False),
    ("IPRES, agence de Kaolack", "IPRES", "Kaolack", "BP 340, Kaolack", "33 941 29 63", SNSERV, False),
    ("IPRES, agence de Saint-Louis", "IPRES", "Saint-Louis", "BP 378, Saint-Louis", "33 961 17 48", SNSERV, False),
    ("IPRES, agence de Louga", "IPRES", "Louga", "BP 319, Louga", "33 967 13 42", SNSERV, False),
    ("IPRES, agence de Diourbel", "IPRES", "Diourbel", "BP 111, Diourbel", "33 971 10 73", SNSERV, False),
    ("IPRES, agence de Ziguinchor", "IPRES", "Ziguinchor", "BP 273, Ziguinchor", "33 991 11 02", SNSERV, False),
    ("IPRES, agence de Kolda", "IPRES", "Kolda", "Adresse non publiée dans la source", "33 996 20 07", SNSERV, False),
    ("IPRES, agence de Tambacounda", "IPRES", "Tambacounda", "BP 43, Tambacounda", "33 981 13 40", SNSERV, False),
    ("SEN-CSU, Agence sénégalaise de la couverture sanitaire universelle, siège", "SEN-CSU", "Dakar", "Cité Keur Gorgui, immeuble El Hadji Serigne Mérina Sylla, Dakar", "Numéro vert 1222 · standard 33 859 15 15", SENLOCAL, False),
]

# (nom, catégorie indiquée dans le décret, région)
HOPITAUX = [
    ("Centre hospitalier universitaire de Fann", "CHU", "Dakar"),
    ("Hôpital Aristide Le Dantec", "Hôpital", "Dakar"),
    ("Centre hospitalier national d'Enfants Albert Royer", "Centre hospitalier national", "Dakar"),
    ("Centre hospitalier national Abass Ndao", "Centre hospitalier national", "Dakar"),
    ("Hôpital général Idrissa Pouye", "Hôpital", "Dakar"),
    ("Centre hospitalier national de Pikine", "Centre hospitalier national", "Dakar"),
    ("Centre hospitalier national Dalal Jamm", "Centre hospitalier national", "Dakar"),
    ("Centre hospitalier national d'Enfants de Diamniadio", "Centre hospitalier national", "Dakar"),
    ("Centre national d'Oncologie de Diamniadio", "Centre national", "Dakar"),
    ("Centre national psychiatrique de Thiaroye", "Centre national", "Dakar"),
    ("Hôpital Principal de Dakar (sous le contrôle du ministère des Forces armées)", "Hôpital", "Dakar"),
    ("Établissement public de santé de niveau 1 Youssou Mbargane de Rufisque", "EPS de niveau 1", "Dakar"),
    ("Établissement public de santé de niveau 1 Roi Baudouin de Guédiawaye", "EPS de niveau 1", "Dakar"),
    ("Établissement public de santé de niveau 1 Institut d'Hygiène sociale", "EPS de niveau 1", "Dakar"),
    ("Centre hospitalier national Matlaboul Fawzaïni de Touba", "Centre hospitalier national", "Diourbel"),
    ("Centre hospitalier national Cheikh Ahmadoul Khadim de Touba", "Centre hospitalier national", "Diourbel"),
    ("Centre hospitalier national Heinrich Lübke de Diourbel", "Centre hospitalier national", "Diourbel"),
    ("Établissement public de santé de niveau 1 de Touba Ndamatou", "EPS de niveau 1", "Diourbel"),
    ("Centre hospitalier national Seydi El Hadji Malick Sy de Tivaouane", "Centre hospitalier national", "Thiès"),
    ("Établissement public de santé de niveau 2 Mame Abdoul Aziz Dabakh de Tivaouane", "EPS de niveau 2", "Thiès"),
    ("Centre hospitalier régional El Hadji Amadou Shakir Ndiéguène de Thiès", "Centre hospitalier régional", "Thiès"),
    ("Centre hospitalier Thierno Mouhamadoul Mansour Barro de Mbour", "Centre hospitalier", "Thiès"),
    ("Centre hospitalier régional Ibrahima Abdoulaye Niasse de Kaolack", "Centre hospitalier régional", "Kaolack"),
    ("Centre hospitalier régional Amadou Sakhir Mbaye de Louga", "Centre hospitalier régional", "Louga"),
    ("Établissement public de santé de niveau 1 Magatte Lo de Linguère", "EPS de niveau 1", "Louga"),
    ("Centre hospitalier régional Lieutenant-Colonel Mamadou Diouf de Saint-Louis", "Centre hospitalier régional", "Saint-Louis"),
    ("Centre hospitalier régional de Ndioum", "Centre hospitalier régional", "Saint-Louis"),
    ("Établissement public de santé de niveau 1 de Richard Toll", "EPS de niveau 1", "Saint-Louis"),
    ("Centre hospitalier régional de Ziguinchor", "Centre hospitalier régional", "Ziguinchor"),
    ("Hôpital de la Paix de Ziguinchor", "Hôpital", "Ziguinchor"),
    ("Centre hospitalier régional de Kolda", "Centre hospitalier régional", "Kolda"),
    ("Centre hospitalier régional de Tambacounda", "Centre hospitalier régional", "Tambacounda"),
    ("Centre hospitalier régional Adja Marième Faye Sall de Fatick", "Centre hospitalier régional", "Fatick"),
    ("Centre hospitalier régional de Ourossogui", "Centre hospitalier régional", "Matam"),
    ("Hôpital régional de Matam", "Hôpital", "Matam"),
    ("Établissement public de santé de niveau 1 Cissé Kane des Agnam", "EPS de niveau 1", "Matam"),
    ("Centre hospitalier régional Amath Dansokho de Kédougou", "Centre hospitalier régional", "Kédougou"),
    ("Centre hospitalier régional Thierno Birahim Ndao de Kaffrine", "Centre hospitalier régional", "Kaffrine"),
    ("Centre hospitalier régional Amadou Tidiane Ba de Sédhiou", "Centre hospitalier régional", "Sédhiou"),
    ("Établissement public de santé de niveau 1 El Hadji Alioune Diagne Mbor", "EPS de niveau 1", "À confirmer"),
]

STYLE = """<style>
.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);border:0}
.ann-onglets{display:flex;gap:.5rem;flex-wrap:wrap;margin:1.2rem 0 .4rem}
.ann-onglets button{font:inherit;font-weight:700;padding:.6rem 1rem;border-radius:999px;border:1px solid var(--trait);background:var(--blanc);color:var(--v800);cursor:pointer}
.ann-onglets button[aria-selected=true]{background:var(--v800);color:var(--blanc);border-color:var(--v800)}
.ann-outils{display:flex;flex-wrap:wrap;gap:.7rem;margin:1rem 0}
.ann-outils input,.ann-outils select{font:inherit;padding:.65rem .9rem;border:1px solid var(--trait);border-radius:var(--r-s);background:var(--blanc);min-width:0;flex:1 1 14rem}
.ann-compte{color:var(--doux);font-size:.95rem;margin:.2rem 0 1rem}
.ann-liste{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(17rem,1fr));padding:0;margin:0;list-style:none}
.ann-carte{border:1px solid var(--trait);border-radius:var(--r);padding:1rem 1.1rem;background:var(--blanc);box-shadow:var(--ombre)}
.ann-carte h3{font-size:1.05rem;margin:0 0 .35rem}
.ann-carte p{margin:.15rem 0;font-size:.97rem}
.ann-region{display:inline-block;font-size:.8rem;font-weight:700;color:var(--v800);background:var(--v50);border-radius:999px;padding:.1rem .6rem;margin:0 .3rem .4rem 0}
.ann-src{font-size:.85rem;color:var(--doux)}
.ann-ok{display:inline-block;font-size:.78rem;font-weight:700;color:#1E6B3A;background:#E3F4E8;border-radius:999px;padding:.1rem .6rem}
.ann-conf{display:inline-block;font-size:.78rem;font-weight:700;color:var(--ambre);background:var(--ambre-50);border-radius:999px;padding:.1rem .6rem}
.ann-encadre{background:var(--surface);border:1px solid var(--trait);border-radius:var(--r);padding:1rem 1.2rem;margin:1.2rem 0}
</style>"""

SCRIPT = """<script>
(function(){var q=document.getElementById('ann-q'),r=document.getElementById('ann-r'),c=document.getElementById('ann-n'),onglet='org';
var bts=[].slice.call(document.querySelectorAll('.ann-onglets button'));
function n(s){return (s||'').toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'');}
function f(){var t=n(q.value),g=r.value,k=0;
[].forEach.call(document.querySelectorAll('[data-panneau]'),function(p){p.hidden=p.dataset.panneau!==onglet;});
[].forEach.call(document.querySelectorAll('[data-panneau="'+onglet+'"] .ann-carte'),function(i){var ok=(!g||i.dataset.region===g)&&(!t||n(i.textContent).indexOf(t)>-1);i.hidden=!ok;if(ok)k++;});
c.textContent=k+(k>1?' adresses affichées':' adresse affichée');}
bts.forEach(function(b){b.addEventListener('click',function(){onglet=b.dataset.onglet;bts.forEach(function(x){x.setAttribute('aria-selected',x===b);});f();});});
if(location.hash==='#sante'){onglet='sante';bts.forEach(function(x){x.setAttribute('aria-selected',x.dataset.onglet==='sante');});}
q.addEventListener('input',f);r.addEventListener('change',f);f();})();
</script>"""


def lien_fiche():
    return '<div class="outil-lien"><p>À quel guichet s\'adresser ?</p><a class="bouton" href="%s">Voir l\'annuaire CSS, IPRES, CSU et hôpitaux</a></div>' % CHEMIN


def _carte_org(o):
    nom, typ, reg, adr, contact, src, ok = o
    badge = '<span class="ann-ok">Vérifié le %s</span>' % VERIF if ok else '<span class="ann-conf">À confirmer</span>'
    return ('<li class="ann-carte" data-region="%s"><span class="ann-region">%s</span><span class="ann-region">%s</span><h3>%s</h3><p>%s</p>%s%s'
            '<p class="ann-src">Source : <a href="%s" rel="noopener">%s</a></p></li>') % (
        e(reg), e(reg), e(typ), e(nom), e(adr), ('<p>%s</p>' % e(contact)) if contact else "", "<p>%s</p>" % badge, src[1], e(src[0]))


def _carte_hop(h):
    nom, cat, reg = h
    return ('<li class="ann-carte" data-region="%s"><span class="ann-region">%s</span><span class="ann-region">%s</span><h3>%s</h3>'
            '<p class="ann-src">Source : <a href="%s" rel="noopener">décret n° 2025-1431</a>. Adresse et téléphone non publiés dans ce texte.</p></li>') % (
        e(reg), e(reg), e(cat), e(nom), DECRET[1])


def page_annuaire(sm):
    regs = {o[2] for o in ORGANISMES} | {h[2] for h in HOPITAUX}
    regions = sorted(regs, key=lambda x: (x == "À confirmer", x != "Dakar", x))
    opts = '<option value="">Toutes les régions</option>' + "".join('<option>%s</option>' % e(x) for x in regions)
    n_ok = sum(1 for o in ORGANISMES if o[6])
    org = "".join(_carte_org(o) for o in ORGANISMES)
    hop = "".join(_carte_hop(h) for h in HOPITAUX)
    corps = (
        STYLE +
        '<p class="chapo">Où s\'adresser pour les cotisations, les allocations familiales, un accident du travail, la retraite ou la couverture maladie : les agences de la CSS et de l\'IPRES, la SEN-CSU et les hôpitaux publics, région par région.</p>'
        '<div class="ann-encadre"><p><strong>Comment lire cet annuaire.</strong> « Vérifié » signifie que l\'adresse a été lue le %s sur le portail officiel commun de la CSS et de l\'IPRES. « À confirmer » signifie qu\'elle vient d\'une page publique ancienne ou d\'un annuaire privé : appelez avant de vous déplacer. Les sites secusociale.sn et ipres.sn ne répondaient pas le jour de notre vérification. Le portail commun ne précise pas, pour chaque agence, si elle relève de la CSS ou de l\'IPRES : nous l\'indiquons « CSS-IPRES ».</p></div>' % VERIF +
        '<div class="ann-onglets" role="tablist"><button type="button" role="tab" data-onglet="org" aria-selected="true">Organismes (%d)</button><button type="button" role="tab" data-onglet="sante" aria-selected="false">Hôpitaux publics (%d)</button></div>' % (len(ORGANISMES), len(HOPITAUX)) +
        '<div class="ann-outils" role="search"><label class="sr-only" for="ann-q">Rechercher</label><input id="ann-q" type="search" placeholder="Ville, organisme ou hôpital (ex : Pikine, IPRES, Touba)" autocomplete="off">'
        '<label class="sr-only" for="ann-r">Région</label><select id="ann-r">%s</select></div>' % opts +
        '<p class="ann-compte" id="ann-n" aria-live="polite"></p>'
        '<div data-panneau="org"><ul class="ann-liste">%s</ul>' % org +
        '<h2>La SEN-CSU dans les régions</h2><p>La SEN-CSU dispose d\'un service régional dans les régions, mais leurs adresses ne sont pas publiées en ligne de façon vérifiable. Pour vous inscrire ou être orienté : le numéro vert <a href="tel:1222">1222</a>, l\'application SEN CSU, ou les Espaces Sénégal Services de votre département, où l\'enrôlement est possible selon la SEN-CSU.</p>'
        '<h2>Et mon IPM ?</h2><p>Depuis la loi n° 2026-19, tout employeur doit affilier ses salariés à une institution de prévoyance maladie (IPM). Il n\'existe pas de liste officielle des IPM publiée en ligne que nous ayons pu vérifier : nous n\'en publions donc pas. Pour trouver la vôtre, demandez à votre service RH ou à votre employeur le nom de l\'IPM et votre numéro d\'adhérent, regardez votre bulletin de paie (la cotisation IPM y figure) ou votre carte d\'IPM. Le décret de répartition des services de l\'État cite aussi l\'Institution de Coordination de l\'Assurance maladie obligatoire, qui coordonne les IPM. Le détail des règles : <a href="/fiches/ipm-assurance-maladie-obligatoire-salaries/">IPM, l\'assurance maladie obligatoire des salariés</a>.</p></div>'
        '<div data-panneau="sante" id="sante" hidden><ul class="ann-liste">%s</ul>' % hop +
        '<p>Cette liste reprend les hôpitaux et centres hospitaliers publics cités dans le décret n° 2025-1431 du 6 septembre 2025 (article 2). Le niveau (1, 2 ou 3) n\'est indiqué que lorsque le décret le précise. La région est déduite de la ville du nom de l\'établissement ; pour l\'EPS El Hadji Alioune Diagne Mbor, le décret ne donne pas la ville, elle reste à confirmer. Les centres de santé, postes de santé, structures militaires autres que l\'Hôpital Principal et cliniques privées n\'y figurent pas.</p></div>'
        '<h2>Ce qu\'il faut savoir</h2><ul>'
        '<li>%d adresses sur %d sont vérifiées sur la source officielle ; les autres sont marquées « à confirmer ».</li>'
        '<li>Beaucoup de démarches de l\'employeur se font désormais en ligne sur le portail commun <a href="https://online.secusociale.sn/cssipres" rel="noopener">Ndamli</a> de la CSS et de l\'IPRES.</li>'
        '<li>Vous voyez une adresse fausse ou une agence manquante ? <a href="/poser-une-question/?depuis=annuaire">Signalez-la</a> : nous corrigeons après vérification.</li></ul>' % (n_ok, len(ORGANISMES)) +
        avertissement() + SCRIPT
    )
    fil = [(CHEMIN, "Annuaire CSS, IPRES, CSU et hôpitaux")]
    main = bandeau(fil, "Annuaire de la sécurité sociale et de la santé au Sénégal") + '<div class="conteneur page-simple"><div class="prose article">%s</div></div>' % corps
    items = [{"@type": "GovernmentOffice", "name": o[0], "address": {"@type": "PostalAddress", "streetAddress": o[3], "addressRegion": o[2], "addressCountry": "SN"}} for o in ORGANISMES]
    items += [{"@type": "Hospital", "name": h[0], "address": {"@type": "PostalAddress", "addressRegion": h[2], "addressCountry": "SN"}} for h in HOPITAUX if h[2] != "À confirmer"]
    liste = {"@context": "https://schema.org", "@type": "ItemList", "name": "Organismes de sécurité sociale et hôpitaux publics du Sénégal", "numberOfItems": len(items),
             "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": it} for i, it in enumerate(items)]}
    page(CHEMIN, "Annuaire CSS, IPRES, SEN-CSU et hôpitaux publics au Sénégal : adresses et téléphones (2026)",
         "Agences de la Caisse de Sécurité sociale et de l'IPRES, SEN-CSU et hôpitaux publics, par région : adresses, téléphones, statut de vérification et source de chaque entrée.",
         main, jsonld=[fil_jsonld(fil), liste])
    sm(CHEMIN, "0.8")
