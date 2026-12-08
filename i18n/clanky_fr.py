"""Articles – français. Textes et slugs ; le modèle est dans i18n/clanky.py."""
HUB = "/fr/articles/"
LOCALE = "fr_FR"
UI = dict(
    articles="Articles", all_articles="Tous les articles", hyrox_programs="Programmes HYROX", programs="Programmes",
    store="Boutique", buy="Acheter", details="Détails", kind="12 semaines · {d} {dw} par semaine · env. {m} min",
    days=lambda d: "jours", one_time="paiement unique",
    note="12 semaines dans l'app Strong Coach. Paiement unique par carte sur str2g.com, sans abonnement. Le paiement se fait en CZK, les montants en € sont approximatifs.",
    all_programs="Tous les programmes", read_more=("À lire aussi", "Plus d'articles"), crumbs="Fil d'Ariane", nav="Principal",
    hx_eyebrow="Notre discipline principale", hx_h=("Avant tout, on fait du", "HYROX."),
    hx_lead="On le court nous-mêmes et la plupart de nos athlètes s'entraînent pour ça. Si tu hésites sur le format par lequel commencer, HYROX est l'entrée la plus simple : règles claires, courses partout en Europe et un entraînement compatible avec un boulot à plein temps.",
    plan="Programme HYROX", coach="Coach HYROX en ligne",
    disc="STR2G n'est pas partenaire officiel d'ATHX, XENOM ou CrossFit. Nous utilisons les noms des compétitions uniquement pour décrire ce à quoi les programmes préparent.",
    privacy=("/privacy/", "Confidentialité"),
    hub_title="Articles : entraînement HYROX, ATHX, XENOM et CrossFit | STR2G",
    hub_desc="Articles sur les compétitions de fitness hybride par les coachs STR2G : HYROX, ATHX, XENOM et CrossFit. Formats, comparatifs et préparation.",
    hub_h=("L'entraînement pour la course.", "Sans blabla."),
    hub_lead="Surtout HYROX, mais aussi ATHX, XENOM et CrossFit. À quoi ressemblent les compétitions, où se perdent le temps et les points, et comment s'y préparer.",
    hub_start="Commence par HYROX", hub_more="Autres formats", hub_progs=("Programmes de 12 semaines", "ATHX, XENOM et CrossFit"),
    hub_pay="Paiement unique par carte sur str2g.com.",
    sg="Guide des stations HYROX", sg_d="Les huit stations HYROX : technique, erreurs, gestion de l'effort et séances.",
    plan_d="Comment construire l'entraînement HYROX : course, force, stations et travail sous fatigue.",
    coach_d="Coaching 1:1 : un plan rien que pour toi et un contact direct avec ton coach.",
    sf_h="Articles",
)
SHORT = {
    "athx-basic": "Ton premier ATHX ou le passage depuis une salle classique. Force, cardio et MetCon à côté du boulot.",
    "athx-advanced": "Tu as la base. Charges plus lourdes, endurance plus longue, MetCons plus rapides sous fatigue.",
    "athx-competitor": "Pour les athlètes qui visent le podium. Cycle de force, allure de course, simulations.",
    "xenom-basic": "Technique de l'arraché et de l'épaulé, progressions de gym et moteur. La base pour les dix épreuves.",
    "xenom-advanced": "Tu as une base CrossFit. Barre plus lourde, plus de gym, un moteur pour les deux jours.",
    "xenom-competitor": "Les dix épreuves, simulations des jours de compétition et récupération entre les deux.",
    "cf-basic": "Tu débutes ou tu reprends. Force, technique et cardio. Pas de WODs au hasard.",
    "cf-advanced": "Tu t'entraînes régulièrement et tu veux faire les WODs en RX. Skills, charges, moteur.",
    "cf-competitor": "Volume et intensité de compétition. Haltéro sous fatigue et journées multi-workouts.",
}
HY = [("STR2G HYROX Basic", "Commencer proprement, pas au hasard. Programme mensuel."),
      ("HYROX Advanced 12 semaines", "Préparation complète pour ta première course."),
      ("STR2G HYROX Competitor", "Tu cours déjà. Maintenant, plus vite.")]

A = {}

A["athx"] = dict(
    draft=False, slug="/fr/articles/athx-explique/", date="2026-12-09",
    title="ATHX expliqué : format, catégories et comment s'y préparer | STR2G",
    desc="ATHX expliqué simplement : trois tests (force, endurance, MetCon X), catégories, notation et comment préparer un ATHX en 12 semaines. Par des coachs qui courent.",
    eyebrow="ATHX", h1=("ATHX", "Force, moteur et MetCon en une journée."),
    nav="C'est quoi ATHX",
    lead="ATHX, c'est la nouvelle compétition hybride dont tout le monde parle en box. Contrairement à HYROX, ce n'est pas une longue course du départ à l'arrivée. Ce sont trois tests séparés dans la même journée, et chacun mesure autre chose.",
    sections=[
        ("À quoi ressemble la compétition", """<p class="lp-p">La journée est découpée en zones. Entre les tests, tu as le temps de t'échauffer, de manger et de récupérer, pour donner tout sur chaque partie. Trois choses sont notées :</p>
<table class="lp-table"><thead><tr><th>Test</th><th>Ce qu'il mesure</th><th>À quoi ça ressemble</th></tr></thead><tbody>
<tr><td>Strength</td><td>La force max</td><td>Gros mouvements de base au max (développé, squat, soulevé de terre) dans une fenêtre de temps</td></tr>
<tr><td>Endurance</td><td>Le moteur et l'allure</td><td>Course et rameur en alternance, le plus de distance possible dans le temps limite</td></tr>
<tr><td>MetCon X</td><td>Le travail sous fatigue</td><td>SkiErg, portés, box jump overs, fentes et burpee broad jumps au chrono</td></tr>
</tbody></table>
<p class="lp-p">On court en solo ou en duo, dans plusieurs catégories (Lite, ATHX, Pro) qui diffèrent par les charges et les distances. Les mouvements et les charges changent d'une saison à l'autre. Vérifie toujours les règles actuelles sur RULES:athx.</p>"""),
        ("Ce que ça change pour l'entraînement", """<p class="lp-p">ATHX punit ton point faible. Tu peux avoir un gros moteur, mais sans force tu perds des points dès la première zone. Et inversement : un costaud qui ne sait pas courir va souffrir pendant 20 minutes en Endurance.</p>
<ul class="lp-list">
<li><b>La force n'est pas un bonus.</b> Squat, soulevé de terre et développé se travaillent en cycles, en montant la charge jusqu'au test de max.</li>
<li><b>Un moteur au seuil.</b> Course et rameur à une allure tenable vingt minutes. Ni sprint, ni footing tranquille.</li>
<li><b>MetCon sous fatigue.</b> Portés, fentes et sauts après du lourd. C'est là que tu apprends à garder ta technique quand ça brûle.</li>
<li><b>Récupérer entre les zones.</b> Le jour J, tu enchaînes trois tests. Il faut savoir redescendre, manger et repartir vite.</li>
</ul>"""),
        ("Les erreurs les plus fréquentes", """<ul class="lp-list">
<li><b>Ne travailler que le cardio.</b> Les athlètes HYROX arrivent avec un bon moteur et laissent la plupart des points dans la zone force.</li>
<li><b>Tester son max pour la première fois le jour J.</b> Le test de max se répète à l'entraînement, échauffement et paliers compris.</li>
<li><b>Partir trop vite en Endurance.</b> L'adrénaline porte les cinq premières minutes, les cinq dernières font la différence.</li>
<li><b>Des WODs au hasard au lieu d'un plan.</b> S'entraîner dur tous les jours ne veut pas dire progresser.</li>
</ul>"""),
        ("À quoi ressemblent 12 semaines de prépa", """<ol class="lp-steps">
<li><b>Semaines 1–4 : base.</b> Technique des mouvements principaux, volume aérobie, MetCons à allure contrôlée.</li>
<li><b>Semaines 5–8 : charge.</b> Bloc de force plus lourd, intervalles au seuil, MetCons plus longs sous fatigue.</li>
<li><b>Semaines 9–11 : spécifique.</b> Simulations de chaque zone, puis de la journée complète. Tu cales l'allure et l'alimentation entre les zones.</li>
<li><b>Semaine 12 : affûtage.</b> Moins de volume, test de max et jambes fraîches au départ.</li>
</ol>
<p class="lp-p">Combien de jours par semaine ? Pour une première compétition, quatre suffisent. Pour jouer le classement, compte cinq à six.</p>"""),
    ],
    picks=["athx-basic", "athx-advanced", "athx-competitor"],
    picks_h="Programmes ATHX",
    faq=[
        ("C'est quoi ATHX ?", "Une compétition de fitness hybride qui teste en une journée la force max, l'endurance (course et rameur) et le MetCon X, c'est-à-dire le travail sous fatigue. On court en solo ou en duo."),
        ("Un débutant peut-il faire ATHX ?", "Oui. La catégorie Lite a des charges plus légères et des variantes plus simples. Il te faut une base en squat, soulevé de terre et développé, et de quoi tenir environ vingt minutes d'effort."),
        ("Combien de temps se préparer pour ATHX ?", "Pour une première compétition, compte environ 12 semaines d'entraînement structuré, quatre fois par semaine. Si tu fais déjà du HYROX ou du CrossFit, tu pars de ce que tu as."),
        ("Peut-on préparer ATHX dans une salle classique ?", "En général oui. Il te faut une barre, un tapis ou un endroit pour courir, un rameur et idéalement un SkiErg. S'il manque quelque chose, on te propose une alternative."),
    ],
    related=["athx-vs-hyrox", "prehled", "xenom"],
)

A["athx-vs-hyrox"] = dict(
    draft=False, slug="/fr/articles/athx-vs-hyrox/", date="2026-12-09",
    title="ATHX vs HYROX : différences en course et à l'entraînement, et par quoi commencer | STR2G",
    desc="ATHX ou HYROX ? Comparatif du format, de la force, de la course et de l'entraînement par des coachs HYROX. Quand ATHX a du sens et comment préparer les deux.",
    eyebrow="Comparatif", h1=("ATHX vs HYROX", "Proches en apparence. Différents dans le détail."),
    nav="ATHX vs HYROX",
    lead="Vous nous demandez souvent s'il faut tenter ATHX quand on fait déjà du HYROX. Réponse courte : vas-y, mais attends-toi à un autre type de douleur. HYROX, c'est une longue course d'un seul bloc. ATHX, ce sont trois tests plus courts, dont un de force pure.",
    sections=[
        ("Les principales différences", """<table class="lp-table"><thead><tr><th></th><th>HYROX</th><th>ATHX</th></tr></thead><tbody>
<tr><td>Format</td><td>8 × 1 km de course + 8 stations d'un seul bloc</td><td>3 tests séparés dans la journée</td></tr>
<tr><td>Durée</td><td>Environ 60–120 min sans pause</td><td>Tests plus courts, avec des pauses</td></tr>
<tr><td>Force</td><td>Force-endurance (traîneaux, fentes, wall balls)</td><td>Force max à la barre + MetCon</td></tr>
<tr><td>Course</td><td>8 km, c'est décisif</td><td>Partie de la zone endurance, avec le rameur</td></tr>
<tr><td>Résultat</td><td>Temps total</td><td>Points pour chaque test</td></tr>
<tr><td>Accès</td><td>Courses partout en Europe, en France aussi</td><td>Moins d'événements pour l'instant, surtout UK et USA</td></tr>
</tbody></table>"""),
        ("Ce que tu apportes du HYROX", """<ul class="lp-list">
<li><b>Le moteur.</b> Courir et ramer en allure, tu sais faire. Tu auras de l'avance dans la zone endurance.</li>
<li><b>Le travail sous fatigue.</b> SkiErg, portés, fentes, burpee broad jumps. Tu connais les mouvements du MetCon X.</li>
<li><b>Le mental.</b> Tu sais gérer ton effort et ne pas paniquer quand ça commence à faire mal.</li>
</ul>"""),
        ("Ce qu'il faudra rattraper", """<ul class="lp-list">
<li><b>La force max.</b> HYROX ne t'apprendra pas à soulever un squat ou un soulevé de terre lourd au max. Il faut un bloc de force dédié.</li>
<li><b>La technique à la barre.</b> À charge max, c'est la technique qui décide. Sans elle, tu risques l'essai non valide ou la blessure.</li>
<li><b>Repartir après une pause.</b> En HYROX, tu enchaînes. En ATHX, il faut relancer la machine après chaque pause.</li>
</ul>"""),
        ("Je peux préparer les deux ?", """<p class="lp-p">Oui, et c'est logique. Une base de force t'aidera aussi sur les traîneaux du HYROX. Décide juste quelle compétition est la principale et construis les 8–12 dernières semaines autour. Deux objectifs principaux dans le même bloc, c'est aucun des deux à fond.</p>
<p class="lp-p">Notre conseil : si tu découvres les compétitions hybrides, commence par HYROX. C'est plus accessible, il y a plus de courses et les règles sont claires. Ajoute ATHX quand tu as la base.</p>"""),
    ],
    picks=["athx-basic", "athx-advanced", "athx-competitor"],
    picks_h="Programmes ATHX",
    faq=[
        ("ATHX est-il plus dur que HYROX ?", "Pas plus dur, différent. HYROX teste davantage l'endurance et la course, ATHX la force max et la capacité à performer plusieurs fois dans la journée."),
        ("L'entraînement HYROX aide-t-il pour ATHX ?", "Dans la zone endurance et le MetCon, oui. La force max à la barre, il faut la travailler à part."),
        ("Par quoi commencer, ATHX ou HYROX ?", "Si tu débutes, on recommande HYROX. Il y a plus de courses, elles sont plus proches et elles te donnent la base sur laquelle construire ATHX."),
    ],
    related=["athx", "prehled", "crossfit"],
)

A["xenom"] = dict(
    draft=False, slug="/fr/articles/xenom-explique/", date="2026-12-09",
    title="XENOM expliqué : le décathlon du fitness, épreuves et préparation | STR2G",
    desc="XENOM expliqué : dix épreuves sur deux jours, notation, catégories et comment s'entraîner pour XENOM. Haltéro, gym et moteur dans un seul plan.",
    eyebrow="XENOM", h1=("XENOM", "Dix épreuves. Deux jours. Impossible de se cacher."),
    nav="C'est quoi XENOM",
    lead="XENOM se présente comme le décathlon du fitness. Et c'est bien vu. Sur deux jours, tu passes dix tests, de l'arraché au max à la gym jusqu'à un long ski et une course. Ici, ce n'est pas le meilleur dans un domaine qui gagne. C'est celui qui n'a pas de trou.",
    sections=[
        ("À quoi ressemble la compétition", """<p class="lp-p">Les dix tests sont répartis sur deux jours. Chaque test a une performance de référence qui vaut 1000 points. Fais mieux et tu marques plus, fais moins bien et tu marques moins. À la fin, on additionne.</p>
<table class="lp-table"><thead><tr><th>Ce qui est testé</th><th>Exemple des éditions passées</th></tr></thead><tbody>
<tr><td>Force max et technique</td><td>Arraché au max, échelle d'épaulés</td></tr>
<tr><td>Gymnastique</td><td>Wall walks, montées de corde, toes to bar, muscle-ups, pompes en équilibre</td></tr>
<tr><td>Moteur court</td><td>Max de calories sur Echo Bike en 60 secondes</td></tr>
<tr><td>Moteur long</td><td>2 km de SkiErg + 3 km de course sans pause</td></tr>
<tr><td>Barre sous fatigue</td><td>Barbell cycling : soulevés de terre, squats, épaulé-jeté, thrusters</td></tr>
</tbody></table>
<p class="lp-p">À côté de la catégorie élite, il y a Foundations, une version adaptée pour une première compétition, et des formules d'une journée avec cinq tests. Les épreuves peuvent changer d'une édition à l'autre. Les règles actuelles sont sur RULES:xenom.</p>"""),
        ("Pour qui est XENOM", """<ul class="lp-list">
<li><b>Les crossfitteurs</b> qui veulent une compétition avec des règles et une notation claires.</li>
<li><b>Les athlètes HYROX</b> qui ont le moteur et veulent ajouter la barre et la gym. Attention, ici on est aussi noté sur le skill.</li>
<li><b>Les athlètes complets</b> qui ne veulent pas être les meilleurs dans un domaine, mais bons partout.</li>
</ul>"""),
        ("Où se perdent les points", """<ul class="lp-list">
<li><b>Un skill qui manque.</b> Sans muscle-up ou sans équilibre, une épreuve entière vaut presque zéro pour toi. Les skills se construisent en mois, pas deux semaines avant.</li>
<li><b>Une technique d'arraché et d'épaulé faible.</b> Ça ne se cache ni au max, ni dans une échelle sous fatigue.</li>
<li><b>Un deuxième jour cassé.</b> Si tu dépasses tes limites le premier jour, il ne reste rien le lendemain. La récup entre les jours fait partie de la prépa.</li>
<li><b>Le moteur long.</b> Les crossfitteurs sous-estiment souvent le ski et la course. 2 km + 3 km, c'est du vrai travail d'endurance.</li>
</ul>"""),
        ("Comment se préparer en 12 semaines", """<ol class="lp-steps">
<li><b>Du skill chaque semaine.</b> Progressions de gym, des wall walks aux toes to bar jusqu'aux muscle-ups. Court, mais souvent.</li>
<li><b>L'haltéro sur deux axes.</b> Technique à barre légère et bloc de force sur l'arraché et l'épaulé.</li>
<li><b>Le moteur sur deux durées.</b> Intervalles courts sur Echo Bike et SkiErg, et ski et course plus longs en allure.</li>
<li><b>Simulations sur deux jours.</b> Les dernières semaines, tu enchaînes des journées de compétition complètes, alimentation et récup comprises.</li>
</ol>"""),
    ],
    picks=["xenom-basic", "xenom-advanced", "xenom-competitor"],
    picks_h="Programmes XENOM",
    faq=[
        ("C'est quoi XENOM ?", "Une compétition surnommée le décathlon du fitness. Dix tests sur deux jours : haltérophilie, gymnastique, moteur court et long, et workouts combinés. Chaque test est noté séparément."),
        ("Peut-on faire XENOM sans muscle-ups ?", "Dans la catégorie adaptée Foundations, oui. En élite, sans eux, tu perds l'essentiel des points sur plusieurs épreuves."),
        ("En quoi XENOM diffère d'une compétition CrossFit ?", "Le format est fixe et les épreuves couvrent tous les domaines. La notation repose sur des performances de référence, pas sur le classement dans chaque workout."),
        ("Combien de temps se préparer pour XENOM ?", "Environ 12 semaines d'entraînement structuré pour une première compétition. Les skills comme le muscle-up ou l'équilibre se construisent sur le long terme."),
    ],
    related=["xenom-z-hyroxu", "crossfit", "prehled"],
)

A["xenom-z-hyroxu"] = dict(
    draft=False, slug="/fr/articles/du-hyrox-au-xenom/", date="2026-12-09",
    title="Du HYROX au XENOM : ce que tu as, ce qui te manque et comment le rattraper | STR2G",
    desc="Tu passes du HYROX au XENOM ? Ce que tu gardes de l'entraînement HYROX, où tu perdras des points (haltéro, gym) et comment construire ta prépa sans te casser.",
    eyebrow="XENOM pour les athlètes HYROX", h1=("Du HYROX au XENOM", "Le moteur, tu l'as. Maintenant, le skill."),
    nav="Du HYROX au XENOM",
    lead="Beaucoup d'athlètes HYROX regardent du côté de XENOM en ce moment. C'est logique : le moteur et le mental du HYROX servent. Mais XENOM note aussi des choses dont tu n'as jamais besoin en HYROX, et c'est précisément là que se perdent le plus de points.",
    sections=[
        ("Ce que tu apportes du HYROX", """<ul class="lp-list">
<li><b>Un moteur long.</b> L'épreuve SkiErg + course, c'est ton terrain.</li>
<li><b>Le travail sous fatigue.</b> Tu sais respirer et tenir l'allure quand ça fait mal.</li>
<li><b>La force-endurance.</b> Les jambes et le gainage des traîneaux et des fentes servent aussi à la barre.</li>
<li><b>La gestion de l'effort.</b> Tu sais qu'une course ne se gagne pas dans la première minute.</li>
</ul>"""),
        ("Où tu vas perdre", """<ul class="lp-list">
<li><b>L'haltéro.</b> L'arraché et l'épaulé, c'est de la technique. La force seule ne suffit pas.</li>
<li><b>La gym.</b> Muscle-ups, équilibres, corde, toes to bar. Rien de tout ça en HYROX, ici ce sont des épreuves entières.</li>
<li><b>L'intensité max courte.</b> 60 secondes à fond sur Echo Bike, c'est un autre sport qu'une heure en allure.</li>
<li><b>Deux jours.</b> HYROX, c'est une course. XENOM demande de performer deux jours de suite.</li>
</ul>"""),
        ("Comment adapter ton entraînement", """<p class="lp-p">Ne jette pas ton entraînement HYROX. Réduis un peu le volume de course et donne le temps libéré au skill et à la barre.</p>
<ol class="lp-steps">
<li><b>Le skill en début de séance.</b> 15–20 minutes de gym ou d'haltéro tant que tu es frais. La technique ne s'apprend pas sous fatigue.</li>
<li><b>Courir deux à trois fois par semaine.</b> Tu gardes ton moteur. Plus de temps va à ce qui te manque.</li>
<li><b>Intervalles courts à fond.</b> Echo Bike et SkiErg sur 30–60 secondes avec une longue récup.</li>
<li><b>Simulations sur deux jours.</b> Dans la deuxième moitié de la prépa, enchaîne deux grosses journées et observe ta récupération.</li>
</ol>"""),
        ("Des attentes réalistes", """<p class="lp-p">Si tu n'as pas le muscle-up, tu l'auras peut-être en 12 semaines, peut-être pas. Ça dépend d'où tu pars. C'est pour ça qu'il est malin de faire ton premier XENOM en catégorie adaptée et de construire les skills sur la durée. Ton moteur HYROX te donnera de l'avance là où les autres décrochent.</p>"""),
    ],
    picks=["xenom-basic", "xenom-advanced", "xenom-competitor"],
    picks_h="Programmes XENOM",
    faq=[
        ("L'entraînement HYROX est-il utile pour XENOM ?", "Pour les épreuves d'endurance et le travail sous fatigue, oui. L'haltéro et la gym se travaillent à part, HYROX ne te les apprendra pas."),
        ("Faut-il passer au XENOM ou rester sur HYROX ?", "Les deux sont possibles. Si tu aimes la polyvalence et la barre, XENOM est un beau défi. Si tu veux être le plus rapide sur une course, reste sur HYROX."),
        ("Quel programme choisir quand on vient du HYROX ?", "Sans base CrossFit, commence par XENOM Basic. Basic s'occupe de la technique et des skills, le moteur, tu l'as déjà grâce au HYROX."),
    ],
    related=["xenom", "athx-vs-hyrox", "prehled"],
)

A["crossfit"] = dict(
    draft=False, slug="/fr/articles/programme-crossfit/", date="2026-12-09",
    title="Programme CrossFit : pourquoi des WODs au hasard ne suffisent pas | STR2G",
    desc="Comment structurer ton entraînement CrossFit pour progresser : force, haltéro, gym et cardio dans un plan de 12 semaines. Pour débutants, RX et compétiteurs.",
    eyebrow="CrossFit", h1=("Programme CrossFit", "Varié ne veut pas dire au hasard."),
    nav="Programme CrossFit",
    lead="Le CrossFit repose sur la variété. Mais la variété sans plan, c'est faire quelque chose de dur tous les jours et se retrouver au même point six mois plus tard. Un WOD au hasard te fatigue. Un plan te fait avancer.",
    sections=[
        ("Pourquoi les WODs au hasard ne marchent pas", """<ul class="lp-list">
<li><b>La force stagne.</b> Sans cycles ni progression de charge, tu tournes autour des mêmes chiffres.</li>
<li><b>Les skills stagnent.</b> Tu n'apprendras pas le muscle-up ou l'équilibre si tu les croises une fois toutes les trois semaines.</li>
<li><b>Pas de récupération.</b> À fond tous les jours, ça mène à la fatigue, pas à la performance. Et souvent à la blessure.</li>
<li><b>Tu ne sais pas si tu progresses.</b> Sans tests répétés, tu n'as rien pour comparer.</li>
</ul>"""),
        ("Ce que doit contenir un bon plan", """<ol class="lp-steps">
<li><b>Un bloc de force.</b> Squat, soulevé de terre et développés en cycles, idéalement terminés par un test.</li>
<li><b>De l'haltéro.</b> Technique d'arraché et d'épaulé régulièrement, pas seulement dans un WOD sous fatigue.</li>
<li><b>De la gym.</b> Progressions des bases jusqu'aux muscle-ups, HSPU et toes to bar. Court et souvent.</li>
<li><b>Du moteur.</b> Intervalles au rameur, au bike et en course sur différentes durées.</li>
<li><b>Des MetCons avec un but.</b> Chacun a son objectif : intensité courte, allure plus longue, barre sous fatigue.</li>
</ol>"""),
        ("À quoi ressemble une semaine", """<table class="lp-table"><thead><tr><th>Jour</th><th>Basic (4 jours)</th><th>Competitor (6 jours)</th></tr></thead><tbody>
<tr><td>Lun</td><td>Force bas du corps + MetCon court</td><td>Haltéro lourde + MetCon</td></tr>
<tr><td>Mar</td><td>Gym + intervalles</td><td>Volume de gym + moteur</td></tr>
<tr><td>Mer</td><td>Repos</td><td>Force + haltéro sous fatigue</td></tr>
<tr><td>Jeu</td><td>Haltéro : technique + MetCon</td><td>Intervalles + skills</td></tr>
<tr><td>Ven</td><td>Repos</td><td>MetCons mixtes</td></tr>
<tr><td>Sam</td><td>Séance mixte plus longue</td><td>Journée compétition : plusieurs workouts d'affilée</td></tr>
<tr><td>Dim</td><td>Repos</td><td>Repos</td></tr>
</tbody></table>
<p class="lp-p">Semaine type. Elle montre l'équilibre des séances, pas les séances exactes de l'app.</p>"""),
        ("Quel niveau choisir", """<ul class="lp-list">
<li><b>Basic :</b> tu débutes ou tu reprends après une pause. Une heure, quatre fois par semaine.</li>
<li><b>Advanced :</b> tu t'entraînes régulièrement et tu veux faire les WODs en RX.</li>
<li><b>Competitor :</b> tu prépares une compétition ou tu vises le leaderboard. Six jours, environ 90 minutes.</li>
</ul>"""),
    ],
    picks=["cf-basic", "cf-advanced", "cf-competitor"],
    picks_h="Programmes CrossFit",
    faq=[
        ("À quelle fréquence faire du CrossFit ?", "Pour commencer, quatre fois par semaine environ une heure. Les compétiteurs s'entraînent cinq à six jours. Plus n'est pas mieux si tu ne récupères pas."),
        ("Peut-on faire du CrossFit dans une salle classique ?", "En partie. Il te faut une barre avec des disques, une barre de traction et idéalement un rameur ou un bike. S'il manque quelque chose, on peut remplacer les mouvements."),
        ("Le CrossFit aide-t-il pour HYROX ?", "Pour la force et le travail sous fatigue, oui. Mais HYROX demande beaucoup de course et un travail spécifique sur les stations. C'est à ça que servent nos programmes HYROX."),
    ],
    related=["xenom", "athx", "prehled"],
)

A["prehled"] = dict(
    draft=False, slug="/fr/articles/hyrox-athx-xenom-crossfit/", date="2026-12-09",
    title="HYROX, ATHX, XENOM ou CrossFit ? Quel format est fait pour toi | STR2G",
    desc="Comparatif des compétitions de fitness hybride : HYROX, ATHX, XENOM et CrossFit. Format, ce qu'elles testent, pour qui et comment s'y préparer. Par des coachs qui courent.",
    eyebrow="Vue d'ensemble", h1=("Quelle compétition ?", "HYROX, ATHX, XENOM, CrossFit."),
    nav="Comparatif des compétitions",
    lead="Les compétitions de fitness se multiplient et chacune prétend être le vrai test de polyvalence. En réalité, chacune teste quelque chose d'un peu différent. Voici un comparatif sans marketing, pour savoir vers quoi tu as envie d'aller.",
    sections=[
        ("Le comparatif en un tableau", """<table class="lp-table"><thead><tr><th></th><th>Ce qu'elle teste</th><th>Format</th><th>Pour qui</th></tr></thead><tbody>
<tr><td><a href="HREF:programs"><b>HYROX</b></a></td><td>Course, force-endurance, travail sous fatigue</td><td>8 × 1 km + 8 stations d'un seul bloc</td><td>Pour tous ceux qui veulent un objectif clair. Le meilleur départ.</td></tr>
<tr><td><a href="HREF:athx"><b>ATHX</b></a></td><td>Force max, moteur, MetCon</td><td>3 tests en une journée</td><td>Pour ceux qui veulent allier force et cardio</td></tr>
<tr><td><a href="HREF:xenom"><b>XENOM</b></a></td><td>Tout : haltéro, gym, moteur</td><td>10 tests sur 2 jours</td><td>Pour les athlètes complets et les crossfitteurs</td></tr>
<tr><td><a href="HREF:crossfit"><b>CrossFit</b></a></td><td>Condition physique large, skills, force</td><td>Compétitions aux workouts variés</td><td>Pour ceux qui aiment la variété et les skills</td></tr>
</tbody></table>"""),
        ("Par où commencer", """<p class="lp-p">Si tu découvres les compétitions hybrides, va vers <a href="HREF:programs">HYROX</a>. Les règles sont claires et identiques partout, il y a des courses dans toute l'Europe et tu peux te préparer dans une salle classique. Surtout, ça te donne une base : moteur, force pour les stations et mental pour le travail sous fatigue. Tu en auras besoin dans tous les autres formats.</p>
<p class="lp-p">Si tu as une base CrossFit et que tu aimes la barre et la gym, regarde XENOM. Si tu as le moteur et que tu veux ajouter de la force pure, ATHX est l'étape logique.</p>"""),
        ("Ce qu'elles ont toutes en commun", """<ul class="lp-list">
<li><b>La structure bat le hasard.</b> Chacune de ces compétitions demande un plan, pas seulement des séances dures.</li>
<li><b>Le travail sous fatigue.</b> Partout, tout se joue sur ta capacité à garder technique et allure quand ça fait mal.</li>
<li><b>Le mental.</b> Gérer ton effort, ne pas paniquer, tenir le plan.</li>
<li><b>La récupération.</b> La performance progresse quand ton corps arrive à absorber le travail. Sommeil et alimentation font partie de l'entraînement.</li>
</ul>"""),
        ("Nos programmes", """<p class="lp-p">Chez nous, HYROX passe en premier. On le court nous-mêmes et la plupart de nos athlètes s'y préparent. En plus, on a des programmes de 12 semaines pour ATHX, XENOM et CrossFit, chacun sur trois niveaux : Basic, Advanced et Competitor. Tout se passe dans l'app Strong Coach, avec un paiement unique sur str2g.com.</p>"""),
    ],
    picks=["athx-basic", "xenom-basic", "cf-basic"],
    picks_h="Programmes pour débuter",
    faq=[
        ("Quelle différence entre HYROX et XENOM ?", "HYROX est une course d'un seul bloc avec de la course à pied et huit stations, le meilleur temps gagne. XENOM compte dix épreuves sur deux jours, haltéro et gym comprises, et chacune est notée séparément."),
        ("Quelle compétition de fitness pour un débutant ?", "HYROX. Règles claires, catégories accessibles, beaucoup de courses en Europe et tu peux t'y préparer dans une salle classique."),
        ("Peut-on faire plusieurs formats ?", "Oui, mais choisis une compétition principale par bloc de 8–12 semaines. Construis ton entraînement autour d'elle et vois le reste comme du bonus."),
    ],
    related=["athx-vs-hyrox", "xenom-z-hyroxu", "crossfit"],
)
