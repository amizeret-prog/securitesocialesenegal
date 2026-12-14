# -*- coding: utf-8 -*-
"""Calculateurs et quiz de securitesocialesenegal.com."""

def champ(id_, label, type_="number", aide="", valeur="", attrs=""):
    a = '<span class="aide">%s</span>' % aide if aide else ""
    if type_ == "number":
        inp = '<input id="%s" name="%s" type="number" inputmode="decimal" min="0" step="any" value="%s"%s>' % (id_, id_, valeur, attrs)
    else:
        inp = '<input id="%s" name="%s" type="%s" value="%s"%s>' % (id_, id_, type_, valeur, attrs)
    return '<div class="champ"><label for="%s">%s%s</label>%s</div>' % (id_, label, a, inp)

def select(id_, label, options, aide=""):
    a = '<span class="aide">%s</span>' % aide if aide else ""
    o = "".join('<option value="%s">%s</option>' % (v, t) for v, t in options)
    return '<div class="champ"><label for="%s">%s%s</label><select id="%s" name="%s">%s</select></div>' % (id_, label, a, id_, id_, o)

def coche(nom, texte):
    return '<label class="coche"><input type="checkbox" name="%s"> %s</label>' % (nom, texte)

def enfant(i):
    return ('<div class="champ champ-double"><label for="age%d">Enfant %d : âge<span class="aide">Laisser vide si pas d\'enfant</span></label>'
            '<input id="age%d" name="age%d" type="number" inputmode="decimal" min="0" max="40" step="any" value="">'
            '<select name="sit%d" aria-label="Situation de l\'enfant %d"><option value="">Situation courante</option><option value="app">En apprentissage</option><option value="etu">Fait des études</option><option value="inf">Infirmité ou maladie incurable</option></select></div>') % (i, i, i, i, i, i)

OUTILS = [
dict(slug="calcul-cotisations-sociales", court="Cotisations sociales", h1="Calculer les cotisations sociales d'un salaire : IPRES, CSS, IPM",
 title="Calcul des cotisations sociales au Sénégal : IPRES, CSS, IPM (2026)",
 desc="Calculez les parts salariale et patronale des cotisations IPRES (régime général et régime complémentaire), CSS (prestations familiales, accidents du travail) et IPM, avec les plafonds en vigueur.",
 icone="calc", calc="cotisations",
 chapo="Indiquez le salaire brut soumis à cotisation. Le calcul applique les taux et plafonds publiés au 1er janvier 2026 et la répartition des articles 75, 212 et 245 du Code.",
 champs=champ("brut", "Salaire brut mensuel soumis à cotisation (FCFA)", aide="Salaire, primes, avantages en nature ; hors remboursements de frais (art. 73)")
  + select("at", "Taux accidents du travail de l'entreprise", [("0.01", "1 % (risque faible : bureaux, commerce)"), ("0.03", "3 % (risque moyen)"), ("0.05", "5 % (risque élevé : BTP, industrie)")], "Il figure sur vos avis de la CSS")
  + champ("ipms", "IPM : taux salarié (%)", aide="Facultatif, selon votre IPM", valeur="")
  + champ("ipme", "IPM : taux employeur (%)", aide="Facultatif, selon votre IPM", valeur="")
  + champ("ipmp", "IPM : plafond mensuel (FCFA)", aide="Facultatif ; vide = pas de plafond", valeur="")
  + champ("smig", "SMIG mensuel en vigueur (FCFA)", aide="Facultatif ; le Code ne fixe pas ce montant. Sert à signaler un salaire inférieur au SMIG (art. 73)")
  + select("assiettec", "Assiette du régime complémentaire", [("", "Afficher les deux méthodes"), ("tranche", "Tranche de 432 000 à 1 296 000 FCFA"), ("totalite", "Totalité du salaire plafonnée à 1 296 000 FCFA")], "Le Code ne la fixe pas : vérifiez auprès de l'IPRES. Sans objet si le salaire ne dépasse pas 432 000 FCFA")
  + "<p class=\"note\">Le régime complémentaire s'applique à tout salarié dont le salaire dépasse le plafond du régime général, quel que soit son statut (art. 243).</p>",
 savoir="<p>Les prestations familiales et les accidents du travail sont à la charge exclusive de l'employeur (art. 75). La retraite est partagée à 60 % pour l'employeur et 40 % pour le salarié (art. 212 et 245). Le régime complémentaire concerne les salariés dont le salaire dépasse le plafond du régime général, cadres ou non (art. 243). Les taux et plafonds sont fixés par arrêté et par les institutions (art. 74). Aucun arrêté pris en application du Code de 2026 n'a été identifié à la date du 14 décembre 2026. En pratique, les institutions continuent d'appliquer les taux et plafonds en vigueur au 1er janvier 2026 (source secondaire : CLEISS) ; le Code ne prévoit pas expressément leur maintien (art. 74 et 325).</p>",
 fiche="taux-cotisations-sociales-ipres-css-ipm",
 base="Code de la sécurité sociale 2026, art. 73 à 75, 212 et 245 ; taux et plafonds au 1er janvier 2026 publiés par le CLEISS (source secondaire). L'assiette du régime complémentaire n'est pas fixée par le Code : elle est calculée, selon les sources, sur la tranche comprise entre 432 000 et 1 296 000 FCFA ou sur le salaire entier plafonné ; le calculateur affiche les deux montants ou la méthode que vous choisissez. Vérifiez auprès de l'IPRES."),

dict(slug="calcul-majorations-de-retard", court="Majorations de retard", h1="Calculer les majorations de retard sur cotisations impayées",
 title="Calcul des majorations de retard de cotisations sociales au Sénégal (10 %)",
 desc="Calculez la majoration de 10 % par mois ou fraction de mois de retard, plafonnée à 50 % par an, et la pénalité de 1 % par jour pour défaut de déclaration nominative.",
 icone="cal", calc="majorations",
 chapo="Indiquez le montant des cotisations dues, la date limite de paiement et la date de paiement effective. Le calcul applique les articles 320 et 324 du Code.",
 champs=champ("du", "Cotisations dues (FCFA)")
  + champ("echeance", "Date limite de paiement", type_="date")
  + champ("paiement", "Date de paiement (ou date du jour)", type_="date")
  + champ("nondeclare", "Montant des sommes non déclarées (FCFA)", aide="Facultatif. L'article 324 vise le montant des sommes non déclarées dans la déclaration nominative des salaires. Le Code ne précise pas s'il s'agit des salaires ou des cotisations : renseignez-vous auprès de votre caisse")
  + champ("joursdecl", "Jours de retard de la déclaration", aide="Facultatif"),
 savoir="<p>Les cotisations non versées dans le délai sont majorées de 10 % par mois ou fraction de mois de retard, dans la limite d'un plafond annuel de 50 % (art. 320). Le défaut de déclaration nominative coûte 1 % des sommes non déclarées par jour de retard (art. 324). Une remise totale ou partielle des majorations peut être demandée au conseil d'administration de l'institution, qui statue dans les trois mois ; la demande ne suspend pas le paiement.</p>",
 fiche="majorations-retard-penalites-cotisations",
 base="Code de la sécurité sociale 2026, art. 320 et 324. Le texte ne précise pas l'application du plafond annuel au-delà de douze mois de retard ; la pénalité de l'article 324 n'a pas de plafond."),

dict(slug="echeances-cotisations-affiliation", court="Échéances de l'employeur", h1="Échéances de l'employeur : paiement des cotisations et affiliation des nouveaux salariés",
 title="Date limite de paiement des cotisations et d'affiliation au Sénégal (2026)",
 desc="Trouvez votre date limite de paiement des cotisations (mensuelle à partir de 20 salariés, trimestrielle en dessous) et la date limite d'affiliation d'un nouveau salarié (deux mois).",
 icone="cal", calc="echeances",
 chapo="Indiquez votre effectif et la période. Ajoutez une date d'embauche pour connaître la date limite d'affiliation. Le calcul applique les articles 90 et 93 du Code.",
 champs=champ("effectif", "Nombre de salariés")
  + champ("periode", "Mois de la période de paie", type_="month")
  + champ("embauche", "Date d'embauche d'un nouveau salarié", type_="date", aide="Facultatif"),
 savoir="<p>L'employeur de vingt salariés ou plus verse ses cotisations dans les quinze premiers jours de chaque mois ; en dessous, dans les quinze premiers jours de chaque trimestre (art. 93). Chaque versement est justifié par une déclaration nominative (art. 92). Chaque salarié est affilié dans les deux mois de son premier embauchage (art. 90).</p>",
 fiche="declaration-nominative-paiement-cotisations",
 base="Code de la sécurité sociale 2026, art. 90, 92 et 93. Le calcul retient la pratique des caisses : les cotisations d'une période sont versées au début du mois ou du trimestre suivant. Vérifiez auprès de votre caisse."),

dict(slug="delais-accident-du-travail", court="Délais de l'accident du travail", h1="Accident du travail : calculer tous les délais",
 title="Délais après un accident du travail au Sénégal : 48 h, 60 jours, 2 ans",
 desc="Entrez la date et l'heure de l'accident : délai de 48 heures pour prévenir l'employeur et déclarer, 60 jours francs de décision de la caisse, deux ans pour déclarer soi-même.",
 icone="cal", calc="delaisat",
 chapo="Indiquez la date et l'heure de l'accident, et si vous la connaissez la date de réception de la déclaration par la caisse. Le calcul applique les articles 107 à 112 du Code.",
 champs=champ("dateat", "Date de l'accident", type_="date")
  + champ("heureat", "Heure de l'accident", type_="time", valeur="10:00")
  + champ("reception", "Date de réception de la déclaration par la caisse", type_="date", aide="Facultatif"),
 savoir="<p>La victime informe l'employeur dans les 48 heures (art. 107). L'employeur avise l'inspection du travail et établit la déclaration dans les 48 heures, délai qui court, en cas de force majeure, du jour où il a eu connaissance de l'accident ; il prend en charge le salaire de la victime jusqu'à la notification de la décision de l'institution (art. 108). La caisse a soixante jours francs à compter de la réception pour se prononcer ; sans réponse, la prise en charge devient obligatoire (art. 112). Si l'employeur ne déclare pas, la victime a jusqu'à la fin de la deuxième année suivant l'accident, ou suivant la première constatation médicale pour une maladie professionnelle (art. 109).</p>",
 fiche="declaration-accident-du-travail-48-heures",
 base="Code de la sécurité sociale 2026, art. 107 à 112. Délai franc : ni le jour de départ ni le jour d'échéance ne sont comptés ; la date affichée est donc le dernier jour utile selon ce mode de calcul."),

dict(slug="calcul-indemnite-journaliere-accident-du-travail", court="Indemnités journalières AT", h1="Calculer l'indemnité journalière d'un accident du travail",
 title="Calcul de l'indemnité journalière d'accident du travail au Sénégal",
 desc="Calculez l'indemnité journalière d'accident du travail : moitié du salaire journalier pendant 28 jours, deux tiers ensuite, avec le plafond du salaire journalier.",
 icone="calc", calc="ijat",
 chapo="Indiquez le salaire perçu pendant les trente jours précédant l'accident et la durée de l'arrêt. Le calcul applique les articles 137 à 140 du Code.",
 champs=champ("sal30", "Salaire perçu sur les 30 jours précédant l'accident (FCFA)", aide="Salaire des trente jours précédant l'accident. Si vous travailliez depuis moins de trente jours, ou avez été absent (maladie, maternité, chômage involontaire, congé non payé), indiquez le salaire que vous auriez perçu sur trente jours (art. 140). Pour une prime couvrant une période plus longue, ne comptez que la part correspondant aux trente jours (art. 139)")
  + champ("jouvr", "Jours ouvrables dans ces 30 jours", valeur="26", aide="Nombre de jours ouvrables contenus dans ces trente jours (souvent 25 ou 26 : comptez-les sur le calendrier, art. 139)")
  + champ("duree", "Durée de l'arrêt (jours)", aide="Jours calendaires, du lendemain de l'arrêt à la guérison ou la consolidation")
  + champ("plafond", "Plafond du salaire journalier (FCFA)", valeur="7560", aide="1 % de la rémunération annuelle de l'assiette AT (art. 138). Dépend du plafond réglementaire de l'assiette, fixé par arrêté et non par le Code : 7 560 avec le plafond de 63 000 FCFA par mois au 1er janvier 2026 (CLEISS), à vérifier auprès de la CSS"),
 savoir="<p>L'indemnité est due dès le lendemain de l'arrêt, jours ouvrables et non ouvrables confondus (art. 137). Elle vaut la moitié du salaire journalier pendant les vingt-huit premiers jours, puis les deux tiers (art. 138). Le salaire journalier est la moyenne des trente jours précédant l'accident divisée par le nombre de jours ouvrables (art. 139), dans la limite de 1 % de la rémunération annuelle retenue pour l'assiette des cotisations accidents du travail.</p>",
 fiche="indemnite-journaliere-accident-du-travail",
 base="Code de la sécurité sociale 2026, art. 137 à 140. Le plafond du salaire journalier dépend du plafond réglementaire de l'assiette accidents du travail, fixé par arrêté et non par le Code : 63 000 FCFA par mois au 1er janvier 2026 selon le CLEISS (source secondaire). Vérifiez auprès de la CSS."),

dict(slug="droit-allocations-familiales", court="Droit aux allocations familiales", h1="Ai-je droit aux allocations familiales ? Le simulateur",
 title="Simulateur droit aux allocations familiales au Sénégal (Code 2026)",
 desc="Vérifiez si vous remplissez les conditions des prestations familiales (3 mois, 18 jours ou 120 heures par mois) et quels enfants ouvrent droit aux allocations familiales ou de maternité.",
 icone="famille", calc="allocfam",
 chapo="Indiquez votre activité et l'âge de vos enfants à charge. Le simulateur applique les articles 194, 195, 201 et 203 du Code. Il ne calcule pas de montant : le taux de base est fixé par décret.",
 champs=champ("moisact", "Mois consécutifs d'activité salariée")
  + champ("jours", "Jours de travail dans le mois", aide="Ou remplissez les heures")
  + champ("heures", "Heures de travail dans le mois", aide="Facultatif")
  + enfant(1) + enfant(2) + enfant(3) + enfant(4) + enfant(5)
  + '<fieldset><legend>Situation</legend>' + coche("residence", "Mes enfants résident au Sénégal") + "</fieldset>",
 savoir="<p>Le droit suppose trois mois consécutifs d'activité et au moins dix-huit jours ou cent vingt heures de travail par mois (art. 195), pour des enfants à charge résidant au Sénégal (art. 194). Les allocations familiales concernent les enfants de plus de deux ans et de moins de dix-huit ans, vingt et un ans en apprentissage, vingt-cinq ans pour les études ou en cas d'infirmité (art. 203). Avant deux ans, ce sont les allocations de maternité (art. 201).</p>",
 fiche="prestations-familiales-conditions",
 base="Code de la sécurité sociale 2026, art. 194, 195, 201 et 203. Simulation indicative : la caisse apprécie la situation sur pièces. Montants fixés par décret (art. 198)."),

dict(slug="droit-pension-retraite", court="Droit à la retraite", h1="Ai-je droit à une pension de retraite ? Âge et délai de stage",
 title="Simulateur retraite IPRES : âge, anticipation, délai de stage (Code 2026)",
 desc="Calculez à quelle date vous atteignez l'âge de la retraite, la date de départ anticipé possible et si vous remplissez le délai de stage de 120 mois ou 1 000 points.",
 icone="retraite", calc="retraite",
 chapo="Indiquez votre date de naissance et votre durée d'affiliation. Le simulateur applique les articles 213 à 215 et 220 du Code.",
 champs=champ("naissance", "Date de naissance", type_="date")
  + champ("ageouv", "Âge d'ouverture du droit (ans)", valeur="60", aide="Fixé par décret ; 60 ans appliqués aujourd'hui par l'IPRES")
  + champ("mois", "Mois d'affiliation au régime général")
  + champ("points", "Points de retraite acquis", aide="Facultatif, figure sur votre relevé IPRES")
  + select("cas", "Situation particulière", [("", "Aucune"), ("inapte", "Déclaré inapte médicalement"), ("penible", "Emploi reconnu pénible"), ("2016", "A cessé toute activité salariée avant le 1er juillet 2016")])
  + '<fieldset><legend>Fin de carrière</legend>' + coche("maison", "Je termine ma carrière comme employé de maison") + "</fieldset>",
 savoir="<p>La pension de vieillesse suppose l'âge d'ouverture, fixé par décret, et un délai de stage d'au moins cent vingt mois ou mille points, soixante mois ou cinq cents points pour un employé de maison (art. 213 et 215). Un départ anticipé est possible jusqu'à cinq ans plus tôt avec un coefficient d'anticipation, ou sans abattement dans trois cas (art. 214). Sans délai de stage suffisant, une allocation unique de vieillesse est versée (art. 220).</p>",
 fiche="retraite-ipres-age-delai-de-stage",
 base="Code de la sécurité sociale 2026, art. 213 à 215 et 220. L'âge de 60 ans résulte des textes antérieurs appliqués par l'IPRES ; il peut être modifié par décret. Le coefficient d'anticipation sera fixé par décret."),

dict(slug="pension-de-reversion", court="Pension de réversion", h1="Pension de réversion : à partir de quand, avec quel abattement ?",
 title="Simulateur pension de réversion veuve ou veuf au Sénégal (Code 2026)",
 desc="Veuve ou veuf : calculez la date à laquelle vous pouvez percevoir la pension de réversion, et l'abattement définitif de 5 % par année en cas de départ anticipé.",
 icone="famille", calc="reversion",
 chapo="Indiquez votre situation au décès. Le simulateur applique les articles 229 et 232 du Code.",
 champs=select("qui", "Vous êtes", [("veuve", "La veuve"), ("veuf", "Le veuf")])
  + champ("naissance", "Votre date de naissance", type_="date")
  + champ("deces", "Date du décès", type_="date")
  + champ("demande", "Date de la demande de pension", type_="date", aide="Facultatif ; vide = date d'effet la plus ancienne possible (voir la note du résultat)")
  + champ("ageliq", "Âge de liquidation de la retraite (veuf)", valeur="60", aide="Suit l'âge de liquidation de la retraite, fixé par décret (art. 213 et 232) ; 60 ans appliqués par l'IPRES (source secondaire)")
  + '<fieldset><legend>Enfants</legend>' + coche("enfant", "J'ai un enfant à charge issu de l'union avec le défunt") + "</fieldset>",
 savoir="<p>La veuve a droit à la pension à cinquante ans, ou à tout âge avec un enfant à charge issu de l'union ; elle peut l'anticiper dès quarante-cinq ans avec un abattement définitif de 5 % par année (art. 229). Le veuf y a droit à l'âge de liquidation de la retraite, fixé par décret, ou cinq ans plus tôt avec le même abattement (art. 213 et 232). Les âges de la veuve et du veuf peuvent être aménagés par décret (art. 229 et 232). Demandez-la dans les six mois du décès, pour un effet le mois suivant le décès si le défunt n'a pas perçu de pension sur ce mois (art. 231 et 234).</p>",
 fiche="pension-de-reversion-veuve-veuf",
 base="Code de la sécurité sociale 2026, art. 229 à 234. L'abattement est calculé entre la date d'effet de la pension et l'âge d'ouverture. Le Code ne précise pas comment se compte une annuité incomplète : le simulateur affiche les deux lectures (annuités entières, ou annuité entamée comptée) ; le décret d'application ou l'IPRES tranchera."),
]

# ---------------- Quiz ----------------
QUIZ = [
dict(slug="nouveau-code-securite-sociale-2026", court="Le nouveau Code 2026", h1="Quiz : connaissez-vous le nouveau Code de la sécurité sociale ?",
 desc="Dix questions sur la loi n° 2026-19 portant Code de la sécurité sociale : affiliation, cotisations, accidents du travail, retraite, IPM. Réponses expliquées et sourcées.",
 chapo="Dix questions sur la loi n° 2026-19. Chaque réponse est expliquée, avec l'article du Code.",
 q=[
  ("Dans quel délai l'employeur doit-il affilier un nouveau salarié ?", ["Huit jours", "Un mois", "Deux mois", "À la fin de l'essai"], 2, "Deux mois à compter du premier embauchage (art. 90).", "immatriculation-employeur-affiliation-salaries"),
  ("Une entreprise de deux salariés doit-elle les affilier à une IPM ?", ["Non, seulement à partir de 20 salariés", "Oui, quel que soit l'effectif", "Seulement les cadres", "Seulement si les salariés le demandent"], 1, "L'affiliation à l'assurance maladie est obligatoire pour tout employeur, quel que soit son effectif (art. 268).", "ipm-assurance-maladie-obligatoire-salaries"),
  ("Qui paie la cotisation de prestations familiales ?", ["Le salarié", "L'employeur seul", "Moitié-moitié", "L'État"], 1, "Prestations familiales et accidents du travail sont à la charge exclusive de l'employeur ; toute convention contraire est nulle (art. 75).", "taux-cotisations-sociales-ipres-css-ipm"),
  ("Comment se répartit la cotisation retraite ?", ["50 % employeur, 50 % salarié", "60 % employeur, 40 % salarié", "70 % employeur, 30 % salarié", "100 % employeur"], 1, "60 % pour l'employeur et 40 % pour l'assuré, au régime général comme au complémentaire (art. 212 et 245).", "taux-cotisations-sociales-ipres-css-ipm"),
  ("Combien coûte un mois de retard de paiement des cotisations ?", ["1 %", "5 %", "10 %", "25 %"], 2, "Majoration de 10 % par mois ou fraction de mois, plafonnée à 50 % par an (art. 320).", "majorations-retard-penalites-cotisations"),
  ("Un stagiaire est-il couvert contre les accidents du travail ?", ["Non, il n'a pas de contrat de travail", "Oui, le Code le couvre expressément", "Seulement s'il est rémunéré", "Seulement au-delà de trois mois"], 1, "Le Code de 2026 couvre l'apprenti, le stagiaire, les élèves de la formation professionnelle et les détenus sous contrat (art. 99).", "apprentis-stagiaires-occasionnels-securite-sociale"),
  ("La caisse ne répond pas à une déclaration d'accident du travail en 60 jours francs. Que se passe-t-il ?", ["L'accident est refusé", "La prise en charge devient obligatoire", "Il faut redéclarer", "Le délai est prolongé"], 1, "À l'expiration des soixante jours francs sans information, la prise en charge devient obligatoire (art. 112).", "reconnaissance-accident-enquete-60-jours"),
  ("Quel délai de stage pour une pension de retraite au régime général ?", ["60 mois", "120 mois ou 1 000 points", "180 mois", "240 mois"], 1, "Cent vingt mois ou mille points ; soixante mois ou cinq cents points pour un employé de maison (art. 215).", "retraite-ipres-age-delai-de-stage"),
  ("Qui est concerné par le nouveau régime obligatoire des indépendants ?", ["Personne, il est facultatif", "Seulement les commerçants", "Commerçants, artisans, professions libérales, agriculteurs, pêcheurs, artistes...", "Seulement les sociétés"], 2, "Le Code crée un régime obligatoire pour les indépendants et en donne une liste large (art. 254 et 256). Les modalités de bénéfice des prestations et d'affiliation seront fixées par décret (art. 254 et 258) ; à la date de mise à jour, aucun décret n'est paru.", "travailleurs-independants-securite-sociale"),
  ("Quel tribunal pour un litige avec la CSS ou l'IPRES ?", ["Le tribunal de grande instance", "Le tribunal administratif", "Le tribunal du travail", "La Cour suprême directement"], 2, "Sauf exception prévue par la loi, le tribunal du travail, même contre une personne morale de droit public ; la procédure est gratuite (art. 291 et 292).", "contentieux-securite-sociale-tribunal-du-travail"),
 ]),
dict(slug="accident-du-travail-vrai-ou-faux", court="Accident du travail", h1="Quiz : l'accident du travail en huit questions",
 desc="Huit questions pour vérifier ce que vous savez de l'accident du travail au Sénégal : trajet, faute, déclaration, indemnités, rente. Réponses expliquées avec les articles du Code 2026.",
 chapo="Huit situations concrètes. Saurez-vous dire ce que prévoit le Code de la sécurité sociale ?",
 q=[
  ("Un salarié se blesse en ne respectant pas une consigne. Est-ce un accident du travail ?", ["Non, c'est sa faute", "Oui, faute ou non de sa part", "Seulement si un témoin est présent", "Seulement s'il est cadre"], 1, "L'accident survenu par le fait ou à l'occasion du travail est reconnu « qu'il y ait faute ou non » de la victime (art. 100). La qualification d'accident du travail est maintenue, mais la faute intentionnelle ou inexcusable de la victime prive de l'indemnité journalière et peut réduire la rente (art. 127).", "accident-du-travail-definition-trajet"),
  ("Un accident sur le trajet habituel entre le domicile et le travail est-il couvert ?", ["Non, jamais", "Oui, sauf si le parcours a été interrompu ou détourné pour un motif personnel étranger aux nécessités essentielles de la vie courante", "Seulement en véhicule de l'entreprise", "Seulement le matin"], 1, "L'accident de trajet entre le domicile et le travail, entre le travail et le lieu habituel des repas ou de la paie, ou pendant une mission autorisée, est un accident du travail, sauf parcours interrompu ou détourné pour un motif d'intérêt personnel étranger aux nécessités essentielles de la vie courante ou indépendant du travail (art. 100).", "accident-du-travail-definition-trajet"),
  ("Dans quel délai l'employeur doit-il déclarer l'accident ?", ["24 heures", "48 heures", "8 jours", "1 mois"], 1, "Quarante-huit heures, à l'inspection du travail et à la caisse, en trois exemplaires (art. 108).", "declaration-accident-du-travail-48-heures"),
  ("L'employeur n'a pas déclaré. Jusqu'à quand la victime peut-elle le faire elle-même ?", ["48 heures", "Six mois", "Un an", "La fin de la deuxième année"], 3, "Jusqu'à l'expiration de la deuxième année suivant l'accident (art. 109).", "declaration-accident-du-travail-48-heures"),
  ("Les indemnités journalières sont-elles versées le dimanche ?", ["Non", "Oui, tous les jours", "Seulement après un mois", "Seulement en cas d'hospitalisation"], 1, "Sans distinction entre jours ouvrables et non ouvrables (art. 137).", "indemnite-journaliere-accident-du-travail"),
  ("À partir de quel jour l'indemnité passe-t-elle aux deux tiers du salaire journalier ?", ["Le 8e jour", "Le 15e jour", "Le 29e jour", "Le 61e jour"], 2, "La moitié les vingt-huit premiers jours, les deux tiers à partir du vingt-neuvième (art. 138).", "indemnite-journaliere-accident-du-travail"),
  ("Une incapacité permanente de 8 % donne droit à...", ["Une rente trimestrielle à vie", "Une allocation unique en capital", "Rien du tout", "Une pension d'invalidité"], 1, "Jusqu'à 10 %, la rente est obligatoirement rachetée sous forme d'allocation unique (art. 157).", "rente-incapacite-permanente-rachat"),
  ("Peut-on cumuler une rente d'accident du travail et un salaire ?", ["Non", "Oui, sans limitation", "Oui, jusqu'au SMIG", "Seulement la première année"], 1, "La rente et le salaire se cumulent sans aucune limitation (art. 156).", "rente-incapacite-permanente-rachat"),
 ]),
dict(slug="employeur-etes-vous-en-regle", court="Employeur : êtes-vous en règle ?", h1="Quiz employeur : êtes-vous en règle avec la sécurité sociale ?",
 desc="Huit questions pour les employeurs et les RH : immatriculation, affiliation, assiette, échéances, déclaration nominative, taxation d'office, contrainte. Réponses sourcées au Code 2026.",
 chapo="Huit questions pour vérifier vos obligations sociales. Chaque réponse renvoie à la fiche et à l'article.",
 q=[
  ("Une prime de fin d'année entre-t-elle dans l'assiette des cotisations ?", ["Non", "Oui", "Seulement au-delà de 100 000 FCFA", "Seulement pour les cadres"], 1, "Indemnités, primes et gratifications sont des rémunérations soumises (art. 73).", "assiette-cotisations-salaire-soumis"),
  ("Un remboursement de frais de mission sur justificatifs est-il cotisable ?", ["Oui", "Non", "Pour moitié", "Seulement à l'IPRES"], 1, "Frais professionnels et remboursements de frais sont exclus (art. 73).", "assiette-cotisations-salaire-soumis"),
  ("Avec 25 salariés, quand payer les cotisations ?", ["Chaque année", "Dans les quinze premiers jours de chaque trimestre", "Dans les quinze premiers jours de chaque mois", "Quand la caisse le demande"], 2, "À partir de vingt salariés, paiement mensuel dans les quinze premiers jours (art. 93).", "declaration-nominative-paiement-cotisations"),
  ("Quelle pénalité si la déclaration nominative des salaires n'est pas déposée ?", ["Aucune si on paie", "1 % des sommes non déclarées par jour de retard", "10 % par mois", "Un forfait de 50 000 FCFA"], 1, "1 % du montant des sommes non déclarées par jour de retard (art. 324).", "declaration-nominative-paiement-cotisations"),
  ("Un employeur qui a déjà déclaré cesse de déclarer. Pour la taxation d'office, la caisse retient sa déclaration antérieure majorée de...", ["10 %", "25 %", "50 %", "70 %"], 3, "70 % (art. 321). Si l'employeur n'a jamais déclaré, les rémunérations sont évaluées d'après le taux de salaire pratiqué dans la profession et au lieu considéré (art. 321).", "taxation-office-contestation"),
  ("Combien de temps pour contester une taxation d'office ?", ["48 heures", "Quinze jours francs", "Deux mois", "Un an"], 1, "Quinze jours francs ; sans réponse de la caisse en trente jours francs, la taxation est annulée (art. 323).", "taxation-office-contestation"),
  ("Pour faire opposition à une contrainte, l'employeur doit...", ["Payer toute la dette", "Fournir une caution égale à la moitié de la créance", "Obtenir l'accord de la caisse", "Rien de particulier"], 1, "Contestations sérieuses et caution égale à la moitié de la créance, dans les quinze jours francs (art. 299).", "mise-en-demeure-contrainte-opposition"),
  ("Vous rachetez un fonds de commerce. Qui paie les cotisations dues ?", ["Le vendeur seul", "Le nouvel acquéreur", "Personne, elles sont effacées", "L'État"], 1, "En cas de cession d'activité, les cotisations sont à la charge du nouvel acquéreur (art. 91). Le Code ne précise pas si le vendeur reste tenu des cotisations antérieures, qui deviennent immédiatement exigibles à la cessation de son activité (art. 91, alinéa 5). Faites vérifier les arriérés avant la reprise.", "declaration-nominative-paiement-cotisations"),
 ]),
]
