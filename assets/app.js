/* Sécurité sociale Sénégal : menu, recherche, calculateurs, quiz. Les montants saisis restent dans le navigateur. */
(function () {
  "use strict";

  /* Menu mobile */
  var btn = document.querySelector(".btn-menu");
  var nav = document.getElementById("nav");
  if (btn && nav) {
    btn.addEventListener("click", function () {
      var ouvert = nav.classList.toggle("ouvert");
      btn.setAttribute("aria-expanded", ouvert ? "true" : "false");
    });
  }

  /* Recherche */
  function norm(s) {
    return (s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9% ]+/g, " ");
  }
  var VIDES = ["le","la","les","de","des","du","un","une","et","ou","a","au","aux","en","pour","par","sur","est","que","qui","quoi","mon","ma","mes","je","il","elle","on","ce","se","sa","son","ses","d","l","peut","peux","combien","comment","quel","quelle","quels","quelles","dans","avec","sans","faut","article","art"];
  function chercher(q) {
    var idx = (window.SSN_INDEX || []).concat(window.SSN_CODE || []);
    var brut = norm(q);
    var num = brut.match(/\b(\d{1,3})\b/);
    var mots = brut.split(/\s+/).filter(function (m) { return m.length > 1 && VIDES.indexOf(m) === -1; });
    if (!mots.length && !num) return [];
    var res = [];
    idx.forEach(function (e) {
      var t = norm(e.t), k = norm(e.k), r = norm(e.r || ""), s = 0, touches = 0;
      if (num && e.n && String(e.n) === num[1] && /art|article/.test(norm(q))) { s += 40; touches++; }
      mots.forEach(function (m) {
        var racine = m.length > 5 ? m.slice(0, m.length - 1) : m;
        var hit = false;
        if (t.indexOf(racine) > -1) { s += 4; hit = true; }
        if (k.indexOf(racine) > -1) { s += 3; hit = true; }
        if (r.indexOf(racine) > -1) { s += 1; hit = true; }
        if (hit) touches++;
      });
      if (touches) {
        s += touches * touches * 2;
        if (e.y === "outil" && /calcul|combien|montant|date|delai/.test(brut)) s += 3;
        if (e.y === "article") s -= 2;
        res.push({ e: e, s: s });
      }
    });
    res.sort(function (a, b) { return b.s - a.s; });
    return res.slice(0, 10).map(function (x) { return x.e; });
  }
  function afficher(liste, cible, q) {
    cible.innerHTML = "";
    if (!q || norm(q).trim().length < 2) return;
    if (!liste.length) {
      var li = document.createElement("li");
      li.className = "vide";
      li.textContent = "Aucune fiche ne correspond encore. Reformulez, ou envoyez-nous votre question : elle nourrira une prochaine fiche.";
      cible.appendChild(li);
      return;
    }
    liste.forEach(function (e) {
      var li = document.createElement("li");
      var a = document.createElement("a");
      a.href = e.u;
      var st = document.createElement("strong");
      st.textContent = e.t;
      var sp = document.createElement("span");
      sp.textContent = e.l;
      a.appendChild(st); a.appendChild(sp); li.appendChild(a); cible.appendChild(li);
    });
  }
  document.querySelectorAll("[data-recherche]").forEach(function (form) {
    var input = form.querySelector("input");
    var cible = document.getElementById(form.getAttribute("data-recherche"));
    if (!input || !cible) return;
    var lancer = function () { afficher(chercher(input.value), cible, input.value); };
    input.addEventListener("input", lancer);
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var r = chercher(input.value);
      if (r.length) { window.location.href = r[0].u; } else { lancer(); }
    });
    var params = new URLSearchParams(window.location.search);
    if (params.get("q")) { input.value = params.get("q"); lancer(); }
  });

  /* Outils */
  var fmt = new Intl.NumberFormat("fr-FR", { maximumFractionDigits: 0 });
  function f(n) { return fmt.format(Math.round(n)).replace(/ | /g, " ") + " FCFA"; }
  function d(n) { return (Math.round(n * 100) / 100).toString().replace(".", ","); }
  function val(form, nom) { var el = form.elements[nom]; if (!el) return 0; var v = parseFloat(String(el.value).replace(",", ".")); return isNaN(v) ? 0 : v; }
  function txt(form, nom) { var el = form.elements[nom]; return el ? String(el.value || "") : ""; }
  function sortie(form, html) { form.querySelector(".resultat").innerHTML = html; }
  var MOIS = ["janvier","février","mars","avril","mai","juin","juillet","août","septembre","octobre","novembre","décembre"];
  var JOURS = ["dimanche","lundi","mardi","mercredi","jeudi","vendredi","samedi"];
  function dt(s) { if (!s) return null; var p = s.split("-"); var x = new Date(+p[0], +p[1] - 1, +(p[2] || 1), 12); return isNaN(x) ? null : x; }
  function fd(x, jour) { return (jour ? JOURS[x.getDay()] + " " : "") + (x.getDate() === 1 ? "1er" : x.getDate()) + " " + MOIS[x.getMonth()] + " " + x.getFullYear(); }
  function plusJours(x, n) { var y = new Date(x.getTime()); y.setDate(y.getDate() + n); return y; }
  function plusMois(x, n) {
    var y = new Date(x.getFullYear(), x.getMonth() + n, 1, 12);
    var der = new Date(y.getFullYear(), y.getMonth() + 1, 0).getDate();
    y.setDate(Math.min(x.getDate(), der));
    return y;
  }
  function ageA(naiss, date) { var a = date.getFullYear() - naiss.getFullYear(); var m = date.getMonth() - naiss.getMonth(); if (m < 0 || (m === 0 && date.getDate() < naiss.getDate())) a--; return a; }

  var CALCS = {
    cotisations: function (form) {
      var brut = val(form, "brut"), at = parseFloat(form.elements.at.value), methode = txt(form, "assiettec"), smig = val(form, "smig");
      var ipms = val(form, "ipms") / 100, ipme = val(form, "ipme") / 100, ipmp = val(form, "ipmp");
      if (!brut) return sortie(form, "<p class='note'>Indiquez le salaire brut soumis à cotisation.</p>");
      var PRG = 432000, PCO = 1296000;
      var bRg = Math.min(brut, PRG), bCss = Math.min(brut, 63000), bIpm = ipmp > 0 ? Math.min(brut, ipmp) : brut;
      var l = [
        ["IPRES régime général (14 %)", bRg, bRg * 0.056, bRg * 0.084],
        ["CSS prestations familiales (7 %)", bCss, 0, bCss * 0.07],
        ["CSS accidents du travail (" + d(at * 100) + " %)", bCss, 0, bCss * at],
        (ipms || ipme) ? ["IPM (" + d(ipms * 100) + " % et " + d(ipme * 100) + " %)", bIpm, bIpm * ipms, bIpm * ipme] : null
      ].filter(Boolean);
      /* Régime complémentaire : critère de l'article 243 (salaire au-dessus du plafond du régime général), quel que soit le statut. Assiette non fixée par le Code : deux méthodes. */
      var comp = brut > PRG, vars = [];
      if (comp) {
        if (methode !== "totalite") vars.push({ nom: "IPRES régime complémentaire (6 %), tranche de 432 000 à 1 296 000 FCFA", court: "tranche de 432 000 à 1 296 000 FCFA", base: Math.max(0, Math.min(brut, PCO) - PRG) });
        if (methode !== "tranche") vars.push({ nom: "IPRES régime complémentaire (6 %), salaire plafonné à 1 296 000 FCFA", court: "salaire plafonné à 1 296 000 FCFA", base: Math.min(brut, PCO) });
        vars.forEach(function (v) { v.s = v.base * 0.024; v.e = v.base * 0.036; });
      }
      var deux = vars.length > 1;
      var ts = 0, te = 0, rows = "";
      function ligne(x) { return "<tr><td>" + x[0] + "</td><td>" + f(x[1]) + "</td><td>" + f(x[2]) + "</td><td>" + f(x[3]) + "</td></tr>"; }
      l.forEach(function (x) { ts += x[2]; te += x[3]; rows += ligne(x); });
      var html = "<p class='note'>Cotisations sociales du mois</p>";
      if (!deux) {
        if (vars.length) { var v1 = vars[0]; ts += v1.s; te += v1.e; rows += ligne([v1.nom, v1.base, v1.s, v1.e]); }
        html += "<p class='montant'>" + f(ts + te) + "</p>";
        html += "<div class='table-defile'><table><thead><tr><th>Cotisation</th><th>Base</th><th>Salarié</th><th>Employeur</th></tr></thead><tbody>" + rows + "<tr><td><strong>Total</strong></td><td></td><td><strong>" + f(ts) + "</strong></td><td><strong>" + f(te) + "</strong></td></tr></tbody></table></div>";
        html += "<ul class='detail'><li>Part salariale retenue sur la paie : " + f(ts) + " (" + d(ts / brut * 100) + " % du brut)</li><li>Coût employeur : " + f(brut + te) + " (salaire + " + f(te) + " de charges sociales, hors CFCE et impôts)</li></ul>";
      } else {
        var tot0 = ts + te, totA = tot0 + vars[0].s + vars[0].e, totB = tot0 + vars[1].s + vars[1].e;
        html += "<p class='montant'>De " + f(totA) + " à " + f(totB) + "</p>";
        html += "<div class='table-defile'><table><thead><tr><th>Cotisation</th><th>Base</th><th>Salarié</th><th>Employeur</th></tr></thead><tbody>" + rows + "<tr><td><strong>Total hors régime complémentaire</strong></td><td></td><td><strong>" + f(ts) + "</strong></td><td><strong>" + f(te) + "</strong></td></tr>";
        vars.forEach(function (v) { html += ligne([v.nom, v.base, v.s, v.e]); });
        html += "</tbody></table></div><ul class='detail'>";
        vars.forEach(function (v) {
          html += "<li>Avec l'assiette « " + v.court + " » : part salariale " + f(ts + v.s) + " (" + d((ts + v.s) / brut * 100) + " % du brut), coût employeur " + f(brut + te + v.e) + "</li>";
        });
        html += "</ul>";
      }
      if (comp) {
        html += "<p class='note'>Le régime complémentaire s'applique à tout salarié dont le salaire dépasse le plafond du régime général, quel que soit son statut (art. 243), à condition d'au moins trente jours de service dans l'établissement. La loi ne retient pas la qualité de cadre ; dans la pratique, l'IPRES y affilie les cadres et assimilés : vérifiez auprès d'elle les salariés à affilier.</p>";
        html += "<p class='note'>Le Code ne fixe pas l'assiette du régime complémentaire (art. 243 et 245) : elle porte, selon les sources, sur la tranche comprise entre 432 000 et 1 296 000 FCFA ou sur la totalité du salaire plafonnée à 1 296 000 FCFA. Vérifiez auprès de l'IPRES." + (deux ? " Tant que ce point n'est pas vérifié, les deux montants sont affichés : choisissez une méthode dans le champ « Assiette du régime complémentaire » pour n'en retenir qu'une." : "") + "</p>";
      } else {
        html += "<p class='note'>Aucune cotisation au régime complémentaire : le salaire ne dépasse pas le plafond du régime général de 432 000 FCFA par mois (art. 243).</p>";
      }
      if ((ipms || ipme) && ipms > ipme) html += "<p class='refus'>La part du salarié ne peut pas dépasser la moitié de la cotisation d'assurance maladie (art. 75). Vérifiez les taux de votre IPM.</p>";
      if (smig > 0 && brut < smig) html += "<p class='refus'>Le salaire saisi est inférieur au SMIG mensuel indiqué. Pour une personne non rémunérée ou qui ne perçoit pas une rémunération normale, la cotisation est calculée sur le salaire minimum interprofessionnel garanti (SMIG) (art. 73). Vérifiez votre situation auprès de la caisse.</p>";
      else if (!smig) html += "<p class='note'>Pour une personne non rémunérée ou qui ne perçoit pas une rémunération normale, la cotisation est calculée sur le salaire minimum interprofessionnel garanti (SMIG) (art. 73) ; le Code ne fixe pas son montant. Saisissez le SMIG mensuel en vigueur pour être alerté si le salaire est en dessous.</p>";
      html += "<p class='note'>Taux et plafonds au 1er janvier 2026 (source secondaire : CLEISS, à vérifier) ; répartition des articles 75, 212 et 245 du Code. Le taux IPM dépend de votre institution.</p>";
      sortie(form, html);
    },
    majorations: function (form) {
      var du = val(form, "du"), e = dt(txt(form, "echeance")), p = dt(txt(form, "paiement")) || new Date();
      var nd = val(form, "nondeclare"), jd = val(form, "joursdecl");
      if ((!du || !e) && !(nd && jd)) return sortie(form, "<p class='note'>Indiquez le montant dû et la date limite, ou les sommes non déclarées et les jours de retard.</p>");
      var html = "", total = 0;
      if (du && e) {
        var k = 0; while (plusMois(e, k) < p && k < 600) k++;
        if (k === 0) { html += "<p class='note'>Paiement à l'échéance : aucune majoration de retard.</p>"; }
        else {
          var taux = Math.min(0.10 * k, 0.50), maj = du * taux; total += maj;
          html += "<p class='note'>Majoration de retard</p><p class='montant'>" + f(maj) + "</p><ul class='detail'>";
          html += "<li>Retard : " + k + " mois ou fraction de mois entamé" + (k > 1 ? "s" : "") + " (échéance le " + fd(e) + ", paiement le " + fd(p) + ")</li>";
          html += "<li>Taux : " + k + " × 10 % = " + d(k * 10) + " %" + (k * 0.10 > 0.50 ? ", ramené au plafond annuel de 50 %" : "") + " (art. 320)</li>";
          html += "<li>Total à régler : " + f(du + maj) + "</li></ul>";
          if (k > 12) html += "<p class='note'>Retard de plus d'un an : le texte ne précise pas comment le plafond annuel de 50 % s'applique au-delà. Le calcul s'arrête à 50 %.</p>";
        }
      }
      if (nd && jd) {
        var pen = nd * 0.01 * jd; total += pen;
        html += "<p><strong>Pénalité pour défaut de déclaration nominative : " + f(pen) + "</strong> (" + d(jd) + " jour" + (jd > 1 ? "s" : "") + " × 1 % de " + f(nd) + ", art. 324). Le Code ne prévoit pas de plafond. L'article 324 vise le montant des sommes non déclarées dans la déclaration nominative des salaires : le Code ne précise pas s'il s'agit des salaires ou des cotisations, renseignez-vous auprès de votre caisse.</p>";
      }
      if (total) html += "<p><strong>Total des majorations et pénalités : " + f(total) + "</strong></p><p class='note'>Une remise totale ou partielle des majorations peut être demandée au conseil d'administration de l'institution (art. 320). La demande ne suspend pas le paiement.</p>";
      sortie(form, html);
    },
    echeances: function (form) {
      var eff = val(form, "effectif"), per = txt(form, "periode"), emb = dt(txt(form, "embauche"));
      if (!eff && !emb) return sortie(form, "<p class='note'>Indiquez l'effectif et la période, ou une date d'embauche.</p>");
      var html = "";
      if (eff && per) {
        var p = dt(per + "-01"), lim, lib;
        if (eff >= 20) { lim = new Date(p.getFullYear(), p.getMonth() + 1, 15, 12); lib = "Paiement mensuel (vingt salariés ou plus)"; }
        else { var t = Math.floor(p.getMonth() / 3); lim = new Date(p.getFullYear(), (t + 1) * 3, 15, 12); lib = "Paiement trimestriel (moins de vingt salariés), trimestre " + MOIS[t * 3] + " à " + MOIS[t * 3 + 2] + " " + p.getFullYear(); }
        html += "<p class='note'>Date limite de paiement et de déclaration nominative</p><p class='montant'>" + fd(lim, true) + "</p><ul class='detail'><li>" + lib + " (art. 93)</li><li>Déclaration nominative des salaires à joindre au versement (art. 92)</li><li>Au-delà : majoration de 10 % par mois ou fraction de mois de retard (art. 320)</li></ul>";
      } else if (eff) {
        html += "<p class='note'>" + (eff >= 20 ? "Paiement mensuel, dans les quinze premiers jours de chaque mois" : "Paiement trimestriel, dans les quinze premiers jours de chaque trimestre") + " (art. 93). Indiquez la période pour obtenir la date.</p>";
      }
      if (emb) {
        var a = plusMois(emb, 2);
        html += "<p><strong>Affiliation du salarié embauché le " + fd(emb) + " : au plus tard le " + fd(a, true) + "</strong> (deux mois, art. 90), IPM comprise quel que soit l'effectif (art. 268).</p>";
      }
      html += "<p class='note'>Le calcul retient la pratique des caisses : cotisations d'une période versées au début du mois ou du trimestre suivant. Si l'échéance tombe un jour non ouvré, vérifiez la pratique de votre caisse.</p>";
      sortie(form, html);
    },
    delaisat: function (form) {
      var j = dt(txt(form, "dateat")), h = txt(form, "heureat") || "12:00", r = dt(txt(form, "reception"));
      if (!j) return sortie(form, "<p class='note'>Indiquez la date de l'accident.</p>");
      var hh = h.split(":"), x = new Date(j.getFullYear(), j.getMonth(), j.getDate(), +hh[0], +(hh[1] || 0));
      var l48 = new Date(x.getTime() + 48 * 3600 * 1000);
      var heure = ("0" + l48.getHours()).slice(-2) + " h " + ("0" + l48.getMinutes()).slice(-2);
      var html = "<p class='note'>Délai de 48 heures</p><p class='montant'>" + fd(l48, true) + " à " + heure + "</p><ul class='detail'>";
      html += "<li>Victime : prévenir l'employeur avant cette limite, sauf force majeure (art. 107)</li>";
      html += "<li>Employeur : aviser l'inspection du travail et établir la déclaration en trois exemplaires avant cette limite (art. 108). En cas de force majeure, ce délai court du jour où l'employeur a eu connaissance de l'accident (art. 108)</li>";
      html += "<li>L'employeur prend en charge le salaire de la victime jusqu'à la notification de la décision de l'institution (art. 108)</li>";
      html += "<li>Intérim ou sous-traitance : l'entreprise utilisatrice informe l'employeur dans les 24 heures, soit avant le " + fd(new Date(x.getTime() + 24 * 3600 * 1000), true) + " (art. 108)</li>";
      var deuxAns = new Date(x.getFullYear() + 2, x.getMonth(), x.getDate(), 12);
      html += "<li>Si l'employeur ne déclare pas, la victime ou ses ayants droit peuvent déclarer jusqu'au " + fd(deuxAns) + " (fin de la deuxième année suivant l'accident, art. 109). Pour une maladie professionnelle, les deux ans courent de la première constatation médicale (art. 109)</li></ul>";
      if (r) {
        var dec = plusJours(r, 61);
        html += "<p><strong>Décision de la caisse attendue au plus tard le " + fd(dec, true) + "</strong> (soixante jours francs après la réception du " + fd(r) + "). Sans réponse à cette date, la prise en charge devient obligatoire (art. 112).</p>";
      } else {
        html += "<p class='note'>Ajoutez la date de réception de la déclaration par la caisse pour connaître la date limite de sa décision (60 jours francs, art. 112).</p>";
      }
      sortie(form, html);
    },
    ijat: function (form) {
      var s = val(form, "sal30"), jo = val(form, "jouvr") || 26, n = Math.round(val(form, "duree")), pl = val(form, "plafond");
      if (!s || !n) return sortie(form, "<p class='note'>Indiquez le salaire des trente derniers jours et la durée de l'arrêt.</p>");
      var sj = s / jo, sjr = pl > 0 ? Math.min(sj, pl) : sj;
      var j1 = Math.min(n, 28), j2 = Math.max(0, n - 28);
      var m1 = j1 * sjr / 2, m2 = j2 * sjr * 2 / 3;
      var html = "<p class='note'>Indemnités journalières pour " + n + " jour" + (n > 1 ? "s" : "") + " d'arrêt</p><p class='montant'>" + f(m1 + m2) + "</p><ul class='detail'>";
      html += "<li>Salaire journalier : " + f(s) + " ÷ " + d(jo) + " jours ouvrables = " + f(sj) + (sjr < sj ? ", ramené au plafond de " + f(pl) : "") + " (art. 138 et 139)</li>";
      if (!(pl > 0)) html += "<li>Aucun plafond n'est appliqué : le salaire journalier ne peut pourtant pas dépasser 1 % de la rémunération annuelle retenue pour l'assiette des cotisations accidents du travail (art. 138)</li>";
      html += "<li>Jours 1 à " + j1 + " : " + j1 + " × " + f(sjr / 2) + " (moitié) = " + f(m1) + "</li>";
      if (j2) html += "<li>Jours 29 à " + n + " : " + j2 + " × " + f(sjr * 2 / 3) + " (deux tiers) = " + f(m2) + "</li>";
      html += "</ul><p class='note'>Versée tous les jours, ouvrables ou non, à compter du lendemain de l'arrêt (art. 137). Si l'employeur maintient tout le salaire et est en règle, il perçoit ces indemnités à votre place (art. 145).</p>";
      html += "<p class='note'>Jusqu'à la notification de la décision de l'institution, l'employeur prend en charge votre salaire (art. 108). Aucune indemnité journalière n'est due si l'accident résulte d'une faute intentionnelle ou inexcusable de la victime (art. 127) : le calculateur ne traite pas ce cas.</p>";
      html += "<p class='note'>Si la victime travaillait depuis moins de trente jours, ou n'a pas travaillé pendant toute la période (maladie, accident, maternité, chômage indépendant de sa volonté, congé non payé), le salaire retenu est celui qu'elle aurait perçu en travaillant dans les mêmes conditions pendant les trente jours (art. 140). Pour une prime couvrant une période plus longue, seule la quote-part des trente jours est comptée (art. 139).</p>";
      html += "<p class='note'>Le plafond du salaire journalier (1 % de la rémunération annuelle retenue pour l'assiette des cotisations accidents du travail, art. 138) dépend du plafond réglementaire de cette assiette, fixé par voie réglementaire (arrêté) et non par le Code : vérifiez sa valeur en vigueur auprès de la CSS.</p>";
      sortie(form, html);
    },
    allocfam: function (form) {
      var mois = val(form, "moisact"), jours = val(form, "jours"), heures = val(form, "heures"), res = form.elements.residence.checked;
      var okAct = mois >= 3 && (jours >= 18 || heures >= 120);
      var enf = [], i;
      for (i = 1; i <= 5; i++) { var a = form.elements["age" + i].value; if (a !== "") enf.push({ n: i, a: parseFloat(String(a).replace(",", ".")), s: form.elements["sit" + i].value }); }
      if (!mois && !enf.length) return sortie(form, "<p class='note'>Indiquez votre activité et l'âge de vos enfants.</p>");
      var html = okAct ? "<p class='note'>Conditions d'activité</p><p class='montant'>Remplies</p>" : "<p class='refus'>Conditions d'activité non remplies : il faut trois mois consécutifs d'activité et au moins dix-huit jours ou cent vingt heures de travail dans le mois (art. 195).</p>";
      if (!res) html += "<p class='refus'>Les enfants doivent résider au Sénégal, sauf convention de sécurité sociale (art. 194).</p>";
      var af = 0, mat = 0, rows = "";
      enf.forEach(function (e) {
        var lim = e.s === "app" ? 21 : (e.s === "etu" || e.s === "inf") ? 25 : 18, r;
        if (e.a < 2) { r = "Allocations de maternité jusqu'à ses deux ans (art. 201)"; mat++; }
        else if (e.a < lim) { r = "Allocations familiales (limite " + lim + " ans, art. 203)"; af++; }
        else { r = "Plus de droit : limite de " + lim + " ans atteinte (art. 203)"; }
        rows += "<li>Enfant " + e.n + " (" + d(e.a) + (e.a >= 2 ? " ans" : " an") + ") : " + r + "</li>";
      });
      var ouvert = okAct && res;
      if (enf.length) {
        html += "<ul class='detail'>" + rows + "</ul>";
        if (ouvert) html += "<p><strong>" + af + " enfant" + (af > 1 ? "s" : "") + " ouvrant droit aux allocations familiales" + (mat ? ", " + mat + " aux allocations de maternité" : "") + ".</strong></p>";
        else html += "<p><strong>Aucun droit ouvert tant que les conditions d'activité (art. 195) et de résidence des enfants (art. 194) ne sont pas remplies.</strong> Les âges ci-dessus indiquent seulement les limites applicables.</p>";
      }
      if (!ouvert) html += "<p class='note'>Le droit est maintenu dans certains cas : congé payé, accident du travail ou maladie professionnelle, maladie constatée (douze mois au plus), congé de maternité, perte d'emploi sous conditions (art. 196). Pour un horaire intermittent ou irrégulier, le temps de travail peut être reporté sur deux mois dans le trimestre (art. 195, alinéa 2).</p>";
      html += "<p class='note'>Simulation indicative. Montants fixés par décret (art. 198) : renseignez-vous auprès de la CSS. Le droit rétroagit à la date d'engagement, dans la limite d'un an (art. 195).</p>";
      sortie(form, html);
    },
    retraite: function (form) {
      var n = dt(txt(form, "naissance")), age = val(form, "ageouv") || 60, mois = val(form, "mois"), pts = val(form, "points"), cas = txt(form, "cas"), maison = form.elements.maison.checked;
      if (!n) return sortie(form, "<p class='note'>Indiquez votre date de naissance.</p>");
      var ouv = new Date(n.getFullYear() + age, n.getMonth(), n.getDate(), 12), ant = new Date(n.getFullYear() + age - 5, n.getMonth(), n.getDate(), 12);
      var seuilM = maison ? 60 : 120, seuilP = maison ? 500 : 1000, seuilPt = maison ? "500" : "1 000";
      var stage = (mois || pts) ? (mois >= seuilM || pts >= seuilP) : null;
      var html = "<p class='note'>Âge d'ouverture du droit (" + d(age) + " ans)</p><p class='montant'>" + fd(ouv) + "</p><ul class='detail'>";
      if (cas) html += "<li><strong>Départ anticipé sans abattement possible " + (ant < new Date() ? "depuis le " : "dès le ") + fd(ant) + "</strong> (" + (cas === "inapte" ? "inaptitude médicale" : cas === "penible" ? "emploi reconnu pénible" : "cessation d'activité avant le 1er juillet 2016") + ", art. 214)</li>";
      else if (stage === false) html += "<li>Aucun départ anticipé n'est possible : il suppose d'avoir rempli la condition d'assurance ouvrant droit à pension (art. 213), soit " + seuilM + " mois ou " + seuilPt + " points (art. 215).</li>";
      else html += "<li>Départ anticipé possible " + (ant < new Date() ? "depuis le " : "dès le ") + fd(ant) + ", avec un coefficient d'anticipation définitif fixé par décret (art. 213)" + (stage === null ? ", à condition d'avoir rempli la condition d'assurance ouvrant droit à pension (art. 213 et 215) : renseignez votre durée d'affiliation" : "") + "</li>";
      html += "</ul>";
      if (mois || pts) {
        if (mois >= seuilM || pts >= seuilP) html += "<p><strong>Délai de stage rempli</strong> : " + (mois ? d(mois) + " mois" : "") + (mois && pts ? " et " : "") + (pts ? d(pts) + " points" : "") + " pour " + seuilM + " mois ou " + seuilPt + " points exigés (art. 215). Vous pouvez prétendre à une pension viagère.</p>";
        else html += "<p class='refus'>Délai de stage non rempli : " + (mois ? d(mois) + " mois" : d(pts) + " points") + " pour " + seuilM + " mois ou " + seuilPt + " points exigés (art. 215). À l'âge légal, après cessation d'activité, vous recevriez une allocation unique de vieillesse (art. 220). Il manque " + (mois ? d(Math.max(0, seuilM - mois)) + " mois" : d(Math.max(0, seuilP - pts)) + " points") + ".</p>";
      }
      html += "<p class='note'>Déposez une demande complète dans les douze mois du départ pour que la pension prenne effet le premier jour du mois suivant (art. 218). L'âge de " + d(age) + " ans est un paramètre : il est fixé par décret.</p>";
      sortie(form, html);
    },
    reversion: function (form) {
      var qui = txt(form, "qui"), n = dt(txt(form, "naissance")), dc = dt(txt(form, "deces")), al = val(form, "ageliq") || 60, enf = form.elements.enfant.checked, dem = dt(txt(form, "demande"));
      if (!n || !dc) return sortie(form, "<p class='note'>Indiquez votre date de naissance et la date du décès.</p>");
      var veuve = qui === "veuve", artD = veuve ? "231" : "234", artA = veuve ? "229" : "232";
      var plein, mini, html;
      if (veuve) { plein = enf ? null : 50; mini = 45; } else { plein = al; mini = al - 5; }
      var ageDc = ageA(n, dc), limite6 = plusMois(dc, 6);
      var apres = new Date(dc.getFullYear(), dc.getMonth() + 1, 1, 12);
      var t0 = new Date(), auj = new Date(t0.getFullYear(), t0.getMonth(), t0.getDate(), 12);
      function debutMois(x) { return new Date(x.getFullYear(), x.getMonth(), 1, 12); }
      function plusAns(x, k) { return new Date(x.getFullYear() + k, x.getMonth(), x.getDate(), 12); }
      /* Date d'effet de la pension (art. 231 et 234) : au plus tôt le premier jour du mois suivant le décès si la demande est faite dans les six mois, sinon le premier jour du mois de la demande. */
      var ref = dem || auj, eff, hyp = false;
      if (ref <= limite6) eff = apres;
      else if (dem || !veuve) eff = debutMois(ref);
      else { var unAn = new Date(auj.getFullYear() - 1, auj.getMonth(), 1, 12); eff = unAn > apres ? unAn : apres; hyp = true; }
      var ageEff = ageA(n, eff);
      var dPlein = plein === null ? null : plusAns(n, plein), dMini = plusAns(n, mini);
      var ouvertDc = plein === null || ageDc >= mini;
      if (plein === null || ageDc >= plein) {
        html = "<p class='note'>Droit à la pension de réversion</p><p class='montant'>Dès le décès</p><p>" + (plein === null ? "Avec un enfant à charge issu de l'union, la veuve y a droit à tout âge (art. 229)." : "Vous aviez " + ageDc + " ans au décès, l'âge d'ouverture retenu de " + plein + " ans est atteint (art. " + artA + ").") + "</p>";
      } else if (ageEff >= plein) {
        html = "<p class='note'>Droit à la pension de réversion</p><p class='montant'>Pension sans abattement</p><p>À la date d'effet retenue (" + fd(eff) + "), vous avez " + ageEff + " ans : l'âge d'ouverture de " + plein + " ans est atteint depuis le " + fd(dPlein) + ". La pension n'est pas réduite (art. " + artA + ").</p>";
      } else {
        html = "<p class='note'>Pension sans abattement à partir du</p><p class='montant'>" + fd(dPlein) + "</p><ul class='detail'>";
        if (ageEff >= mini) {
          var k = 0; while (plusAns(eff, k + 1) <= dPlein) k++;
          var exact = plusAns(eff, k).getTime() === dPlein.getTime();
          html += "<li>Ou dès le " + fd(eff) + ", avec un abattement définitif de 5 % par annuité d'anticipation : <strong>" + k + " × 5 % = " + (k * 5) + " %</strong> (" + k + " annuité" + (k > 1 ? "s" : "") + " entière" + (k > 1 ? "s" : "") + ")" + (exact ? "" : " ou <strong>" + (k + 1) + " × 5 % = " + ((k + 1) * 5) + " %</strong> si l'annuité entamée compte pour une annuité entière") + "</li>";
          if (!exact) html += "<li>Le Code ne précise pas comment se compte une annuité incomplète (art. " + artA + ") : le décret d'application ou l'IPRES tranchera.</li>";
          html += "<li>L'anticipation suppose d'être éligible à une pension viagère (art. " + artA + ").</li>";
        } else {
          html += "<li>Anticipation possible au plus tôt le " + fd(dMini) + ", avec un abattement définitif de 5 % par annuité d'anticipation (art. " + artA + ")</li>";
        }
        html += "</ul><p class='note'>" + (veuve ? "Article 229" : "Article 232") + ". L'abattement est définitif : comparez avant de choisir.</p>";
      }
      if (ouvertDc) {
        if (ref <= limite6) html += "<p><strong>Demande à déposer avant le " + fd(limite6) + "</strong> (six mois après le décès) pour un effet au premier jour du mois suivant le décès (art. " + artD + "), à condition que " + (veuve ? "le défunt" : "la défunte") + " n'ait pas perçu de pension pour ce mois.</p>";
        else html += "<p><strong>Le délai de six mois suivant le décès est dépassé (" + fd(limite6) + ").</strong> La pension prend effet le premier jour du mois civil de réception de la demande (art. " + artD + ")" + (veuve ? ", avec un rappel plafonné à une année d'arrérages si le dépôt tardif n'est pas imputable à l'allocataire (art. 231)" : "") + ". Déposez la demande sans attendre.</p>";
      } else if (ageEff >= mini) {
        html += "<p>Votre droit est ouvert à la date d'effet retenue. La pension prend effet le premier jour du mois civil de réception de la demande, ou le premier jour du mois suivant le décès si la demande a été faite dans les six mois (art. " + artD + ").</p>";
      } else {
        html += "<p>Votre droit s'ouvrira le " + fd(dMini) + " (anticipation) ou le " + fd(dPlein) + " (sans abattement) (art. " + artA + ") ; déposez la demande à ce moment (art. " + artD + ").</p>";
      }
      if (hyp) html += "<p class='note'>Aucune date de demande n'est saisie : le simulateur retient la date d'effet la plus ancienne que permet l'article 231 (le premier jour du mois suivant le décès, ou, si le décès remonte à plus d'un an, un an avant aujourd'hui, rappel plafonné à une année d'arrérages si le retard ne vous est pas imputable). Si le retard vous est imputable, la pension prend effet le premier jour du mois de la demande et l'abattement se calcule à cette date. Indiquez la date de la demande pour un calcul précis.</p>";
      if (veuve) html += "<p class='note'>Les âges de la veuve peuvent être aménagés par décret (art. 229).</p>";
      else html += "<p class='note'>L'âge d'ouverture du veuf suit l'âge de liquidation de la retraite, fixé par décret (art. 213 et 232). Le simulateur retient " + al + " ans, âge appliqué par l'IPRES en vertu des textes antérieurs (source secondaire, à vérifier auprès de l'IPRES). Les âges de la veuve et du veuf peuvent être aménagés par décret (art. 229 et 232).</p>";
      sortie(form, html);
    }
  };
  document.querySelectorAll("form[data-calc]").forEach(function (form) {
    var fn = CALCS[form.getAttribute("data-calc")];
    if (!fn) return;
    form.addEventListener("submit", function (ev) { ev.preventDefault(); fn(form); });
    form.addEventListener("input", function () { if (form.dataset.lance) fn(form); });
    form.addEventListener("change", function () { if (form.dataset.lance) fn(form); });
    form.addEventListener("submit", function () { form.dataset.lance = "1"; });
  });

  /* Quiz */
  document.querySelectorAll("[data-quiz]").forEach(function (quiz) {
    var blocs = quiz.querySelectorAll(".quiz-q"), score = 0, faits = 0, total = blocs.length;
    var aff = quiz.querySelector(".score"), rail = quiz.querySelector(".rail i");
    function maj() {
      if (rail) rail.style.width = (faits / total * 100) + "%";
      aff.textContent = faits < total ? "Score : " + score + " / " + faits + " (" + (total - faits) + " question(s) restante(s))" : "Résultat final : " + score + " / " + total + (score === total ? ". Sans faute." : score >= total * 0.7 ? ". Solide." : ". Les fiches liées vous aideront à combler les écarts.");
    }
    blocs.forEach(function (b) {
      var bonne = parseInt(b.getAttribute("data-bonne"), 10);
      var boutons = b.querySelectorAll("button");
      boutons.forEach(function (bt, i) {
        bt.addEventListener("click", function () {
          boutons.forEach(function (x, k) { x.disabled = true; if (k === bonne) x.classList.add("juste"); });
          if (i === bonne) { score++; } else { bt.classList.add("faux"); }
          faits++;
          var ex = b.querySelector(".explication"); ex.hidden = false;
          maj();
        });
      });
    });
    maj();
  });
})();
