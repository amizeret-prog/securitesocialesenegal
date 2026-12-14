# -*- coding: utf-8 -*-
"""Fiches : famille et maternité, retraite, santé, indépendants, institutions."""

JO = lambda a: ("Loi n° 2026-19 du 3 septembre 2026 portant Code de la sécurité sociale, " + a, "jo")
CT = lambda a: ("Loi n° 2026-18 portant Code du travail, " + a + " (Journal officiel n° 7931 du 17 septembre 2026)", "jo")
AGE = ("Âge de 60 ans appliqué par l'IPRES en vertu des textes antérieurs au Code de 2026", "secondaire")

FICHES = [
# ---------------- Famille ----------------
dict(
slug="prestations-familiales-conditions", theme="famille-et-maternite",
court="Prestations familiales : conditions",
h1="Prestations familiales : qui y a droit et quand le droit est maintenu",
title="Prestations familiales CSS au Sénégal : conditions d'ouverture et maintien (2026)",
desc="Salarié ayant des enfants à charge résidant au Sénégal, trois mois d'activité consécutifs et 18 jours ou 120 heures par mois ; droit maintenu en congé, maladie, maternité, perte d'emploi. Articles 193 à 198 du Code 2026.",
arts="Code de la sécurité sociale 2026, art. 193 à 198", statut="ok",
essentiel="Les prestations familiales sont ouvertes au salarié qui a à sa charge un ou plusieurs enfants résidant au Sénégal (art. 194). Il doit justifier de trois mois consécutifs d'activité et d'au moins dix-huit jours ou cent vingt heures de travail par mois (art. 195). Le droit est maintenu pendant les congés payés, les arrêts pour accident du travail, la maladie (douze mois au plus), le congé de maternité et, sous conditions, après une perte d'emploi (art. 196). Le père et la mère ne cumulent pas : le régime le plus avantageux s'applique (art. 197).",
corps="""
<h2 id="qui">Qui est couvert</h2>
<p>La branche est instituée au profit des travailleurs salariés relevant du Code du travail et du Code de la marine marchande, ayant à charge un ou plusieurs enfants résidant au Sénégal (art. 194). Le droit continue pendant une mission à l'étranger de six mois au plus, renouvelable une fois, et pendant un stage de formation à l'étranger.</p>
<p>Ne sont pas visés : les travailleurs dont les enfants relèvent d'un régime plus favorable, et ceux qui résident habituellement à l'étranger et viennent au Sénégal pour une mission de six mois au plus.</p>

<h2 id="conditions">Les conditions d'activité</h2>
<ul>
<li>Activité chez un ou plusieurs employeurs pendant <strong>trois mois consécutifs</strong> (art. 195).</li>
<li>Au moins <strong>dix-huit jours ou cent vingt heures</strong> de travail dans le mois.</li>
<li>Pour les emplois à horaire intermittent ou irrégulier, ce temps peut être apprécié sur deux mois dans le trimestre.</li>
<li>Le droit rétroagit à la date d'engagement, dans la limite d'un an.</li>
</ul>

<h2 id="maintien">Quand le droit est maintenu</h2>
<div class="table-defile"><table>
<thead><tr><th>Situation</th><th>Maintien</th></tr></thead>
<tbody>
<tr><td>Congé payé</td><td>Oui</td></tr>
<tr><td>Accident du travail, maladie professionnelle</td><td>Oui</td></tr>
<tr><td>Maladie constatée par certificat médical</td><td>Douze mois au plus</td></tr>
<tr><td>Congé de maternité</td><td>Oui</td></tr>
<tr><td>Perte d'emploi après 6 mois de présence continue</td><td>3 mois</td></tr>
<tr><td>Perte d'emploi après 12 mois</td><td>6 mois</td></tr>
<tr><td>Perte d'emploi après 18 mois et plus</td><td>12 mois</td></tr>
</tbody></table></div>
<p>Source : article 196. La perte d'emploi ne doit pas résulter d'un licenciement pour faute lourde, d'une démission ou d'un départ à la retraite. En cas de reprise d'emploi dans les six mois, les conditions de trois mois et de dix-huit jours ne sont pas opposées. Les prestations sont dues pour tout le mois où le droit prend fin.</p>
<p>Continuent aussi à percevoir les prestations : les veuves d'allocataires et les travailleurs en incapacité permanente totale après un accident du travail, pour les enfants restés à leur charge.</p>

<h2 id="montant">Le montant</h2>
<p>Le Code ne fixe pas de montant : le taux de base est fixé par décret en fonction du coût de la vie et de l'équilibre de la branche (art. 198). Consultez la CSS pour le montant en vigueur.</p>

<h2 id="erreurs-frequentes">Les erreurs fréquentes</h2>
<ul>
<li>Ne pas réclamer la rétroactivité : elle remonte jusqu'à un an.</li>
<li>Arrêter de déclarer ses enfants après une perte d'emploi alors que le droit est maintenu.</li>
</ul>
""",
faq=[
("Quelles conditions pour toucher les allocations familiales au Sénégal ?", "Être salarié avec des enfants à charge résidant au Sénégal, justifier de trois mois consécutifs d'activité et d'au moins dix-huit jours ou cent vingt heures de travail par mois (art. 194 et 195)."),
("Garde-t-on les allocations familiales après un licenciement ?", "Oui, trois, six ou douze mois selon l'ancienneté (six, douze ou dix-huit mois de présence), sauf faute lourde, démission ou retraite (art. 196)."),
],
sources=[JO("art. 193 à 198")],
voir=["allocations-familiales-enfants-age", "maternite-allocations-prenatales-indemnites", "salarie-non-declare-cotisations-non-versees"],
outil="droit-allocations-familiales",
),

dict(
slug="allocations-familiales-enfants-age", theme="famille-et-maternite",
court="Allocations familiales : quels enfants",
h1="Allocations familiales : enfants concernés, limites d'âge et prestations en nature",
title="Allocations familiales Sénégal : âge des enfants (2 à 18, 21 ou 25 ans)",
desc="Allocations familiales pour chaque enfant à charge de plus de deux ans et de moins de dix-huit ans ; 21 ans en apprentissage, 25 ans aux études ou en cas d'infirmité. Enfants légitimes, naturels, adoptés et sous tutelle. Art. 203 à 207.",
arts="Code de la sécurité sociale 2026, art. 199 à 207", statut="ok",
essentiel="Les allocations familiales sont versées pour chaque enfant à charge âgé de plus de deux ans et de moins de dix-huit ans (art. 203). La limite passe à vingt et un ans en apprentissage et à vingt-cinq ans pour les études ou en cas d'infirmité ou de maladie incurable empêchant de travailler. Ouvrent droit l'enfant légitime ou naturel, l'enfant adopté et l'enfant sous tutelle légale (art. 204). Avant deux ans, ce sont les allocations de maternité qui prennent le relais (art. 201).",
corps="""
<h2 id="age">Les limites d'âge</h2>
<div class="table-defile"><table>
<thead><tr><th>Situation de l'enfant</th><th>Âge ouvrant droit</th></tr></thead>
<tbody>
<tr><td>Cas général</td><td>Plus de 2 ans et moins de 18 ans</td></tr>
<tr><td>En apprentissage</td><td>Jusqu'à 21 ans</td></tr>
<tr><td>Poursuit des études</td><td>Jusqu'à 25 ans</td></tr>
<tr><td>Infirmité ou maladie incurable l'empêchant de travailler</td><td>Jusqu'à 25 ans</td></tr>
</tbody></table></div>
<p>Source : article 203. De la naissance au deuxième anniversaire, l'enfant ouvre droit aux allocations de maternité (art. 201).</p>

<h2 id="quels-enfants">Quels enfants</h2>
<p>L'enfant légitime et naturel de l'assuré, l'enfant adopté conformément à la loi, l'enfant placé sous sa tutelle légale (art. 204). L'enfant « à charge » est celui dont le logement, la nourriture, l'habillement, les soins et l'éducation sont assumés par l'assuré, et qui est enregistré à l'état civil (art. 3). Les prestations d'un enfant sous tutelle sont versées au tuteur ; celles d'un orphelin non placé sous tutelle à la personne qui en a la charge (art. 196).</p>

<h2 id="liste">Toutes les prestations familiales</h2>
<ul>
<li>Allocations prénatales (art. 200).</li>
<li>Allocations de maternité (art. 201).</li>
<li>Allocations familiales (art. 203).</li>
<li>Indemnités journalières de congé de maternité (art. 202).</li>
<li>Prestations en nature et action sanitaire, sociale et familiale, financées par un fonds dédié (art. 205 à 207).</li>
</ul>
<p>Les conditions d'attribution, de suspension et d'extinction sont fixées par décret (art. 204 et 205).</p>

<h2 id="exemple">Exemple</h2>
<p>Khady a trois enfants de 1, 7 et 20 ans ; l'aîné est étudiant. Ouvrent droit aux allocations familiales l'enfant de 7 ans et l'étudiant de 20 ans. Le plus jeune ouvre droit aux allocations de maternité jusqu'à ses deux ans. Vérifiez votre situation avec le <a href="/outils/droit-allocations-familiales/">simulateur de droits</a>.</p>
""",
faq=[
("Jusqu'à quel âge touche-t-on les allocations familiales ?", "Jusqu'à 18 ans, 21 ans pour un apprenti, 25 ans pour un étudiant ou un enfant infirme ou atteint d'une maladie incurable (art. 203)."),
("Les enfants adoptés ouvrent-ils droit aux allocations familiales ?", "Oui, l'enfant adopté conformément à la loi et l'enfant sous tutelle légale ouvrent droit (art. 204)."),
],
sources=[JO("art. 3, 196 et 199 à 207")],
voir=["prestations-familiales-conditions", "maternite-allocations-prenatales-indemnites"],
outil="droit-allocations-familiales",
),

dict(
slug="maternite-allocations-prenatales-indemnites", theme="famille-et-maternite",
court="Maternité",
h1="Maternité : allocations prénatales, allocations de maternité et indemnités de congé",
title="Maternité au Sénégal : allocations prénatales, indemnités journalières (2026)",
desc="Allocations prénatales de la déclaration de grossesse à l'accouchement, allocations de maternité jusqu'aux deux ans de l'enfant, indemnités journalières pendant les 18 semaines de congé du Code du travail 2026. Articles 199 à 202.",
arts="Code de la sécurité sociale 2026, art. 199 à 202 ; Code du travail 2026, art. 277", statut="ok",
essentiel="Trois prestations accompagnent la maternité. Les allocations prénatales sont dues de la déclaration de grossesse à l'accouchement (art. 200). Les allocations de maternité, de la naissance au deuxième anniversaire de l'enfant, pour chaque naissance même multiple (art. 201). La salariée perçoit des indemnités journalières pendant son congé de maternité (art. 202), porté à dix-huit semaines par le Code du travail de 2026.",
corps="""
<h2 id="prenatales">Allocations prénatales</h2>
<p>Elles sont ouvertes, du jour où la grossesse est déclarée jusqu'à l'accouchement, à toute femme conjointe d'un travailleur, à toute salariée non mariée et à toute salariée dont le mari n'a pas d'activité rémunérée (art. 200). Déclarez la grossesse le plus tôt possible : le droit part de cette déclaration.</p>

<h2 id="maternite">Allocations de maternité</h2>
<p>Elles sont ouvertes à toute salariée ou conjointe d'un salarié qui donne naissance, sous contrôle médical, à un enfant né vivant et inscrit à l'état civil. Le droit court de la naissance au deuxième anniversaire de l'enfant. En cas de naissance multiple, chaque naissance compte pour une maternité distincte (art. 201).</p>

<h2 id="indemnites">Indemnités journalières de congé de maternité</h2>
<p>La salariée a droit à des indemnités journalières pendant la durée du congé de maternité prévu par le Code du travail (art. 202). Ce congé est de <strong>dix-huit semaines</strong> consécutives, dont douze après l'accouchement (Code du travail, art. 277). Le Code de la sécurité sociale ne fixe pas le montant de ces indemnités : renseignez-vous auprès de la CSS sur les modalités en vigueur.</p>
<p>Le droit aux prestations familiales est maintenu pendant le congé de maternité (art. 196).</p>

<h2 id="soins">Les soins</h2>
<p>Les accouchements font partie des prestations couvertes par l'IPM (art. 273). Le fonds d'action sanitaire, sociale et familiale finance notamment la protection maternelle et infantile (art. 207).</p>

<h2 id="erreurs-frequentes">Les erreurs fréquentes</h2>
<ul>
<li>Déclarer la grossesse tardivement et perdre des mois d'allocations prénatales.</li>
<li>Oublier de faire inscrire l'enfant à l'état civil, condition des allocations de maternité.</li>
</ul>
""",
faq=[
("Combien dure le congé de maternité au Sénégal en 2026 ?", "Dix-huit semaines, dont douze après l'accouchement (Code du travail, art. 277). La salariée perçoit des indemnités journalières pendant ce congé (Code de la sécurité sociale, art. 202)."),
("Jusqu'à quand sont versées les allocations de maternité ?", "Jusqu'au deuxième anniversaire de l'enfant (art. 201)."),
],
sources=[JO("art. 196, 199 à 202, 207 et 273"), CT("art. 277")],
voir=["allocations-familiales-enfants-age", "prestations-familiales-conditions", "ipm-assurance-maladie-obligatoire-salaries"],
),

# ---------------- Retraite ----------------
dict(
slug="retraite-ipres-age-delai-de-stage", theme="retraite-et-invalidite",
court="Retraite : âge et durée",
h1="Retraite au régime général (IPRES) : âge, délai de stage, demande et pension minimale",
title="Retraite IPRES : âge, 120 mois ou 1 000 points, demande (Code 2026)",
desc="Pension de vieillesse avec 120 mois d'affiliation ou 1 000 points (60 mois ou 500 points pour un employé de maison), âge fixé par décret, demande dans les 12 mois, allocation unique sinon. Articles 208 à 220 du Code 2026.",
arts="Code de la sécurité sociale 2026, art. 208 à 220", statut="attente",
essentiel="Le droit à pension de vieillesse suppose l'âge d'ouverture et un délai de stage d'au moins cent vingt mois ou mille points de retraite ; soixante mois ou cinq cents points pour une carrière terminée comme employé de maison (art. 215). L'âge est fixé par décret (art. 213) ; l'IPRES applique aujourd'hui 60 ans. La pension prend effet le premier jour du mois qui suit, si la demande complète est déposée dans les douze mois du départ (art. 218). Sans délai de stage suffisant, l'assuré reçoit une allocation unique de vieillesse (art. 220).",
corps="""
<h2 id="age">L'âge d'ouverture du droit</h2>
<p>Il est fixé par décret, après avis de l'institution (art. 213). Il peut être relevé de cinq ans au plus par décret pour préserver l'équilibre du régime ou selon l'espérance de vie. À notre connaissance, aucun décret pris en application du Code de 2026 n'est paru : l'IPRES applique l'âge de <strong>60 ans</strong> prévu par les textes antérieurs. Vérifiez auprès de l'IPRES avant toute décision.</p>

<h2 id="delai-de-stage">Le délai de stage</h2>
<div class="table-defile"><table>
<thead><tr><th>Fin de carrière</th><th>Délai de stage minimal</th></tr></thead>
<tbody>
<tr><td>Régime général</td><td>120 mois d'affiliation ou 1 000 points de retraite</td></tr>
<tr><td>Employé de maison</td><td>60 mois d'affiliation ou 500 points de retraite</td></tr>
</tbody></table></div>
<p>Source : article 215. Un décret peut aménager ces durées.</p>

<h2 id="periodes">Les périodes qui comptent</h2>
<p>Donnent lieu à points de retraite (art. 211) :</p>
<ul>
<li>les périodes de services effectifs déclarées et dûment justifiées, <strong>qu'elles aient ou non donné lieu à cotisation</strong> ;</li>
<li>les périodes de suspension du contrat prévues par le Code du travail, sauf mandat électif ou mise en disponibilité ;</li>
<li>les interruptions pour invalidité.</li>
</ul>
<p>Continuer à travailler et à cotiser jusqu'à cinq ans après l'âge d'ouverture donne des points de bonification (art. 211). Est assuré le travailleur resté au moins trente jours dans un établissement ; l'ancien salarié qui a perdu son emploi peut maintenir volontairement son affiliation après un an de cotisation (art. 210).</p>

<h2 id="demande">La demande et le point de départ</h2>
<ul>
<li>La liquidation se fait sur demande, avec un justificatif de cessation d'activité (art. 216).</li>
<li>Demande complète dans les <strong>douze mois</strong> du départ : la pension prend effet le premier jour du mois civil qui suit la réunion des conditions (art. 218).</li>
<li>Demande plus tardive : effet au premier jour du mois de réception, avec un rappel plafonné à un an si le retard n'est pas de votre fait.</li>
<li>Les révisions ne peuvent pas ouvrir de rappel sur plus de cinq ans.</li>
</ul>

<h2 id="montants">Pension minimale et allocation unique</h2>
<ul>
<li>Une pension minimale, fixée par décret, garantit un plancher mensuel (art. 219).</li>
<li>L'assuré qui a l'âge légal et a cessé toute activité salariée sans remplir le délai de stage reçoit une <strong>allocation unique de vieillesse</strong> (art. 220).</li>
<li>La reprise d'une activité suspend la pension (art. 217).</li>
</ul>

<h2 id="impot-sur-la-pension">L'impôt sur la pension</h2>
<p>La pension de retraite est imposable à l'impôt sur le revenu, après un abattement de 40 % qui ne peut être inférieur à 1 800 000 FCFA par an (Code général des impôts, art. 164). La caisse retient aussi la taxe représentative de l'impôt du minimum fiscal. Le détail et un calculateur sur <a href="https://impotssenegal.com/fiches/pension-retraite-impot-sur-le-revenu/?utm_source=securitesocialesenegal&amp;utm_medium=site&amp;utm_campaign=contenu&amp;utm_content=retraite" rel="noopener">impotssenegal.com</a>.</p>

<h2 id="erreurs-frequentes">Les erreurs fréquentes</h2>
<ul>
<li>Déposer la demande plus de douze mois après le départ et perdre des mois de pension.</li>
<li>Ne pas faire valider des périodes non cotisées mais justifiées.</li>
</ul>
""",
faq=[
("Combien de temps faut-il avoir cotisé pour avoir une retraite IPRES ?", "Au moins cent vingt mois d'affiliation ou mille points de retraite, soixante mois ou cinq cents points pour un employé de maison (art. 215)."),
("À quel âge part-on à la retraite au Sénégal ?", "Le Code de 2026 renvoie à un décret (art. 213). L'IPRES applique aujourd'hui l'âge de 60 ans des textes antérieurs ; une retraite anticipée est possible jusqu'à cinq ans plus tôt."),
("Que touche-t-on sans assez de cotisations ?", "Une allocation unique de vieillesse, versée une fois (art. 220)."),
],
sources=[JO("art. 208 à 220"), AGE],
voir=["retraite-anticipee-sans-abattement", "retraite-complementaire-cadres", "pension-de-reversion-veuve-veuf"],
outil="droit-pension-retraite",
),

dict(
slug="retraite-anticipee-sans-abattement", theme="retraite-et-invalidite",
court="Retraite anticipée",
h1="Retraite anticipée : jusqu'à cinq ans plus tôt, avec ou sans abattement",
title="Retraite anticipée au Sénégal : sans abattement pour inaptitude ou pénibilité",
desc="Départ anticipé possible jusqu'à cinq ans avant l'âge légal avec un coefficient d'anticipation, ou sans abattement pour les inaptes, les emplois pénibles et ceux ayant cessé toute activité avant le 1er juillet 2016. Articles 213 et 214.",
arts="Code de la sécurité sociale 2026, art. 213, 214, 226 et 250", statut="attente",
essentiel="Tout assuré qui remplit le délai de stage peut demander sa pension jusqu'à cinq ans avant l'âge d'ouverture, avec un coefficient d'anticipation définitif fixé par décret (art. 213). La retraite anticipée est sans abattement dans trois cas : inaptitude médicale, emploi reconnu pénible, ou cessation de toute activité salariée avant le 1er juillet 2016 (art. 214). Les critères de pénibilité seront fixés par décret.",
corps="""
<h2 id="avec-abattement">L'anticipation avec abattement</h2>
<p>L'assuré qui remplit la condition d'assurance ouvrant droit à une pension viagère peut en demander la jouissance <strong>au plus tôt cinq ans avant l'âge d'ouverture</strong>. Un coefficient d'anticipation définitif, fixé par décret après avis de l'institution, s'applique alors à ses droits (art. 213). L'abattement est la réduction appliquée à la pension liquidée avant l'âge légal (art. 3).</p>

<h2 id="sans-abattement">Les trois cas sans abattement</h2>
<ol>
<li>Les travailleurs <strong>déclarés inaptes médicalement</strong>.</li>
<li>Les travailleurs ayant <strong>cessé toute activité salariée avant le 1er juillet 2016</strong>.</li>
<li>Les travailleurs occupant des <strong>emplois reconnus pénibles</strong> par la réglementation ou par les conventions et accords collectifs. Les critères de pénibilité seront fixés par décret.</li>
</ol>
<p>Dans ces cas, la retraite est possible cinq ans avant l'âge d'ouverture sans réduction (art. 214).</p>

<h2 id="invalidite">Invalidité et régime complémentaire</h2>
<ul>
<li>La pension d'invalidité est remplacée, à l'âge d'anticipation, par une pension de vieillesse sans abattement (art. 226).</li>
<li>Au régime complémentaire, le travailleur reconnu inapte entre l'âge minimum d'anticipation et l'âge normal perçoit sa pension sans coefficient d'anticipation (art. 250).</li>
</ul>

<h2 id="exemple">Exemple</h2>
<p>Avec un âge d'ouverture de 60 ans, Mamadou, déclaré inapte médicalement, peut liquider sa pension sans abattement dès 55 ans. Son collègue en bonne santé peut aussi partir à 55 ans, mais avec le coefficient d'anticipation, qui réduit sa pension définitivement.</p>
""",
faq=[
("Peut-on partir à la retraite avant 60 ans au Sénégal ?", "Oui, jusqu'à cinq ans avant l'âge d'ouverture, avec un coefficient d'anticipation (art. 213), ou sans abattement en cas d'inaptitude, d'emploi pénible ou de cessation d'activité avant le 1er juillet 2016 (art. 214)."),
],
sources=[JO("art. 3, 213, 214, 226 et 250"), AGE],
voir=["retraite-ipres-age-delai-de-stage", "pension-invalidite", "retraite-complementaire-cadres"],
outil="droit-pension-retraite",
),

dict(
slug="retraite-complementaire-cadres", theme="retraite-et-invalidite",
court="Retraite complémentaire des cadres",
h1="Régime complémentaire de retraite (cadres) : qui cotise, comment, quelles prestations",
title="Retraite complémentaire IPRES cadres : cotisation 6 %, 60/40 (Code 2026)",
desc="Relèvent du régime complémentaire les salariés dont les salaires dépassent le plafond du régime général ; cotisation partagée 60 % employeur, 40 % salarié ; même âge ; liquidation d'office avec la pension de base. Articles 241 à 253.",
arts="Code de la sécurité sociale 2026, art. 241 à 253", statut="attente",
essentiel="Relèvent du régime complémentaire les travailleurs restés au moins trente jours dans un établissement et dont les salaires dépassent le plafond du régime général de retraite (art. 243). Tout employeur immatriculé au régime général l'est d'office au complémentaire (art. 242). La cotisation est partagée à 60 % pour l'employeur et 40 % pour l'assuré (art. 245). Âge, délai de stage et réversion suivent le régime général ; la pension complémentaire est liquidée d'office avec la pension de base (art. 246 à 252).",
corps="""
<h2 id="qui">Qui relève du régime</h2>
<ul>
<li>Les travailleurs restés en service au moins trente jours dans un établissement, dont les salaires <strong>dépassent le plafond du régime général</strong> (art. 243).</li>
<li>Les anciens assurés qui maintiennent volontairement leur affiliation, après un an de cotisation.</li>
<li>En qualité de bénéficiaires : les anciens cadres pensionnés, les bénéficiaires de l'allocation forfaitaire et les survivants.</li>
<li>Les travailleurs indépendants dont les revenus dépassent le seuil du régime général (art. 255).</li>
</ul>

<h2 id="cotisation">La cotisation</h2>
<p>Le conseil d'administration fixe chaque année, au 4e trimestre, le taux de l'exercice suivant, dans les limites fixées par le ministre (art. 245). La cotisation est répartie à <strong>60 % pour l'employeur et 40 % pour l'assuré</strong>. Au 1er janvier 2026, le taux publié par le CLEISS est de 6 % (3,6 % et 2,4 %), dans la limite de 1 296 000 FCFA par mois.</p>

<h2 id="prestations">Les prestations</h2>
<p>Pension complémentaire, allocation unique complémentaire, pension complémentaire d'invalidité, pensions de survivants, allocation forfaitaire cadre et remboursements de cotisations (art. 241). Les droits acquis, notamment l'allocation forfaitaire cadre, sont préservés (art. 325).</p>

<h2 id="regles">Les règles communes avec le régime général</h2>
<ul>
<li>Même âge d'ouverture et mêmes aménagements (art. 246).</li>
<li>Même délai de stage (art. 247).</li>
<li>Liquidation <strong>d'office</strong> dès l'enregistrement de la demande au régime général (art. 248).</li>
<li>Allocation unique complémentaire si la condition d'assurance n'est pas remplie (art. 249).</li>
<li>Réversion selon les mêmes modalités que le régime général (art. 252).</li>
</ul>
""",
faq=[
("Qui cotise à la retraite complémentaire des cadres ?", "Les salariés dont les salaires dépassent le plafond du régime général de retraite, après trente jours dans l'établissement (art. 243)."),
("Faut-il une demande séparée pour la retraite complémentaire ?", "Non. La pension complémentaire est liquidée d'office dès l'enregistrement de la demande au régime général (art. 248)."),
],
sources=[JO("art. 241 à 253, 255 et 325"), ("Taux et plafond du régime complémentaire au 1er janvier 2026 (CLEISS)", "secondaire")],
voir=["retraite-ipres-age-delai-de-stage", "taux-cotisations-sociales-ipres-css-ipm", "pension-de-reversion-veuve-veuf"],
),

dict(
slug="pension-de-reversion-veuve-veuf", theme="retraite-et-invalidite",
court="Pension de réversion",
h1="Pension de réversion : veuve, veuf, âge d'ouverture, abattement et délai de demande",
title="Pension de réversion IPRES : veuve à 50 ans ou dès 45 ans, veuf (Code 2026)",
desc="Veuve : à 50 ans, à tout âge avec un enfant à charge, ou dès 45 ans avec 5 % d'abattement par année ; veuf : à l'âge de la retraite ou 5 ans avant avec abattement. Demande dans les six mois du décès. Art. 227 à 239.",
arts="Code de la sécurité sociale 2026, art. 227 à 239", statut="ok",
essentiel="Au décès d'un assuré en activité ou d'un pensionné, ses ayants droit perçoivent une pension de réversion (art. 227). La veuve y a droit à cinquante ans, ou à tout âge si elle a un enfant à charge issu de l'union ; elle peut l'anticiper dès quarante-cinq ans avec un abattement définitif de 5 % par année (art. 229). Le veuf y a droit à l'âge de liquidation de la retraite, ou cinq ans plus tôt avec le même abattement (art. 232). Déposez la demande dans les six mois du décès.",
corps="""
<h2 id="qui">Qui est survivant</h2>
<ul>
<li>Le conjoint au sens du Code de la famille.</li>
<li>L'orphelin du défunt et l'enfant adopté judiciairement.</li>
<li>L'ascendant, en l'absence de conjoint survivant et de descendant au premier degré, s'il n'a pas été condamné pour abandon de famille.</li>
</ul>
<p>Source : article 228.</p>

<h2 id="age">L'âge d'ouverture</h2>
<div class="table-defile"><table>
<thead><tr><th>Survivant</th><th>Droit plein</th><th>Anticipation</th></tr></thead>
<tbody>
<tr><td>Veuve</td><td>50 ans, ou tout âge avec un enfant à charge issu de l'union</td><td>Dès 45 ans, abattement définitif de 5 % par année d'anticipation (art. 229)</td></tr>
<tr><td>Veuf</td><td>Âge de liquidation de la retraite</td><td>Cinq ans avant, abattement définitif de 5 % par année (art. 232)</td></tr>
</tbody></table></div>
<p>Ces âges peuvent être aménagés par décret. Les modalités de calcul de la pension, y compris l'allocation unique, relèvent d'un décret (art. 227, 230 et 233).</p>

<h2 id="delai">Le délai de six mois</h2>
<p>La pension prend effet le premier jour du mois civil qui suit le décès, si la demande parvient à l'institution <strong>dans les six mois</strong> et que le défunt n'a pas perçu de pension pour ce mois (art. 231 et 234). Au-delà, effet au premier jour du mois de réception. Pour la veuve, un rappel d'un an au plus est possible si le retard ne lui est pas imputable.</p>

<h2 id="plafond">Plafond et cumul</h2>
<ul>
<li>Le total des pensions de survivants ne peut pas dépasser la pension à laquelle l'assuré avait ou aurait eu droit ; sinon, réduction proportionnelle (art. 238).</li>
<li>Deux prestations de même nature, notamment deux réversions : seule la plus importante est servie (art. 239).</li>
</ul>

<h2 id="exemple">Exemple</h2>
<p>Aïda, 47 ans, perd son mari ; leurs enfants sont majeurs et autonomes. Elle peut attendre 50 ans pour une pension pleine, ou la demander dès maintenant avec un abattement de 3 × 5 % = 15 %, définitif. Comparez avec le <a href="/outils/pension-de-reversion/">simulateur de réversion</a>.</p>
""",
faq=[
("À quel âge une veuve touche-t-elle la pension de réversion ?", "À cinquante ans, à tout âge si elle a un enfant à charge issu de l'union, ou dès quarante-cinq ans avec un abattement définitif de 5 % par année d'anticipation (art. 229)."),
("Dans quel délai demander la pension de réversion ?", "Dans les six mois du décès pour un effet au premier jour du mois suivant (art. 231 et 234)."),
],
sources=[JO("art. 227 à 239")],
voir=["pension-orphelin", "retraite-ipres-age-delai-de-stage", "deces-accident-du-travail-ayants-droit"],
outil="pension-de-reversion",
),

dict(
slug="pension-orphelin", theme="retraite-et-invalidite",
court="Pension d'orphelin",
h1="Pension d'orphelin : âge, conditions et délai de demande",
title="Pension d'orphelin IPRES au Sénégal : moins de 21 ans, 23 ans aux études",
desc="Pension d'orphelin pour l'enfant à charge de moins de 21 ans, ou 23 ans aux études ou infirme, quand l'autre parent n'était pas marié au défunt ou est décédé. Demande dans les six mois. Articles 235 à 237.",
arts="Code de la sécurité sociale 2026, art. 228 et 235 à 238", statut="ok",
essentiel="La pension d'orphelin est ouverte à l'enfant à charge de moins de vingt et un ans dont le parent survivant n'était pas marié avec le défunt, ou dont les deux parents sont décédés (art. 235). Elle est aussi due si le père ne peut pas encore prétendre à une pension de veuf. La limite passe à vingt-trois ans pour les études ou en cas d'infirmité ou de maladie incurable. La demande est faite par la personne qui a la charge de l'enfant, ou par l'orphelin majeur, dans les six mois du décès (art. 236 et 237).",
corps="""
<h2 id="conditions">Les conditions</h2>
<ul>
<li>Enfant à charge de moins de <strong>21 ans</strong>.</li>
<li>Parent survivant non marié avec le défunt, ou deux parents décédés, ou père ne pouvant pas encore prétendre à une pension de veuf.</li>
<li>Jusqu'à <strong>23 ans</strong> si l'enfant poursuit des études ou ne peut travailler en raison d'une infirmité ou d'une maladie incurable.</li>
</ul>
<p>Source : article 235. L'enfant adopté judiciairement est assimilé (art. 228).</p>

<h2 id="demande">La demande</h2>
<p>Elle est faite par la personne qui a la charge de l'enfant mineur, ou par l'orphelin majeur (art. 236). Déposée dans les six mois du décès, elle prend effet le premier jour du mois suivant ; plus tard, au premier jour du mois de réception (art. 237).</p>

<h2 id="plafond">Plafond</h2>
<p>L'ensemble des pensions de survivants ne peut pas dépasser la pension de l'assuré défunt (art. 238). Le montant relève d'un décret (art. 236).</p>
""",
faq=[
("Jusqu'à quel âge est versée la pension d'orphelin ?", "Jusqu'à vingt et un ans, ou vingt-trois ans si l'enfant fait des études ou ne peut travailler du fait d'une infirmité ou d'une maladie incurable (art. 235)."),
],
sources=[JO("art. 228 et 235 à 238")],
voir=["pension-de-reversion-veuve-veuf", "deces-accident-du-travail-ayants-droit"],
),

dict(
slug="pension-invalidite", theme="retraite-et-invalidite",
court="Pension d'invalidité",
h1="Pension d'invalidité : réduction des deux tiers, constatation, révision, tierce personne",
title="Pension d'invalidité IPRES au Sénégal : conditions et révision (Code 2026)",
desc="Est invalide l'assuré dont la capacité de travail ou de gain est réduite d'au moins deux tiers par une maladie ou un accident non professionnel. Constatation, expertise, révision, majoration tierce personne, passage à la retraite. Art. 221 à 226.",
arts="Code de la sécurité sociale 2026, art. 221 à 226", statut="attente",
essentiel="Est invalide l'assuré dont la capacité de travail ou de gain est réduite d'au moins deux tiers, de façon permanente, par une maladie ou un accident d'origine non professionnelle (art. 221). L'état est constaté par le médecin traitant et confirmé par le médecin-conseil (art. 222). La pension est temporaire et révisable (art. 224) ; elle est majorée en cas de besoin d'une tierce personne (art. 225) et remplacée à l'âge d'anticipation par une pension de vieillesse sans abattement (art. 226).",
corps="""
<h2 id="definition">Qui est invalide</h2>
<p>L'assuré qui, par suite de maladie ou d'accident <strong>non professionnel</strong>, subit une diminution permanente de ses capacités physiques ou mentales, certifiée par un médecin désigné ou agréé par l'institution, réduisant d'<strong>au moins deux tiers</strong> sa capacité de travail ou de gain (art. 221). Un accident du travail relève de la rente d'accident du travail, pas de cette pension.</p>

<h2 id="constatation">Constatation et désaccord</h2>
<p>Le médecin-conseil apprécie l'état en tenant compte de la capacité restante, de l'âge, de l'état général, des aptitudes et de la formation (art. 222). En cas de désaccord avec le médecin traitant, un médecin expert rend son rapport en quinze jours au plus ; son avis s'impose (art. 223).</p>

<h2 id="pension">La pension</h2>
<ul>
<li>Modalités et montant fixés par décret (art. 223) ; elle ne peut être inférieure à la pension minimale (art. 219).</li>
<li>Concédée à titre temporaire et révisable après examen (art. 224).</li>
<li>Majoration si l'assuré a besoin de façon constante d'une tierce personne, dans la limite de taux fixés par décret, avec confirmation annuelle (art. 225).</li>
<li>Remplacée à l'âge d'anticipation par une pension de vieillesse sans abattement (art. 226).</li>
<li>Les périodes d'invalidité sont validées pour la retraite (art. 211).</li>
</ul>
""",
faq=[
("Quel taux d'invalidité pour une pension d'invalidité au Sénégal ?", "Une réduction d'au moins deux tiers de la capacité de travail ou de gain, d'origine non professionnelle (art. 221)."),
],
sources=[JO("art. 211, 219 et 221 à 226")],
voir=["retraite-anticipee-sans-abattement", "rente-incapacite-permanente-rachat", "retraite-ipres-age-delai-de-stage"],
),

dict(
slug="remboursement-cotisations-retraite", theme="retraite-et-invalidite",
court="Remboursement de cotisations",
h1="Remboursement des cotisations retraite : doubles cotisations, droits insuffisants, départ du Sénégal",
title="Remboursement des cotisations IPRES : cas prévus par le Code 2026",
desc="Part salariale remboursée en cas de cotisations en double, de droits insuffisants à l'âge de la retraite, de départ négocié anticipé, ou pour les étrangers qui rentrent définitivement selon la réciprocité. Articles 240 et 253.",
arts="Code de la sécurité sociale 2026, art. 240 et 253", statut="ok",
essentiel="La part salariale des cotisations retraite est remboursée dans quatre cas : cotisations versées en double au-delà du plafond, cotisations insuffisantes pour ouvrir le moindre droit une fois l'âge dépassé, cotisations versées par anticipation lors d'un départ négocié, et départ définitif d'un étranger dont le pays accorde la réciprocité (art. 240 et 253). Si une convention de sécurité sociale existe, il choisit entre remboursement et pension.",
corps="""
<h2 id="cas">Les quatre cas</h2>
<ol>
<li><strong>Doubles cotisations</strong> : cotisations versées en double pour un même assuré, remboursement de la part salariale pour la partie supérieure au plafond.</li>
<li><strong>Droits insuffisants</strong> : si, une fois l'âge d'ouverture dépassé, les cotisations ne permettent aucune prestation, la part salariale est remboursée.</li>
<li><strong>Départs négociés</strong> : cotisations versées par anticipation dont l'assuré ne peut jouir.</li>
<li><strong>Étrangers rentrant définitivement</strong> : remboursement si leur pays accorde la réciprocité aux Sénégalais ; s'il existe une convention ou un accord de retraite, droit d'option entre remboursement et liquidation des droits à l'âge normal.</li>
</ol>
<p>Sources : articles 240 (régime général) et 253 (régime complémentaire).</p>

<h2 id="attention">À savoir</h2>
<ul>
<li>Seule la <strong>part salariale</strong> est remboursée.</li>
<li>L'allocation unique de vieillesse (art. 220) existe aussi pour celui qui a l'âge mais pas le délai de stage : comparez avant de choisir.</li>
<li>Des conventions bilatérales peuvent permettre de totaliser les périodes et d'exporter la pension (art. 5).</li>
</ul>
""",
faq=[
("Un étranger qui quitte le Sénégal peut-il récupérer ses cotisations IPRES ?", "Oui pour la part salariale, si son pays accorde la réciprocité aux Sénégalais ; s'il existe une convention de retraite, il choisit entre remboursement et pension à l'âge normal (art. 240)."),
],
sources=[JO("art. 5, 220, 240 et 253")],
voir=["retraite-ipres-age-delai-de-stage", "senegalais-exterieur-etrangers-securite-sociale"],
),

# ---------------- Santé ----------------
dict(
slug="ipm-assurance-maladie-obligatoire-salaries", theme="sante-et-assurance-maladie",
court="IPM : assurance maladie des salariés",
h1="IPM : l'assurance maladie obligatoire des salariés et de leur famille",
title="IPM obligatoire au Sénégal pour tout employeur : ce que dit le Code 2026",
desc="Tout employeur, quel que soit son effectif, affilie ses salariés à une IPM qui couvre partiellement leurs frais médicaux et ceux de leur conjoint et enfants. Délai de stage, maintien des droits, fonds de garantie. Articles 262 à 278.",
arts="Code de la sécurité sociale 2026, art. 262 à 272 et 275 à 278", statut="attente",
essentiel="Le régime d'assurance maladie obligatoire des salariés est géré par des institutions de prévoyance maladie (IPM) d'entreprise ou interentreprises, qui prennent en charge une partie des frais médicaux, pharmaceutiques et d'hospitalisation engagés au Sénégal (art. 267). L'affiliation est obligatoire pour tout employeur, quel que soit son effectif (art. 268). Elle couvre le salarié, son conjoint et ses enfants à charge (art. 269). Le droit s'ouvre après un délai de stage fixé par décret et se maintient pendant une durée équivalente après la sortie (art. 271).",
corps="""
<h2 id="trois-regimes">L'assurance maladie universelle en trois régimes</h2>
<p>Le Code organise l'assurance maladie universelle en trois régimes (art. 262) : l'assurance maladie obligatoire des salariés, celle des travailleurs indépendants, et l'assistance médicale pour les personnes sans ressources. Toute autre souscription pour les mêmes personnes ne peut être que complémentaire.</p>

<h2 id="affiliation">L'affiliation</h2>
<ul>
<li>Obligatoire pour <strong>tout employeur quel que soit son effectif</strong> (art. 268).</li>
<li>À défaut, l'employeur paie la totalité des frais médicaux, pharmaceutiques et d'hospitalisation du salarié et de sa famille, sans préjudice d'une amende (art. 268).</li>
<li>Les travailleurs non permanents (apprentis, stagiaires, occasionnels, saisonniers, CDD de trois mois au plus) relèvent d'une institution interentreprises spécifique (art. 270).</li>
</ul>

<h2 id="qui-est-couvert">Qui est couvert</h2>
<p>Le salarié, son conjoint au sens du Code de la famille et ses enfants à charge (art. 269).</p>

<h2 id="droits">Ouverture et maintien des droits</h2>
<ul>
<li>Le droit est subordonné à un <strong>délai de stage</strong> fixé par décret (art. 271).</li>
<li>La personne qui quitte le régime garde ses droits pendant une période égale au délai de stage.</li>
<li>Le salarié qui change d'IPM reste pris en charge par l'ancienne pendant le délai de stage de la nouvelle.</li>
<li>Une seule institution prend en charge un même acte (art. 272).</li>
</ul>

<h2 id="solidarite">Coordination et solidarité</h2>
<ul>
<li>Une institution coordonne les IPM et gère un <strong>fonds de garantie</strong> qui assure leur solvabilité (art. 275 et 276).</li>
<li>Un fonds d'action sociale et sanitaire, géré par l'institution de retraite et alimenté jusqu'à 3 % des pensions servies, assure la couverture maladie de base des retraités et de leur famille (art. 277 et 278).</li>
<li>Des mécanismes simplifiés sont prévus pour les très petites entreprises, sous des seuils fixés par décret (art. 267).</li>
</ul>
""",
faq=[
("L'IPM est-elle obligatoire pour une petite entreprise ?", "Oui. L'affiliation est obligatoire pour tout employeur quel que soit son effectif (art. 268)."),
("Qui est couvert par l'IPM ?", "Le salarié, son conjoint au sens du Code de la famille et ses enfants à charge (art. 269)."),
("Les retraités ont-ils une couverture maladie ?", "Le Code crée un fonds d'action sociale et sanitaire, géré par l'institution de retraite, pour leur couverture maladie de base et celle de leur famille (art. 277)."),
],
sources=[JO("art. 262 à 272 et 275 à 278")],
voir=["soins-couverts-exclusions-ipm", "immatriculation-employeur-affiliation-salaries", "apprentis-stagiaires-occasionnels-securite-sociale"],
),

dict(
slug="soins-couverts-exclusions-ipm", theme="sante-et-assurance-maladie",
court="Soins couverts et exclusions",
h1="Ce que l'IPM rembourse et ce qu'elle ne rembourse pas",
title="IPM : soins couverts et exclusions (Code de la sécurité sociale 2026)",
desc="Consultations, analyses, imagerie, médicaments sur ordonnance, soins dentaires, accouchements, optique, transport et hospitalisation sont couverts ; médicaments de confort, rééducation, chirurgie esthétique, pédicure en sont exclus. Articles 273 et 274.",
arts="Code de la sécurité sociale 2026, art. 264, 273 et 274", statut="ok",
essentiel="L'IPM couvre les consultations de médecine générale et spécialisée, les analyses, l'imagerie et les médicaments sur ordonnance, les soins conservateurs ou extractions dentaires, les accouchements, l'optique, le transport pour hospitalisation et l'hospitalisation médicale et chirurgicale (art. 273). Sont exclus notamment les médicaments de confort, les massages et séances de rééducation, la chirurgie esthétique et les soins de pédicure (art. 274). La prise en charge est partielle et ses modalités relèvent d'un décret.",
corps="""
<h2 id="couvert">Ce qui est couvert</h2>
<ul>
<li>Consultations de médecine générale et spécialisée.</li>
<li>Analyses, imagerie médicale et médicaments prescrits sur ordonnance.</li>
<li>Soins conservateurs ou extractions dentaires.</li>
<li>Accouchements.</li>
<li>Optique médicale.</li>
<li>Transport aller-retour sur prescription pour une hospitalisation dans l'établissement le plus proche.</li>
<li>Hospitalisation chirurgicale et médicale.</li>
</ul>
<p>Source : article 273. Les modalités de prise en charge sont fixées par décret.</p>

<h2 id="exclu">Ce qui est exclu</h2>
<ul>
<li>Médicaments dits de confort, sans caractère thérapeutique avéré.</li>
<li>Massages, séances de rééducation, de diathermie ou d'hydrothérapie.</li>
<li>Objets à usage médical.</li>
<li>Chirurgie esthétique ou de rajeunissement.</li>
<li>Opérations destinées à remédier à une infirmité ou à une malformation.</li>
<li>Soins de pédicure et de manucure.</li>
<li>Gymnastique corrective.</li>
</ul>
<p>Source : article 274. Une liste détaillée sera fixée par arrêté. Une prise en charge dans le champ des exclusions reste possible avec un accord préalable de l'IPM.</p>

<h2 id="articulation">Articulation avec les autres branches</h2>
<p>L'assurance maladie couvre les soins qui ne sont pas pris en charge par une autre branche (art. 264). Les soins liés à un accident du travail ou à une maladie professionnelle relèvent de la CSS, qui les prend en charge intégralement selon ses tarifs (art. 160 et 167).</p>
""",
faq=[
("L'IPM rembourse-t-elle les lunettes ?", "Oui, l'optique médicale fait partie des prestations couvertes (art. 273), selon les modalités de prise en charge de votre IPM."),
("La kinésithérapie est-elle prise en charge par l'IPM ?", "Les massages et séances de rééducation figurent dans les exclusions (art. 274), sauf accord préalable de l'IPM."),
],
sources=[JO("art. 160, 167, 264, 273 et 274")],
voir=["ipm-assurance-maladie-obligatoire-salaries", "soins-appareillage-frais-deplacement-accident"],
),

dict(
slug="travailleurs-independants-securite-sociale", theme="sante-et-assurance-maladie",
court="Travailleurs indépendants",
h1="Travailleurs indépendants : le nouveau régime obligatoire de sécurité sociale",
title="Sécurité sociale des travailleurs indépendants au Sénégal (Code 2026)",
desc="Commerçants, artisans, professions libérales, agriculteurs, transporteurs, pêcheurs, artistes et mandataires non salariés relèvent d'un régime obligatoire : maladie, retraite, famille, accidents du travail. Cotisations à leur charge. Art. 254 à 261 et 279 à 282.",
arts="Code de la sécurité sociale 2026, art. 254 à 261 et 279 à 282", statut="attente",
essentiel="Le Code de 2026 crée un régime de sécurité sociale obligatoire des travailleurs indépendants : maladie, vieillesse, invalidité et survivants, prestations familiales, accidents du travail (art. 254). Il vise notamment les professions libérales, exploitants agricoles et forestiers, transporteurs, commerçants, pêcheurs, artisans, artistes et mandataires sociaux non salariés, ainsi que le conjoint collaborateur (art. 256). Les cotisations sont entièrement à leur charge (art. 259). Les modalités dépendent de décrets.",
corps="""
<h2 id="qui">Qui est concerné</h2>
<p>Le travailleur indépendant exerce pour son compte une activité qui lui procure un revenu (art. 3). L'article 256 cite notamment :</p>
<ul>
<li>les professions libérales réglementées sans lien de subordination : avocat, notaire, huissier, médecin, pharmacien, vétérinaire, biologiste, chirurgien-dentiste, architecte, géomètre, expert-comptable, commissaire-priseur ;</li>
<li>l'exploitant agricole et forestier, le transporteur ;</li>
<li>le commerçant, le pêcheur, l'artisan, l'artiste, l'interprète et le musicien, le mandataire social non salarié.</li>
</ul>
<p>Le conjoint qui collabore régulièrement à l'activité sans lien de subordination est assimilé.</p>

<h2 id="affiliation">Affiliation et cotisations</h2>
<ul>
<li>Affiliation par déclaration auprès de l'institution (art. 258), selon des modalités fixées par décret.</li>
<li>Cotisations <strong>entièrement à la charge de l'assuré</strong> (art. 75 et 259), assiette et taux fixés comme pour le régime général (art. 74).</li>
<li>Au-dessus du seuil de revenus du régime général : assujettissement au régime complémentaire de retraite (art. 255).</li>
<li>Comptabilité distincte par branche (art. 260) ; gestion par les institutions existantes et l'organisme chargé de l'assurance maladie universelle (art. 261).</li>
</ul>

<h2 id="maladie">L'assurance maladie des indépendants</h2>
<p>Gérée par l'organisme public chargé de l'assurance maladie universelle, qui peut déléguer à des gestionnaires privés (art. 279). Elle couvre l'assuré, son conjoint et ses enfants (légitimes, naturels, adoptés, sous tutelle) s'ils n'ont pas d'autre couverture (art. 281).</p>

<h2 id="en-attente">Ce qui reste à fixer</h2>
<p>Les conditions de bénéfice des prestations (art. 254), les modalités d'affiliation (art. 258) et celles de l'assurance maladie (art. 279) relèvent de décrets non publiés à ce jour.</p>
""",
faq=[
("Un commerçant doit-il cotiser à la sécurité sociale au Sénégal ?", "Le Code de 2026 crée un régime obligatoire pour les indépendants, dont les commerçants (art. 254 et 256). Ses modalités dépendent de décrets à venir."),
("Qui paie les cotisations d'un travailleur indépendant ?", "Lui seul : elles sont entièrement à sa charge (art. 75 et 259)."),
],
sources=[JO("art. 3, 74, 75, 254 à 261 et 279 à 282")],
voir=["senegalais-exterieur-etrangers-securite-sociale", "assistance-medicale-personnes-sans-ressources", "ipm-assurance-maladie-obligatoire-salaries"],
),

dict(
slug="assistance-medicale-personnes-sans-ressources", theme="sante-et-assurance-maladie",
court="Assistance médicale",
h1="Assistance médicale : la couverture des personnes sans ressources",
title="Régime d'assistance médicale au Sénégal : bénéficiaires et financement (2026)",
desc="Le régime d'assistance médicale couvre les personnes sans ressources suffisantes, leur conjoint et leurs enfants, ainsi que les pensionnaires d'orphelinats et d'établissements d'accueil. Paquet minimum par décret, financement par l'État. Art. 283 à 289.",
arts="Code de la sécurité sociale 2026, art. 283 à 289", statut="attente",
essentiel="Le régime d'assistance médicale bénéficie aux personnes qui ne disposent pas des ressources nécessaires pour cotiser, formellement identifiées, ainsi qu'à leur conjoint et à leurs enfants (art. 284). Les pensionnaires d'orphelinats et d'établissements accueillant enfants abandonnés ou adultes sans famille sont aussi couverts (art. 285). Il est géré par l'organisme public de l'assurance maladie universelle et financé principalement par l'État (art. 283 et 289). Le paquet de services relève d'un décret.",
corps="""
<h2 id="beneficiaires">Les bénéficiaires</h2>
<ul>
<li>Les personnes sans ressources suffisantes pour contribuer aux régimes obligatoires, formellement identifiées.</li>
<li>Leur conjoint.</li>
<li>Leurs enfants à charge non salariés de vingt-trois ans au plus, ceux qui poursuivent des études ou un apprentissage quel que soit leur âge, et l'enfant handicapé dans l'impossibilité de travailler, quel que soit son âge.</li>
</ul>
<p>Source : article 284. S'y ajoutent les pensionnaires des orphelinats et établissements à but non lucratif accueillant des enfants abandonnés ou des adultes sans famille, selon une liste fixée par décret (art. 285).</p>

<h2 id="prestations">Les prestations</h2>
<ul>
<li>Un paquet minimum de services fixé par décret (art. 286).</li>
<li>Des tarifs fixés par arrêté interministériel (art. 287).</li>
<li>Une gratuité de certaines prestations ou pathologies pour certaines populations, par décret (art. 288).</li>
</ul>

<h2 id="financement">Le financement</h2>
<p>Dotation budgétaire de l'État, produits financiers, dons et legs, subventions publiques (art. 289).</p>
""",
faq=[
("Qui peut bénéficier de l'assistance médicale ?", "Les personnes sans ressources suffisantes pour cotiser, formellement identifiées, avec leur conjoint et leurs enfants à charge (art. 284)."),
],
sources=[JO("art. 283 à 289")],
voir=["travailleurs-independants-securite-sociale", "ipm-assurance-maladie-obligatoire-salaries"],
),

dict(
slug="senegalais-exterieur-etrangers-securite-sociale", theme="retraite-et-invalidite",
court="Diaspora et étrangers",
h1="Sénégalais de l'extérieur et travailleurs étrangers : affiliation volontaire, conventions, départ",
title="Diaspora et étrangers : sécurité sociale au Sénégal (Code 2026)",
desc="Les Sénégalais établis à l'étranger sans couverture peuvent s'affilier volontairement à la retraite des indépendants ; les étrangers résidant et travaillant au Sénégal sont affiliés ; conventions bilatérales, capital AT et remboursement au départ. Art. 4, 5, 159, 240 et 257.",
arts="Code de la sécurité sociale 2026, art. 4, 5, 159, 194, 240 et 257", statut="attente",
essentiel="Toute personne résidant et travaillant au Sénégal, quelle que soit sa nationalité, a droit d'être affiliée (art. 4). Le Sénégalais établi à l'étranger sans couverture dans son pays d'accueil peut s'affilier volontairement à la branche retraite du régime des indépendants (art. 257). Des conventions bilatérales ou multilatérales règlent les droits de ceux qui ne résident pas au Sénégal (art. 5). Au départ définitif, l'étranger peut, selon les cas, toucher un capital d'accident du travail ou se faire rembourser sa part de cotisations retraite (art. 159 et 240).",
corps="""
<h2 id="territorialite">Le principe : territorialité</h2>
<p>La territorialité garantit à toute personne résidant au Sénégal et y exerçant une activité professionnelle, indépendamment de sa nationalité, le droit d'être affiliée (art. 4). Le principe de non-discrimination assure l'égalité de traitement.</p>

<h2 id="diaspora">Sénégalais de l'extérieur</h2>
<p>Le travailleur sénégalais établi à l'étranger, sans couverture sociale dans son pays d'accueil, peut s'affilier <strong>volontairement à la branche retraite</strong> du régime des indépendants, dans des conditions fixées par décret (art. 257). C'est une nouveauté du Code de 2026.</p>

<h2 id="conventions">Conventions et portabilité</h2>
<p>Des conventions bilatérales ou multilatérales fixent les droits des assurés qui ne remplissent pas la condition de résidence ; des accords de paiement entre caisses sont recherchés pour la portabilité des prestations (art. 5). Pour les prestations familiales, ces conventions peuvent couvrir les enfants résidant hors du Sénégal (art. 194).</p>

<h2 id="etrangers">Travailleurs étrangers qui quittent le Sénégal</h2>
<ul>
<li><strong>Rente d'accident du travail</strong> : capital égal à trois fois la rente, sauf accord de sécurité sociale ou réciprocité, auquel cas les droits sont ceux des nationaux (art. 159).</li>
<li><strong>Retraite</strong> : remboursement de la part salariale si le pays accorde la réciprocité ; avec une convention, choix entre remboursement et pension à l'âge normal (art. 240).</li>
</ul>
""",
faq=[
("Un Sénégalais de la diaspora peut-il cotiser pour sa retraite au Sénégal ?", "Oui, s'il n'a pas de couverture dans son pays d'accueil, en s'affiliant volontairement à la branche retraite du régime des indépendants (art. 257). Les conditions seront fixées par décret."),
],
sources=[JO("art. 4, 5, 159, 194, 240 et 257")],
voir=["remboursement-cotisations-retraite", "travailleurs-independants-securite-sociale"],
),

dict(
slug="institutions-prevoyance-sociale-gouvernance", theme="controle-et-litiges",
court="Les institutions et leur gouvernance",
h1="CSS, IPRES, IPM : comment le Code 2026 organise les institutions de prévoyance sociale",
title="Institutions de prévoyance sociale au Sénégal : gouvernance (Code 2026)",
desc="Statut, conseil d'administration de 14 membres (État, employeurs, travailleurs), directeur général nommé sur appel à candidatures, tutelle, contrôle, réserves, dématérialisation : le cadre institutionnel du Code de la sécurité sociale 2026.",
arts="Code de la sécurité sociale 2026, art. 7 à 86", statut="ok",
essentiel="Les branches sont gérées par des institutions de prévoyance sociale, personnes morales investies d'une mission de service public, sous la tutelle technique du ministre de la Sécurité sociale et financière du ministre des Finances (art. 7 et 8). Chacune est administrée par un conseil de quatorze membres : trois pour l'État, quatre pour les employeurs, sept pour les travailleurs (art. 19). Le directeur général est nommé pour cinq ans, renouvelable une fois, après appel à candidatures (art. 44).",
corps="""
<h2 id="statut">Le statut</h2>
<p>L'institution de prévoyance sociale est une personne morale à caractère spécial, investie d'une mission de service public, dotée de l'autonomie financière (art. 8). Elle est autorisée à exercer par arrêté (art. 9) ; ses biens sont insaisissables (art. 13). Les IPM ont une organisation propre, avec un bureau exécutif (art. 51 et 52).</p>

<h2 id="conseil">Le conseil d'administration</h2>
<ul>
<li>Quatorze membres : 3 représentants de l'État employeur, 4 des employeurs, 7 des travailleurs, plus deux représentants des tutelles avec voix consultative (art. 19).</li>
<li>Mandat de trois ans, renouvelable une fois (art. 22) ; présidence tournante entre collège employeurs et collège travailleurs (art. 28).</li>
<li>Au moins quatre sessions par an (art. 32) ; comités d'audit, de recours gracieux et d'investissement (art. 30).</li>
<li>Sont inéligibles notamment les employeurs redevables de cotisations envers l'institution (art. 25).</li>
</ul>

<h2 id="direction">La direction générale</h2>
<p>Le directeur général est nommé pour cinq ans, renouvelable une fois, par le conseil, en dehors de ses membres, après appel à candidatures sur des critères de compétence et d'intégrité ; la nomination est entérinée par arrêté (art. 44). Il signe un contrat de performance (art. 45) et peut être suspendu ou révoqué pour carence ou mauvaise gestion (art. 46).</p>

<h2 id="controle">Tutelle et contrôle</h2>
<ul>
<li>Les délibérations deviennent exécutoires si les ministres de tutelle ne s'y opposent pas dans les dix jours ouvrables (art. 34).</li>
<li>Contrôle de l'organe régional de prévoyance sociale, des corps de contrôle de l'État et de commissaires aux comptes (art. 62 à 64).</li>
<li>Étude actuarielle de chaque branche au moins tous les cinq ans (art. 86) ; réserves de sécurité, de trésorerie et techniques (art. 81 à 85).</li>
</ul>

<h2 id="usagers">Ce qui change pour les usagers</h2>
<ul>
<li>Procédures dématérialisables, avec authentification, traçabilité et protection des données (art. 70).</li>
<li>Compte individuel tenu pour chaque assuré et information périodique (art. 77).</li>
<li>Systèmes d'information interopérables contre la fraude (art. 71).</li>
</ul>
""",
faq=[
("Qui dirige la CSS et l'IPRES ?", "Un conseil d'administration tripartite de quatorze membres et un directeur général nommé pour cinq ans après appel à candidatures (art. 19 et 44)."),
],
sources=[JO("art. 7 à 86")],
voir=["controles-sanctions-fraude", "taux-cotisations-sociales-ipres-css-ipm"],
),
]
