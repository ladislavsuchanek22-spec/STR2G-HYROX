"""Artikelen – Nederlands. Teksten en slugs; de template staat in i18n/clanky.py."""
HUB = "/nl/artikelen/"
LOCALE = "nl_NL"
UI = dict(
    articles="Artikelen", all_articles="Alle artikelen", hyrox_programs="HYROX programma's", programs="Programma's",
    store="Shop", buy="Kopen", details="Details", kind="12 weken · {d} {dw} per week · ca. {m} min",
    days=lambda d: "dagen", one_time="eenmalig",
    note="12 weken in de Strong Coach app. Eenmalige betaling met je kaart op str2g.com, geen abonnement. Je betaalt in CZK, de bedragen in € zijn bij benadering.",
    all_programs="Alle programma's", read_more=("Lees verder", "Meer artikelen"), crumbs="Kruimelpad", nav="Hoofd",
    hx_eyebrow="Onze hoofdsport", hx_h=("Bovenal doen we", "HYROX."),
    hx_lead="We racen het zelf en de meeste van onze atleten trainen ervoor. Twijfel je met welk format je moet beginnen? HYROX is de makkelijkste instap: duidelijke regels, races door heel Europa en training die je naast een fulltime baan kunt doen.",
    plan="HYROX trainingsschema", coach="HYROX online coach",
    disc="STR2G is geen officiële partner van ATHX, XENOM of CrossFit. We gebruiken de namen van de wedstrijden alleen om te beschrijven waar de programma's op voorbereiden.",
    privacy=("/privacy/", "Privacy"),
    hub_title="Artikelen: HYROX, ATHX, XENOM & CrossFit training | STR2G",
    hub_desc="Artikelen over hybride fitnesswedstrijden van de STR2G coaches: HYROX, ATHX, XENOM en CrossFit. Formats, vergelijkingen en hoe je je voorbereidt.",
    hub_h=("Trainen voor de race.", "Zonder poespas."),
    hub_lead="Vooral HYROX, maar ook ATHX, XENOM en CrossFit. Hoe de wedstrijden eruitzien, waar tijd en punten verloren gaan en hoe je je voorbereidt.",
    hub_start="Begin met HYROX", hub_more="Andere formats", hub_progs=("Programma's van 12 weken", "ATHX, XENOM & CrossFit"),
    hub_pay="Eenmalige betaling met je kaart op str2g.com.",
    sg="HYROX stationsgids", sg_d="Alle acht HYROX stations: techniek, fouten, tempo en trainingen.",
    plan_d="Zo bouw je HYROX training op: hardlopen, kracht, stations en werken onder vermoeidheid.",
    coach_d="1:1 coaching: een schema alleen voor jou en direct contact met je coach.",
    sf_h="Artikelen",
)
SHORT = {
    "athx-basic": "Je eerste ATHX of de overstap vanuit een gewone gym. Kracht, conditie en MetCon naast je werk.",
    "athx-advanced": "De basis staat. Zwaardere gewichten, langer uithoudingsvermogen, snellere MetCons onder vermoeidheid.",
    "athx-competitor": "Voor atleten die voor een podiumplek gaan. Krachtcyclus, racetempo, simulaties.",
    "xenom-basic": "Techniek van snatch en clean, gymnastiekprogressies en motor. De basis voor alle tien de onderdelen.",
    "xenom-advanced": "Je hebt een CrossFit-basis. Zwaardere barbell, meer gymnastiek, motor voor beide dagen.",
    "xenom-competitor": "Alle tien de onderdelen, simulaties van de wedstrijddagen en herstel daartussen.",
    "cf-basic": "Je begint of pakt het weer op. Kracht, techniek en conditie. Geen willekeurige WODs.",
    "cf-advanced": "Je traint regelmatig en wilt WODs RX doen. Skills, gewichten, motor.",
    "cf-competitor": "Volume en intensiteit voor wedstrijden. Liften onder vermoeidheid en dagen met meerdere workouts.",
}
HY = [("STR2G HYROX Basic", "Goed beginnen, niet op de gok. Maandprogramma."),
      ("HYROX Advanced 12 weken", "Complete voorbereiding op je eerste race."),
      ("STR2G HYROX Competitor", "Je racet al. Nu sneller.")]

A = {}

A["athx"] = dict(
    draft=False, slug="/nl/artikelen/wat-is-athx/", date="2026-12-09",
    title="ATHX uitgelegd: format, categorieën en hoe je ervoor traint | STR2G",
    desc="ATHX simpel uitgelegd: drie tests (kracht, uithoudingsvermogen, MetCon X), categorieën, puntentelling en hoe je in 12 weken traint voor ATHX. Van coaches die zelf racen.",
    eyebrow="ATHX", h1=("ATHX", "Kracht, motor en MetCon op één dag."),
    nav="Wat is ATHX",
    lead="ATHX is de nieuwe hybride wedstrijd waar in bijna elke box over gepraat wordt. Anders dan HYROX is het geen lange race van start tot finish. Het zijn drie losse tests op één dag, en elke test meet iets anders.",
    sections=[
        ("Zo ziet de wedstrijd eruit", """<p class="lp-p">De dag is opgedeeld in zones. Tussen de tests heb je tijd om op te warmen, te eten en te herstellen, zodat je elk onderdeel vol kunt gaan. Er worden drie dingen gescoord:</p>
<table class="lp-table"><thead><tr><th>Test</th><th>Wat hij meet</th><th>Hoe het er ongeveer uitziet</th></tr></thead><tbody>
<tr><td>Strength</td><td>Maximale kracht</td><td>Zware basisoefeningen op maximaal (press, squat, deadlift) binnen een tijdvenster</td></tr>
<tr><td>Endurance</td><td>Motor en tempo</td><td>Afwisselend lopen en roeien, zo veel mogelijk afstand binnen de tijdslimiet</td></tr>
<tr><td>MetCon X</td><td>Werken onder vermoeidheid</td><td>SkiErg, carries, box jump overs, lunges en burpee broad jumps op tijd</td></tr>
</tbody></table>
<p class="lp-p">Je racet solo of in duo's, in verschillende categorieën (Lite, ATHX, Pro) met andere gewichten en afstanden. Oefeningen en gewichten veranderen per seizoen. Check altijd de actuele regels op RULES:athx.</p>"""),
        ("Wat dit betekent voor je training", """<p class="lp-p">ATHX straft je zwakke plek af. Je kunt een sterke motor hebben, maar zonder kracht verlies je al in de eerste zone punten. En andersom: een sterke lifter die niet kan lopen, lijdt 20 minuten in Endurance.</p>
<ul class="lp-list">
<li><b>Kracht is geen extraatje.</b> Squat, deadlift en press train je in cycli, waarbij je het gewicht opbouwt tot een maxtest.</li>
<li><b>Motor op drempel.</b> Lopen en roeien in een tempo dat je twintig minuten volhoudt. Geen sprint, geen rustig joggen.</li>
<li><b>MetCon onder vermoeidheid.</b> Carries, lunges en sprongen na zwaar werk. Hier leer je je techniek vast te houden als het pijn doet.</li>
<li><b>Herstellen tussen de zones.</b> Op wedstrijddag doe je drie tests. Je moet snel afkoelen, eten en weer opstarten.</li>
</ul>"""),
        ("De meest gemaakte fouten", """<ul class="lp-list">
<li><b>Alleen conditie trainen.</b> HYROX atleten komen met een goede motor en laten de meeste punten liggen in de krachtzone.</li>
<li><b>Je max voor het eerst op wedstrijddag.</b> De maxtest oefen je in training, inclusief warming-up en gewichtssprongen.</li>
<li><b>Te snel starten in Endurance.</b> De eerste vijf minuten draagt de adrenaline je, de laatste vijf beslissen.</li>
<li><b>Willekeurige WODs in plaats van een schema.</b> Elke dag hard trainen betekent niet dat je beter wordt.</li>
</ul>"""),
        ("Zo zien 12 weken voorbereiding eruit", """<ol class="lp-steps">
<li><b>Week 1–4: basis.</b> Techniek van de hoofdoefeningen, aeroob volume, MetCons in een gecontroleerd tempo.</li>
<li><b>Week 5–8: belasting.</b> Zwaarder krachtblok, intervallen op drempel, langere MetCons onder vermoeidheid.</li>
<li><b>Week 9–11: specifiek.</b> Losse zones simuleren en daarna de hele dag. Tempo en eten tussen de zones afstemmen.</li>
<li><b>Week 12: aanscherpen.</b> Minder volume, maxtest en frisse benen aan de start.</li>
</ol>
<p class="lp-p">Hoeveel dagen per week? Voor je eerste wedstrijd zijn vier dagen genoeg. Wil je meedoen om een plek, reken dan op vijf tot zes.</p>"""),
    ],
    picks=["athx-basic", "athx-advanced", "athx-competitor"],
    picks_h="Programma's voor ATHX",
    faq=[
        ("Wat is ATHX?", "Een hybride fitnesswedstrijd die op één dag maximale kracht, uithoudingsvermogen (lopen en roeien) en MetCon X, werken onder vermoeidheid, test. Je racet solo of in duo's."),
        ("Kan ik ATHX doen als beginner?", "Ja. De categorie Lite heeft lichtere gewichten en eenvoudigere varianten. Je hebt een basis nodig in squat, deadlift en press, en conditie voor zo'n twintig minuten werk."),
        ("Hoe lang moet ik me voorbereiden op ATHX?", "Reken voor je eerste wedstrijd op ongeveer 12 weken gestructureerde training, vier keer per week. Train je al HYROX of CrossFit, dan bouw je verder op wat je hebt."),
        ("Kan ik in een gewone gym voor ATHX trainen?", "Meestal wel. Je hebt een barbell, een loopband of een plek om te lopen, een roeier en liefst een SkiErg nodig. Ontbreekt er iets, dan stellen we een alternatief voor."),
    ],
    related=["athx-vs-hyrox", "prehled", "xenom"],
)

A["athx-vs-hyrox"] = dict(
    draft=False, slug="/nl/artikelen/athx-vs-hyrox/", date="2026-12-09",
    title="ATHX vs HYROX: verschillen in wedstrijd en training, en waar je begint | STR2G",
    desc="ATHX of HYROX? Een vergelijking van format, kracht, lopen en training door HYROX coaches. Wanneer ATHX zin heeft en hoe je de voorbereiding op beide combineert.",
    eyebrow="Vergelijking", h1=("ATHX vs HYROX", "Op het oog vergelijkbaar. Anders in de details."),
    nav="ATHX vs HYROX",
    lead="Jullie vragen vaak of je ATHX moet proberen als je al HYROX doet. Kort antwoord: zeker, maar reken op een ander soort pijn. HYROX is één lange race in één keer. ATHX zijn drie kortere tests, en een daarvan is pure kracht.",
    sections=[
        ("De belangrijkste verschillen", """<table class="lp-table"><thead><tr><th></th><th>HYROX</th><th>ATHX</th></tr></thead><tbody>
<tr><td>Format</td><td>8 × 1 km lopen + 8 stations in één keer</td><td>3 losse tests op één dag</td></tr>
<tr><td>Duur</td><td>Ongeveer 60–120 min zonder pauze</td><td>Kortere tests met pauzes ertussen</td></tr>
<tr><td>Kracht</td><td>Krachtuithoudingsvermogen (sleds, lunges, wall balls)</td><td>Maximale kracht met de barbell + MetCon</td></tr>
<tr><td>Lopen</td><td>8 km, beslist de race</td><td>Deel van de endurance-zone, samen met roeien</td></tr>
<tr><td>Resultaat</td><td>Totale tijd</td><td>Punten per test</td></tr>
<tr><td>Bereikbaarheid</td><td>Races door heel Europa, ook in Nederland</td><td>Voorlopig minder events, vooral in het VK en de VS</td></tr>
</tbody></table>"""),
        ("Wat je meeneemt uit HYROX", """<ul class="lp-list">
<li><b>Motor.</b> Lopen en roeien op tempo kun je. In de endurance-zone heb je een voorsprong.</li>
<li><b>Werken onder vermoeidheid.</b> SkiErg, carries, lunges, burpee broad jumps. De bewegingen uit MetCon X ken je.</li>
<li><b>Hoofd.</b> Je kunt je krachten verdelen en raakt niet in paniek als het pijn gaat doen.</li>
</ul>"""),
        ("Wat je moet inhalen", """<ul class="lp-list">
<li><b>Maximale kracht.</b> HYROX leert je geen zware squat of deadlift op maximaal. Daar heb je een eigen krachtblok voor nodig.</li>
<li><b>Techniek met de barbell.</b> Bij maximaal gewicht beslist de techniek. Zonder techniek riskeer je een ongeldige poging of een blessure.</li>
<li><b>Opnieuw opstarten na de pauze.</b> Bij HYROX ga je door. Bij ATHX moet je na elke pauze weer aan.</li>
</ul>"""),
        ("Kan ik voor allebei trainen?", """<p class="lp-p">Ja, en dat is logisch. Een krachtbasis helpt je ook op de HYROX sleds. Bepaal alleen welke wedstrijd de belangrijkste is en bouw de laatste 8–12 weken daaromheen. Twee hoofddoelen in één blok betekent dat geen van beide optimaal gaat.</p>
<p class="lp-p">Onze tip: begin je met hybride wedstrijden, doe dan eerst HYROX. Het is toegankelijker, er zijn meer races en de regels zijn duidelijk. Voeg ATHX toe als de basis staat.</p>"""),
    ],
    picks=["athx-basic", "athx-advanced", "athx-competitor"],
    picks_h="Programma's voor ATHX",
    faq=[
        ("Is ATHX zwaarder dan HYROX?", "Niet zwaarder, anders. HYROX test meer uithoudingsvermogen en lopen, ATHX maximale kracht en het vermogen om meerdere keren per dag te presteren."),
        ("Helpt HYROX training me bij ATHX?", "In de endurance-zone en de MetCon wel. Maximale kracht met de barbell moet je apart trainen."),
        ("Waar begin ik, ATHX of HYROX?", "Als je begint, raden we HYROX aan. Er zijn meer races, ze zijn dichterbij en ze geven je de basis om ATHX op te bouwen."),
    ],
    related=["athx", "prehled", "crossfit"],
)

A["xenom"] = dict(
    draft=False, slug="/nl/artikelen/wat-is-xenom/", date="2026-12-09",
    title="XENOM uitgelegd: de tienkamp van fitness, onderdelen en voorbereiding | STR2G",
    desc="XENOM uitgelegd: tien onderdelen in twee dagen, puntentelling, categorieën en hoe je voor XENOM traint. Gewichtheffen, gymnastiek en motor in één schema.",
    eyebrow="XENOM", h1=("XENOM", "Tien onderdelen. Twee dagen. Nergens verstoppen."),
    nav="Wat is XENOM",
    lead="XENOM noemt zichzelf de tienkamp van fitness. En dat klopt. In twee dagen ga je door tien tests, van een maximale snatch via gymnastiek tot een lange ski en run. Hier wint niet wie in één ding de beste is. Hier wint wie geen gat heeft.",
    sections=[
        ("Zo ziet de wedstrijd eruit", """<p class="lp-p">De tien tests zijn verdeeld over twee dagen. Elke test heeft een referentieprestatie die 1000 punten waard is. Doe je het beter, dan scoor je meer, kom je tekort, dan minder. Aan het eind worden de punten opgeteld.</p>
<table class="lp-table"><thead><tr><th>Wat getest wordt</th><th>Voorbeeld uit eerdere edities</th></tr></thead><tbody>
<tr><td>Maximale kracht en techniek</td><td>Maximale snatch, clean-ladder</td></tr>
<tr><td>Gymnastiek</td><td>Wall walks, touwklimmen, toes to bar, muscle-ups, handstand push-ups</td></tr>
<tr><td>Korte motor</td><td>Maximaal aantal calorieën op de Echo Bike in 60 seconden</td></tr>
<tr><td>Lange motor</td><td>2 km SkiErg + 3 km lopen zonder pauze</td></tr>
<tr><td>Barbell onder vermoeidheid</td><td>Barbell cycling: deadlifts, squats, shoulder to overhead, thrusters</td></tr>
</tbody></table>
<p class="lp-p">Naast de elitecategorie is er Foundations, een geschaalde versie voor wie voor het eerst meedoet, en eendaagse varianten met vijf tests. De onderdelen kunnen per event veranderen. De actuele regels vind je op RULES:xenom.</p>"""),
        ("Voor wie XENOM is", """<ul class="lp-list">
<li><b>Voor CrossFitters</b> die een wedstrijd willen met duidelijke regels en puntentelling.</li>
<li><b>Voor HYROX atleten</b> die een motor hebben en barbell en gymnastiek willen toevoegen. Houd er rekening mee dat hier ook skill gescoord wordt.</li>
<li><b>Voor allround atleten</b> die niet in één ding de beste willen zijn, maar overal goed in.</li>
</ul>"""),
        ("Waar punten verloren gaan", """<ul class="lp-list">
<li><b>Een ontbrekende skill.</b> Zonder muscle-up of handstand is een heel onderdeel bijna nul voor je. Skills bouw je in maanden op, niet twee weken voor de wedstrijd.</li>
<li><b>Zwakke snatch- en clean-techniek.</b> Op maximaal en in een ladder onder vermoeidheid kun je dat niet verbergen.</li>
<li><b>Een kapotte tweede dag.</b> Wie op dag één over de grens gaat, heeft op dag twee niets meer over. Herstel tussen de dagen hoort bij de voorbereiding.</li>
<li><b>Lange motor.</b> CrossFitters onderschatten vaak de ski en run. 2 km + 3 km is echt duurwerk.</li>
</ul>"""),
        ("Zo bereid je je voor in 12 weken", """<ol class="lp-steps">
<li><b>Elke week skills.</b> Gymnastiekprogressies van wall walks via toes to bar naar muscle-ups. Kort, maar vaak.</li>
<li><b>Gewichtheffen op twee sporen.</b> Techniek met een lichte barbell en een krachtblok voor snatch en clean.</li>
<li><b>Motor op twee lengtes.</b> Korte intervallen op Echo Bike en SkiErg, en een langere ski en run op tempo.</li>
<li><b>Simulaties van twee dagen.</b> In de laatste weken oefen je complete wedstrijddagen achter elkaar, inclusief eten en herstel.</li>
</ol>"""),
    ],
    picks=["xenom-basic", "xenom-advanced", "xenom-competitor"],
    picks_h="Programma's voor XENOM",
    faq=[
        ("Wat is XENOM?", "Een fitnesswedstrijd die de tienkamp van fitness wordt genoemd. Tien tests in twee dagen: gewichtheffen, gymnastiek, korte en lange motor en gecombineerde workouts. Elke test wordt apart gescoord."),
        ("Kan ik XENOM doen zonder muscle-ups?", "In de geschaalde categorie Foundations wel. In de elitecategorie verlies je zonder muscle-ups bij meerdere onderdelen de meeste punten."),
        ("Hoe verschilt XENOM van een CrossFit-wedstrijd?", "Het format ligt vast en de onderdelen dekken alle gebieden. De puntentelling is gebaseerd op referentieprestaties, niet op je plek per workout."),
        ("Hoe lang moet ik me voorbereiden op XENOM?", "Ongeveer 12 weken gestructureerde training voor je eerste event. Skills als de muscle-up of handstand bouw je op de lange termijn op."),
    ],
    related=["xenom-z-hyroxu", "crossfit", "prehled"],
)

A["xenom-z-hyroxu"] = dict(
    draft=False, slug="/nl/artikelen/van-hyrox-naar-xenom/", date="2026-12-09",
    title="Van HYROX naar XENOM: wat je hebt, wat je mist en hoe je het inhaalt | STR2G",
    desc="Stap je over van HYROX naar XENOM? Wat je uit je HYROX training meeneemt, waar je punten verliest (gewichtheffen, gymnastiek) en hoe je je voorbereiding opbouwt zonder kapot te gaan.",
    eyebrow="XENOM voor HYROX atleten", h1=("Van HYROX naar XENOM", "De motor heb je. Nu de skill."),
    nav="Van HYROX naar XENOM",
    lead="Veel HYROX atleten kijken nu naar XENOM. Logisch: de motor en het hoofd uit HYROX komen goed van pas. Maar XENOM scoort ook dingen die je bij HYROX nooit nodig hebt, en precies daar gaan de meeste punten verloren.",
    sections=[
        ("Wat je meeneemt uit HYROX", """<ul class="lp-list">
<li><b>Lange motor.</b> Het onderdeel met SkiErg en lopen is jouw speelveld.</li>
<li><b>Werken onder vermoeidheid.</b> Je kunt ademen en je tempo vasthouden als het pijn doet.</li>
<li><b>Krachtuithoudingsvermogen.</b> Benen en romp van sleds en lunges helpen ook met de barbell.</li>
<li><b>Tempo.</b> Je weet dat een race niet in de eerste minuut gewonnen wordt.</li>
</ul>"""),
        ("Waar je gaat verliezen", """<ul class="lp-list">
<li><b>Gewichtheffen.</b> Snatch en clean zijn techniek. Met alleen kracht lukt het niet.</li>
<li><b>Gymnastiek.</b> Muscle-ups, handstands, touwklimmen, toes to bar. Bij HYROX heb je er niets van nodig, hier zijn het hele onderdelen.</li>
<li><b>Korte maximale intensiteit.</b> 60 seconden vol op de Echo Bike is een andere sport dan een uur op tempo.</li>
<li><b>Twee dagen.</b> HYROX is één race. XENOM vraagt twee dagen achter elkaar om prestaties.</li>
</ul>"""),
        ("Zo pas je je training aan", """<p class="lp-p">Gooi je HYROX training niet weg. Haal wat loopvolume weg en geef de vrijgekomen tijd aan skills en de barbell.</p>
<ol class="lp-steps">
<li><b>Skill aan het begin van de sessie.</b> 15–20 minuten gymnastiek of gewichtheffen zolang je fris bent. Onder vermoeidheid leer je geen techniek.</li>
<li><b>Twee tot drie keer per week lopen.</b> Je motor houd je. Meer tijd gaat naar wat je mist.</li>
<li><b>Korte intervallen op maximaal.</b> Echo Bike en SkiErg van 30–60 seconden met lange rust.</li>
<li><b>Simulaties van twee dagen.</b> Probeer in de tweede helft van je voorbereiding twee zware dagen achter elkaar en kijk hoe je herstelt.</li>
</ol>"""),
        ("Realistische verwachtingen", """<p class="lp-p">Heb je geen muscle-up, dan haal je hem in 12 weken misschien wel, misschien niet. Dat hangt af van waar je begint. Daarom is het slim om je eerste XENOM in de geschaalde categorie te doen en skills op de lange termijn op te bouwen. Je HYROX motor geeft je een voorsprong waar anderen achterblijven.</p>"""),
    ],
    picks=["xenom-basic", "xenom-advanced", "xenom-competitor"],
    picks_h="Programma's voor XENOM",
    faq=[
        ("Is HYROX training goed voor XENOM?", "Voor de duuronderdelen en werken onder vermoeidheid wel. Gewichtheffen en gymnastiek moet je apart trainen, dat leert HYROX je niet."),
        ("Moet ik XENOM gaan doen of bij HYROX blijven?", "Allebei kan. Houd je van veelzijdigheid en de barbell, dan is XENOM een mooie uitdaging. Wil je in één race de snelste zijn, blijf dan bij HYROX."),
        ("Welk programma kies ik als ik van HYROX kom?", "Zonder CrossFit-basis begin je met XENOM Basic. Basic werkt aan techniek en skills, de motor heb je al uit HYROX."),
    ],
    related=["xenom", "athx-vs-hyrox", "prehled"],
)

A["crossfit"] = dict(
    draft=False, slug="/nl/artikelen/crossfit-trainingsschema/", date="2026-12-09",
    title="CrossFit trainingsschema: waarom willekeurige WODs niet genoeg zijn | STR2G",
    desc="Zo structureer je CrossFit training zodat je beter blijft worden: kracht, gewichtheffen, gymnastiek en conditie in één schema van 12 weken. Voor beginners, RX en wedstrijdatleten.",
    eyebrow="CrossFit", h1=("CrossFit schema", "Gevarieerd betekent niet willekeurig."),
    nav="CrossFit trainingsschema",
    lead="CrossFit draait om variatie. Maar variatie zonder schema betekent dat je elke dag iets zwaars doet en na een halfjaar nog op dezelfde plek staat. Een willekeurige WOD maakt je moe. Een schema brengt je verder.",
    sections=[
        ("Waarom willekeurige WODs niet werken", """<ul class="lp-list">
<li><b>Kracht groeit niet.</b> Zonder cycli en geleidelijke opbouw blijf je hangen op dezelfde getallen.</li>
<li><b>Skills staan stil.</b> Een muscle-up of handstand leer je niet als je hem eens in de drie weken tegenkomt.</li>
<li><b>Geen herstel.</b> Elke dag vol leidt tot vermoeidheid, niet tot prestatie. En vaak tot blessures.</li>
<li><b>Je weet niet of je beter wordt.</b> Zonder herhaalde tests heb je niets om mee te vergelijken.</li>
</ul>"""),
        ("Wat een goed schema bevat", """<ol class="lp-steps">
<li><b>Een krachtblok.</b> Squat, deadlift en presses in cycli, liefst afgesloten met een test.</li>
<li><b>Gewichtheffen.</b> Techniek van snatch en clean regelmatig, niet alleen in een WOD onder vermoeidheid.</li>
<li><b>Gymnastiek.</b> Progressies van de basis naar muscle-ups, HSPU en toes to bar. Kort en vaak.</li>
<li><b>Motor.</b> Intervallen op roeier, bike en lopend in verschillende lengtes.</li>
<li><b>MetCons met een doel.</b> Elke MetCon heeft zijn eigen doel: korte intensiteit, langer tempo, barbell onder vermoeidheid.</li>
</ol>"""),
        ("Zo ziet een week eruit", """<table class="lp-table"><thead><tr><th>Dag</th><th>Basic (4 dagen)</th><th>Competitor (6 dagen)</th></tr></thead><tbody>
<tr><td>Ma</td><td>Kracht onderlichaam + korte MetCon</td><td>Zwaar gewichtheffen + MetCon</td></tr>
<tr><td>Di</td><td>Gymnastiek + intervallen</td><td>Gymnastiekvolume + motor</td></tr>
<tr><td>Wo</td><td>Rust</td><td>Kracht + liften onder vermoeidheid</td></tr>
<tr><td>Do</td><td>Gewichtheffen: techniek + MetCon</td><td>Intervallen + skills</td></tr>
<tr><td>Vr</td><td>Rust</td><td>Gemixte MetCons</td></tr>
<tr><td>Za</td><td>Langere gemixte sessie</td><td>Wedstrijddag: meerdere workouts achter elkaar</td></tr>
<tr><td>Zo</td><td>Rust</td><td>Rust</td></tr>
</tbody></table>
<p class="lp-p">Voorbeeldweek. Hij laat de verhouding van de sessies zien, niet de exacte trainingen in de app.</p>"""),
        ("Welk niveau past bij je", """<ul class="lp-list">
<li><b>Basic:</b> je begint of pakt het na een pauze weer op. Een uur, vier keer per week.</li>
<li><b>Advanced:</b> je traint regelmatig en wilt workouts RX doen.</li>
<li><b>Competitor:</b> je bereidt je voor op een wedstrijd of jaagt op een plek in het leaderboard. Zes dagen, ca. 90 minuten.</li>
</ul>"""),
    ],
    picks=["cf-basic", "cf-advanced", "cf-competitor"],
    picks_h="CrossFit programma's",
    faq=[
        ("Hoe vaak moet ik CrossFit trainen?", "Om te beginnen vier keer per week ongeveer een uur. Wedstrijdatleten trainen vijf tot zes dagen. Meer is niet beter als je niet herstelt."),
        ("Kan ik CrossFit doen in een gewone gym?", "Gedeeltelijk. Je hebt een barbell met schijven, een optrekstang en liefst een roeier of bike nodig. Ontbreekt er iets, dan kun je oefeningen vervangen."),
        ("Helpt CrossFit me bij HYROX?", "Met kracht en werken onder vermoeidheid wel. Maar HYROX vraagt veel lopen en stationsspecifieke training. Daar hebben we onze HYROX programma's voor."),
    ],
    related=["xenom", "athx", "prehled"],
)

A["prehled"] = dict(
    draft=False, slug="/nl/artikelen/hyrox-athx-xenom-crossfit/", date="2026-12-09",
    title="HYROX, ATHX, XENOM of CrossFit? Welk format past bij jou | STR2G",
    desc="Vergelijking van hybride fitnesswedstrijden: HYROX, ATHX, XENOM en CrossFit. Format, wat ze testen, voor wie ze zijn en hoe je ervoor traint. Van coaches die zelf racen.",
    eyebrow="Overzicht", h1=("Welke wedstrijd?", "HYROX, ATHX, XENOM, CrossFit."),
    nav="Wedstrijden vergeleken",
    lead="Er komen steeds meer fitnesswedstrijden bij en elke wedstrijd beweert de echte test van veelzijdigheid te zijn. De waarheid: elke wedstrijd test iets anders. Hier is een vergelijking zonder marketing, zodat je weet waar je naartoe getrokken wordt.",
    sections=[
        ("De vergelijking in één tabel", """<table class="lp-table"><thead><tr><th></th><th>Wat het test</th><th>Format</th><th>Voor wie</th></tr></thead><tbody>
<tr><td><a href="HREF:programs"><b>HYROX</b></a></td><td>Lopen, krachtuithoudingsvermogen, werken onder vermoeidheid</td><td>8 × 1 km + 8 stations in één keer</td><td>Voor iedereen die een duidelijk doel wil. De beste start.</td></tr>
<tr><td><a href="HREF:athx"><b>ATHX</b></a></td><td>Maximale kracht, motor, MetCon</td><td>3 tests op één dag</td><td>Voor wie kracht en conditie wil combineren</td></tr>
<tr><td><a href="HREF:xenom"><b>XENOM</b></a></td><td>Alles: gewichtheffen, gymnastiek, motor</td><td>10 tests in 2 dagen</td><td>Voor allround atleten en CrossFitters</td></tr>
<tr><td><a href="HREF:crossfit"><b>CrossFit</b></a></td><td>Brede fitheid, skills, kracht</td><td>Wedstrijden met wisselende workouts</td><td>Voor wie houdt van variatie en skills</td></tr>
</tbody></table>"""),
        ("Waar begin je", """<p class="lp-p">Begin je met hybride wedstrijden, kies dan <a href="HREF:programs">HYROX</a>. De regels zijn duidelijk en overal hetzelfde, er zijn races door heel Europa en je kunt je voorbereiden in een gewone gym. Vooral geeft het je een basis: motor, kracht voor de stations en het hoofd voor werken onder vermoeidheid. Die heb je in elk ander format ook nodig.</p>
<p class="lp-p">Heb je een CrossFit-basis en hou je van barbell en gymnastiek, kijk dan naar XENOM. Heb je een motor en wil je pure kracht toevoegen, dan is ATHX de logische volgende stap.</p>"""),
        ("Wat ze allemaal gemeen hebben", """<ul class="lp-list">
<li><b>Structuur wint van toeval.</b> Elk van deze wedstrijden vraagt om een schema, niet alleen om zware sessies.</li>
<li><b>Werken onder vermoeidheid.</b> Overal beslist hoe je techniek en tempo vasthoudt als het pijn doet.</li>
<li><b>Hoofd.</b> Krachten verdelen, niet in paniek raken, bij het plan blijven.</li>
<li><b>Herstel.</b> Prestaties groeien als je lichaam ze kan verwerken. Slaap en eten horen bij de training.</li>
</ul>"""),
        ("Onze programma's", """<p class="lp-p">Bij ons staat HYROX op de eerste plek. We racen het zelf en de meeste van onze atleten trainen ervoor. Daarnaast hebben we programma's van 12 weken voor ATHX, XENOM en CrossFit, elk in drie niveaus: Basic, Advanced en Competitor. Alles draait in de Strong Coach app en je betaalt eenmalig op str2g.com.</p>"""),
    ],
    picks=["athx-basic", "xenom-basic", "cf-basic"],
    picks_h="Programma's om mee te beginnen",
    faq=[
        ("Wat is het verschil tussen HYROX en XENOM?", "HYROX is één race in één keer met lopen en acht stations, de snelste tijd wint. XENOM heeft tien onderdelen in twee dagen, inclusief gewichtheffen en gymnastiek, en elk onderdeel wordt apart gescoord."),
        ("Welke fitnesswedstrijd is het beste voor een beginner?", "HYROX. Duidelijke regels, beginnerscategorieën, veel races in Europa en je kunt ervoor trainen in een gewone gym."),
        ("Kan ik in meerdere formats meedoen?", "Ja, maar kies per blok van 8–12 weken één hoofdwedstrijd. Bouw je training daaromheen en zie de rest als bonus."),
    ],
    related=["athx-vs-hyrox", "xenom-z-hyroxu", "crossfit"],
)
