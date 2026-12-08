# -*- coding: utf-8 -*-
# Contenu des pages « Tout ce que Bivouak sait faire » et « Partage et coach ».
# Exécuté par build.py (mêmes variables : page, write, IMG, html, os).
# Pour modifier un texte : change-le ici, puis relance « python3 build.py ».
# Chaque ligne s'appuie sur le mode d'emploi (UserGuide.swift) : ne rien promettre de plus.

def _fig(name, alt, kind="phone"):
    if not os.path.exists(os.path.join(IMG, name)):
        return ""
    box = '<div class="phone real"><img src="img/%s" alt="%s" loading="lazy"></div>' if kind == "phone" else '<div class="paper"><img src="img/%s" alt="%s" loading="lazy"></div>'
    return ('<figure class="xfig %s">%s<figcaption>%s</figcaption></figure>' % (kind, box % (name, html.escape(alt)), html.escape(alt)))

def _cards(items):
    out = ""
    for t, p, f in items:
        out += '<article class="card"><h3>%s</h3><p>%s</p>%s</article>' % (t, p, ('<p class="fmt">%s</p>' % f) if f else "")
    return '<div class="xcards">%s</div>' % out

def _sec(sid, title, intro, items, figs=()):
    side = "".join(_fig(*f) for f in figs if (len(f) < 3 or f[2] == "phone"))
    wide = "".join(_fig(f[0], f[1], "paper") for f in figs if len(f) > 2 and f[2] in ("paper", "wide"))
    cls = "xrow withfig" if side else "xrow"
    side = '<div class="xfigs">%s</div>' % side if side else ""
    wide = '<div class="xwide">%s</div>' % wide if wide else ""
    return ('<section class="wrap band xsec" id="%s"><h2>%s</h2><p class="sub">%s</p><div class="%s">%s%s</div>%s</section>'
            % (sid, title, intro, cls, _cards(items), side, wide))

# ------------------------------------------------------------------ PARTAGE, EXPORTS, COACH
PARTAGE = [
 ("partager", "Partager une sortie, un souvenir",
  "Une belle sortie, un test réussi, une course terminée : Bivouak fabrique de quoi l’envoyer. Rien n’est partagé sans que tu choisisses toi-même où l’envoyer.",
  [("Image souvenir", "Une image carrée verticale : nom de la sortie, date, chiffres clés, tes photos et la carte du parcours si l’activité a une trace GPS. Ta photo et le logo de ton club s’affichent en haut à droite.", "Image"),
   ("Diplôme de course", "Sur la page résultat d’une course terminée : un diplôme en A4 paysage avec ta photo, ton nom, la course, la date, ton temps et ton classement s’ils sont renseignés. Marqué « personnel, non officiel ».", "PDF"),
   ("Résultats d’un test", "FTP, VMA, nage : le résultat lu dans les tours, ta valeur enregistrée, les tests précédents, le tableau des tours et tes notes.", "PDF"),
   ("Souvenir de stage", "Le bilan d’un stage (séances, durée, distance, dénivelé, détail par discipline) en image à partager, et son programme jour par jour avec le réalisé.", "Image · PDF")],
  [("shot-piscine.jpg", "Le bouton de partage, en haut du détail d’une activité"), ("shot-carte.jpg", "L’image souvenir obtenue, prête à envoyer", "paper")]),
 ("pdf", "Exporter en PDF",
  "Pour imprimer, afficher sur le frigo, envoyer à ton coach, ton club ou ton assureur. Chaque PDF porte ton nom et ta photo en en-tête.",
  [("Ta semaine", "Une page A4 : la semaine en un coup d’œil, le point de Bivouak et le détail de chaque séance (durée, distance, charge, consigne, case à cocher).", "PDF"),
   ("Ton mois", "Un calendrier A4 paysage pensé pour le frigo ou la porte : chaque séance est une tuile colorée, avec l’icône du sport, lisible de loin.", "PDF"),
   ("Ton plan complet", "Le plan semaine par semaine, avec phase, durée, distance et état de chaque séance : « pour mon coach ».", "PDF"),
   ("Tes seuils et zones", "FTP, FC max, FC de repos, VMA, nage de référence, VO2 max, avec leur origine (saisi, testé, estimé), leur date, et les zones de puissance.", "PDF"),
   ("La fiche et le journal de course", "Tout ce que tu as renseigné pour la course sur une page lisible, et un journal A4 à imprimer : pratique quand le téléphone est interdit sur la course.", "PDF"),
   ("Ton équipement", "Matériel en service et retiré, dates et prix d’achat, garanties, numéros de série et Bicycode : utile pour un inventaire ou ton assurance (ce n’est pas une preuve d’achat).", "PDF"),
   ("Ton budget", "Dépensé, prévu, dépensé par catégorie et détail, selon la période et les filtres choisis.", "PDF"),
   ("Le bilan d’un stage", "Programme et bilan : résumé, heures par discipline, tableau jour par jour.", "PDF")],
  [("shot-exportplan.jpg", "Le menu d’export de l’onglet Plan"), ("shot-pdfsemaine.jpg", "Le PDF de la semaine (A4), tel qu’il sort de l’app", "paper")]),
 ("tableur", "Exporter vers Excel, Numbers, Sheets",
  "Tes données ne sont pas enfermées : elles sortent dans un format que n’importe quel tableur ouvre, et certaines peuvent y être retravaillées puis réimportées.",
  [("Le plan, ligne par ligne", "Une ligne par séance : date, phase, sport, type, durée, distance, charge prévue, séance clé, état, description. Aucune donnée de santé n’est incluse.", "CSV"),
   ("Créer ton plan avec ton IA ou ton entraîneur", "ChatGPT, Claude, Gemini ou Le Chat, avec ton propre abonnement, ou ton entraîneur : Bivouak prépare un texte avec ton objectif, tes autres courses, les règles du tableau et la façon d’écrire les étapes des séances (« 15min échauffement + 8x(30s 95-100%VMA, 30s récup) »). Tu colles la réponse dans Bivouak : il contrôle chaque ligne et chaque structure, te montre ce qui change, et tes séances structurées partent sur ta montre.", "IA"),
   ("Modifier ton plan dans un tableur", "Exporte ton plan, un modèle vide ou le guide des champs, change durées, distances et notes, puis réimporte. Avant tout changement, Bivouak affiche ce qu’il a compris et les lignes refusées avec la raison.", "CSV"),
   ("Le budget, dans les deux sens", "L’export a les mêmes colonnes que l’import : tu peux le retravailler puis le réimporter. Un fichier modèle est proposé, et les lignes déjà présentes sont ignorées.", "CSV"),
   ("Le matériel", "Ton garage entier, ou un seul espace, dans un tableur à retravailler.", "CSV")],
  [("shot-exportbudget.jpg", "Le menu du budget : import et export CSV, export PDF"), ("shot-budget.jpg", "Le budget par poste")]),
 ("envoyer", "Envoyer tes séances, importer tes sorties",
  "Bivouak fonctionne seul, mais parle avec le reste de ton matériel, sans rien envoyer sans ton geste.",
  [("Vers l’Apple Watch", "Tes séances partent dans l’app Entraînement de la montre : les 14 prochains jours d’un coup, ou une séance à la fois, avec leurs étapes et la puissance cible du vélo. Aucune app à installer sur la montre.", "Direct"),
   ("Vers Garmin, Coros, Polar…", "Via Intervals.icu une fois connecté : les séances prévues arrivent sur ta montre.", "Intervals.icu"),
   ("Séances en fichier", "Exporte une séance détaillée en .zwo (Zwift et logiciels compatibles) ou en .fit (montre ou compteur Garmin), avec les cibles calculées d’après tes seuils.", ".zwo · .fit"),
   ("Importer tes sorties", "Fichiers .fit, .gpx, .tcx de toutes les marques, Garmin Connect, ou Intervals.icu qui récupère Polar, COROS, Suunto, Wahoo, Strava… Une sortie déjà présente n’est jamais comptée deux fois.", "Import"),
   ("Parcours", "Un GPX reçu par Mail, Fichiers ou Komoot se range en dossier, avec sa carte, sa distance et son dénivelé, et peut repartir vers une autre app.", "GPX")],
  [("shot-seance.jpg", "Une séance, avec « Renvoyer vers ma montre »"), ("shot-intervals.jpg", "La connexion à Intervals.icu")]),
 ("coach", "Travailler avec ton coach",
  "Bivouak ne remplace ni ton coach ni ses outils. Il s’y branche : ses séances arrivent chez toi, et tes données lui arrivent sous des formats qu’il lit déjà.",
  [("Ses séances arrivent dans ton plan", "Si ton plan vient d’un coach et qu’Intervals.icu est relié, Bivouak regarde au plus une fois par jour les séances déposées, jusqu’à 4 mois à l’avance. Tu coches, tu importes.", "Coach → toi"),
   ("Tu décides, séance par séance", "Aperçu complet avant de choisir : importer dans ton plan, garder dans tes séances créées, ou te la reproposer plus tard. Si le coach modifie une séance déjà importée, elle est reproposée avec la mention « modifiée ».", "Coach → toi"),
   ("Sa cible, comparée à ta séance", "Quand elle existe, Bivouak lit la cible des étapes de travail (allure en pourcentage de ta VMA, ou puissance) et la compare à ce que tu as fait, sans l’échauffement ni les récupérations.", "Coach → toi"),
   ("Pas de doublon avec le plan", "Séance du coach et séance de Bivouak le même jour, dans le même sport : celle de Bivouak n’est pas comptée comme ratée, elle est marquée « remplacée ».", "Coach → toi"),
   ("Ton plan, pour lui", "Le plan complet en PDF, semaine par semaine, ou en CSV pour qu’il le reprenne dans son tableur.", "Toi → coach"),
   ("Tes repères", "Le PDF des seuils et zones, avec l’origine et la date de chaque valeur. À confirmer par un test.", "Toi → coach"),
   ("Tes tests", "Le PDF des résultats d’un test (FTP, VMA, nage). Pour un test fait avec ton coach, marque l’activité « C’est un test de performance » : à lui et à toi d’en tirer la conclusion.", "Toi → coach"),
   ("Tes sorties, sans rien changer", "Si ton coach suit déjà tes sorties dans Intervals.icu ou Garmin Connect, rien ne change : Bivouak les lit, il ne te demande pas de les republier.", "Toi → coach")],
  [("shot-coachimport.jpg", "Les séances de ton coach, trouvées dans Intervals.icu"), ("shot-seuils.jpg", "Tes seuils, avec le bouton de partage en PDF")]),
]
PARTAGE_NOTE = ("<p class=\"note\"><strong>Bivouak n’est pas une plateforme de coaching en ligne.</strong> Il n’y a ni messagerie ni compte partagé avec ton coach : l’échange passe par Intervals.icu et par les documents que tu envoies toi-même, quand tu le décides.</p>")

# ------------------------------------------------------------------ CATALOGUE
CATALOGUE = [
 ("plan", "📅", "Plan d’entraînement", [
  "Volume de la frise réglable de −30 % à +30 % : toutes les séances du plan s’adaptent, la forme du plan (phases, récupération, affûtage) est conservée",
  "Démarrage rapide (environ une minute) ou « Je règle tout maintenant » : tu choisis ton rythme au premier lancement",
  "Courses connues : une liste filtrée par format, avec recherche par nom ou ville, pour préremplir ta course",
  "Préremplir avec le guide de la course : un PDF ou un lien, Bivouak en tire horaires, barrières et rappels (lecture avancée sur ton iPhone)",
  "Plan par phases pour ton objectif : 10 km, semi, marathon, trail, ultra, triathlon du S à l’Ironman, duathlon, swimrun, aquathlon",
  "Un « ? » à côté du nom de chaque phase, dans la frise de saison et au Camp de base : à quoi sert la base, le développement, le spécifique ou l’affûtage, quelles séances t’attendent et ce que tu devrais ressentir",
  "Calendrier d’abord : vues liste, grille et mois, avec ce qui est fait et ce qui reste",
  "Un plan qui s’adapte : ajuster sans repartir de zéro, recalculer à partir du lundi suivant",
  "Tes indisponibilités (vacances, déplacement, séminaire) prises en compte, pour tous tes plans",
  "Maladie, blessure ou fatigue : un seul formulaire de santé, depuis le Plan, le Camp de base ou une activité ; tu choisis de te reposer sur des dates ou seulement d’alléger",
  "Pendant une période d’indisponibilité, un bandeau en haut de l’accueil te laisse la terminer, la prolonger ou la modifier ; à la fin, l’app te demande de tes nouvelles, puis te souhaite un bon retour et compte ce que tu as quand même fait",
  "Toutes tes indisponibilités, en cours et passées, se gèrent depuis le Plan, le Camp de base ou l’accueil",
  "Avant de modifier ton plan (régénérer après une maladie, alléger, réagencer la semaine), l’app te montre ce qui va changer : séances décalées, allégées ou retirées, volume de chaque semaine. Tu appliques ou tu abandonnes, et le bilan reste dans « Modifications du plan »",
  "Courses secondaires, de préparation et stages affichés sur la frise, avec l’icône de leur sport (les trois pour un triathlon) et leur nom au doigt, dans une bande au-dessus des barres, avec un drapeau à damier sur la dernière semaine de la préparation, les indisponibilités en rouge et une légende qui explique chaque icône",
  "La frise de la saison garde l’objectif entier ; les jours perdus (maladie, blessure, vacances) apparaissent dessous avec une icône et une bande",
  "Séances « pas faites » conservées avec ton commentaire, sans te punir",
  "Douleur déclarée : Bivouak te propose quel sport ménager",
  "Échéance trop courte : le plan n’est pas comprimé, tu le rejoins à la bonne semaine",
  "Pas de seuil ni de test ? Un temps de course récent (5 km, 10 km, semi) suffit pour estimer ta VMA",
  "« Préparation déjà entamée » : ton historique comparé à ce que le plan idéal aurait demandé",
  "Plusieurs objectifs (A, B, C) et plan figé à l’approche de la course",
  "Enchaînements vélo-course (bricks) en triathlon, expliqués",
  "Trail : côtes, descentes, dénivelé de la semaine, sorties enchaînées",
  "Protections pour les débutants et règles spécifiques pour les moins de 18 ans",
  "Temps disponible, jours préférés et plafond d’heures, sport par sport",
  "Estimation de temps de course à trois repères",
  "Plan modifiable dans Excel, Numbers ou Sheets, puis réimporté avec contrôle ligne par ligne",
  "Crée ton propre plan, toi-même, avec ton entraîneur ou avec ton IA (ChatGPT, Claude, Gemini…), séances structurées comprises",
  "Tes séances créées à la main restent dans le plan",
  "Météo dans le plan et dans le Tracker",
  "Camp de base : l’avis de Bivouak sur ta semaine, un conseil et jamais une consigne"]),
 ("seances", "⏱️", "Séances et sorties", [
  "Relier ma montre en trois gestes, via Intervals.icu : Garmin, Polar, COROS, Suunto, Wahoo, Strava",
  "Séance écourtée ou annulée : tu en donnes la raison, et Bivouak s’en sert pour te proposer d’alléger",
  "Home trainer Bluetooth : mode ERG, séance par étapes, test FTP, roulage libre",
  "Parcours et cols : dix cols mythiques de France, la pente est reproduite par le trainer",
  "Écran de séance personnalisable : gros chiffre, ordre, champs masqués, verrou, mode paysage",
  "Animation rétro en mode paysage, pour le plaisir",
  "Tracker GPS sans montre : course à pied, trail, vélo, parcours chargé, annonces vocales",
  "Séance interrompue : tu peux la reprendre",
  "Séance guidée au Tracker, comme sur une montre d’entraînement : « Rép 3/6 », récup en chrono inversé, étapes au temps ou à la distance (400 m sur piste), bouton « Tour »",
  "Cible à l’allure ou au % de FC max, marge réglable (±10 s/km, ±5 bpm), jauge en direct, trois bips avant chaque changement et alerte si tu sors de la cible",
  "Bilan « Tes répétitions » : chaque répétition face à sa cible, en vert ou en orange",
  "Créer une séance ou partir d’un modèle, rangée dans ta bibliothèque",
  "Tests de niveau (FTP, VMA, nage) et PDF des résultats",
  "Import de fichiers .fit, .gpx, .tcx de toutes les marques, sans doublon",
  "Import depuis Garmin Connect et Intervals.icu, sans doublon",
  "Envoi des séances vers l’Apple Watch, ou vers Garmin, Coros, Polar via Intervals.icu",
  "Export d’une séance en .zwo ou .fit",
  "Détail d’une activité : synthèse, statistiques, graphiques, photos, vidéos, météo, favorites, corbeille"]),
 ("jourj", "🏁", "Jour J", [
  "La fiche d’un objectif : la course, ton dossier personnel, la logistique et le jour J réunis au même endroit",
  "Fiche de course : dossard et code, hébergement, trajets, rappels, suivi de l’athlète, déroulé, parcours",
  "Choisir une course connue pour préremplir ton objectif",
  "Rappels d’inscription, de la veille et du jour J sur ton téléphone",
  "Hébergement avec adresse sur la carte, guidage (Plans, Waze, Google Maps), réservation et contact",
  "Trajets : coût du déplacement (essence, péages, partage entre personnes), voyage en plusieurs étapes",
  "Empreinte carbone indicative des déplacements",
  "Barrières horaires (trail et triathlon)",
  "Checklists en dossiers, aussi en widget et en plein écran ; « Mes checklists » (dans Matos & ravito) réunit tes listes de base, avec des listes déjà prêtes par type d'épreuve (veille, jour J, sacs T1 et T2, après la course) à modifier, renommer ou dupliquer ; tu crées aussi les tiennes (sacs de course, tâches de veille, matin, après) et tu les reprends en un geste pour un autre objectif",
  "Course en relais : ta partie (distance ou sports) règle ton plan, tes temps visés et ta fiche d’allure ; équipe, nom d’équipe et objectif d’équipe",
  "Album de la course : 30 photos et 3 vidéos, et un souvenir à partager (carte image et texte, avec ton équipe en relais)",
  "Lien vers les résultats de la course, avec le nom d’équipe à chercher en relais",
  "Nutrition de course : ton apport en glucides",
  "Guide de l’athlète en PDF ou page web : l’app préremplit horaires, retrait des dossards et déroulé",
  "Journal de course imprimable et fiche de course en PDF",
  "Une course d’un autre sport dans ta préparation"]),
 ("papiers", "🗂️", "Papiers, bibliothèque et coffre", [
  "PPS, licence, certificat médical, assurance : dates d’expiration et alertes avant l’échéance",
  "PPS dans sa propre rubrique, protégée par Face ID",
  "Historique de santé protégé par Face ID ou le code de l’iPhone",
  "Documents envoyés depuis Mail, Fichiers ou WhatsApp : PDF, images, Word, Excel…",
  "Parcours GPX rangés en dossiers, avec carte, distance et dénivelé",
  "Photos de tes activités, de ton équipement et de ta nutrition, réunies et filtrables",
  "Dossards avec la course associée, véhicules pour tes trajets",
  "Adresses favorites : magasin, club, atelier",
  "Liens et favoris, ajoutés depuis Safari ou Chrome",
  "Mes séances créées et plans archivés"]),
 ("materiel", "🎒", "Matériel", [
  "Vélos, chaussures, pièces et composants rangés en arbre",
  "Usure au kilomètre, à l’heure ou au temps, avec alertes",
  "Règles d’entretien, interventions, casse et réparation, historique modifiable",
  "Piles, batteries et historique des charges",
  "Garantie, facture, numéro de série et marquage antivol Bicycode",
  "Étude posturale (bike fitting) rangée avec son PDF",
  "Espaces du garage : atelier, placard, sacs de trail ou de piscine, et les tiens",
  "Les composants suivent le vélo utilisé pour chaque sortie",
  "Entretiens à venir et documents qui expirent, en un écran",
  "Une illustration Bivouak dessinée pour chaque type d’équipement et de produit de nutrition (vélo, casque aéro, chaussures, gel…) tant que tu n’as pas mis ta photo, rangées dans la bibliothèque de photos pour les partager ou les appliquer",
  "Sur chaque fiche, la photo est grande et s’ouvre en plein écran ; le crayon la change ou la retire, partout de la même façon",
  "Ta première activité Bivouak reçoit un visuel souvenir : elle apparaît dans tes souvenirs et te donne envie d’ajouter tes propres photos",
  "Statistiques du matériel : classement, coût aux 100 km, fréquence des charges",
  "Liste au Père Noël",
  "Export PDF (inventaire) et CSV"]),
 ("budget", "💶", "Budget", [
  "Combien te coûte ta passion : déjà dépensé, encore à sortir, liste au Père Noël",
  "Par poste, discipline, objectif ou mois, sur 12 mois ou une année",
  "Dépenses prévues et dépenses partagées (seule ta part compte)",
  "Dépenses récurrentes : licence, piscine, assurance, coaching…",
  "Ce qui est compté tout seul, et ce que tu notes toi-même",
  "Import CSV avec fichier modèle, export PDF et CSV (Excel)",
  "Devise au choix : euro, franc suisse, dollar canadien ou américain, livre"]),
 ("nutrition", "🍌", "Nutrition", [
  "Mon frigo : gels, barres, pâtes de fruits, boissons, avec glucides et sodium",
  "Favoris, produits les plus utilisés, copie d’un produit",
  "Nutrition de tes sorties et de ta course",
  "Mes courses : la liste des achats",
  "Photos de tes produits"]),
 ("stats", "📊", "Statistiques et forme", [
  "Puissance au kilo (W/kg) sur tes sorties à vélo, d’après ton poids du jour",
  "Performances : VO2 max, VMA, FTP, CSS, records",
  "Activité : séances, heures, kilomètres, par semaine ou par mois",
  "Forme, fatigue et fraîcheur, charge sur 7 jours",
  "Réussite du plan et chances d’atteindre l’objectif",
  "Un « i » sur chaque indicateur : ce qu’il mesure et comment il est calculé",
  "Statistiques du matériel, du budget et de la nutrition",
  "Tuiles à ranger, à replier et à masquer",
  "Graphiques où le doigt lit la valeur, en portrait comme en paysage"]),
 ("souvenirs", "🏆", "Souvenirs et partage", [
  "Palmarès, avec filtre par période",
  "Diplôme de course personnel (PDF), non officiel",
  "Image souvenir d’une activité : nom, date, chiffres, photos et carte",
  "Stages : programme jour par jour, réalisé, bilan PDF, image souvenir",
  "Souvenirs de sortie ou de course dans le petit message du jour",
  "Photos et vidéos de tes activités",
  "Au coin du feu : le débrief du jour"]),
 ("coach", "🤝", "Coach et échanges", [
  "Séances de ton coach déposées dans Intervals.icu, reconnues et importables",
  "Aperçu avant de décider : importer, garder dans tes séances, ou reproposer plus tard",
  "Cible de ton coach comparée à ta séance",
  "Plan complet en PDF « pour mon coach »",
  "Seuils et zones en PDF, avec l’origine de chaque valeur",
  "Résultats de test en PDF",
  "Pas de messagerie : l’échange passe par Intervals.icu et par tes documents"]),
 ("quotidien", "📱", "Au quotidien", [
  "Parcours de découverte : la prochaine étape proposée sur le tableau de bord, sans rien d’obligatoire",
  "Widget Checklist : coche ta liste de course (sac T1, matériel obligatoire…) depuis l’écran d’accueil",
  "Six widgets : compte à rebours, prochaine séance, ma semaine, souvenirs, checklist et rappels",
  "Widget Checklist : choisis ta course et ta liste (sac T1, matériel…), coche directement depuis l’écran d’accueil, feuillette les pages, change de liste",
  "Widget Rappels : les rappels d’une course avec leur heure, tous ou sur la période de ton choix",
  "Liste en plein écran : grosses cases, une page par sac, écran qui reste allumé",
  "La cloche orange : seulement quand quelque chose est à faire bientôt",
  "Recherche dans toute l’app",
  "Thèmes d’affichage",
  "Raccourcis vers tes autres apps, sur le tableau de bord",
  "Bivi la mascotte, et des « Le saviez-vous ? » qui expliquent chaque écran",
  "Tableau de bord à ranger comme tu veux",
  "Mode d’emploi, glossaire et boutons « ? » dans l’app",
  "Alertes sur l’écran verrouillé"]),
 ("donnees", "🔒", "Tes données", [
  "Sans compte, sans serveur Bivouak, sans publicité, sans mesure d’audience",
  "Tout est enregistré sur ton iPhone",
  "Sauvegarde chiffrée par mot de passe, automatique ou à la demande",
  "Compteur de sauvegarde, et bilan de ce qui est retrouvé après une restauration",
  "Changement de téléphone : tu restaures ton fichier",
  "Connexions facultatives : rien ne part sans ton geste"]),
 ("profil", "⚙️", "Profil et réglages", [
  "Tes seuils (FTP, FC max, VMA, nage) saisis, testés ou estimés, avec leur origine",
  "Mes sports : l’app n’affiche que ce que tu pratiques",
  "Ton ou tes clubs, licence et certificat médical",
  "Ton nom, ta photo et ton club en en-tête de tous tes exports",
  "Devise, notifications et affichage réglables",
  "Démarrage rapide (environ une minute) ou personnalisé"]),
]

def build_pages2():
    # --- Partage et coach
    secs = "".join(_sec(*s) for s in PARTAGE)
    nav = "".join('<a href="#%s">%s</a>' % (s[0], s[1]) for s in PARTAGE)
    body = ('<section class="pagehead" style="--bg:url(img/band-dusk.jpg)"><div class="wrap"><h1>Partager, exporter, travailler avec ton coach</h1>'
            '<p class="lead">Ce que tu saisis dans Bivouak sert à d’autres que toi : ton coach, ton club, tes proches, ton assureur, ton frigo. Tout sort en image, en PDF ou en tableur, quand tu le décides.</p></div></section>'
            '<div class="wrap"><div class="cat-chips" style="padding-top:26px">%s</div></div>%s'
            '<section class="wrap band">%s<p class="center" style="margin-top:26px"><a class="ghost dark" href="tout-en-un.html">Tout ce que Bivouak sait faire</a> <a class="ghost dark" href="connexions.html">Montres et connexions</a></p></section>') % (nav, secs, PARTAGE_NOTE)
    write("partager.html", page("partager.html", "Partage, exports et coach", body,
          desc="Partager une activité en image, exporter plan, budget et matériel en PDF ou CSV, travailler avec ton coach via Intervals.icu : tout ce que Bivouak Endurance sait envoyer et recevoir."))
    # --- Catalogue
    n = sum(len(c[3]) for c in CATALOGUE)
    chips = "".join('<a href="#c-%s">%s %s</a>' % (c[0], c[1], c[2]) for c in CATALOGUE)
    blocks = "".join('<section class="cat-sec" id="c-%s"><h2>%s %s</h2><ul class="ticks">%s</ul></section>'
                     % (c[0], c[1], c[2], "".join("<li>%s</li>" % html.escape(x) for x in c[3])) for c in CATALOGUE)
    js = r"""<script>
const q=document.getElementById('q'),secs=[...document.querySelectorAll('.cat-sec')],cnt=document.getElementById('cnt');
const norm=s=>s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'');
q.addEventListener('input',()=>{const v=norm(q.value.trim());let n=0;
 secs.forEach(s=>{let any=0;s.querySelectorAll('li').forEach(li=>{const ok=!v||norm(li.textContent).includes(v);li.hidden=!ok;if(ok){any++;n++}});s.hidden=!any});
 cnt.textContent=v?(n+' résultat'+(n>1?'s':'')):'';});
</script>"""
    body = ('<section class="pagehead" style="--bg:url(img/band-night.jpg)"><div class="wrap"><h1>Tout ce que Bivouak sait faire</h1>'
            '<p class="lead">%d fonctions, en un coup d’œil. Cherche un mot (budget, CSV, coach, widget, Garmin…) ou parcours les rubriques. Chaque ligne est détaillée dans le mode d’emploi.</p>'
            '<input id="q" type="search" placeholder="Chercher une fonction…" aria-label="Chercher une fonction"> <span id="cnt" class="tiny"></span></div></section>'
            '<div class="wrap" style="padding:26px 0 60px"><div class="cat-chips" style="margin-bottom:22px">%s</div>%s'
            '<p class="center" style="margin-top:30px"><a class="ghost dark" href="fonctionnalites.html">Explorer par brique, avec captures</a> <a class="ghost dark" href="partager.html">Partage, exports et coach</a> <a class="ghost dark" href="mode-emploi.html">Mode d’emploi complet</a></p></div>%s') % (n, chips, blocks, js)
    write("tout-en-un.html", page("tout-en-un.html", "Tout ce que Bivouak sait faire", body,
          desc="Toutes les fonctions de Bivouak Endurance en un coup d’œil : plan, séances, jour J, matériel, budget, nutrition, statistiques, souvenirs, coach, sauvegarde."))

build_pages2()

# ------------------------------------------------------------------ ASTUCES (lues dans les fichiers NudgeTips*.swift de l'app)
import re as _re, glob as _glob
_CATS = [
 ("montres", "⌚", "Montres, coach et connexions", 2, r"coach|intervals|garmin|apple watch|montre|strava|zwift|coros|polar|suunto|wahoo|synchro|capteur|bluetooth"),
 ("budget", "💶", "Budget", 2, r"budget|dépense|coût|devise|récurrent|\bprix\b|empreinte"),
 ("nutrition", "🍌", "Nutrition", 2, r"frigo|nutrition|glucide|\bgels?\b|boisson|sodium|ravitaill|hydrat"),
 ("materiel", "🎒", "Matériel et entretien", 2, r"matériel|équipement|vélo|pièce|entretien|pneu|chaîne|di2|\bpiles?\b|batterie|garantie|bicycode|chaussure|garage|usure|kilométrage|composant|roue|frein|placard"),
 ("courses", "🏁", "Courses et jour J", 2, r"objectif|course|dossard|hébergement|trajet|jour j|barrière|stage|palmarès|diplôme|résultat|compte à rebours|checklist|veille"),
 ("plan", "📅", "Plan et séances", 1, r"plan|séance|semaine|phase|recalcul|brick|calendrier|entraînement|tracker|home trainer|seuil|ftp|vma|indisponib|statistique"),
 ("biblio", "🗂️", "Bibliothèque, documents et favoris", 2, r"bibliothèque|document|\blien|favori|\bpps\b|licence|certificat|club|adresse|vidéo|parcours|gpx|raccourci"),
 ("donnees", "🔒", "Sauvegarde et données", 3, r"sauvegard|restaur|confidentialit|face id|chiffr"),
 ("quotidien", "📱", "Au quotidien", 1, r"tableau de bord|widget|cloche|alerte|recherche|thème|mascotte|notification|profil|réglage|astuce|aide|glossaire"),
]
_SKIP = _re.compile(r"a quitté|n.est plus|désormais|ne s.affiche plus|n.apparaît plus|\(test\)|contrôle du moteur|contrôle de l.accueil", _re.I)
def _unesc(s):
    return s.replace('\\"', '"').replace("\\\\", "\\").replace("\\n", " ").replace("\\t", " ")
def load_tips():
    d = os.path.dirname(SRC); seen = set(); out = []
    for f in sorted(_glob.glob(os.path.join(d, "NudgeTips*.swift"))):
        s = open(f, encoding="utf-8").read()
        for m in _re.finditer(r'TipDef\(id:\s*"([^"]+)",\s*text:\s*"((?:[^"\\]|\\.)*)"', s):
            t = _unesc(m.group(2)).strip().replace("Plan de Samuel","Plan de ton prénom")
            if "\\(" in t or _SKIP.search(t) or t in seen: continue
            seen.add(t); out.append((m.group(1), t))
    return out
def classify(tid, t):
    low = t.lower(); head = low[:110]; best, bs = "quotidien", 0
    for key, ico, name, w, rx in _CATS:
        sc = w * (len(_re.findall(rx, low)) + len(_re.findall(rx, head)))
        if sc > bs: best, bs = key, sc
    return best

def build_tips_page():
    n = len(load_tips())
    ASTUCES = [
     "Pas envie de tout saisir ? « Créer mon vélo avec ses pièces et rappels » prépare chaîne, pneus, freins… avec leurs alertes d’entretien, à zéro kilomètre.",
     "Bibliothèque → Adresses favorites : ton magasin, ton club ou ton atelier avec adresse, site et catalogue PDF. Tu le retrouves ensuite dans l’achat d’un équipement.",
     "Dans ta bibliothèque, un geste suffit pour ajouter ta pièce d’identité, ton certificat médical, ta licence ou ton assurance, avec leur date de fin de validité.",
     "Renseigne le site web de ton club : il rejoint tes favoris et devient un raccourci sur ton tableau de bord.",
     "Une petite brique 🧱 sur une journée, c’est un brick : un enchaînement vélo puis course. Ouvre la séance pour les conseils de Bivouak sur la transition.",
     "Tu as un abonnement ChatGPT, Claude ou Gemini ? Onglet Plan, « Créer mon propre plan » : Bivouak lui donne ton objectif, tes autres courses et les règles, tu colles sa réponse et tu choisis d’appliquer ou non.",
     "Tu veux envoyer ton plan à ton entraîneur ou à ton club ? Le bouton d’export de l’écran Plan sort tout le plan, du début à la course, en PDF ou en CSV.",
     "Tu peux aussi bâtir ton plan dans Intervals.icu (éditeur de plans, ou « Annual Plan » pour les phases) : les séances placées dans son calendrier te sont proposées à l’import, et tu suis tout dans Bivouak, avec la nutrition et le matériel.",
     "Un équipement de ta liste au Père Noël passe dans ton garage et ton budget avec « Je l’ai acheté ! ».",
    ]
    RAPPELS = [
     "Programme un rappel d’entretien (chaîne, pneus, chaussures) sur ton matériel : Bivouak te prévient à temps.",
     "Un rappel d’entretien peut ne dépendre que du temps : liquide préventif tous les 3 mois, même si tu n’as pas roulé.",
     "Connecte ton capteur ou ton home trainer en Bluetooth : Bivouak te propose de le créer dans ton équipement, avec un rappel de pile ou de batterie.",
     "Un rappel orange ou rouge ? Touche-le : « Résoudre maintenant » t’amène directement au bon endroit pour le régler.",
     "Un rappel te dérange ? Touche-le, puis réponds « Non, ne plus me le rappeler » : il disparaît jusqu’à ce que tu le réaffiches.",
     "Pense à ta sauvegarde : elle te protège si tu changes de téléphone ou si tu perds tes données.",
    ]
    li = lambda L: "".join("<li>%s</li>" % html.escape(x) for x in L)
    figs = '<div class="xfigs" style="flex-direction:row;gap:16px">%s%s</div>' % (_fig("shot-tip.jpg", "Le « Le saviez-vous ? » apparaît quand tu ouvres un écran"), _fig("shot-objectif.jpg", "Les rappels arrivent sur le tableau de bord, avec « Résoudre maintenant »"))
    body = ('<section class="pagehead" style="--bg:url(img/band-sunrise.jpg)"><div class="wrap"><h1>Les petits plus</h1>'
            '<p class="lead">Bivouak ne se contente pas d’afficher tes données : il te souffle de petits conseils et te rappelle ce qu’on oublie toujours, au bon moment.</p></div></section>'
            '<div class="wrap" style="padding:30px 0 60px">'
            '<div class="xrow withfig tips"><div>'
            '<h2>Comment ça marche</h2>'
            '<p>Quand tu ouvres un écran pour la première fois, une petite carte « Le saviez-vous ? » t’explique à quoi il sert et te montre un geste utile. Tu peux la passer d’un tap, elle ne revient pas t’embêter.</p>'
            '<p>À côté, des <strong>rappels</strong> s’affichent sur ton tableau de bord : un entretien à prévoir, un papier qui expire, une sauvegarde à faire. Orange quand ça approche, rouge quand c’est urgent. Un tap sur « Résoudre maintenant » t’amène au bon endroit.</p>'
            '<p>Tu gardes la main : dans les réglages de Mon Bivouak, tu choisis quels messages s’affichent (rappels, conseils, souvenirs), et tu peux en faire taire un seul.</p>'
            '<p><strong>%d astuces</strong> sont cachées dans l’app. On ne les liste pas toutes ici : les découvrir au fil de l’eau, c’est la moitié du plaisir. Voici une poignée d’exemples, <em>à titre d’illustration seulement</em>.</p>'
            '</div>%s</div>'
            '<section class="cat-sec"><h2>💡 Des astuces, quelques exemples</h2><ul class="ticks">%s</ul></section>'
            '<section class="cat-sec"><h2>🔔 Des rappels, quelques exemples</h2><ul class="ticks">%s</ul></section>'
            '<p class="tiny center" style="margin-top:18px">Exemples choisis parmi %d. Les autres, tu les croiseras en utilisant l’app.</p>'
            '<p class="center" style="margin-top:30px"><a class="ghost dark" href="tout-en-un.html">Tout ce que Bivouak sait faire</a> <a class="ghost dark" href="mode-emploi.html">Mode d’emploi complet</a></p></div>') % (n, figs, li(ASTUCES), li(RAPPELS), n)
    write("astuces.html", page("astuces.html", "Les petits plus", body,
          desc="Les petits plus de Bivouak Endurance : des astuces « Le saviez-vous ? » et des rappels au bon moment, avec quelques exemples."))
    return {}

_g = build_tips_page()
print({k: len(v) for k, v in _g.items()})
