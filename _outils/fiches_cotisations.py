# -*- coding: utf-8 -*-
"""Fiches : cotisations et déclarations, contrôle et litiges."""

CLEISS = ("Taux et plafonds au 1er janvier 2026 publiés par le CLEISS (« Les cotisations au Sénégal »)", "secondaire")
JO = lambda a: ("Loi n° 2026-19 du 3 septembre 2026 portant Code de la sécurité sociale, " + a, "jo")

FICHES = [
dict(
slug="immatriculation-employeur-affiliation-salaries", theme="cotisations-et-declarations",
court="Immatriculation et affiliation",
h1="Immatriculation de l'employeur et affiliation des salariés : qui, quand, comment",
title="Immatriculation employeur et affiliation des salariés au Sénégal (Code 2026)",
desc="Tout employeur doit s'immatriculer auprès des institutions de prévoyance sociale et affilier chaque salarié dans les deux mois de l'embauche, IPM comprise, quel que soit l'effectif. Ce que dit le Code de 2026.",
arts="Code de la sécurité sociale 2026, art. 89, 90, 99, 242, 243 et 268", statut="ok",
essentiel="Tout employeur doit s'immatriculer auprès des institutions de prévoyance sociale (art. 89) ; le Code ne fixe pas de délai pour cette formalité, renvoyée aux règlements intérieurs des institutions. L'employeur affilie ensuite chaque travailleur dans un délai de deux mois à compter de son premier embauchage (art. 90). L'affiliation à une institution d'assurance maladie (IPM) est obligatoire pour tout employeur, quel que soit son effectif (art. 268). Sans affiliation maladie, l'employeur paie lui-même la totalité des frais médicaux du salarié et de sa famille.",
corps="""
<h2 id="deux-formalites">Deux formalités distinctes</h2>
<p>Le Code distingue deux opérations que l'on confond souvent :</p>
<ul>
<li><strong>L'immatriculation</strong> concerne l'entreprise. C'est la procédure par laquelle l'employeur s'enregistre auprès des institutions de prévoyance sociale pour déclarer et cotiser pour ses travailleurs (art. 3). Tout employeur au sens du Code du travail y est tenu (Code de la sécurité sociale, art. 89). Le Code ne fixe pas de délai : il renvoie aux règlements intérieurs des institutions. Faites-le au plus tard avant l'expiration du délai d'affiliation de deux mois de votre premier salarié (art. 90).</li>
<li><strong>L'affiliation</strong> concerne chaque salarié. C'est son rattachement obligatoire aux régimes de sécurité sociale (art. 3). L'employeur l'accomplit dans les <strong>deux mois</strong> qui suivent le premier embauchage du travailleur (art. 90).</li>
</ul>
<p>Les modalités pratiques (formulaires, pièces, canal de dépôt) relèvent des règlements intérieurs de chaque institution (art. 89 et 90). Le Code autorise aussi les institutions à dématérialiser l'ensemble de ces procédures (art. 70).</p>

<h2 id="aupres-de-qui">Auprès de qui ?</h2>
<p>Le Code parle d'« institutions de prévoyance sociale » sans les nommer. En pratique, au Sénégal :</p>
<div class="table-defile"><table>
<thead><tr><th>Branche</th><th>Institution en pratique</th><th>Base dans le Code</th></tr></thead>
<tbody>
<tr><td>Accidents du travail, maladies professionnelles, prestations familiales</td><td>Caisse de sécurité sociale (CSS)</td><td>art. 99 à 207</td></tr>
<tr><td>Retraite du régime général et régime complémentaire</td><td>Institution de prévoyance retraite du Sénégal (IPRES)</td><td>art. 208 à 253</td></tr>
<tr><td>Soins médicaux des salariés et de leur famille</td><td>Institution de prévoyance maladie (IPM) d'entreprise ou interentreprises</td><td>art. 262 à 278</td></tr>
</tbody></table></div>
<p>Un employeur déjà immatriculé au régime général de retraite est immatriculé d'office au régime complémentaire (art. 242). Relèvent en plus de ce régime, à compter de leur date d'embauche, les salariés restés au moins trente jours dans l'établissement dont le salaire dépasse le plafond du régime général de retraite (art. 243). Le critère légal est le dépassement du plafond, non le statut de cadre.</p>

<h2 id="l-ipm-pour-tous">L'assurance maladie : obligatoire dès le premier salarié</h2>
<p>L'article 268 est sans ambiguïté : l'affiliation des travailleurs à une institution chargée du régime d'assurance maladie est obligatoire <strong>pour tout employeur quel que soit son effectif</strong>. La couverture porte sur le travailleur, son conjoint au sens du Code de la famille et ses enfants à charge (art. 269).</p>
<p>Pour les travailleurs non permanents (apprenti, stagiaire, travailleur occasionnel, CDD de trois mois au plus, saisonnier), le Code crée une institution interentreprises spécifique (art. 270). Son organisation sera fixée par arrêté (art. 270). Les modalités pratiques de la couverture maladie obligatoire sont, elles, renvoyées à un décret (art. 268). En attendant ces textes, interrogez l'IPM de l'entreprise.</p>

<h2 id="consequences">Ce que coûte une affiliation oubliée</h2>
<ul>
<li><strong>Maladie</strong> : sans affiliation, l'employeur prend en charge la totalité des frais médicaux, pharmaceutiques et d'hospitalisation du salarié malade et de sa famille, sans préjudice d'une amende administrative de l'inspecteur du travail et de la sécurité sociale, dont les manquements visés et les montants doivent être fixés par un décret non publié à ce jour (art. 268 et 309).</li>
<li><strong>Cotisations</strong> : elles restent dues. L'institution peut procéder à une taxation d'office (art. 321) et appliquer des majorations de retard de 10 % par mois ou fraction de mois, dans la limite d'un plafond annuel de 50 % des sommes dues (art. 320).</li>
<li><strong>Salarié</strong> : il peut demander à tout moment à l'institution l'état de ses cotisations, et poursuivre l'employeur devant le tribunal du travail pour obtenir réparation du préjudice subi (art. 305).</li>
</ul>

<h2 id="exemple">Exemple</h2>
<p>Une boutique de Thiès embauche Moussa le 10 février 2027. L'employeur doit l'avoir affilié au plus tard le <strong>10 avril 2027</strong>. Si la boutique n'a encore jamais employé personne, elle doit d'abord s'immatriculer. Moussa doit aussi être rattaché à une IPM, même si la boutique n'a qu'un salarié.</p>
<p>Calculez la date limite pour chaque embauche avec le <a href="/outils/echeances-cotisations-affiliation/">calculateur d'échéances</a>.</p>

<h2 id="erreurs-frequentes">Les erreurs fréquentes</h2>
<ul>
<li>Attendre la fin de la période d'essai pour affilier : le délai de deux mois court dès l'embauche.</li>
<li>Croire que l'IPM n'est obligatoire qu'au-delà d'un certain effectif : le Code de 2026 la rend obligatoire quel que soit l'effectif.</li>
<li>Oublier les apprentis et stagiaires : ils sont couverts contre les accidents du travail et l'obligation d'affiliation incombe à la structure qui les encadre (art. 99).</li>
</ul>
""",
faq=[
("Dans quel délai faut-il affilier un nouveau salarié ?", "Dans les deux mois qui suivent son premier embauchage (Code de la sécurité sociale 2026, art. 90)."),
("Une entreprise d'un seul salarié doit-elle adhérer à une IPM ?", "Oui. L'affiliation au régime d'assurance maladie est obligatoire pour tout employeur, quel que soit son effectif (art. 268)."),
("Que risque l'employeur qui n'affilie pas son salarié à une IPM ?", "Il supporte la totalité des frais médicaux, pharmaceutiques et d'hospitalisation du salarié et de sa famille, et pourra se voir infliger une amende administrative de l'inspecteur du travail et de la sécurité sociale, dont le décret d'application n'est pas publié à ce jour (art. 268 et 309)."),
],
sources=[JO("art. 3, 70, 89, 90, 99, 242, 243, 268 à 270, 305, 309, 320 et 321")],
voir=["declaration-nominative-paiement-cotisations", "ipm-assurance-maladie-obligatoire-salaries", "salarie-non-declare-cotisations-non-versees"],
outil="echeances-cotisations-affiliation",
),

dict(
slug="taux-cotisations-sociales-ipres-css-ipm", theme="cotisations-et-declarations",
court="Taux et répartition des cotisations",
h1="Taux de cotisations sociales au Sénégal : IPRES, CSS, IPM et ce que change le Code 2026",
title="Taux de cotisations sociales Sénégal 2026 : IPRES, CSS, IPM, plafonds",
desc="IPRES 14 % (8,4 % employeur, 5,6 % salarié), régime complémentaire 6 %, CSS 7 % et accidents du travail 1 à 5 %, IPM : taux et plafonds en vigueur, et règles de fixation et de répartition du Code de la sécurité sociale 2026.",
arts="Code de la sécurité sociale 2026, art. 73 à 75, 212, 243 et 245", statut="attente",
essentiel="Le Code de 2026 ne fixe pas lui-même les taux : le ministre fixe par arrêté un taux maximal, et le cas échéant minimal, et chaque institution fixe ses taux dans ces limites (art. 74). Il fixe en revanche la répartition : prestations familiales et accidents du travail entièrement à la charge de l'employeur (art. 75), retraite à 60 % pour l'employeur et 40 % pour le salarié (art. 212 et 245). À notre connaissance, aucun arrêté pris en application du Code n'a modifié les taux publiés au 1er janvier 2026 par le CLEISS (source secondaire, dernière vérification le 14 décembre 2026) : confirmez-les sur vos avis d'échéance.",
corps="""
<h2 id="taux-en-vigueur">Les taux et plafonds en vigueur</h2>
<div class="table-defile"><table>
<thead><tr><th>Cotisation</th><th>Employeur</th><th>Salarié</th><th>Plafond mensuel</th></tr></thead>
<tbody>
<tr><td>IPRES, régime général de retraite</td><td>8,4 %</td><td>5,6 %</td><td>432 000 FCFA</td></tr>
<tr><td>IPRES, régime complémentaire</td><td>3,6 %</td><td>2,4 %</td><td>1 296 000 FCFA</td></tr>
<tr><td>CSS, prestations familiales</td><td>7 %</td><td>0</td><td>63 000 FCFA</td></tr>
<tr><td>CSS, accidents du travail et maladies professionnelles</td><td>1 %, 3 % ou 5 % selon le risque</td><td>0</td><td>63 000 FCFA</td></tr>
<tr><td>IPM, assurance maladie</td><td colspan="2">Selon l'IPM, la part du salarié ne pouvant excéder la moitié de la cotisation (art. 75)</td><td>Selon l'IPM</td></tr>
</tbody></table></div>
<p>Taux et plafonds au 1er janvier 2026 publiés par le CLEISS (source secondaire, dernière vérification le 14 décembre 2026). À notre connaissance, aucun arrêté pris en application du nouveau Code ne les a encore modifiés. Le Code ne fixe pas lui-même ces taux : ils relèvent d'arrêtés du ministre et des conseils d'administration des institutions (art. 74, 212 et 245). Confirmez-les sur vos avis d'échéance. Le taux accidents du travail de votre entreprise figure sur vos avis de la CSS.</p>
<p><strong>Régime complémentaire.</strong> Le critère légal n'est pas le statut de cadre : y relèvent, à compter de leur date d'embauche, les salariés restés au moins trente jours dans l'établissement dont le salaire dépasse le plafond du régime général (art. 243). La cotisation est de 6 %, dont 3,6 % pour l'employeur et 2,4 % pour le salarié (art. 245). Le Code ne précise pas l'assiette de cette cotisation : selon le CLEISS, elle porte sur la part du salaire comprise entre 432 000 et 1 296 000 FCFA, et certaines paies l'appliquent au salaire entier plafonné à 1 296 000 FCFA. Vérifiez la pratique de l'IPRES pour votre entreprise.</p>

<h2 id="qui-fixe-les-taux">Qui fixe les taux depuis 2026</h2>
<ul>
<li>Le <strong>ministre chargé de la Sécurité sociale</strong> fixe par arrêté, après consultation de l'institution, un taux maximal et s'il y a lieu un taux minimal pour chaque catégorie de risque (art. 74).</li>
<li>Le <strong>conseil d'administration</strong> de chaque institution fixe, dans ces limites et sur la base d'études actuarielles, des taux identiques pour toutes les entreprises et tous les assurés (art. 74). Pour la retraite, il fixe chaque année, au 4e trimestre, le taux d'appel de l'exercice suivant (art. 212 et 245).</li>
<li>Le taux <strong>accidents du travail</strong> fait exception : le ministre le fixe selon le niveau de risque du secteur d'activité de l'employeur ou de l'entreprise utilisatrice (art. 74).</li>
</ul>

<h2 id="repartition">Qui paie quoi</h2>
<ul>
<li><strong>Prestations familiales, accidents du travail et maladies professionnelles</strong> : à la charge exclusive de l'employeur. Toute convention contraire est nulle (art. 75).</li>
<li><strong>Vieillesse, invalidité, survivants et soins médicaux</strong> : partagés entre employeur et salarié selon des pourcentages fixés par arrêté. La part du salarié ne peut pas dépasser la moitié (art. 75).</li>
<li><strong>Retraite</strong> : le Code fixe directement la répartition à 60 % pour l'employeur et 40 % pour l'assuré, au régime général comme au régime complémentaire (art. 212 et 245). C'est exactement le partage 8,4 % et 5,6 % du taux de 14 %.</li>
</ul>
<p>La part salariale est précomptée sur chaque paie et le salarié ne peut pas s'y opposer. L'employeur reste seul redevable envers l'institution de la déclaration et du versement de l'ensemble (art. 75 et 91).</p>

<h2 id="exemple">Exemple chiffré</h2>
<p>Awa, comptable non cadre, salaire brut de <strong>350 000 FCFA</strong>, entreprise de services à 1 % d'accidents du travail. IPM non comptée.</p>
<div class="table-defile"><table>
<thead><tr><th>Cotisation</th><th>Base</th><th>Salariée</th><th>Employeur</th></tr></thead>
<tbody>
<tr><td>IPRES régime général</td><td>350 000</td><td>19 600</td><td>29 400</td></tr>
<tr><td>CSS prestations familiales</td><td>63 000</td><td>0</td><td>4 410</td></tr>
<tr><td>CSS accidents du travail</td><td>63 000</td><td>0</td><td>630</td></tr>
<tr><td><strong>Total</strong></td><td></td><td><strong>19 600 FCFA</strong></td><td><strong>34 440 FCFA</strong></td></tr>
</tbody></table></div>
<p>Refaites le calcul avec vos chiffres, IPM comprise, dans le <a href="/outils/calcul-cotisations-sociales/">calculateur de cotisations</a>.</p>

<h2 id="erreurs-frequentes">Les erreurs fréquentes</h2>
<ul>
<li>Retenir au salarié une part de cotisation de prestations familiales ou d'accidents du travail : c'est interdit et toute clause en ce sens est nulle (art. 75).</li>
<li>Appliquer le taux au salaire entier sans plafond.</li>
<li>Garder un ancien taux accidents du travail après un changement d'activité.</li>
</ul>
""",
faq=[
("Quel est le taux de cotisation IPRES en 2026 ?", "14 % au régime général, dont 8,4 % pour l'employeur et 5,6 % pour le salarié, dans la limite de 432 000 FCFA par mois. Les salariés dont le salaire dépasse le plafond du régime général et qui sont restés au moins trente jours dans l'établissement relèvent en plus du régime complémentaire, au taux de 6 % (3,6 % employeur et 2,4 % salarié) (art. 243 et 245). Le critère légal est le dépassement du plafond, non le statut de cadre. Le Code ne précise pas l'assiette de cette cotisation : vérifiez-la auprès de l'IPRES. Le partage des taux correspond à la règle des 60 % et 40 % du Code (art. 212 et 245)."),
("Le salarié paie-t-il une cotisation à la CSS ?", "Non. Les prestations familiales et les accidents du travail sont à la charge exclusive de l'employeur (art. 75)."),
("Les taux ont-ils changé avec le nouveau Code ?", "À notre connaissance, aucun arrêté pris en application du nouveau Code n'a modifié les taux et plafonds publiés au 1er janvier 2026 par le CLEISS (source secondaire, dernière vérification le 14 décembre 2026). Le Code ne fixe pas lui-même ces taux : ils relèvent d'arrêtés du ministre et des conseils d'administration des institutions (art. 74, 212 et 245). Confirmez-les sur vos avis d'échéance."),
],
sources=[JO("art. 73 à 75, 91, 212, 243 et 245"), CLEISS],
voir=["assiette-cotisations-salaire-soumis", "declaration-nominative-paiement-cotisations", "retraite-complementaire-cadres"],
outil="calcul-cotisations-sociales",
),

dict(
slug="assiette-cotisations-salaire-soumis", theme="cotisations-et-declarations",
court="Assiette des cotisations",
h1="Sur quoi calcule-t-on les cotisations sociales ? L'assiette selon le Code 2026",
title="Assiette des cotisations sociales au Sénégal : primes, avantages en nature, frais",
desc="Salaires, congés payés, primes, gratifications et avantages en nature entrent dans l'assiette des cotisations ; frais professionnels et remboursements de frais en sont exclus. Plancher au SMIG. Article 73 du Code de la sécurité sociale 2026.",
arts="Code de la sécurité sociale 2026, art. 73, 74, 91 et 99", statut="attente",
essentiel="Les cotisations portent sur l'ensemble des rémunérations, gains ou honoraires, dans la limite des plafonds (art. 73). Tout ce qui est versé en contrepartie ou à l'occasion du travail est compris : salaires, allocations de congés payés, indemnités, primes, gratifications, avantages en espèces et en nature. Seuls les frais professionnels et les remboursements de frais sont exclus. Une personne non rémunérée ou sans rémunération normale cotise sur le SMIG ou le SMAG (art. 73), sous réserve des assiettes particulières : allocation de l'apprenti et du stagiaire, base forfaitaire des élèves (art. 99), forfaits fixés par arrêté pour certaines catégories (art. 74).",
corps="""
<h2 id="ce-qui-entre">Ce qui entre dans l'assiette</h2>
<p>Sont des rémunérations soumises « toutes les sommes versées ou dues à l'assuré en contrepartie ou à l'occasion d'un travail » (art. 73), notamment :</p>
<ul>
<li>le salaire de base et les gains ;</li>
<li>les allocations de congés payés ;</li>
<li>les indemnités, primes et gratifications (ancienneté, rendement, treizième mois, prime de fin d'année...) ;</li>
<li>tous les autres avantages en espèces et en nature (logement, véhicule, nourriture...).</li>
</ul>
<p>Les avantages en nature sont évalués forfaitairement <strong>comme en matière d'impôt</strong> (art. 73) : on reprend la valeur retenue pour l'impôt sur le revenu. Le barème officiel (logement, véhicule, domestiques) est détaillé sur <a href="https://impotssenegal.com/fiches/avantages-en-nature-logement-voiture-salaire/?utm_source=securitesocialesenegal&amp;utm_medium=site&amp;utm_campaign=contenu&amp;utm_content=assiette" rel="noopener">impotssenegal.com</a>, avec un <a href="https://impotssenegal.com/outils/calcul-avantages-en-nature/?utm_source=securitesocialesenegal&amp;utm_medium=site&amp;utm_campaign=contenu&amp;utm_content=assiette" rel="noopener">calculateur</a>.</p>

<h2 id="ce-qui-sort">Ce qui en sort</h2>
<p>L'article 73 exclut deux catégories : les <strong>frais professionnels</strong> et les <strong>indemnités représentatives de remboursement de frais</strong>. Une indemnité qui rembourse une dépense réelle engagée pour le travail (déplacement, mission) n'est pas cotisable. Une somme forfaitaire versée sans lien avec une dépense réelle risque d'être requalifiée en complément de salaire.</p>
<p class="encart">Le Code ne liste pas les indemnités de rupture (licenciement, fin de CDD). L'article 73 vise « les indemnités » sans distinction et n'exclut expressément que les frais professionnels et les remboursements de frais : à la lettre, les indemnités de rupture entreraient donc dans l'assiette. La pratique des institutions peut être différente. En l'absence de texte d'application, interrogez votre caisse par écrit avant de les exclure.</p>

<h2 id="plancher">Un plancher : le salaire minimum</h2>
<p>Pour les personnes non rémunérées ou qui ne perçoivent pas une rémunération normale, la cotisation est calculée sur le <strong>salaire minimum interprofessionnel ou agricole garanti</strong> (SMIG ou SMAG). Au-dessus de ce minimum, c'est la rémunération réelle qui sert de base (art. 73).</p>
<p><strong>Assiettes particulières.</strong> Pour l'apprenti et le stagiaire, l'article 99 assoit les cotisations sur l'allocation qui leur est versée, aux taux applicables aux travailleurs ; pour les élèves et apprenants, sur une base forfaitaire fixée par arrêté. Cet article figure dans le chapitre des accidents du travail : il vaut donc au moins pour cette branche, et le Code ne dit pas expressément comment il s'articule avec la règle du SMIG de l'article 73 pour les autres branches. Faites confirmer la base retenue par l'institution. Plus largement, certaines catégories d'assurés cotisent sur un montant forfaitaire fixé par arrêté (art. 74).</p>

<h2 id="plafonds">Des plafonds par branche</h2>
<p>L'assiette est retenue « dans la limite des plafonds réglementaires » (art. 73). Chaque branche a son plafond mensuel : 432 000 FCFA pour la retraite du régime général, 1 296 000 FCFA pour le régime complémentaire, auquel relèvent les salariés dont le salaire dépasse le plafond du régime général (art. 243), 63 000 FCFA pour les prestations familiales et les accidents du travail (CLEISS, 1er janvier 2026). Le Code ne précise pas si le plafond du régime complémentaire s'applique à la tranche de salaire supérieure à 432 000 FCFA ou au salaire entier. Ces plafonds sont fixés par arrêté du ministre (art. 91) ; l'arrêté n'est pas reproduit ici, les montants viennent du CLEISS (source secondaire, vérifiés le 14 décembre 2026). Si un salarié travaille pour plusieurs employeurs, chacun déclare et cotise au prorata de la rémunération qu'il verse, dans la limite des plafonds (art. 91).</p>

<h2 id="exemple">Exemple</h2>
<p>Ibrahima touche 300 000 FCFA de salaire, 40 000 FCFA de prime de rendement et un remboursement de 25 000 FCFA de frais de mission sur justificatifs. L'assiette retraite est de <strong>340 000 FCFA</strong> : la prime est comprise, le remboursement de frais ne l'est pas.</p>

<h2 id="erreurs-frequentes">Les erreurs fréquentes</h2>
<ul>
<li>Exclure les primes ou la gratification de fin d'année : elles sont expressément visées.</li>
<li>Oublier l'avantage en nature logement ou véhicule.</li>
<li>Qualifier de « frais » un forfait versé sans dépense réelle.</li>
</ul>
""",
faq=[
("Les primes sont-elles soumises aux cotisations sociales ?", "Oui. Indemnités, primes et gratifications font partie des rémunérations soumises (art. 73)."),
("Les remboursements de frais sont-ils cotisables ?", "Non. Les frais professionnels et les indemnités représentatives de remboursement de frais sont exclus de l'assiette (art. 73)."),
("Comment évaluer un avantage en nature ?", "Forfaitairement, comme en matière d'impôt (art. 73)."),
("Sur quelle base cotise-t-on pour un apprenti ou un stagiaire ?", "L'article 99 assoit les cotisations sur l'allocation qui leur est versée, aux taux applicables aux travailleurs. Cet article figure dans le chapitre des accidents du travail : pour les autres branches, faites confirmer la base par l'institution (art. 73, 74 et 99)."),
],
sources=[JO("art. 73, 74, 91 et 99"), CLEISS],
voir=["taux-cotisations-sociales-ipres-css-ipm", "declaration-nominative-paiement-cotisations", "taxation-office-contestation"],
outil="calcul-cotisations-sociales",
),

dict(
slug="declaration-nominative-paiement-cotisations", theme="cotisations-et-declarations",
court="Déclarer et payer les cotisations",
h1="Déclaration nominative des salaires et paiement des cotisations : les échéances du Code 2026",
title="Déclaration et paiement des cotisations sociales au Sénégal : délais 2026",
desc="Paiement dans les quinze premiers jours de chaque mois à partir de vingt salariés, de chaque trimestre en dessous ; déclaration nominative mensuelle ou trimestrielle ; exigibilité immédiate en cas de cessation. Articles 91 à 93 du Code 2026.",
arts="Code de la sécurité sociale 2026, art. 91 à 93, 320 et 324", statut="ok",
essentiel="L'employeur verse les cotisations dans les quinze premiers jours de chaque mois s'il occupe vingt salariés ou plus, dans les quinze premiers jours de chaque trimestre en dessous (art. 93). Chaque versement est justifié par une déclaration nominative des salaires, mensuelle ou trimestrielle (art. 92). Une déclaration manquante coûte 1 % des sommes non déclarées par jour de retard (art. 324), le point de départ de ce retard n'étant pas précisé par le Code.",
corps="""
<h2 id="echeances">Les échéances de paiement</h2>
<div class="table-defile"><table>
<thead><tr><th>Effectif</th><th>Périodicité</th><th>Date limite</th></tr></thead>
<tbody>
<tr><td>Vingt salariés ou plus</td><td>Mensuelle</td><td>Dans les quinze premiers jours de chaque mois</td></tr>
<tr><td>Moins de vingt salariés</td><td>Trimestrielle</td><td>Dans les quinze premiers jours de chaque trimestre</td></tr>
</tbody></table></div>
<p>Source : article 93. Le Code ne précise pas si l'échéance porte sur la période écoulée : la pratique des caisses est de payer au début du mois ou du trimestre les cotisations de la période précédente.</p>
<p>Passé ce délai, les cotisations sont majorées de 10 % par mois ou fraction de mois de retard, dans la limite d'un plafond annuel de 50 % des sommes dues (art. 320).</p>

<h2 id="declaration-nominative">La déclaration nominative des salaires</h2>
<p>En justification de chaque versement, l'employeur fournit une déclaration nominative, mensuelle ou trimestrielle, des salaires versés à son personnel (art. 92). Il déclare l'ensemble des rémunérations servant de base au calcul et en verse le montant à l'échéance (art. 91).</p>
<p>Le défaut de déclaration est sanctionné à part : <strong>1 % du montant des sommes non déclarées par jour de retard</strong> (art. 324). Le Code ne prévoit pas de plafond pour cette pénalité. Il ne fixe pas non plus de date limite autonome pour la déclaration nominative, qui accompagne chaque versement (art. 92), ni le point de départ du retard visé par l'article 324 : la date d'échéance du paiement (art. 93) est la référence la plus probable, à confirmer auprès de votre institution.</p>

<h2 id="precompte">Le précompte de la part salariale</h2>
<p>Les sommes dues par les travailleurs sont précomptées d'office par l'employeur sur les salaires (art. 91). L'employeur est redevable de l'ensemble des cotisations, part salariale comprise (art. 75). Retenir la part salariale sans la reverser expose à des poursuites.</p>

<h2 id="cas-particuliers">Les cas particuliers de l'article 91</h2>
<ul>
<li><strong>Salarié à plusieurs employeurs</strong> : chacun déclare et cotise proportionnellement à la rémunération qu'il paie, dans la limite des plafonds.</li>
<li><strong>Cessation d'activité</strong> ou <strong>départ définitif d'un salarié</strong> : les cotisations deviennent immédiatement exigibles.</li>
<li><strong>Cession de l'activité</strong> : les cotisations sont à la charge du nouvel acquéreur. Le texte ne dit pas expressément s'il vise aussi les arriérés du cédant ; la lecture la plus prudente est de considérer qu'ils peuvent être réclamés au repreneur. Exigez une attestation de situation sociale du cédant avant la reprise.</li>
</ul>
<p>Les frais de versement (frais bancaires, de transfert) sont à la charge de l'employeur (art. 75).</p>

<h2 id="exemple">Exemple</h2>
<p>Un cabinet de 12 salariés paie par trimestre. Pour le trimestre janvier-mars, il verse et déclare au plus tard le <strong>15 avril</strong>. Dès qu'il occupe vingt salariés ou plus, il relève du paiement mensuel (art. 93). Le Code ne précise ni le mode de calcul de l'effectif ni la date de changement de périodicité : demandez à votre institution à partir de quelle échéance la bascule s'applique. Calculez vos échéances avec le <a href="/outils/echeances-cotisations-affiliation/">calculateur d'échéances</a> et les pénalités possibles avec le <a href="/outils/calcul-majorations-de-retard/">calculateur de majorations</a>.</p>

<h2 id="erreurs-frequentes">Les erreurs fréquentes</h2>
<ul>
<li>Rester en paiement trimestriel après avoir atteint vingt salariés.</li>
<li>Payer sans déposer la déclaration nominative : la pénalité de 1 % par jour s'applique quand même.</li>
<li>Reprendre une entreprise sans vérifier ses arriérés de cotisations.</li>
</ul>
""",
faq=[
("Quand faut-il payer les cotisations sociales au Sénégal ?", "Dans les quinze premiers jours de chaque mois pour un employeur de vingt salariés ou plus, de chaque trimestre sinon (art. 93)."),
("Quelle est la pénalité pour une déclaration nominative en retard ?", "1 % du montant des sommes non déclarées par jour de retard (art. 324). Le Code ne fixe pas de date limite propre à la déclaration nominative, qui accompagne chaque versement (art. 92) : la date d'échéance du paiement (art. 93) est la référence la plus probable, à confirmer auprès de votre institution."),
("Qui paie les cotisations impayées quand une entreprise est cédée ?", "L'article 91 met les cotisations à la charge du nouvel acquéreur en cas de cession d'activité. Le texte ne dit pas expressément s'il vise aussi les arriérés du cédant ; la lecture la plus prudente est de considérer qu'ils peuvent être réclamés au repreneur. Exigez une attestation de situation sociale du cédant avant la reprise."),
],
sources=[JO("art. 75, 91 à 93, 320 et 324")],
voir=["majorations-retard-penalites-cotisations", "taux-cotisations-sociales-ipres-css-ipm", "immatriculation-employeur-affiliation-salaries"],
outil="echeances-cotisations-affiliation",
),

dict(
slug="apprentis-stagiaires-occasionnels-securite-sociale", theme="cotisations-et-declarations",
court="Apprentis, stagiaires, occasionnels",
h1="Apprentis, stagiaires, élèves et travailleurs occasionnels : quelle sécurité sociale ?",
title="Sécurité sociale des stagiaires, apprentis et occasionnels au Sénégal (2026)",
desc="Les apprentis, stagiaires, élèves de la formation professionnelle et détenus sous contrat sont couverts contre les accidents du travail ; pour les non permanents, le Code prévoit une IPM interentreprises dont l'organisation reste à fixer par arrêté. Ce que prévoit le Code 2026.",
arts="Code de la sécurité sociale 2026, art. 94, 99, 108, 135, 136, 146 et 270", statut="attente",
essentiel="Le Code de 2026 couvre expressément contre les accidents du travail et les maladies professionnelles les apprentis, les stagiaires, les élèves et apprenants de la formation professionnelle et technique et les détenus disposant d'un contrat de travail (art. 99). C'est la structure qui encadre l'activité qui les affilie. Pour la maladie, le Code crée une institution interentreprises spécifique pour les apprentis, stagiaires, occasionnels, saisonniers et CDD de trois mois au plus (art. 270), dont l'organisation doit être fixée par arrêté. Plusieurs points dépendent encore de textes d'application (art. 94, 99, 146 et 270).",
corps="""
<h2 id="accidents-du-travail">Couverts contre les accidents du travail</h2>
<p>Outre les salariés, l'article 99 couvre contre les accidents du travail et les maladies professionnelles :</p>
<ul>
<li>l'apprenti ;</li>
<li>le stagiaire ;</li>
<li>l'élève ou l'apprenant d'un établissement de formation professionnelle et technique ou d'un centre d'apprentissage, et la personne placée dans un centre de formation, d'incubation, de réadaptation professionnelle ou de rééducation relevant du service de l'éducation surveillée, pour les maladies professionnelles ou les accidents survenus par le fait ou à l'occasion de cet enseignement ;</li>
<li>les détenus disposant d'un contrat de travail.</li>
</ul>
<p>L'affiliation incombe à la personne qui organise et encadre l'activité comportant le risque. Elle accomplit toutes les formalités d'affiliation, de déclaration et de prise en charge (art. 99).</p>

<h2 id="cotisations">Sur quelle base cotiser ?</h2>
<ul>
<li><strong>Apprenti et stagiaire</strong> : l'article 99, placé dans le chapitre des accidents du travail, assoit la cotisation sur l'allocation qui leur est versée, aux mêmes taux que pour les salariés.</li>
<li><strong>Élèves et apprenants</strong> : base forfaitaire fixée par arrêté du ministre (art. 99), arrêté dont le texte n'est pas reproduit ici.</li>
</ul>
<p>L'article 73 prévoit de son côté que la cotisation des personnes non rémunérées ou sans rémunération normale est calculée sur le SMIG ou le SMAG. Le Code ne dit pas expressément comment les deux règles s'articulent : la règle spéciale de l'article 99 devrait primer pour la cotisation accidents du travail, mais faites confirmer la base retenue par l'institution. Pour les autres branches (retraite, prestations familiales, maladie), le Code ne précise pas la base propre aux apprentis et stagiaires.</p>
<p>En cas d'accident, l'indemnité de l'apprenti est calculée sur au moins le salaire minimum de la catégorie de l'emploi qualifié où il aurait été classé (art. 135). Celle du stagiaire est égale au salaire minimum de la catégorie où il est classé (art. 136). Les règles particulières de calcul et de liquidation des rentes applicables aux apprentis et aux stagiaires sont fixées par arrêté du ministre chargé de la Sécurité sociale (art. 146) : ce régime d'indemnisation n'est donc pas complet tant que cet arrêté n'est pas publié.</p>

<h2 id="maladie">La couverture maladie des non permanents</h2>
<p>L'article 270 crée une institution de prévoyance sociale interentreprises de type spécifique pour les soins médicaux des travailleurs non permanents, notamment l'apprenti, le stagiaire, le travailleur occasionnel, le salarié en CDD de trois mois au plus et le travailleur saisonnier. Les modalités d'organisation et de fonctionnement de cette institution sont fixées par arrêté du ministre chargé de la Sécurité sociale : tant que cet arrêté n'est pas publié, renseignez-vous auprès de l'inspection du travail et de la sécurité sociale sur l'IPM compétente.</p>

<h2 id="occasionnels">Les travailleurs occasionnels</h2>
<p>Un décret doit fixer les conditions particulières dans lesquelles ils bénéficient des prestations (art. 94) ; il n'est pas publié à ce jour. En cas d'accident, l'employeur joint à la déclaration le bulletin de paie de la semaine de l'accident ou tout autre justificatif de paiement (art. 108).</p>

<h2 id="erreurs-frequentes">Les erreurs fréquentes</h2>
<ul>
<li>Penser qu'un stagiaire n'est pas couvert faute de contrat de travail.</li>
<li>Ne pas déclarer l'accident d'un apprenti dans les 48 heures.</li>
<li>Laisser un saisonnier sans couverture maladie.</li>
</ul>
""",
faq=[
("Un stagiaire est-il couvert en cas d'accident du travail ?", "Oui. Le Code de 2026 couvre expressément le stagiaire, et la structure qui l'encadre doit l'affilier (art. 99)."),
("Sur quelle base cotise-t-on pour un apprenti ?", "Pour la branche accidents du travail et maladies professionnelles, l'article 99 assoit la cotisation sur l'allocation qui lui est versée, aux mêmes taux que pour les salariés. L'article 73 prévoit par ailleurs un calcul sur le SMIG pour les personnes sans rémunération normale : le Code ne tranche pas expressément l'articulation, faites confirmer la base par l'institution."),
],
sources=[JO("art. 94, 99, 108, 135, 136, 146 et 270")],
voir=["immatriculation-employeur-affiliation-salaries", "declaration-accident-du-travail-48-heures", "ipm-assurance-maladie-obligatoire-salaries"],
),

dict(
slug="tres-petites-entreprises-mecanismes-simplifies", theme="cotisations-et-declarations",
court="Très petites entreprises",
h1="Très petites entreprises : les mécanismes simplifiés de sécurité sociale du Code 2026",
title="TPE au Sénégal : mécanismes simplifiés de sécurité sociale (Code 2026)",
desc="Le Code de la sécurité sociale 2026 prévoit des mécanismes simplifiés et obligatoires d'affiliation, de cotisation et de soins pour les unités économiques sous des seuils d'effectif et de chiffre d'affaires fixés par décret. État des lieux.",
arts="Code de la sécurité sociale 2026, art. 6, 87 et 267", statut="attente",
essentiel="Le Code annonce des mécanismes simplifiés et obligatoires pour les très petites unités économiques : dérogation aux règles d'affiliation, d'immatriculation, de cotisation et de recouvrement (art. 87), et gestion simplifiée des soins médicaux (art. 267). Les seuils d'effectif et de chiffre d'affaires, comme les modalités, dépendent de décrets non publiés à ce jour. En attendant, le droit commun s'applique.",
corps="""
<h2 id="ce-que-dit-le-code">Ce que dit le Code</h2>
<ul>
<li>Les régimes aménagent des mécanismes simplifiés au profit des très petites unités économiques (art. 6).</li>
<li>Par dérogation aux règles d'affiliation, d'immatriculation, de cotisation et de recouvrement, des mécanismes simplifiés <strong>et obligatoires</strong> sont institués pour les unités dont l'effectif et le chiffre d'affaires ne dépassent pas des seuils fixés par décret (art. 87).</li>
<li>Même logique pour les soins médicaux : des mécanismes simplifiés de gestion sont institués sous les mêmes conditions de seuils (art. 267).</li>
</ul>

<h2 id="en-attendant">En attendant le décret</h2>
<p>Les seuils et les modalités ne sont pas encore fixés. D'ici là, une petite entreprise applique les règles générales : immatriculation, affiliation de chaque salarié dans les deux mois, IPM obligatoire quel que soit l'effectif, paiement trimestriel sous vingt salariés.</p>
<p>Nous publierons le décret et son mode d'emploi dès sa parution sur la page des <a href="/textes-d-application/">textes d'application attendus</a>.</p>

<h2 id="ce-que-le-code-garantit">Ce que le Code garantit déjà</h2>
<p>Le Code qualifie ces mécanismes d'obligatoires (art. 87) : une très petite entreprise ne sera pas dispensée de sécurité sociale. Ils dérogent aux règles d'affiliation, d'immatriculation, de cotisation et de recouvrement ; le contenu exact de la couverture et des cotisations dépendra des décrets d'application, non publiés à ce jour.</p>
""",
faq=[
("Une très petite entreprise est-elle dispensée de cotisations ?", "Non. Le Code prévoit des mécanismes simplifiés et obligatoires, pas une dispense (art. 87). Les seuils seront fixés par décret."),
],
sources=[JO("art. 6, 87 et 267")],
voir=["immatriculation-employeur-affiliation-salaries", "declaration-nominative-paiement-cotisations"],
),

dict(
slug="majorations-retard-penalites-cotisations", theme="controle-et-litiges",
court="Majorations de retard",
h1="Cotisations payées en retard : majorations, pénalités et remise gracieuse",
title="Retard de paiement des cotisations sociales au Sénégal : 10 % par mois",
desc="Majoration de 10 % par mois ou fraction de mois de retard, plafonnée à 50 % par an ; pénalité de 1 % par jour pour défaut de déclaration ; remise gracieuse sur demande. Articles 320 et 324 du Code de la sécurité sociale 2026.",
arts="Code de la sécurité sociale 2026, art. 78, 319, 320 et 324", statut="ok",
essentiel="Une cotisation non versée à l'échéance est majorée de 10 % par mois ou fraction de mois de retard, jusqu'à un plafond annuel de 50 % des sommes dues (art. 320). Le défaut de déclaration nominative coûte en plus 1 % des sommes non déclarées par jour de retard (art. 324). L'employeur peut demander une remise totale ou partielle des majorations de retard (art. 320) ; le conseil d'administration répond dans les trois mois, par une décision motivée. Selon la définition du Code, la remise gracieuse vise aussi les pénalités pour défaut de déclaration (art. 3).",
corps="""
<h2 id="les-majorations">La majoration de retard</h2>
<p>Les cotisations non versées dans le délai donnent lieu, à titre de pénalité, à une <strong>majoration de 10 % par mois ou fraction de mois de retard</strong>, dans la limite d'un <strong>plafond annuel de 50 %</strong> des sommes dues (art. 320). Un jour de retard au-delà d'un mois compte pour un mois entier.</p>
<div class="table-defile"><table>
<thead><tr><th>Retard</th><th>Majoration</th><th>Sur 1 000 000 FCFA dus</th></tr></thead>
<tbody>
<tr><td>1 jour à 1 mois</td><td>10 %</td><td>100 000 FCFA</td></tr>
<tr><td>Plus de 1 mois à 2 mois</td><td>20 %</td><td>200 000 FCFA</td></tr>
<tr><td>Plus de 4 mois à 5 mois</td><td>50 %</td><td>500 000 FCFA</td></tr>
<tr><td>Au-delà de 5 mois, dans l'année</td><td>50 % (plafond)</td><td>500 000 FCFA</td></tr>
</tbody></table></div>
<p>Le texte ne précise pas comment le plafond annuel joue pour un retard de plus d'un an. Les frais de versement des majorations sont à la charge de l'employeur (art. 320).</p>

<h2 id="defaut-de-declaration">La pénalité pour défaut de déclaration</h2>
<p>L'employeur qui ne fournit pas la déclaration nominative des salaires (art. 92) encourt une pénalité de <strong>1 % du montant des sommes non déclarées par jour de retard</strong> (art. 324). Elle s'ajoute à la majoration de retard si les cotisations ne sont pas non plus payées. Aucun plafond n'est prévu. Le Code ne fixe pas de date limite propre à la déclaration nominative ni le point de départ de cette pénalité (art. 92) ; la date d'échéance du paiement (art. 93) est la référence la plus probable.</p>

<h2 id="remise-gracieuse">Obtenir une remise</h2>
<ul>
<li>Le conseil d'administration de l'institution peut accorder une remise totale ou partielle des majorations de retard, <strong>sur demande de l'employeur</strong> (art. 320).</li>
<li>Il examine la demande dans les trois mois et rend une décision motivée.</li>
<li>La demande ne suspend pas le paiement des majorations : payez d'abord le principal pour arrêter le compteur.</li>
</ul>
<p>Le Code définit la remise gracieuse comme la renonciation partielle ou totale de l'institution, sur demande du débiteur, aux majorations de retard ou aux pénalités consécutives au non-respect de l'obligation déclarative (art. 3). Selon cette définition, la pénalité de 1 % par jour de l'article 324 pourrait donc aussi faire l'objet d'une remise. L'article 320, qui organise la procédure, ne mentionne toutefois que les majorations de retard : demandez-la expressément et faites confirmer la lecture retenue par l'institution.</p>

<h2 id="autres-majorations">Une autre majoration : la prévention</h2>
<p>Une majoration de cotisations de 10 % peut aussi frapper l'employeur qui ne respecte pas les mesures de prévention prescrites par l'inspecteur du travail ou l'agent habilité de l'institution (art. 189 et 319).</p>

<h2 id="exemple">Exemple</h2>
<p>Une PME devait 2 400 000 FCFA de cotisations le 15 mars. Elle paie le 2 mai, soit un mois et dix-sept jours de retard : deux périodes entamées, majoration de <strong>20 %, soit 480 000 FCFA</strong>. Faites le calcul avec le <a href="/outils/calcul-majorations-de-retard/">calculateur de majorations</a>.</p>

<h2 id="erreurs-frequentes">Les erreurs fréquentes</h2>
<ul>
<li>Attendre la réponse à une demande de remise avant de payer : elle n'est pas suspensive.</li>
<li>Payer sans déclarer : la pénalité de 1 % par jour continue de courir.</li>
<li>Penser qu'une créance admise en non-valeur est effacée : la procédure peut reprendre à tout moment (art. 78).</li>
</ul>
""",
faq=[
("Quelle est la majoration pour retard de paiement des cotisations sociales ?", "10 % par mois ou fraction de mois de retard, dans la limite d'un plafond annuel de 50 % des sommes dues (art. 320)."),
("Peut-on obtenir l'annulation des majorations de retard ?", "Oui, en partie ou en totalité, sur demande de l'employeur au conseil d'administration de l'institution, qui statue dans les trois mois par une décision motivée (art. 320). La définition de la remise gracieuse vise aussi les pénalités pour défaut de déclaration (art. 3) : demandez-la expressément pour la pénalité de l'article 324 et confirmez la lecture auprès de l'institution."),
("La demande de remise suspend-elle le paiement ?", "Non (art. 320)."),
],
sources=[JO("art. 3, 78, 92, 189, 319, 320 et 324")],
voir=["mise-en-demeure-contrainte-opposition", "taxation-office-contestation", "declaration-nominative-paiement-cotisations"],
outil="calcul-majorations-de-retard",
),

dict(
slug="taxation-office-contestation", theme="controle-et-litiges",
court="Taxation d'office",
h1="Taxation d'office des cotisations : quand elle s'applique et comment la contester",
title="Taxation d'office des cotisations sociales au Sénégal : majoration de 70 %",
desc="Sans déclaration ou en cas de déclaration inexacte, l'institution peut taxer d'office : sur le salaire de la profession, ou sur la dernière déclaration majorée de 70 %. Contestation en 15 jours francs, réponse en 30 jours. Art. 321 à 323.",
arts="Code de la sécurité sociale 2026, art. 321 à 323", statut="ok",
essentiel="Si les rémunérations n'ont pas été déclarées ou si la déclaration est inexacte, l'institution peut fixer elle-même les cotisations (art. 321). Sans aucune déclaration antérieure, elle évalue d'après les salaires pratiqués dans la profession et le lieu. Avec une déclaration antérieure, elle retient cette déclaration majorée de 70 %. L'employeur conteste par écrit dans les quinze jours francs ; sans réponse de l'institution en trente jours francs, la taxation est annulée (art. 323).",
corps="""
<h2 id="quand">Quand l'institution peut taxer d'office</h2>
<p>Deux situations ouvrent la taxation d'office (art. 321) : les rémunérations n'ont pas été déclarées, ou les déclarations se révèlent inexactes.</p>

<h2 id="comment">Comment le montant est fixé</h2>
<div class="table-defile"><table>
<thead><tr><th>Situation</th><th>Base retenue</th></tr></thead>
<tbody>
<tr><td>L'employeur n'a jamais déclaré de rémunérations</td><td>Taux de salaire pratiqué dans la profession et au lieu considéré ; durée d'emploi établie par les déclarations des intéressés ou tout autre moyen de preuve</td></tr>
<tr><td>L'employeur a déjà déclaré</td><td>Dernière déclaration majorée de <strong>70 %</strong>, jusqu'à ce qu'un décompte sur bases réelles soit possible</td></tr>
</tbody></table></div>

<h2 id="notification">Ce que doit contenir la notification</h2>
<p>La décision est notifiée par écrit (huissier, voie administrative, lettre recommandée ou tout moyen laissant une trace écrite). Elle mentionne notamment les bases de calcul, les éléments d'évaluation, le montant des cotisations et contributions dues, et les voies et délais de recours (art. 322). Une notification qui omet ces mentions est fragile.</p>

<h2 id="contester">Contester : le calendrier</h2>
<ol>
<li><strong>15 jours francs</strong> à compter de la notification pour contester auprès de l'institution, par écrit et de façon motivée, pièces à l'appui (art. 323).</li>
<li>La contestation suspend l'émission de la contrainte, mais pas l'exigibilité des cotisations.</li>
<li>L'institution statue dans les <strong>30 jours francs</strong>. Sans réponse dans ce délai, <strong>la taxation est annulée</strong>.</li>
<li>La décision rendue sur la contestation peut faire l'objet d'un recours devant le tribunal du travail (art. 323). Le Code renvoie aux articles 302 à 306, qui ne fixent pas de délai pour saisir le tribunal : agissez sans attendre et, en cas de contrainte, respectez le délai d'opposition de quinze jours francs (art. 299).</li>
</ol>

<h2 id="exemple">Exemple</h2>
<p>Un atelier déclarait 1 500 000 FCFA de salaires par trimestre puis cesse de déclarer. L'institution le taxe sur 2 550 000 FCFA (1 500 000 + 70 %). L'atelier dépose, dans les quinze jours francs, ses bulletins de paie montrant une masse salariale réelle de 1 600 000 FCFA. L'institution doit statuer dans les trente jours francs : si elle retient les bulletins, les cotisations sont recalculées sur 1 600 000 FCFA de rémunérations au lieu de 2 550 000 FCFA ; si elle ne répond pas dans ce délai, la taxation est annulée (art. 323). Les montants de cet exemple sont des rémunérations, non des cotisations : les taux s'appliquent ensuite à ces bases.</p>

<h2 id="erreurs-frequentes">Les erreurs fréquentes</h2>
<ul>
<li>Laisser passer le délai de quinze jours francs.</li>
<li>Contester sans pièces : la contestation doit être motivée.</li>
<li>Croire que la contestation suspend tout : les cotisations restent exigibles.</li>
</ul>
""",
faq=[
("Qu'est-ce que la taxation d'office en sécurité sociale ?", "C'est la fixation des cotisations par l'institution elle-même quand l'employeur n'a pas déclaré ou a mal déclaré : sur les salaires de la profession, ou sur la dernière déclaration majorée de 70 % (art. 321)."),
("Quel délai pour contester une taxation d'office ?", "Quinze jours francs à compter de la notification. L'institution répond dans les trente jours francs, faute de quoi la taxation est annulée (art. 323)."),
],
sources=[JO("art. 299, 302 à 306 et 321 à 323")],
voir=["mise-en-demeure-contrainte-opposition", "majorations-retard-penalites-cotisations", "assiette-cotisations-salaire-soumis"],
),

dict(
slug="mise-en-demeure-contrainte-opposition", theme="controle-et-litiges",
court="Mise en demeure et contrainte",
h1="Recouvrement des cotisations : mise en demeure, contrainte, opposition et prescription",
title="Mise en demeure, contrainte et opposition : recouvrement des cotisations au Sénégal",
desc="Mise en demeure avec 30 jours francs pour régulariser, contrainte rendue exécutoire, opposition en 15 jours francs avec caution de la moitié de la créance, appel, privilège de 5 ans, prescription de 5 ans. Articles 297 à 307.",
arts="Code de la sécurité sociale 2026, art. 297 à 308", statut="ok",
essentiel="Toute poursuite commence par une mise en demeure qui laisse trente jours francs pour régulariser (art. 297). Ensuite, l'institution peut délivrer une contrainte rendue exécutoire par le président du tribunal du travail (art. 298). L'employeur dispose de quinze jours francs pour y faire opposition, avec des contestations sérieuses et une caution égale à la moitié de la créance (art. 299). L'action se prescrit par cinq ans à compter de l'exigibilité (art. 306).",
corps="""
<h2 id="les-etapes">Les étapes du recouvrement forcé</h2>
<ol>
<li><strong>Mise en demeure</strong> par huissier, voie administrative, lettre recommandée ou tout moyen laissant une trace écrite : l'employeur a <strong>30 jours francs</strong> à compter de sa réception pour régulariser (art. 297).</li>
<li><strong>Contrainte</strong> : si la mise en demeure reste sans effet, le directeur général ou le gérant de l'institution peut délivrer une contrainte, visée et rendue exécutoire par le président du tribunal du travail dans les cinq jours francs du dépôt. Elle est signifiée et s'exécute comme un titre exécutoire (art. 298).</li>
<li><strong>Avis à tiers détenteur</strong> : après notification de la contrainte, l'institution peut faire saisir les sommes détenues par un tiers (banque, client). Le tiers qui ne s'exécute pas devient personnellement débiteur (art. 307).</li>
</ol>

<h2 id="opposition">Faire opposition à la contrainte</h2>
<ul>
<li>Au greffe du tribunal du travail compétent, dans les <strong>15 jours francs</strong> de la réception, sous peine d'irrecevabilité (art. 299).</li>
<li>L'opposition n'est recevable, et l'exécution suspendue, que si l'employeur soulève des <strong>contestations sérieuses</strong> et fournit une <strong>caution bancaire ou un cautionnement égal à la moitié de la créance</strong> (art. 299).</li>
<li>Tentative de conciliation, puis jugement en chambre du conseil, non susceptible d'opposition (art. 301). Le tribunal peut ordonner l'exécution provisoire (art. 302).</li>
<li>Appel dans les <strong>15 jours francs</strong> du jugement contradictoire, par déclaration au greffe (art. 303), puis pourvoi en cassation (art. 304).</li>
</ul>

<h2 id="garanties">Les garanties de l'institution</h2>
<ul>
<li><strong>Privilège</strong> sur les biens meubles et <strong>hypothèque légale</strong> sur les immeubles pendant cinq ans à compter de l'exigibilité (art. 307).</li>
<li><strong>Prescription</strong> de l'action en recouvrement : cinq ans à compter de l'exigibilité (art. 306).</li>
<li><strong>Prescription pénale</strong> des infractions de recouvrement : trois ans, à compter de l'expiration du délai qui suit la mise en demeure (art. 308).</li>
</ul>
<p>Les institutions peuvent se mandater entre elles pour recouvrer leurs créances, ou recourir à des tiers avec l'autorisation de la tutelle (art. 76 et 296).</p>

<h2 id="que-faire">Que faire à réception d'une mise en demeure ?</h2>
<ol>
<li>Vérifier les périodes, les bases et les montants réclamés.</li>
<li>Si la somme réclamée résulte d'une taxation d'office, la contester par écrit et de façon motivée dans les quinze jours francs de sa notification : la contestation suspend l'émission de la contrainte, sans suspendre l'exigibilité des cotisations (art. 323).</li>
<li>Régulariser ou proposer un échéancier dans les trente jours francs.</li>
<li>Demander en parallèle la remise des majorations (art. 320).</li>
<li>Préparer la caution si une opposition à contrainte est envisagée.</li>
</ol>

<h2 id="erreurs-frequentes">Les erreurs fréquentes</h2>
<ul>
<li>Ignorer la mise en demeure : elle ouvre la voie à la contrainte et fait courir le délai pénal.</li>
<li>Former opposition sans caution : elle est irrecevable.</li>
<li>Laisser passer le délai de quinze jours francs.</li>
</ul>
""",
faq=[
("Combien de temps a l'employeur après une mise en demeure de la caisse ?", "Trente jours francs à compter de sa réception pour régulariser (art. 297)."),
("Comment contester une contrainte de la CSS ou de l'IPRES ?", "Par opposition au greffe du tribunal du travail dans les quinze jours francs, avec des contestations sérieuses et une caution égale à la moitié de la créance (art. 299)."),
("Au bout de combien de temps les cotisations sont-elles prescrites ?", "Cinq ans à compter de leur exigibilité (art. 306)."),
],
sources=[JO("art. 76, 296 à 308, 320 et 323")],
voir=["majorations-retard-penalites-cotisations", "taxation-office-contestation", "contentieux-securite-sociale-tribunal-du-travail"],
),

dict(
slug="salarie-non-declare-cotisations-non-versees", theme="controle-et-litiges",
court="Salarié non déclaré",
h1="Votre employeur ne vous a pas déclaré ou ne verse pas vos cotisations : vos droits",
title="Employeur qui ne déclare pas ou ne cotise pas : recours du salarié au Sénégal",
desc="Tout salarié peut demander à l'institution l'état de son affiliation et de ses cotisations, et poursuivre l'employeur devant le tribunal du travail pour réparation. Accidents du travail et frais médicaux : ce que prévoit le Code 2026.",
arts="Code de la sécurité sociale 2026, art. 109, 211, 244, 268 et 305", statut="ok",
essentiel="Vous pouvez demander à tout moment à l'institution de prévoyance sociale si vous êtes inscrit et où en sont vos cotisations (art. 305). Si l'employeur ne vous a pas affilié ou n'a pas versé tout ou partie des cotisations, vous pouvez le poursuivre devant le tribunal du travail pour obtenir réparation du préjudice. Sans IPM, c'est l'employeur qui paie vos frais médicaux (art. 268).",
corps="""
<h2 id="verifier">Vérifier sa situation</h2>
<p>« Tout travailleur peut solliciter et obtenir à tout moment de l'institution de prévoyance sociale, des renseignements sur son inscription dans ses livres et l'état de ses cotisations par son employeur » (art. 305). L'institution tient un compte individuel pour chaque assuré et doit l'en informer périodiquement (art. 77).</p>
<p>En pratique : demandez votre relevé à l'IPRES (retraite) et à la CSS (prestations familiales, accidents du travail), avec votre pièce d'identité et vos bulletins de paie.</p>

<h2 id="agir">Agir contre l'employeur</h2>
<ul>
<li><strong>Réparation</strong> : si l'employeur ne vous a pas affilié ou n'a pas versé tout ou partie des cotisations, vous pouvez le poursuivre devant le tribunal du travail du ressort pour obtenir réparation du préjudice subi (art. 305). La procédure est gratuite (art. 291).</li>
<li><strong>Signalement</strong> : l'inspection du travail et de la sécurité sociale contrôle l'application du Code ; elle pourra prononcer une amende administrative lorsque le décret prévu à l'article 309 sera publié. Elle constate aussi les infractions par procès-verbal (art. 316).</li>
</ul>

<h2 id="ce-qui-est-protege">Ce qui reste protégé, et ses limites</h2>
<ul>
<li><strong>Accident du travail</strong> : si l'employeur ne déclare pas, vous pouvez déclarer vous-même jusqu'à la fin de la deuxième année suivant l'accident (art. 109).</li>
<li><strong>Soins</strong> : sans affiliation à une IPM, l'employeur prend en charge la totalité de vos frais médicaux, pharmaceutiques et d'hospitalisation, et ceux de votre famille (art. 268).</li>
<li><strong>Retraite</strong> : les périodes de services effectifs déclarées et dûment justifiées sont validées « qu'elles aient ou non donné lieu à cotisation », mais seulement à partir de la date d'effet de l'adhésion de l'entreprise (art. 211 et 244). Si votre employeur n'est pas immatriculé ou ne vous a jamais déclaré, rien ne garantit que ces périodes soient validées d'office : demandez votre relevé, signalez la situation à l'institution et à l'inspection, et agissez en réparation devant le tribunal du travail (art. 305). Gardez vos contrats, bulletins et certificats de travail.</li>
</ul>

<h2 id="preuves">Les pièces à conserver</h2>
<ul>
<li>Contrat de travail, lettre d'engagement, bulletins de paie mentionnant les retenues IPRES et IPM.</li>
<li>Relevés de virements de salaire.</li>
<li>Certificat de travail à chaque départ.</li>
</ul>

<h2 id="erreurs-frequentes">Les erreurs fréquentes</h2>
<ul>
<li>Découvrir l'absence de cotisations au moment de liquider sa retraite : vérifiez chaque année.</li>
<li>Jeter ses anciens bulletins de paie.</li>
</ul>
""",
faq=[
("Comment savoir si mon employeur verse mes cotisations ?", "Demandez à l'institution de prévoyance sociale l'état de votre inscription et de vos cotisations : elle doit vous répondre (art. 305)."),
("Que faire si mon employeur ne m'a pas déclaré à l'IPRES ou à la CSS ?", "Vous pouvez le poursuivre devant le tribunal du travail pour obtenir réparation du préjudice subi (art. 305), et saisir l'inspection du travail et de la sécurité sociale."),
],
sources=[JO("art. 77, 109, 211, 244, 268, 291, 305, 309 et 316")],
voir=["immatriculation-employeur-affiliation-salaries", "contentieux-securite-sociale-tribunal-du-travail", "retraite-ipres-age-delai-de-stage"],
),

dict(
slug="contentieux-securite-sociale-tribunal-du-travail", theme="controle-et-litiges",
court="Litiges : tribunal du travail",
h1="Litige avec la CSS, l'IPRES ou une IPM : le contentieux de la sécurité sociale",
title="Contentieux de la sécurité sociale au Sénégal : tribunal du travail, gratuité",
desc="Les litiges de sécurité sociale (cotisations et prestations) relèvent du tribunal du travail, même contre l'État. Procédure gratuite, assistance judiciaire pour les victimes et allocataires. Articles 290 à 295 du Code 2026.",
arts="Code de la sécurité sociale 2026, art. 290 à 295, 299, 303 et 306", statut="ok",
essentiel="Sauf exception, tous les litiges nés du Code de la sécurité sociale vont devant le tribunal du travail, même quand l'État ou une collectivité est en cause (art. 292). Les procédures sont gratuites (art. 291). Les allocataires, les victimes d'accident du travail et leurs ayants droit, ainsi que les attributaires des prestations, bénéficient de l'assistance judiciaire en première instance et en appel, dans les conditions fixées par le Code du travail (Code de la sécurité sociale, art. 295).",
corps="""
<h2 id="deux-contentieux">Deux familles de litiges</h2>
<ul>
<li><strong>Recouvrement des cotisations</strong> : immatriculation, affiliation, déclarations nominatives, assiette, taux, non-reversement (art. 290). Procédure propre des articles 290 à 308 (art. 294) : mise en demeure, contrainte, opposition.</li>
<li><strong>Prestations</strong> : ouverture et liquidation des droits, service des prestations, qualité de bénéficiaire, contrôle médical (art. 290). Procédure : celle du Code du travail pour les prestations (Code de la sécurité sociale, art. 294).</li>
</ul>

<h2 id="quel-tribunal">Quel tribunal ?</h2>
<ul>
<li>Le <strong>tribunal du travail</strong>, compétent même contre une personne morale de droit public, sans formalité préalable (art. 292).</li>
<li>Sauf exception prévue par la loi, celui du <strong>lieu d'emploi ou de résidence du travailleur</strong> (art. 293).</li>
<li>Pour un accident du travail : celui du lieu de l'établissement auquel appartient la victime, ou, s'il est à l'étranger, du principal établissement de l'employeur au Sénégal (art. 293).</li>
</ul>

<h2 id="gratuite">Gratuité et assistance judiciaire</h2>
<p>Les procédures sont gratuites (art. 291). L'assistance judiciaire est accordée aux allocataires, aux victimes d'accident du travail, à leurs ayants droit et aux attributaires des prestations, en première instance et en appel, dans les conditions fixées par le Code du travail, y compris pour l'exécution des décisions (art. 295).</p>

<h2 id="avant-le-juge">Avant le juge : les recours internes</h2>
<ul>
<li>Désaccord médical : expertise par un médecin expert dont l'avis s'impose (art. 121 et 223).</li>
<li>Majorations de retard : demande de remise au conseil d'administration (art. 320). Chaque conseil comporte un comité de recours gracieux (art. 30).</li>
<li>Taxation d'office : contestation auprès de l'institution en quinze jours francs (art. 323).</li>
</ul>

<h2 id="delais">Les délais à ne pas manquer</h2>
<ul>
<li><strong>Opposition à contrainte</strong> : quinze jours francs à compter de sa réception, avec des contestations sérieuses et une caution égale à la moitié de la créance (art. 299).</li>
<li><strong>Appel</strong> : quinze jours francs à compter du jugement contradictoire, par déclaration au greffe (art. 303).</li>
<li><strong>Action en recouvrement des cotisations</strong> : prescrite par cinq ans à compter de l'exigibilité (art. 306).</li>
</ul>

<h2 id="erreurs-frequentes">Les erreurs fréquentes</h2>
<ul>
<li>Saisir le tribunal de grande instance : c'est le tribunal du travail qui est compétent.</li>
<li>Renoncer par crainte des frais : la procédure est gratuite.</li>
</ul>
""",
faq=[
("Quel tribunal pour un litige avec la CSS ou l'IPRES ?", "Sauf exception prévue par la loi, le tribunal du travail du lieu d'emploi ou de résidence du travailleur ; pour un accident du travail, celui du lieu de l'établissement auquel appartient la victime (art. 292 et 293)."),
("Faut-il payer pour engager une procédure contre une caisse de sécurité sociale ?", "Non, les procédures sont gratuites (art. 291)."),
],
sources=[JO("art. 30, 121, 223, 290 à 295, 299, 303, 306, 320 et 323")],
voir=["mise-en-demeure-contrainte-opposition", "salarie-non-declare-cotisations-non-versees", "controles-sanctions-fraude"],
),

dict(
slug="controles-sanctions-fraude", theme="controle-et-litiges",
court="Contrôles, fraude et sanctions",
h1="Contrôles, fraude aux prestations et sanctions pénales dans le Code de la sécurité sociale",
title="Contrôles et sanctions de la sécurité sociale au Sénégal : amendes, fraude",
desc="Agents habilités et inspecteurs du travail contrôlent les entreprises ; l'entrave aux agents des caisses est punie de 500 000 à 2 000 000 FCFA ; la fraude aux prestations relève de l'escroquerie. Articles 60 et 309 à 318.",
arts="Code de la sécurité sociale 2026, art. 60 et 309 à 318", statut="attente",
essentiel="Les entreprises sont contrôlées par l'inspection du travail et de la sécurité sociale et par des agents des institutions habilités chaque année (art. 60). Entraver l'action des agents habilités des institutions est puni de 500 000 à 2 000 000 FCFA d'amende et de quinze jours à trois mois d'emprisonnement, ou de l'une de ces deux peines (art. 313). Entraver l'inspecteur du travail et de la sécurité sociale est puni des peines prévues par le Code du travail (Code de la sécurité sociale, art. 312 ; Code du travail, art. 457) : 1 000 000 à 10 000 000 FCFA d'amende et trois mois à un an d'emprisonnement, ou l'une de ces deux peines (Code du travail, art. 457). La fraude ou la fausse déclaration pour obtenir des prestations est punie comme une escroquerie, avec remboursement de l'indu (art. 310). Le montant des amendes administratives sera fixé par décret (art. 309).",
corps="""
<h2 id="qui-controle">Qui contrôle</h2>
<ul>
<li><strong>L'inspection du travail et de la sécurité sociale</strong>, dans les conditions du Code du travail (Code de la sécurité sociale, art. 60). Elle constate les infractions par procès-verbal faisant foi jusqu'à preuve contraire (art. 316).</li>
<li><strong>Les agents des institutions</strong> dont la liste est fixée chaque année par le directeur général du Travail et de la Sécurité sociale (art. 60).</li>
<li><strong>Les officiers de police judiciaire</strong>, selon le droit commun (art. 317).</li>
</ul>

<h2 id="sanctions-employeur">Les sanctions</h2>
<div class="table-defile"><table>
<thead><tr><th>Manquement</th><th>Sanction</th><th>Article</th></tr></thead>
<tbody>
<tr><td>Manquements au Code et à ses règlements</td><td>Amende administrative de l'inspecteur, montants fixés par décret</td><td>art. 309</td></tr>
<tr><td>Entrave à l'inspecteur du travail et de la sécurité sociale</td><td>Peines du Code du travail : 1 000 000 à 10 000 000 FCFA et trois mois à un an, ou l'une des deux (Code du travail, art. 457)</td><td>art. 312</td></tr>
<tr><td>Entrave aux agents habilités des institutions</td><td>500 000 à 2 000 000 FCFA et 15 jours à 3 mois, ou l'une des deux</td><td>art. 313</td></tr>
<tr><td>Infractions multiples</td><td>Une amende par infraction, notamment par travailleur concerné</td><td>art. 318</td></tr>
</tbody></table></div>
<p>La responsabilité pénale des personnes morales peut être engagée (art. 315) et la récidive s'apprécie selon le Code pénal (art. 314).</p>

<h2 id="fraude">Fraude aux prestations</h2>
<p>Toute personne qui obtient ou tente d'obtenir des prestations indues par fraude ou fausse déclaration encourt les peines de l'escroquerie et doit rembourser l'indu (art. 310). Par exception, les prestations indûment versées à la suite d'une manœuvre frauduleuse ou d'une fausse déclaration de l'allocataire ne bénéficient pas de l'insaisissabilité ni de l'incessibilité (art. 95).</p>
<p>Pour l'employeur qui déclare des salaires inexacts, l'institution peut procéder à une taxation d'office (art. 321) et appliquer les majorations et pénalités des articles 320 et 324.</p>
<p>Les administrateurs, dirigeants et agents des institutions coupables de faux ou de détournement relèvent du Code pénal (art. 311).</p>

<h2 id="en-attente">Ce qui reste à préciser</h2>
<p>La liste des manquements passibles d'amende administrative et leurs montants dépendent d'un décret non publié à ce jour (art. 309).</p>
""",
faq=[
("Quelle sanction pour un employeur qui refuse le contrôle d'un agent de la caisse ?", "Une amende de 500 000 à 2 000 000 FCFA et un emprisonnement de quinze jours à trois mois, ou l'une de ces deux peines (art. 313)."),
("Que risque-t-on pour une fausse déclaration à la CSS ou à l'IPRES ?", "Pour obtenir des prestations indues, une fraude ou une fausse déclaration expose aux peines de l'escroquerie et au remboursement de l'indu (art. 310). Pour l'employeur qui déclare des salaires inexacts, l'institution peut procéder à une taxation d'office (art. 321) et appliquer les majorations et pénalités des articles 320 et 324."),
],
sources=[JO("art. 60, 95, 309 à 318, 320, 321 et 324")],
voir=["contentieux-securite-sociale-tribunal-du-travail", "taxation-office-contestation", "majorations-retard-penalites-cotisations"],
),
]
