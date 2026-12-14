# -*- coding: utf-8 -*-
"""Fiches : accidents du travail et maladies professionnelles."""

JO = lambda a: ("Loi n° 2026-19 du 3 septembre 2026 portant Code de la sécurité sociale, " + a, "jo")
CLEISS = ("Plafond de l'assiette accidents du travail au 1er janvier 2026 (CLEISS)", "secondaire")
CT = lambda a: ("Loi n° 2026-18 portant Code du travail, " + a + " (Journal officiel n° 7931 du 17 septembre 2026)", "jo")

FICHES = [
dict(
slug="accident-du-travail-definition-trajet", theme="accidents-du-travail",
court="Accident du travail et de trajet",
h1="Qu'est-ce qu'un accident du travail ? Définition, accident de trajet et mission",
title="Accident du travail et accident de trajet au Sénégal : définition (Code 2026)",
desc="Est accident du travail tout accident survenu par le fait ou à l'occasion du travail, faute ou non de la victime. Trajet domicile-travail, repas, paie et missions autorisées sont couverts. Article 100 du Code de la sécurité sociale 2026.",
arts="Code de la sécurité sociale 2026, art. 99, 100 et 127 ; Code du travail 2026, art. 272", statut="ok",
essentiel="Est un accident du travail, quelle qu'en soit la cause, l'accident survenu par le fait ou à l'occasion du travail, qu'il y ait faute ou non de la victime (art. 100). L'accident de trajet est assimilé : aller et retour entre le domicile et le travail, entre le travail et le lieu du repas ou de la paie, et pendant les missions autorisées, si le parcours n'a pas été interrompu ou détourné pour un motif personnel.",
corps="""
<h2 id="definition">La définition</h2>
<p>L'article 100 retient une définition large : est accident du travail <strong>quelle qu'en soit la cause</strong>, l'accident survenu <strong>par le fait ou à l'occasion du travail</strong>, à toute personne salariée relevant du Code du travail ou du Code de la marine marchande, ou travaillant à son propre compte, à quelque titre ou en quelque lieu que ce soit, <strong>qu'il y ait faute ou non de sa part</strong>.</p>
<p>La faute de la victime n'empêche donc pas la reconnaissance. Si elle est intentionnelle ou inexcusable, l'accident ne donne pas lieu à l'indemnité journalière, une partie des prestations en espèces restant servie aux personnes à charge en cas de décès, et l'institution peut diminuer la rente, sauf recours devant la juridiction compétente (art. 127).</p>

<h2 id="trajet">L'accident de trajet</h2>
<p>Est également un accident du travail l'accident survenu pendant le trajet aller et retour (art. 100) :</p>
<ul>
<li>entre le domicile, les résidences ou tout lieu où le travailleur se rend habituellement pour des motifs familiaux, et le lieu de travail ;</li>
<li>entre le lieu de travail et le restaurant, la cantine ou le lieu où il prend habituellement ses repas ou perçoit son salaire ;</li>
<li>pendant les voyages et missions dûment autorisés par l'employeur et liés à l'objet social de l'entreprise.</li>
</ul>
<p><strong>La condition</strong> : le parcours ne doit pas avoir été interrompu ou détourné pour un motif dicté par l'intérêt personnel et étranger aux nécessités essentielles de la vie courante ou indépendant du travail. À titre d'illustration, un bref arrêt pour un achat de première nécessité sur la route relève normalement des nécessités essentielles de la vie courante, alors qu'un détour pour une visite privée risque d'être regardé comme un motif d'intérêt personnel. Le Code ne donne pas d'exemple : l'appréciation se fait au cas par cas, d'abord par l'institution, puis par le juge en cas de désaccord (art. 100).</p>

<h2 id="teletravail">Le télétravail</h2>
<p>L'accident survenu sur le lieu où s'exerce le télétravail, par le fait ou à l'occasion de l'activité professionnelle du télétravailleur, est présumé être un accident du travail au sens du Code de la sécurité sociale (Code du travail, art. 272).</p>

<h2 id="qui-est-couvert">Qui est couvert</h2>
<p>Les salariés relevant du Code du travail ou du Code de la marine marchande, ainsi que les apprentis, les stagiaires, les détenus disposant d'un contrat de travail et, pour les seuls accidents survenus par le fait ou à l'occasion de leur enseignement, les élèves et apprenants de la formation professionnelle et technique et les personnes placées dans un centre relevant de l'éducation surveillée (art. 99). Le Code crée pour les travailleurs indépendants un régime comportant une branche accidents du travail, dont les modalités et conditions seront fixées par décret (art. 254).</p>

<h2 id="exemples">Exemples</h2>
<div class="table-defile"><table>
<thead><tr><th>Situation</th><th>Accident du travail ?</th></tr></thead>
<tbody>
<tr><td>Fatou se coupe en manipulant une machine, sans respecter la consigne</td><td>Oui : la faute de la victime n'exclut pas l'accident du travail</td></tr>
<tr><td>Modou est renversé en allant au bureau, sur son trajet habituel</td><td>Oui, accident de trajet</td></tr>
<tr><td>Awa se blesse en se rendant à pied, sans détour, au restaurant où elle déjeune chaque midi</td><td>Oui, accident de trajet entre le lieu de travail et le lieu habituel des repas (art. 100)</td></tr>
<tr><td>Awa se blesse pendant le repas, à l'intérieur du restaurant</td><td>Pas un accident de trajet : sa prise en charge dépend du lien avec le travail et relève de l'appréciation de l'institution</td></tr>
<tr><td>Cheikh chute lors d'une mission à Saint-Louis autorisée par l'employeur</td><td>Oui, mission autorisée</td></tr>
<tr><td>Ibou fait un détour d'une heure pour une affaire personnelle et a un accident pendant ce détour</td><td>Non, parcours détourné pour un motif personnel</td></tr>
</tbody></table></div>

<h2 id="et-ensuite">Les démarches qui suivent</h2>
<p>Victime : prévenez l'employeur dans les 48 heures. Employeur : déclarez dans les 48 heures. Voir la fiche <a href="/fiches/declaration-accident-du-travail-48-heures/">déclaration de l'accident du travail</a>.</p>
""",
faq=[
("L'accident de trajet est-il un accident du travail au Sénégal ?", "Oui, sur le trajet aller et retour entre le domicile et le travail, ou le lieu habituel des repas ou de la paie, si le parcours n'a pas été interrompu ou détourné pour un motif personnel (art. 100)."),
("Un accident dû à ma propre faute est-il un accident du travail ?", "Oui. Le Code vise l'accident survenu par le fait ou à l'occasion du travail « qu'il y ait faute ou non » de la victime (art. 100). Une faute intentionnelle ou inexcusable de la victime supprime l'indemnité journalière et permet à l'institution de diminuer la rente (art. 127)."),
],
sources=[JO("art. 99, 100, 127 et 254"), CT("art. 272")],
voir=["declaration-accident-du-travail-48-heures", "reconnaissance-accident-enquete-60-jours", "faute-inexcusable-faute-victime-tiers"],
outil="delais-accident-du-travail",
),

dict(
slug="declaration-accident-du-travail-48-heures", theme="accidents-du-travail",
court="Déclarer un accident du travail",
h1="Déclaration d'accident du travail : 48 heures, trois exemplaires, les pièces à joindre",
title="Déclaration d'accident du travail au Sénégal : délai de 48 h et pièces (2026)",
desc="La victime prévient l'employeur dans les 48 heures ; l'employeur avise l'inspection du travail et déclare à la CSS dans les 48 heures, en trois exemplaires, avec certificat médical et bulletin de salaire. À défaut, la victime a deux ans. Art. 107 à 109.",
arts="Code de la sécurité sociale 2026, art. 107 à 109, 138 et 139 ; Code du travail 2026, art. 316", statut="ok",
essentiel="La victime informe l'employeur dans les quarante-huit heures, sauf force majeure (art. 107). L'employeur assure les premiers soins, avise l'inspection du travail et de la sécurité sociale et établit la déclaration en trois exemplaires dans les quarante-huit heures (art. 108). Jusqu'à la notification de la décision de l'institution, il prend en charge le salaire de la victime dans les proportions de l'indemnité journalière : l'article 108 renvoie à l'article 139, et les taux de la moitié puis des deux tiers figurent à l'article 138. En cas d'accident mortel, l'avis à l'inspecteur du travail est donné sans délai par tout moyen d'urgence (Code du travail, art. 316). Si l'employeur ne déclare pas, la victime ou ses ayants droit peuvent le faire jusqu'à la fin de la deuxième année (art. 109).",
corps="""
<h2 id="victime">Côté victime</h2>
<ul>
<li>Informer l'employeur ou l'un de ses préposés <strong>dans les 48 heures</strong>, sauf force majeure. En cas de décès, l'obligation pèse sur les ayants droit (art. 107).</li>
<li>Si l'employeur ne déclare pas : déclarer soi-même jusqu'à l'expiration de la <strong>deuxième année</strong> suivant l'accident ou la première constatation médicale de la maladie (art. 109).</li>
</ul>

<h2 id="employeur-soins">Côté employeur : la prise en charge immédiate</h2>
<p>Dès l'accident, l'employeur doit (art. 108) :</p>
<ul>
<li>faire assurer les soins de première urgence ;</li>
<li>aviser le médecin de l'entreprise, ou à défaut le médecin le plus proche ;</li>
<li>diriger si besoin la victime, munie d'un carnet d'accident du travail, vers le service de santé de l'entreprise ou la formation sanitaire la plus proche ;</li>
<li><strong>prendre en charge le salaire</strong> de la victime dans les proportions prévues par le Code, jusqu'à la notification de la décision de l'institution.</li>
</ul>
<p>Ces proportions sont celles de l'indemnité journalière : l'article 108 renvoie à l'article 139, qui définit le salaire journalier, et les taux eux-mêmes (la moitié de ce salaire pendant les vingt-huit premiers jours, puis les deux tiers, dans la limite du plafond) figurent à l'article 138. Le Code ne dit pas si l'institution rembourse ces sommes à l'employeur : ce point dépend des textes d'application. Un maintien plus favorable du salaire, prévu par un contrat, une convention ou les usages, reste possible (art. 145).</p>
<p>Pour un intérimaire, c'est l'entreprise utilisatrice qui fait assurer les premiers soins. L'employeur assure aussi les premiers soins au travailleur indépendant et au salarié d'une entreprise extérieure présents sur son site.</p>

<h2 id="employeur-declaration">Côté employeur : la déclaration</h2>
<ol>
<li><strong>Dans les 48 heures</strong> de l'accident (ou du jour où il en a eu connaissance en cas de force majeure), aviser l'inspection du travail et de la sécurité sociale du ressort.</li>
<li>Dans le même délai, établir la déclaration en <strong>trois exemplaires</strong> : un pour l'inspection, un pour l'institution de prévoyance sociale (la CSS en pratique), un conservé.</li>
<li>Joindre à chaque exemplaire : le certificat médical du médecin traitant, un bulletin de salaire ou une attestation du salaire du mois précédent, une copie de la pièce d'identité ou un extrait de naissance, et pour un occasionnel le bulletin de la semaine.</li>
<li>Notifier par écrit à la victime l'envoi de la déclaration.</li>
</ol>
<p><strong>Accident mortel</strong> : l'employeur avise l'inspecteur du travail et de la sécurité sociale sans délai, par tout moyen d'urgence (Code du travail, art. 316), puis établit la déclaration dans les quarante-huit heures (art. 108).</p>
<p>Intérim ou sous-traitance : l'entreprise utilisatrice, ou l'entreprise dans laquelle intervient le salarié d'une entreprise extérieure, avise elle-même l'inspecteur du travail et de la sécurité sociale (Code du travail, art. 316). Elle informe dans les <strong>24 heures</strong> l'entreprise de travail temporaire ou l'entreprise extérieure, qui établit la déclaration d'accident (art. 108). Pour un travailleur indépendant intervenant sur le site, l'avis à l'inspecteur incombe aussi à l'entreprise utilisatrice (Code du travail, art. 316).</p>

<h2 id="maladie-professionnelle">Maladie professionnelle</h2>
<p>Les mêmes règles s'appliquent, la date de la première constatation médicale servant de point de départ (art. 105). Le travailleur qui n'est plus en activité déclare lui-même sa maladie professionnelle dans un délai de deux ans au plus à compter de sa constatation, lorsqu'il est établi qu'elle est essentiellement et directement causée par son travail habituel (art. 109).</p>

<h2 id="exemple">Exemple</h2>
<p>Accident un lundi à 10 h. La victime doit prévenir au plus tard le mercredi 10 h ; l'employeur doit aviser l'inspection et envoyer la déclaration dans le même délai. Calculez vos dates avec le <a href="/outils/delais-accident-du-travail/">calculateur des délais</a>.</p>

<h2 id="erreurs-frequentes">Les erreurs fréquentes</h2>
<ul>
<li>Déclarer seulement à la CSS en oubliant l'inspection du travail.</li>
<li>Envoyer la déclaration sans certificat médical ni bulletin de salaire.</li>
<li>Cesser de verser, avant la notification de la décision de l'institution, la part du salaire que le Code met à la charge de l'employeur (art. 108).</li>
<li>Croire qu'une déclaration tardive de l'employeur prive la victime de ses droits : elle a deux ans pour agir.</li>
</ul>
""",
faq=[
("Quel est le délai pour déclarer un accident du travail au Sénégal ?", "Quarante-huit heures pour la victime vis-à-vis de l'employeur (art. 107), et quarante-huit heures pour l'employeur vis-à-vis de l'inspection du travail et de l'institution (art. 108). En cas d'accident mortel, l'avis à l'inspecteur du travail est donné sans délai par tout moyen d'urgence (Code du travail, art. 316)."),
("Que faire si mon employeur ne déclare pas mon accident ?", "Vous pouvez faire la déclaration vous-même, ou vos ayants droit, jusqu'à la fin de la deuxième année suivant l'accident (art. 109)."),
("Qui paie le salaire juste après l'accident ?", "L'employeur prend en charge le salaire de la victime dans les proportions de l'indemnité journalière (la moitié du salaire journalier, puis les deux tiers : art. 108, 138 et 139), jusqu'à la notification de la décision de l'institution. Le Code ne dit pas si l'institution lui rembourse ces sommes."),
],
sources=[JO("art. 105, 107 à 109, 138, 139 et 145"), CT("art. 316")],
voir=["reconnaissance-accident-enquete-60-jours", "indemnite-journaliere-accident-du-travail", "accident-du-travail-definition-trajet"],
outil="delais-accident-du-travail",
),

dict(
slug="reconnaissance-accident-enquete-60-jours", theme="accidents-du-travail",
court="Reconnaissance et enquête",
h1="Reconnaissance de l'accident du travail : enquête, délai de 60 jours, contrôle médical",
title="Reconnaissance d'un accident du travail : délai de 60 jours de la CSS (2026)",
desc="L'institution dispose de 60 jours francs pour reconnaître ou non le caractère professionnel ; sans réponse, la prise en charge devient obligatoire. Enquête contradictoire, enquête immédiate en cas d'accident grave, expertise médicale. Art. 110 à 123.",
arts="Code de la sécurité sociale 2026, art. 110 à 123, 137, 146, 154 et 157", statut="ok",
essentiel="L'institution a soixante jours francs à compter de la réception de la déclaration pour se prononcer sur le caractère professionnel de l'accident. Passé ce délai sans réponse, la prise en charge devient obligatoire (art. 112). Elle peut reconnaître sans enquête si le caractère professionnel est manifeste (art. 110). Un accident mortel ou grave déclenche une enquête immédiate de l'inspecteur du travail, qui tient lieu d'enquête administrative (art. 113). En cas de désaccord médical, l'avis d'un médecin expert s'impose (art. 121).",
corps="""
<h2 id="delai">Le délai de 60 jours</h2>
<p>L'institution dispose de <strong>soixante jours francs</strong>, à compter de la réception de la déclaration, pour se prononcer. À l'expiration de ce délai, si l'employeur, la victime ou ses ayants droit n'ont pas été informés de la suite réservée, <strong>la prise en charge devient obligatoire</strong> (art. 112).</p>

<h2 id="enquete">L'enquête administrative</h2>
<ul>
<li>L'institution peut reconnaître l'accident sans enquête si son caractère professionnel ressort manifestement des circonstances ou des pièces (art. 110).</li>
<li>Sinon, ses agents mènent une enquête <strong>contradictoire</strong> sur les causes, la nature et les circonstances, et sur d'éventuelles fautes (art. 110). Les témoins sont entendus en présence de la victime et de l'employeur ; le rapport leur est adressé (art. 111).</li>
<li>La victime peut se faire assister par son médecin traitant ou une personne de son choix (art. 114).</li>
</ul>

<h2 id="accident-grave">Accident mortel ou grave</h2>
<p>Lorsque l'accident a entraîné ou risque d'entraîner la mort ou une incapacité permanente, l'inspecteur du travail et de la sécurité sociale du lieu de l'accident enquête immédiatement, avec si besoin des médecins-inspecteurs, des officiers de police judiciaire et des experts agréés (art. 113). L'enquête menée par l'inspecteur du travail tient lieu d'enquête administrative (art. 113). L'expert rend son rapport en quinze jours francs (art. 115). Le procès-verbal fait foi jusqu'à preuve du contraire et une copie est adressée à la victime, à l'employeur et à l'institution (art. 116).</p>

<h2 id="controle-medical">Contrôle et expertise médicale</h2>
<ul>
<li>L'institution peut à tout moment faire procéder à un contrôle sur pièces ou à un examen médical (art. 118). La victime doit s'y soumettre et suivre les prescriptions, sous peine de suspension des prestations (art. 119 et 120).</li>
<li>Les soins complémentaires (nouvelle chirurgie, rééducation, prothèse...) nécessitent un accord préalable, notifié dans les quinze jours ; le silence vaut acceptation (art. 117).</li>
<li>En cas de désaccord entre le médecin-conseil et le médecin traitant, un médecin expert est choisi d'un commun accord par le médecin traitant et le médecin-conseil ; à défaut, par le directeur général du Travail et de la Sécurité sociale, après avis du directeur général de la Santé. Il rend son rapport dans un délai d'un mois et son avis s'impose aux parties (art. 121).</li>
</ul>

<h2 id="guerison-consolidation">Guérison ou consolidation</h2>
<p>Le médecin traitant adresse un certificat précisant la date de guérison ou de consolidation et, le cas échéant, le taux d'incapacité permanente. L'institution fixe ces éléments au vu du certificat et de l'avis de son médecin-conseil (art. 123). La guérison ou la consolidation met fin à l'indemnité journalière (art. 137). En cas d'incapacité permanente, une rente est due à compter du lendemain de la consolidation (art. 146 et 154) ; si le taux ne dépasse pas 10 %, elle est versée une fois pour toutes sous forme d'allocation unique (art. 157).</p>

<h2 id="erreurs-frequentes">Les erreurs fréquentes</h2>
<ul>
<li>Ne pas noter la date de réception de la déclaration par l'institution : c'est le point de départ des soixante jours.</li>
<li>Refuser un contrôle médical : les prestations peuvent être suspendues.</li>
</ul>
""",
faq=[
("Combien de temps la CSS a-t-elle pour reconnaître un accident du travail ?", "Soixante jours francs à compter de la réception de la déclaration. Sans réponse dans ce délai, la prise en charge devient obligatoire (art. 112)."),
("Que faire en cas de désaccord avec le médecin-conseil ?", "Un médecin expert est choisi d'un commun accord par le médecin traitant et le médecin-conseil ; à défaut, par le directeur général du Travail et de la Sécurité sociale après avis du directeur général de la Santé. Son avis s'impose aux parties (art. 121)."),
],
sources=[JO("art. 110 à 123, 137, 146, 154 et 157")],
voir=["declaration-accident-du-travail-48-heures", "indemnite-journaliere-accident-du-travail", "rente-incapacite-permanente-rachat"],
outil="delais-accident-du-travail",
),

dict(
slug="maladie-professionnelle-reconnaissance", theme="accidents-du-travail",
court="Maladie professionnelle",
h1="Maladie professionnelle : tableaux, présomption et reconnaissance hors tableau",
title="Maladie professionnelle au Sénégal : reconnaissance et déclaration (Code 2026)",
desc="Une maladie inscrite au tableau et contractée dans ses conditions est professionnelle ; hors tableau, elle l'est si elle est essentiellement et directement causée par le travail, après avis d'un comité médical en 90 jours. Art. 101 à 106.",
arts="Code de la sécurité sociale 2026, art. 101 à 106 et 109", statut="attente",
essentiel="Est professionnelle la maladie inscrite au tableau des maladies professionnelles et contractée dans les conditions qu'il fixe (art. 101). Hors tableau, une maladie est présumée professionnelle s'il est établi qu'elle est essentiellement et directement causée par le travail habituel de la victime, après avis d'un comité de trois médecins rendu en quatre-vingt-dix jours au plus (art. 102). Les règles de déclaration et de réparation des accidents du travail s'appliquent (art. 105).",
corps="""
<h2 id="tableaux">Les tableaux</h2>
<p>Le tableau des maladies professionnelles est établi par arrêté conjoint des ministres chargés de la Sécurité sociale et de la Santé (art. 101), et les modalités de prise en charge administrative et médicale par arrêté du ministre chargé de la Sécurité sociale (art. 109). À la date de dernière vérification (14 décembre 2026), aucun arrêté pris en application du Code de 2026 n'a été repéré : renseignez-vous auprès de la CSS sur le tableau qu'elle applique. Le tableau est mis à jour tous les cinq ans par un comité de médecins spécialistes désignés par les États membres de l'organe régional de prévoyance sociale (art. 103). La première constatation médicale doit intervenir pendant l'exposition au risque ou pendant le délai de prise en charge fixé par le tableau (art. 104).</p>

<h2 id="hors-tableau">Hors tableau : la présomption de l'article 102</h2>
<p>Une maladie non inscrite est présumée professionnelle lorsqu'il est établi qu'elle est <strong>essentiellement et directement causée par le travail habituel</strong> de la victime. Avant toute prise en charge, un comité rend un avis motivé : le médecin-conseil de l'institution, le médecin traitant et un médecin expert désigné par le ministre de la Santé. Il se prononce dans un délai maximum de <strong>quatre-vingt-dix jours</strong> suivant sa saisine.</p>

<h2 id="declaration">La déclaration</h2>
<ul>
<li>Mêmes règles que pour l'accident du travail ; la date de la première constatation médicale sert de point de départ (art. 105).</li>
<li>Le travailleur qui n'est plus en activité déclare lui-même sa maladie dans un délai de deux ans au plus à compter de sa constatation, lorsqu'il est établi qu'elle est essentiellement et directement causée par son travail habituel (art. 109).</li>
<li>L'employeur qui utilise des procédés susceptibles de provoquer des maladies professionnelles doit le déclarer à l'institution et à l'inspection du travail (art. 106).</li>
<li>Les médecins signalent les nouveaux cas de pathologies professionnelles à l'institution, à l'inspection du travail et à l'inspection médicale du travail (art. 103).</li>
</ul>

<h2 id="reparation">La réparation</h2>
<p>Identique à celle de l'accident du travail : soins, indemnités journalières, rente ou allocation en cas d'incapacité permanente (art. 105 et 124).</p>

<h2 id="erreurs-frequentes">Les erreurs fréquentes</h2>
<ul>
<li>Renoncer parce que la maladie n'est pas au tableau : la voie de l'article 102 existe.</li>
<li>Laisser passer deux ans après la constatation quand on a quitté l'entreprise.</li>
</ul>
""",
faq=[
("Une maladie qui n'est pas dans le tableau peut-elle être reconnue professionnelle ?", "Oui, s'il est établi qu'elle est essentiellement et directement causée par le travail habituel, après avis d'un comité de trois médecins rendu en quatre-vingt-dix jours au plus (art. 102)."),
("J'ai quitté mon emploi : puis-je encore déclarer une maladie professionnelle ?", "Oui, dans un délai de deux ans au plus à compter de la constatation de la maladie, lorsqu'il est établi qu'elle est essentiellement et directement causée par votre travail habituel (art. 109)."),
],
sources=[JO("art. 101 à 106, 109 et 124")],
voir=["declaration-accident-du-travail-48-heures", "indemnite-journaliere-accident-du-travail", "prevention-risques-professionnels-majoration"],
),

dict(
slug="indemnite-journaliere-accident-du-travail", theme="accidents-du-travail",
court="Indemnités journalières",
h1="Indemnité journalière d'accident du travail : calcul, plafond, paiement et subrogation",
title="Indemnité journalière accident du travail Sénégal : 1/2 puis 2/3 du salaire",
desc="Indemnité journalière due dès le lendemain de l'arrêt, tous les jours : moitié du salaire journalier les 28 premiers jours, deux tiers ensuite, salaire journalier plafonné. Subrogation de l'employeur qui maintient le salaire. Articles 134 à 145.",
arts="Code de la sécurité sociale 2026, art. 73, 108, 127 et 134 à 145", statut="attente",
essentiel="L'indemnité journalière est due à partir du lendemain de l'arrêt, jours ouvrables et non ouvrables confondus, jusqu'à la guérison, la consolidation ou le décès (art. 137). Elle vaut la moitié du salaire journalier pendant les vingt-huit premiers jours, puis les deux tiers (art. 138). Le salaire journalier est la moyenne des trente jours précédant l'accident, divisée par les jours ouvrables (art. 139), dans la limite de 1 % de la rémunération annuelle retenue pour l'assiette accidents du travail, elle-même plafonnée par voie réglementaire (art. 73 et 138). Elle n'est pas due si l'accident résulte d'une faute intentionnelle ou inexcusable de la victime (art. 127).",
corps="""
<h2 id="quand">À partir de quand</h2>
<p>L'indemnité est payée à compter du jour qui suit l'arrêt de travail, <strong>sans distinction entre jours ouvrables et non ouvrables</strong>, pendant toute l'incapacité qui précède la guérison, la consolidation ou le décès, y compris en cas de rechute ou d'aggravation, et y compris le jour du décès (art. 137). Le jour de l'accident n'est donc pas indemnisé par l'institution.</p>
<p>Exception : l'accident résultant d'une faute intentionnelle ou inexcusable de la victime ne donne pas lieu à l'indemnité journalière (art. 127).</p>
<p>En attendant la décision de l'institution, l'employeur prend en charge le salaire de la victime dans les proportions prévues par le Code (art. 108, qui renvoie à l'article 139 ; les taux de la moitié puis des deux tiers figurent à l'article 138). Le Code ne prévoit pas expressément le remboursement de ces sommes à l'employeur. S'il maintient la totalité du salaire et qu'il est en règle avec l'institution, il est subrogé dans les indemnités journalières (art. 145).</p>

<h2 id="montant">Le montant</h2>
<div class="table-defile"><table>
<thead><tr><th>Période d'arrêt</th><th>Indemnité journalière</th></tr></thead>
<tbody>
<tr><td>Du 1er au 28e jour</td><td>1/2 du salaire journalier</td></tr>
<tr><td>À partir du 29e jour</td><td>2/3 du salaire journalier</td></tr>
</tbody></table></div>
<p>Source : article 138.</p>

<h2 id="salaire-journalier">Le salaire journalier de base</h2>
<ul>
<li>C'est le salaire moyen des <strong>trente jours précédant l'accident</strong> : salaire perçu sur la période divisé par le nombre de jours ouvrables qu'elle contient (art. 139). Seule la quote-part des primes portant sur une période plus longue est retenue.</li>
<li>Il comprend tout ce qui est soumis à cotisation (art. 134).</li>
<li>Apprentis et stagiaires : la rémunération servant de base à l'indemnité de l'apprenti ne peut être inférieure au salaire minimum de la catégorie de l'emploi qualifié où il aurait normalement été classé (art. 135) ; celle du stagiaire est égale au salaire minimum de la catégorie de l'emploi où il est classé (art. 136).</li>
<li>Si la victime travaillait depuis moins de trente jours, ou a été absente (maladie, maternité, chômage involontaire, congé sans solde), on retient ce qu'elle aurait perçu sur trente jours (art. 140).</li>
<li><strong>Plafond</strong> : le salaire journalier retenu ne peut dépasser 1 % de la rémunération annuelle retenue pour l'assiette des cotisations accidents du travail (art. 138). Cette assiette est plafonnée par voie réglementaire (art. 73). Selon le CLEISS (source secondaire), le plafond est de 63 000 FCFA par mois au 1er janvier 2026, soit 756 000 FCFA par an et un salaire journalier plafonné à <strong>7 560 FCFA</strong>. Ce chiffre n'est pas fixé par le Code et n'a pas été confirmé par un texte réglementaire à la date du 14 décembre 2026 : vérifiez-le auprès de la CSS.</li>
</ul>

<h2 id="revision">Révision et aggravation</h2>
<ul>
<li>Arrêt de plus de trois mois et augmentation générale des salaires de la catégorie : l'indemnité est révisée à la demande de la victime, avec effet au premier jour du quatrième mois ou à la date de l'augmentation (art. 141).</li>
<li>Aggravation entraînant une nouvelle incapacité temporaire : calcul sur les trente jours précédant le nouvel arrêt (art. 142).</li>
</ul>

<h2 id="paiement">Paiement et subrogation</h2>
<ul>
<li>L'institution paie la victime, aux intervalles prévus pour le salaire par le Code du travail (Code de la sécurité sociale, art. 143 et 144). Un mandat écrit au conjoint ou à un tiers vaut pour un seul paiement.</li>
<li>L'institution peut surseoir au paiement pour procéder aux vérifications nécessaires sous huitaine à compter de la notification du sursis ; si la victime est mineure, l'indemnité est versée à son représentant légal (art. 143).</li>
<li>L'employeur qui maintient <strong>tout le salaire</strong> est subrogé de plein droit dans les indemnités journalières, s'il est en règle avec l'institution (art. 145).</li>
<li>L'institution ne peut pas suspendre l'indemnité au motif que l'employeur maintient tout ou partie du salaire (art. 145).</li>
<li>Lorsque le salaire est maintenu sous déduction des indemnités journalières et que l'employeur paie sans opérer cette déduction, il peut seulement poursuivre le recouvrement de cette somme auprès de l'institution (art. 145).</li>
</ul>

<h2 id="exemple">Exemple</h2>
<p>Salaire journalier de 6 000 FCFA (sous le plafond), arrêt de 40 jours : 28 jours × 3 000 = 84 000 FCFA, puis 12 jours × 4 000 = 48 000 FCFA, soit <strong>132 000 FCFA</strong>.</p>
<p>Exemple au plafond : Cheikh a gagné 260 000 FCFA sur les trente jours précédant l'accident, qui comptaient 26 jours ouvrables. Son salaire journalier réel est de 10 000 FCFA, mais le salaire journalier retenu est plafonné à 7 560 FCFA (art. 138). Arrêt de 40 jours : 28 jours × 3 780 = 105 840 FCFA, puis 12 jours × 5 040 = 60 480 FCFA, soit <strong>166 320 FCFA</strong>. Le plafond de 7 560 FCFA découle du plafond de 63 000 FCFA par mois relevé auprès du CLEISS (source secondaire), à confirmer auprès de la CSS.</p>
<p>Faites le calcul avec vos chiffres dans le <a href="/outils/calcul-indemnite-journaliere-accident-du-travail/">calculateur d'indemnités journalières</a>.</p>

<h2 id="erreurs-frequentes">Les erreurs fréquentes</h2>
<ul>
<li>Ne compter que les jours ouvrables : l'indemnité est due tous les jours.</li>
<li>Oublier le plafond du salaire journalier.</li>
<li>Maintenir le salaire sans être à jour de ses cotisations : la subrogation ne joue pas.</li>
</ul>
""",
faq=[
("Combien touche-t-on en arrêt pour accident du travail au Sénégal ?", "La moitié du salaire journalier pendant les vingt-huit premiers jours, puis les deux tiers (art. 138), dans la limite d'un salaire journalier plafonné (art. 138), le plafond de l'assiette étant fixé par voie réglementaire et à confirmer auprès de la CSS. Aucune indemnité journalière n'est due si l'accident résulte d'une faute intentionnelle ou inexcusable de la victime (art. 127)."),
("L'indemnité journalière est-elle versée le week-end ?", "Oui, sans distinction entre jours ouvrables et non ouvrables (art. 137)."),
("Mon employeur maintient mon salaire : qui touche les indemnités ?", "S'il maintient tout le salaire et est en règle avec l'institution, l'employeur est subrogé et perçoit les indemnités journalières à votre place (art. 145)."),
],
sources=[JO("art. 73, 108, 127 et 134 à 145"), CLEISS],
voir=["rente-incapacite-permanente-rachat", "declaration-accident-du-travail-48-heures", "reclassement-reeducation-apres-accident"],
outil="calcul-indemnite-journaliere-accident-du-travail",
),

dict(
slug="rente-incapacite-permanente-rachat", theme="accidents-du-travail",
court="Rente d'incapacité permanente",
h1="Incapacité permanente après un accident du travail : rente, rachat, révision, paiement",
title="Rente d'accident du travail au Sénégal : taux, rachat sous 10 %, tierce personne",
desc="Rente dès la consolidation en cas d'incapacité permanente ; rachat obligatoire en capital jusqu'à 10 % ; majoration de 40 % pour tierce personne ; paiement trimestriel ou mensuel ; cumul avec le salaire. Articles 146 à 159.",
arts="Code de la sécurité sociale 2026, art. 146 à 159", statut="attente",
essentiel="La victime d'une incapacité permanente médicalement constatée a droit à une rente dès le lendemain de la consolidation (art. 146 et 154). Si le taux ne dépasse pas 10 %, la rente est obligatoirement versée en capital, sous forme d'allocation unique (art. 157). Au-delà, elle est payée trimestriellement, ou mensuellement à partir de 75 % sur demande (art. 153). Elle est majorée de 40 % si l'incapacité est totale et oblige la victime à recourir à une tierce personne pour les actes ordinaires de la vie (art. 148) et se cumule sans limite avec un salaire (art. 156). Les règles de calcul seront fixées par arrêté.",
corps="""
<h2 id="taux">Le taux d'incapacité</h2>
<p>L'incapacité peut être totale ou partielle. Le taux est fixé d'après la nature de l'infirmité, l'état général, l'âge organique, les facultés physiques et mentales, les aptitudes et la qualification professionnelle, sur la base d'un barème indicatif commun aux États de l'organe régional de prévoyance sociale (art. 149). L'institution le fixe au vu du certificat de consolidation et de l'avis de son médecin-conseil (art. 123).</p>

<h2 id="calcul">Le calcul de la rente</h2>
<p>Le Code renvoie à un <strong>arrêté du ministre</strong> les règles de calcul et de liquidation des rentes, y compris pour les apprentis et stagiaires (art. 146). Tant qu'il n'est pas publié, aucun barème ne figure dans le Code lui-même. Les rentes d'une incapacité supérieure à 10 % sont revalorisées par arrêté conjoint (art. 147).</p>

<h2 id="rachat">Le rachat en capital</h2>
<ul>
<li><strong>Taux de 10 % ou moins</strong> : rachat obligatoire, sous forme d'allocation unique (art. 157).</li>
<li><strong>Taux supérieur à 10 %</strong> : après cinq ans à compter du lendemain de la consolidation, la victime peut demander le versement du quart du capital représentatif de la portion de rente correspondant à un taux de 50 % au plus. La demande, motivée, doit être faite dans les deux ans qui suivent ces cinq ans. La conversion est irrévocable (art. 157).</li>
</ul>

<h2 id="majoration">Tierce personne</h2>
<p>Si l'incapacité est totale et oblige la victime à recourir à l'assistance d'une tierce personne pour les actes ordinaires de la vie, la rente est majorée de <strong>40 %</strong>, sans que la majoration puisse être inférieure à 70 % du salaire minimum annuel de réparation (art. 148). Le Code ne fixe pas ce salaire minimum : son montant dépend d'un texte d'application, dont la publication n'a pas été repérée à la date du 14 décembre 2026.</p>

<h2 id="paiement">Paiement</h2>
<div class="table-defile"><table>
<thead><tr><th>Taux d'incapacité</th><th>Périodicité</th></tr></thead>
<tbody>
<tr><td>Moins de 75 %</td><td>Trimestrielle, à terme échu</td></tr>
<tr><td>75 % à 99 %</td><td>Mensuelle sur demande</td></tr>
<tr><td>100 %</td><td>Mensuelle obligatoire, à la résidence du titulaire</td></tr>
</tbody></table></div>
<p>Source : article 153. La rente est payée directement au bénéficiaire, sans délégation à un tiers. Des avances sur rente sont possibles en cas de contestation ne portant pas sur le caractère professionnel (art. 155).</p>

<h2 id="revision">Révision</h2>
<p>Toute aggravation ou atténuation peut entraîner une révision, à l'initiative de l'institution (qui prévient la victime trente jours avant l'examen) ou de la victime, certificat du médecin traitant à l'appui. La nouvelle rente court du jour de la constatation (art. 150).</p>

<h2 id="cumul">Cumul</h2>
<ul>
<li>La rente et le salaire se cumulent <strong>sans aucune limitation</strong> (art. 156).</li>
<li>Elle se cumule avec une pension d'invalidité ou de retraite constituée par des retenues sur salaire (art. 156).</li>
<li>Le travailleur étranger qui quitte le Sénégal reçoit un capital égal à trois fois la rente, sauf accord de sécurité sociale ou réciprocité (art. 159).</li>
</ul>
""",
faq=[
("Qu'est-ce que le rachat obligatoire de la rente ?", "Quand le taux d'incapacité ne dépasse pas 10 %, la rente est versée une fois pour toutes sous forme d'allocation unique (art. 157)."),
("Peut-on cumuler une rente d'accident du travail et un salaire ?", "Oui, sans aucune limitation (art. 156)."),
("La rente est-elle payée chaque mois ?", "Chaque trimestre en principe ; chaque mois sur demande à partir de 75 % d'incapacité, et obligatoirement à 100 % (art. 153)."),
],
sources=[JO("art. 123 et 146 à 159")],
voir=["indemnite-journaliere-accident-du-travail", "deces-accident-du-travail-ayants-droit", "reclassement-reeducation-apres-accident"],
),

dict(
slug="faute-inexcusable-faute-victime-tiers", theme="accidents-du-travail",
court="Faute inexcusable",
h1="Faute inexcusable de l'employeur, faute de la victime, faute d'un tiers : qui paie quoi",
title="Faute inexcusable de l'employeur au Sénégal : majoration des indemnités (2026)",
desc="Faute inexcusable de l'employeur : indemnités majorées, récupérées par une cotisation supplémentaire. Faute de la victime : pas d'indemnité journalière, rente réduite. Faute d'un tiers : recours de droit commun. Articles 127 à 133.",
arts="Code de la sécurité sociale 2026, art. 127 à 133", statut="ok",
essentiel="Quand l'accident est dû à une faute inexcusable de l'employeur ou d'un préposé, les indemnités de la victime sont majorées ; l'institution paie la majoration puis la récupère par une cotisation supplémentaire imposée à l'employeur (art. 128). Une faute intentionnelle de l'employeur, de l'entreprise utilisatrice ou de l'un de leurs préposés permet à la victime de demander à l'auteur réparation du préjudice que le Code ne répare pas (art. 129) ; la faute d'un tiers ouvre la même action selon le droit commun (art. 130). La faute intentionnelle ou inexcusable de la victime supprime l'indemnité journalière et peut réduire la rente (art. 127).",
corps="""
<h2 id="faute-inexcusable-employeur">La faute inexcusable de l'employeur</h2>
<ul>
<li>Les indemnités dues à la victime ou à ses ayants droit sont <strong>majorées</strong> (art. 128).</li>
<li>Le montant est fixé par l'institution en accord avec la victime et l'employeur, ou à défaut par le tribunal du travail, sans que la rente dépasse la fraction du salaire annuel correspondant à la réduction de capacité, ni ce salaire.</li>
<li>L'institution paie la majoration et la récupère par une <strong>cotisation supplémentaire</strong> imposée à l'employeur, dont elle fixe le taux et la durée, sauf recours devant le tribunal du travail.</li>
</ul>

<h2 id="interim">Intérim et entreprises extérieures</h2>
<p>Le Code de 2026 répartit la charge (art. 128) :</p>
<ul>
<li>faute inexcusable de l'<strong>entreprise utilisatrice</strong> : la majoration est à sa charge ;</li>
<li>faute de l'<strong>entreprise de travail temporaire</strong>, notamment visite médicale d'embauche, vérification de l'aptitude ou déclaration de l'accident manquées : la majoration est à sa charge ;</li>
<li>faute de l'<strong>entreprise extérieure</strong> : la majoration est à sa charge.</li>
</ul>

<h2 id="faute-intentionnelle">Faute intentionnelle de l'employeur ou faute d'un tiers</h2>
<p>Si l'accident est dû à une faute intentionnelle de l'employeur, de l'entreprise utilisatrice ou de l'un de leurs préposés, la victime ou ses ayants droit conservent contre l'auteur le droit de demander réparation du préjudice que le Code ne répare pas (art. 129). Si l'accident est causé par un tiers, la même action s'exerce selon le droit commun, dans la mesure où le préjudice n'est pas réparé par le Code (art. 130). Dans les deux cas, l'institution sert les prestations et indemnités.</p>
<p>L'institution peut se faire rembourser par l'auteur ou le civilement responsable (art. 131) et doit être appelée à tout procès ou transaction sur la réparation (art. 132). Ces deux actions de l'institution doivent intervenir jusqu'à la consolidation de la victime, nonobstant toute stipulation contraire (art. 133). Le Code ne fixe pas ici de délai propre à l'action de la victime contre l'auteur : ce point relève du droit commun, à vérifier selon votre situation.</p>

<h2 id="faute-victime">La faute de la victime</h2>
<ul>
<li>Faute intentionnelle ou inexcusable : <strong>pas d'indemnité journalière</strong>, une partie des prestations en espèces étant servie aux personnes à charge en cas de décès (art. 127).</li>
<li>L'institution peut réduire la rente, sauf recours devant la juridiction compétente. Le taux de réduction sera fixé par arrêté.</li>
<li>Une simple faute ne retire rien : l'accident du travail est reconnu « qu'il y ait faute ou non » (art. 100).</li>
</ul>
""",
faq=[
("Qu'est-ce que la faute inexcusable de l'employeur ?", "Le Code de 2026 ne la définit pas. Il en tire les conséquences : majoration des indemnités de la victime, récupérée sur l'employeur par une cotisation supplémentaire (art. 128)."),
("Qui paie quand un intérimaire est blessé par la faute de l'entreprise utilisatrice ?", "L'entreprise utilisatrice supporte la majoration des indemnités (art. 128)."),
],
sources=[JO("art. 100 et 127 à 133")],
voir=["accident-du-travail-definition-trajet", "rente-incapacite-permanente-rachat", "prevention-risques-professionnels-majoration"],
),

dict(
slug="soins-appareillage-frais-deplacement-accident", theme="accidents-du-travail",
court="Soins, appareils, déplacements",
h1="Accident du travail : soins pris en charge, prothèses, frais de déplacement",
title="Accident du travail : soins, prothèses et frais de déplacement remboursés (2026)",
desc="L'institution paie directement soins, médicaments, hospitalisation, prothèses et appareils, et rembourse transport, séjour et perte de salaire lors des convocations et soins. Accord préalable, tarifs, propriété des appareils. Art. 160 à 183.",
arts="Code de la sécurité sociale 2026, art. 117 et 160 à 183", statut="ok",
essentiel="L'institution prend en charge ou rembourse les soins, examens, médicaments, hospitalisations, appareils de prothèse et d'orthopédie et les frais de déplacement (art. 160). Elle paie en principe directement les soignants, sur la base de tarifs fixés par arrêté (art. 167). Les soins complémentaires et appareils exigent son accord, réputé acquis sans réponse en quinze jours (art. 117). Les déplacements pour convocation, contrôle ou soins sont remboursés, avec une indemnité égale à l'indemnité journalière pour la perte de salaire (art. 178 à 183).",
corps="""
<h2 id="soins">Les soins pris en charge</h2>
<p>L'article 160 vise notamment : actes médicaux et chirurgicaux, soins dentaires, examens et analyses, produits pharmaceutiques, frais d'hospitalisation, appareils de prothèse et d'orthopédie et frais de déplacement. L'institution verse directement aux prestataires, sauf préfinancement, selon des tarifs de responsabilité fixés par arrêté (art. 167).</p>
<p>Les traitements complémentaires (interventions successives, chirurgie esthétique liée au travail, rechutes, réadaptation, rééducation, prothèses) exigent l'accord préalable de l'institution, demandé par le médecin traitant. La réponse intervient dans les quinze jours ; <strong>le silence vaut acceptation</strong>. Sans accord préalable, l'institution peut refuser de payer les praticiens (art. 117).</p>

<h2 id="appareils">Prothèses et appareils</h2>
<ul>
<li>Un appareil par infirmité, et selon le cas un appareil de secours, une voiturette ou un fauteuil roulant pour les lésions graves et incurables de l'appareil locomoteur (art. 162). Le mutilé des membres inférieurs a droit, en cas de nécessité, à un appareil provisoire avant l'appareillage définitif (art. 162).</li>
<li>Accord de l'institution pour la fourniture, la réparation et le renouvellement (art. 161 et 164). Le renouvellement suppose un appareil hors d'usage et irréparable, sauf lésions évolutives.</li>
<li>Prothèse dentaire chez un praticien agréé, sauf maxillo-faciale (art. 163).</li>
<li>Les appareils restent la propriété de l'institution et ne peuvent être ni cédés ni vendus (art. 165). La victime en assure la garde et l'entretien ; les détériorations ou pertes intentionnelles ou dues à une négligence flagrante restent à sa charge, et sauf force majeure un appareil non représenté n'est pas remplacé (art. 164).</li>
<li>L'institution peut refuser tout ou partie des frais engagés à la requête de la victime ou de ses ayants droit lorsque cette requête est reconnue manifestement abusive (art. 168).</li>
</ul>

<h2 id="deplacements">Frais de déplacement</h2>
<ul>
<li>Bénéficiaires : la victime, ses ayants droit et témoins convoqués, l'accompagnant si la victime ne peut se déplacer seule, sur présentation d'un certificat médical constatant cette impossibilité (art. 178).</li>
<li>Transport selon le trajet le plus court et le moyen le plus économique, sauf justification médicale ou attestation de l'employeur ; prise en charge directe si les frais dépassent les moyens de la victime (art. 180).</li>
<li>Repas et coucher selon les tarifs de la convention collective de la victime (art. 181).</li>
<li>Perte de salaire indemnisée à hauteur de l'indemnité journalière (art. 182).</li>
<li>Justificatifs : la convocation, ou un certificat médical constatant l'impossibilité de consulter le spécialiste ou de recevoir les soins nécessaires sur place, et le titre de transport (art. 183).</li>
</ul>
<p>Le travailleur déplacé ou muté, accidenté et ne pouvant poursuivre sur place, a droit au remboursement de son retour à sa résidence habituelle, à la charge de l'employeur (art. 125).</p>
""",
faq=[
("Les médicaments sont-ils remboursés après un accident du travail ?", "Oui, la fourniture de produits pharmaceutiques fait partie des prestations en nature (art. 160)."),
("Combien de temps la CSS a-t-elle pour accepter des soins complémentaires ?", "Quinze jours. Le dépassement de ce délai vaut acceptation (art. 117)."),
],
sources=[JO("art. 117, 125 et 160 à 183")],
voir=["indemnite-journaliere-accident-du-travail", "reclassement-reeducation-apres-accident", "reconnaissance-accident-enquete-60-jours"],
),

dict(
slug="reclassement-reeducation-apres-accident", theme="accidents-du-travail",
court="Reclassement et rééducation",
h1="Inaptitude après un accident du travail : réadaptation, rééducation et reclassement",
title="Reclassement après accident du travail au Sénégal : obligation de l'employeur",
desc="L'employeur s'efforce de reclasser le salarié devenu inapte ; à défaut, rupture d'accord parties ou licenciement autorisé par l'inspecteur du travail. Réadaptation et rééducation indemnisées, quota de mutilés du travail. Art. 169 à 177.",
arts="Code de la sécurité sociale 2026, art. 169 à 177 et 184 à 185 ; Code du travail 2026, art. 338", statut="ok",
essentiel="L'employeur s'efforce de reclasser dans l'entreprise le travailleur devenu inapte à son ancien emploi (art. 175). S'il ne dispose d'aucun poste, le contrat peut être rompu d'accord parties ; en cas de désaccord, le licenciement exige l'autorisation de l'inspecteur du travail, comme pour un délégué du personnel. Pendant la réadaptation et la rééducation, la victime perçoit l'indemnité journalière ou la rente, la plus élevée des deux (art. 170 et 176).",
corps="""
<h2 id="readaptation">Réadaptation fonctionnelle</h2>
<p>Toute victime qui ne peut récupérer une physiologie normale a droit à la réadaptation fonctionnelle, sous surveillance médicale (art. 169). Pendant le traitement, elle perçoit l'indemnité journalière, ou la rente si la blessure était déjà consolidée : seule la plus élevée est versée (art. 170). Aucune cotisation accidents du travail n'est due pour elle pendant cette période (art. 172). Une fois la réadaptation acquise, la rente reste intégralement due, quelle que soit la nouvelle qualification de la victime (art. 170). Un accident survenu pendant la réadaptation est pris en charge par l'institution ; il est déclaré par le directeur de l'établissement où sont assurés les traitements, ou à défaut par la victime ou ses ayants droit (art. 171). Pendant la réadaptation, la victime se soumet aux visites, contrôles et exercices prescrits et s'abstient de toute activité non autorisée par le médecin traitant (art. 173).</p>

<h2 id="reeducation">Rééducation professionnelle</h2>
<p>Elle est ouverte à toute victime devenue inapte à sa profession, sur entente préalable (art. 174). Frais de rééducation, de voyage et d'appareils sont pris en charge ; l'indemnité journalière est versée pendant la rééducation (art. 176). En cas d'interruption volontaire, la victime ne conserve que l'indemnité journalière ou la rente, selon qu'il y a ou non consolidation. En cas d'interruption involontaire, notamment pour accident ou maladie, l'indemnité est maintenue pour une durée fixée par le médecin traitant après accord du médecin-conseil (art. 177).</p>

<h2 id="reprise-partielle">Reprise partielle du travail</h2>
<p>En cas de reprise partielle pour favoriser la rééducation, la victime perçoit le plein salaire du travail effectué ; l'employeur supporte la différence entre ce salaire et l'indemnité journalière maintenue (art. 170 et 176).</p>

<h2 id="reclassement">L'obligation de reclassement</h2>
<ol>
<li>L'employeur s'efforce de reclasser le travailleur sur un poste correspondant à ses aptitudes (art. 175).</li>
<li>À défaut d'emploi disponible : rupture d'accord parties possible.</li>
<li>En cas de désaccord : licenciement soumis à l'<strong>autorisation de l'inspecteur du travail et de la sécurité sociale</strong>, dans les conditions prévues pour le délégué du personnel par le Code du travail.</li>
</ol>
<p>Le licenciement fondé sur une inaptitude consécutive à un accident du travail ou à une maladie professionnelle suit cette procédure du Code de la sécurité sociale (Code du travail, art. 338).</p>
<p>Un décret fixera le pourcentage d'emplois réservés aux mutilés du travail selon l'activité et l'effectif (art. 175).</p>

<h2 id="rechute">Rechute</h2>
<p>La rechute suppose un fait nouveau : aggravation de la lésion initiale ou apparition d'une nouvelle lésion liée à l'accident, chez une personne considérée comme guérie ou consolidée, ou qui n'avait souffert jusqu'alors d'aucune lésion apparente (art. 184). La victime en apporte la preuve (radiographies, certificats) ; l'institution apprécie le lien et la prend en charge comme l'accident initial (art. 185).</p>
""",
faq=[
("Peut-on licencier un salarié devenu inapte après un accident du travail ?", "Seulement après avoir cherché à le reclasser. Sans poste disponible, la rupture se fait d'accord parties ; en cas de désaccord, il faut l'autorisation de l'inspecteur du travail (art. 175). Le Code du travail renvoie expressément à cette procédure pour le licenciement pour inaptitude d'origine professionnelle (Code du travail, art. 338)."),
],
sources=[JO("art. 169 à 177, 184 et 185"), CT("art. 338")],
voir=["rente-incapacite-permanente-rachat", "indemnite-journaliere-accident-du-travail", "soins-appareillage-frais-deplacement-accident"],
),

dict(
slug="deces-accident-du-travail-ayants-droit", theme="accidents-du-travail",
court="Décès : droits des ayants droit",
h1="Décès à la suite d'un accident du travail : frais funéraires et rentes des ayants droit",
title="Décès par accident du travail au Sénégal : rentes et frais funéraires (2026)",
desc="Frais funéraires remboursés dans la limite du double du salaire mensuel moyen, transport du corps, rentes des ayants droit plafonnées à 85 % du salaire annuel, rachat en cas de remariage. Articles 126, 151 à 158.",
arts="Code de la sécurité sociale 2026, art. 73, 126, 127, 128, 143, 151 à 153, 155, 158 et 159", statut="attente",
essentiel="En cas d'accident mortel, l'institution rembourse les frais funéraires dans la limite du double de la rémunération mensuelle moyenne soumise à cotisation, et peut prendre en charge le transport du corps (art. 126). Les ayants droit perçoivent une rente, dont les règles seront fixées par arrêté (art. 151), l'ensemble ne pouvant dépasser 85 % du salaire annuel de la victime (art. 152). Le conjoint survivant qui se remarie sans enfant ayant droit reçoit au plus trois fois la rente, une fois pour toutes (art. 158).",
corps="""
<h2 id="frais">Frais funéraires et transport</h2>
<p>Les frais funéraires sont remboursés aux ayants droit dans la limite des frais exposés, sans dépasser <strong>le double de la rémunération mensuelle moyenne</strong> soumise à cotisation de la victime (art. 126). L'institution prend aussi en charge le transport des restes vers le lieu de sépulture choisi par la famille lorsque la victime avait quitté sa résidence à la demande de l'employeur ou est décédée en déplacement professionnel.</p>
<p>La rémunération « soumise à cotisation » étant retenue dans la limite des plafonds réglementaires (art. 73), le remboursement peut être limité au double du plafond de l'assiette accidents du travail, soit 126 000 FCFA avec le plafond de 63 000 FCFA par mois relevé auprès du CLEISS au 1er janvier 2026 (source secondaire). Ce point dépend de la pratique de la CSS : vérifiez-le auprès d'elle.</p>

<h2 id="rentes">Les rentes des ayants droit</h2>
<ul>
<li>Les ayants droit ont droit à une rente ; ses conditions, son calcul et son partage relèvent d'un <strong>arrêté</strong> (art. 151).</li>
<li>Ayants droit étrangers : l'ayant droit étranger d'un travailleur étranger ne reçoit aucune indemnité s'il ne résidait pas au Sénégal au moment de l'accident ; l'ayant droit étranger qui cesse de résider au Sénégal reçoit un capital égal à trois fois sa rente. Ces restrictions ne s'appliquent pas lorsque le pays d'origine a conclu avec le Sénégal un accord de sécurité sociale ou accorde les mêmes droits aux Sénégalais (art. 159).</li>
<li>Si l'accident est dû à une faute inexcusable de l'employeur, les indemnités des ayants droit sont majorées (art. 128). S'il est dû à une faute intentionnelle ou inexcusable de la victime, une partie des prestations en espèces leur reste servie (art. 127).</li>
<li>En cas de contestation ne portant pas sur le caractère professionnel de l'accident, ils peuvent demander des avances sur rente (art. 155).</li>
<li>Le total des rentes ne peut pas dépasser <strong>85 % du salaire annuel</strong> de la victime ; au-delà, réduction proportionnelle (art. 152).</li>
<li>Les arrérages courent du lendemain du décès (art. 154).</li>
<li>Les indemnités journalières dues à la victime au jour du décès sont payées aux ayants droit sur pièces (art. 143).</li>
</ul>

<h2 id="remariage">Remariage du conjoint survivant</h2>
<p>Le conjoint survivant sans enfant ayant droit perd la rente en cas de nouveau mariage et reçoit une indemnité totale d'au plus trois fois la rente. S'il a des enfants ayants droit, ce rachat est différé tant que l'un d'eux a droit à une rente (art. 158).</p>

<h2 id="delais">Les délais à surveiller</h2>
<ul>
<li>Les ayants droit informent l'employeur dans les quarante-huit heures du décès lié au travail, sauf force majeure (art. 107).</li>
<li>Arrérages non réclamés dans les deux ans suivant le décès du titulaire d'une rente : ils ne peuvent plus être versés (art. 153).</li>
</ul>
<p>Les prestations familiales continuent d'être versées à la veuve d'un allocataire pour les enfants restés à sa charge (art. 196). La pension de réversion de l'IPRES s'y ajoute : voir <a href="/fiches/pension-de-reversion-veuve-veuf/">pension de réversion</a>.</p>
""",
faq=[
("Les frais d'obsèques sont-ils remboursés après un accident du travail mortel ?", "Oui, dans la limite des frais exposés et du double de la rémunération mensuelle moyenne soumise à cotisation de la victime (art. 126). Cette rémunération étant retenue dans la limite de plafonds réglementaires (art. 73), le remboursement peut être inférieur au double du salaire réel : vérifiez-le auprès de la CSS."),
("Quel est le plafond des rentes versées aux ayants droit ?", "85 % du salaire annuel de la victime pour l'ensemble des rentes (art. 152)."),
],
sources=[JO("art. 73, 107, 126 à 128, 143 et 151 à 159"), CLEISS],
voir=["pension-de-reversion-veuve-veuf", "rente-incapacite-permanente-rachat", "pension-orphelin"],
),

dict(
slug="prevention-risques-professionnels-majoration", theme="accidents-du-travail",
court="Prévention des risques",
h1="Prévention des risques professionnels : programme, fonds et majoration de 10 %",
title="Prévention des risques professionnels au Sénégal : obligations et majoration",
desc="Politique nationale de sécurité et santé au travail, programme annuel de prévention, agents habilités, fonds de prévention, majoration de cotisation de 10 % pour l'employeur qui ignore les mesures prescrites. Art. 186 à 192 et 319.",
arts="Code de la sécurité sociale 2026, art. 186 à 192 et 319", statut="attente",
essentiel="L'institution élabore chaque année un programme de prévention des risques professionnels avec la direction générale du Travail (art. 188). Inspecteurs, médecins-inspecteurs et agents de prévention habilités mènent les actions (art. 190). L'employeur qui ne respecte pas les mesures de prévention prescrites peut se voir imposer une majoration de cotisations de 10 % (art. 189 et 319), en plus des amendes éventuelles. Le Code ne précise ni les cotisations visées ni la durée de la majoration.",
corps="""
<h2 id="cadre">Le cadre</h2>
<ul>
<li>Le ministère élabore une politique nationale de sécurité et santé au travail, avec un programme national renouvelable tous les cinq ans (art. 187).</li>
<li>L'institution élabore un programme annuel de prévention, approuvé par son conseil d'administration (art. 188).</li>
<li>Un fonds de prévention des risques professionnels finance ces actions ; ses modalités relèvent d'un décret (art. 191).</li>
</ul>

<h2 id="missions">Ce que fait l'institution</h2>
<p>Elle tient les statistiques d'accidents et de maladies par catégorie d'entreprise, enquête sur les conditions de sécurité, sensibilise, promeut la formation et peut subventionner les initiatives de prévention (art. 189 et 192).</p>

<h2 id="majoration">La majoration de 10 %</h2>
<p>Une majoration de cotisations sociales de <strong>10 %</strong> peut être imposée à l'employeur qui ne respecte pas les mesures de prévention prescrites par l'inspecteur du travail et de la sécurité sociale ou par l'agent habilité de l'institution (art. 319). Elle s'applique sans préjudice des amendes administratives ou pénales (art. 189).</p>
<p>Le Code ne précise pas sur quelles cotisations ni pendant combien de temps la majoration de 10 % s'applique. Ces points, comme les modalités d'application des mesures de prévention, relèvent d'un décret (art. 192 et 319), dont la publication n'a pas été repérée à la date du 14 décembre 2026.</p>

<h2 id="obligations-employeur">Les obligations concrètes de l'employeur</h2>
<ul>
<li>Déclarer à l'institution et à l'inspection du travail les procédés de travail susceptibles de provoquer des maladies professionnelles (art. 106).</li>
<li>Appliquer les mesures prescrites lors des contrôles.</li>
<li>Laisser les agents habilités de l'institution contrôler : l'entrave à leur action est punie d'une amende de 500 000 à 2 000 000 FCFA et d'un emprisonnement de quinze jours à trois mois, ou de l'une de ces deux peines (art. 313).</li>
</ul>
""",
faq=[
("Quelle sanction si l'employeur ignore les mesures de prévention prescrites ?", "Une majoration de ses cotisations de 10 %, en plus des amendes administratives ou pénales éventuelles (art. 189 et 319)."),
],
sources=[JO("art. 106, 186 à 192, 313 et 319")],
voir=["faute-inexcusable-faute-victime-tiers", "maladie-professionnelle-reconnaissance", "controles-sanctions-fraude"],
),
]
