"""Artikel – Deutsch. Texte und Slugs; die Vorlage ist in i18n/clanky.py."""
HUB = "/de/artikel/"
LOCALE = "de_DE"
UI = dict(
    articles="Artikel", all_articles="Alle Artikel", hyrox_programs="HYROX Programme", programs="Programme",
    store="Shop", buy="Kaufen", details="Details", kind="12 Wochen · {d} {dw} pro Woche · ca. {m} Min.",
    days=lambda d: "Tage", one_time="einmalig",
    note="12 Wochen in der Strong Coach App. Einmalzahlung per Karte auf str2g.com, kein Abo. Bezahlt wird in CZK, die €-Beträge sind ungefähr.",
    all_programs="Alle Programme", read_more=("Weiterlesen", "Mehr Artikel"), crumbs="Brotkrumen", nav="Haupt",
    hx_eyebrow="Unsere Hauptdisziplin", hx_h=("Vor allem machen wir", "HYROX."),
    hx_lead="Wir laufen ihn selbst und die meisten unserer Athleten trainieren genau dafür. Wenn du nicht weißt, mit welchem Format du anfangen sollst: HYROX ist der einfachste Einstieg. Klare Regeln, Rennen in ganz Europa und Training, das neben dem Job funktioniert.",
    plan="HYROX Trainingsplan", coach="HYROX Online-Coaching",
    disc="STR2G ist kein offizieller Partner von ATHX, XENOM oder CrossFit. Die Namen der Wettkämpfe verwenden wir nur, um zu beschreiben, worauf die Programme vorbereiten.",
    privacy=("/privacy/", "Datenschutz"),
    hub_title="Artikel: HYROX, ATHX, XENOM & CrossFit Training | STR2G",
    hub_desc="Artikel über hybride Fitness-Wettkämpfe von den STR2G Coaches: HYROX, ATHX, XENOM und CrossFit. Formate, Vergleiche und wie du dich vorbereitest.",
    hub_h=("Wettkampftraining.", "Ohne Blabla."),
    hub_lead="Vor allem HYROX, aber auch ATHX, XENOM und CrossFit. Wie die Wettkämpfe aussehen, wo Zeit und Punkte verloren gehen und wie du dich vorbereitest.",
    hub_start="Starte mit HYROX", hub_more="Weitere Formate", hub_progs=("12-Wochen-Programme", "ATHX, XENOM & CrossFit"),
    hub_pay="Einmalzahlung per Karte auf str2g.com.",
    sg="HYROX Stationen-Guide", sg_d="Alle acht HYROX Stationen: Technik, Fehler, Pacing und Workouts. Kostenloses PDF.",
    plan_d="So baust du HYROX Training auf: Laufen, Kraft, Stationen und Arbeit unter Ermüdung.",
    coach_d="1:1 Coaching: ein Plan nur für dich und direkter Kontakt zum Coach.",
    sf_h="Artikel",
)
SHORT = {
    "athx-basic": "Dein erstes ATHX oder der Umstieg aus dem normalen Gym. Kraft, Kondition und MetCon neben dem Job.",
    "athx-advanced": "Die Basis steht. Schwerere Gewichte, längere Ausdauer, schnellere MetCons unter Ermüdung.",
    "athx-competitor": "Für Athleten, die um Platzierungen kämpfen. Kraftzyklus, Renntempo, Simulationen.",
    "xenom-basic": "Reißen und Umsetzen Schritt für Schritt, Turn-Progressionen und Motor. Die Basis für alle zehn Disziplinen.",
    "xenom-advanced": "Du hast eine CrossFit-Basis. Schwerere Hantel, mehr Turnen, Motor für beide Tage.",
    "xenom-competitor": "Alle zehn Events, Simulation der Wettkampftage und Regeneration dazwischen.",
    "cf-basic": "Du fängst an oder steigst wieder ein. Kraft, Technik und Kondition. Keine zufälligen WODs.",
    "cf-advanced": "Du trainierst regelmäßig und willst Workouts RX machen. Skills, Gewichte, Motor.",
    "cf-competitor": "Umfang und Intensität für den Wettkampf. Heben unter Ermüdung und Wettkampftage.",
}
HY = [("STR2G HYROX Basic", "Richtig anfangen, nicht zufällig. Monatsprogramm."),
      ("12-Wochen HYROX Advanced", "Komplette Vorbereitung auf dein erstes Rennen."),
      ("STR2G HYROX Competitor", "Du startest schon. Jetzt schneller.")]

A = {}

A["athx"] = dict(
    draft=False, slug="/de/artikel/athx-erklaert/", date="2026-12-09",
    title="ATHX erklärt: Ablauf, Kategorien und wie du dafür trainierst | STR2G",
    desc="ATHX einfach erklärt: drei Tests (Kraft, Ausdauer, MetCon X), Kategorien, Wertung und wie du in 12 Wochen auf ATHX trainierst. Von Coaches, die selbst starten.",
    eyebrow="ATHX", h1=("ATHX", "Kraft, Motor und MetCon an einem Tag."),
    nav="Was ist ATHX",
    lead="ATHX ist der neue Hybrid-Wettkampf, über den gerade in jeder Box gesprochen wird. Anders als HYROX ist es kein langes Rennen von Start bis Ziel. Es sind drei getrennte Tests an einem Tag, und jeder misst etwas anderes.",
    sections=[
        ("So sieht der Wettkampf aus", """<p class="lp-p">Der Tag ist in Zonen aufgeteilt. Zwischen den Tests hast du Zeit zum Aufwärmen, Essen und Erholen, damit du jeden Teil voll gehen kannst. Gewertet werden drei Dinge:</p>
<table class="lp-table"><thead><tr><th>Test</th><th>Was er misst</th><th>Wie es ungefähr aussieht</th></tr></thead><tbody>
<tr><td>Strength</td><td>Maximalkraft</td><td>Schwere Grundübungen auf Maximum (Drücken, Kniebeuge, Kreuzheben) in einem Zeitfenster</td></tr>
<tr><td>Endurance</td><td>Motor und Tempo</td><td>Laufen und Rudern im Wechsel, so weit wie möglich im Zeitlimit</td></tr>
<tr><td>MetCon X</td><td>Arbeit unter Ermüdung</td><td>SkiErg, Tragen, Box Jump Overs, Ausfallschritte und Burpee Broad Jumps auf Zeit</td></tr>
</tbody></table>
<p class="lp-p">Gestartet wird einzeln oder zu zweit, in mehreren Kategorien (Lite, ATHX, Pro) mit unterschiedlichen Gewichten und Distanzen. Übungen und Gewichte ändern sich von Saison zu Saison. Die aktuellen Regeln findest du immer auf RULES:athx.</p>"""),
        ("Was das fürs Training heißt", """<p class="lp-p">ATHX bestraft deine Schwachstelle. Du kannst einen starken Motor haben, aber ohne Kraft verlierst du schon in der ersten Zone Punkte. Und umgekehrt: Wer stark ist, aber nicht laufen kann, quält sich 20 Minuten durch Endurance.</p>
<ul class="lp-list">
<li><b>Kraft ist kein Extra.</b> Kniebeuge, Kreuzheben und Drücken trainierst du in Zyklen und steigerst das Gewicht bis zum Maximaltest.</li>
<li><b>Motor an der Schwelle.</b> Laufen und Rudern in einem Tempo, das du zwanzig Minuten hältst. Kein Sprint, kein lockeres Joggen.</li>
<li><b>MetCon unter Ermüdung.</b> Tragen, Ausfallschritte und Sprünge nach schwerer Arbeit. Hier lernst du, die Technik zu halten, wenn es wehtut.</li>
<li><b>Erholung zwischen den Zonen.</b> Am Wettkampftag machst du drei Tests. Du musst schnell runterkommen, essen und wieder hochfahren.</li>
</ul>"""),
        ("Die häufigsten Fehler", """<ul class="lp-list">
<li><b>Nur Kondition trainieren.</b> HYROX Athleten kommen mit einem guten Motor und lassen die meisten Punkte in der Kraftzone liegen.</li>
<li><b>Das Maximum zum ersten Mal am Wettkampftag.</b> Den Maximaltest übst du im Training, inklusive Aufwärmen und Gewichtssprüngen.</li>
<li><b>Endurance zu schnell anlaufen.</b> Die ersten fünf Minuten trägt dich das Adrenalin, die letzten fünf entscheiden.</li>
<li><b>Zufällige WODs statt Plan.</b> Jeden Tag hart trainieren heißt nicht, dass du besser wirst.</li>
</ul>"""),
        ("So sehen 12 Wochen Vorbereitung aus", """<ol class="lp-steps">
<li><b>Wochen 1–4: Basis.</b> Technik der Hauptübungen, aerober Umfang, MetCons in kontrolliertem Tempo.</li>
<li><b>Wochen 5–8: Belastung.</b> Schwererer Kraftblock, Intervalle an der Schwelle, längere MetCons unter Ermüdung.</li>
<li><b>Wochen 9–11: Spezifik.</b> Einzelne Zonen simulieren, dann den ganzen Tag. Tempo und Essen zwischen den Zonen abstimmen.</li>
<li><b>Woche 12: Feinschliff.</b> Weniger Umfang, Maximaltest und frische Beine am Start.</li>
</ol>
<p class="lp-p">Wie viele Tage pro Woche? Für den ersten Wettkampf reichen vier. Wenn du um Platzierungen kämpfen willst, plane fünf bis sechs ein.</p>"""),
    ],
    picks=["athx-basic", "athx-advanced", "athx-competitor"],
    picks_h="Programme für ATHX",
    faq=[
        ("Was ist ATHX?", "Ein hybrider Fitness-Wettkampf, der an einem Tag Maximalkraft, Ausdauer (Laufen und Rudern) und MetCon X, also Arbeit unter Ermüdung, testet. Gestartet wird einzeln oder zu zweit."),
        ("Schaffe ich ATHX als Anfänger?", "Ja. Die Kategorie Lite hat leichtere Gewichte und einfachere Übungsvarianten. Du brauchst eine Basis in Kniebeuge, Kreuzheben und Drücken und Kondition für etwa zwanzig Minuten Arbeit."),
        ("Wie lange sollte ich mich auf ATHX vorbereiten?", "Für den ersten Wettkampf etwa 12 Wochen strukturiertes Training, viermal pro Woche. Wenn du schon HYROX oder CrossFit trainierst, baust du darauf auf."),
        ("Kann ich im normalen Gym für ATHX trainieren?", "Meistens ja. Du brauchst eine Langhantel, ein Laufband oder eine Laufstrecke, ein Rudergerät und idealerweise einen SkiErg. Wenn etwas fehlt, schlagen wir dir Alternativen vor."),
    ],
    related=["athx-vs-hyrox", "prehled", "xenom"],
)

A["athx-vs-hyrox"] = dict(
    draft=False, slug="/de/artikel/athx-vs-hyrox/", date="2026-12-09",
    title="ATHX vs. HYROX: Unterschiede im Wettkampf und Training, und womit anfangen | STR2G",
    desc="ATHX oder HYROX? Vergleich von Format, Kraft, Laufen und Training von HYROX Coaches. Wann ATHX Sinn macht und wie du die Vorbereitung auf beides kombinierst.",
    eyebrow="Vergleich", h1=("ATHX vs. HYROX", "Ähnlich auf den ersten Blick. Anders im Detail."),
    nav="ATHX vs. HYROX",
    lead="Ihr fragt oft, ob ihr ATHX probieren sollt, wenn ihr schon HYROX macht. Kurze Antwort: klar, aber stell dich auf eine andere Art von Schmerz ein. HYROX ist ein langes Rennen am Stück. ATHX sind drei kürzere Tests, und einer davon ist reine Kraft.",
    sections=[
        ("Die wichtigsten Unterschiede", """<table class="lp-table"><thead><tr><th></th><th>HYROX</th><th>ATHX</th></tr></thead><tbody>
<tr><td>Format</td><td>8 × 1 km Laufen + 8 Stationen am Stück</td><td>3 getrennte Tests an einem Tag</td></tr>
<tr><td>Dauer</td><td>Etwa 60–120 Min. ohne Pause</td><td>Kürzere Tests mit Pausen dazwischen</td></tr>
<tr><td>Kraft</td><td>Kraftausdauer (Schlitten, Ausfallschritte, Wall Balls)</td><td>Maximalkraft an der Langhantel + MetCon</td></tr>
<tr><td>Laufen</td><td>8 km, entscheidet das Rennen</td><td>Teil der Ausdauerzone, zusammen mit Rudern</td></tr>
<tr><td>Ergebnis</td><td>Gesamtzeit</td><td>Punkte für jeden Test</td></tr>
<tr><td>Verfügbarkeit</td><td>Rennen in ganz Europa, auch in Deutschland</td><td>Bisher weniger Events, vor allem UK und USA</td></tr>
</tbody></table>"""),
        ("Was du aus HYROX mitbringst", """<ul class="lp-list">
<li><b>Motor.</b> Laufen und Rudern im Tempo kannst du. In der Ausdauerzone hast du einen Vorsprung.</li>
<li><b>Arbeit unter Ermüdung.</b> SkiErg, Tragen, Ausfallschritte, Burpee Broad Jumps. Die Bewegungen aus MetCon X kennst du.</li>
<li><b>Kopf.</b> Du kannst dir die Kräfte einteilen und gerätst nicht in Panik, wenn es wehtut.</li>
</ul>"""),
        ("Was du aufholen musst", """<ul class="lp-list">
<li><b>Maximalkraft.</b> HYROX bringt dir keine schwere Kniebeuge oder kein schweres Kreuzheben auf Maximum bei. Dafür brauchst du einen eigenen Kraftblock.</li>
<li><b>Technik an der Hantel.</b> Beim Maximalgewicht entscheidet die Technik. Ohne sie riskierst du einen ungültigen Versuch oder eine Verletzung.</li>
<li><b>Neustart nach der Pause.</b> Bei HYROX läufst du durch. Bei ATHX musst du nach der Pause wieder voll da sein.</li>
</ul>"""),
        ("Kann ich für beides trainieren?", """<p class="lp-p">Ja, und es macht Sinn. Eine Kraftbasis hilft dir auch am HYROX Schlitten. Entscheide nur, welcher Wettkampf der Hauptwettkampf ist, und bau die letzten 8–12 Wochen darauf auf. Zwei Hauptwettkämpfe in einem Block heißt, dass keiner davon voll sitzt.</p>
<p class="lp-p">Unser Tipp: Wenn du mit Hybrid-Wettkämpfen anfängst, mach zuerst HYROX. Es ist zugänglicher, es gibt mehr Rennen und die Regeln sind klar. ATHX kommt dazu, wenn die Basis steht.</p>"""),
    ],
    picks=["athx-basic", "athx-advanced", "athx-competitor"],
    picks_h="Programme für ATHX",
    faq=[
        ("Ist ATHX härter als HYROX?", "Nicht härter, anders. HYROX testet mehr Ausdauer und Laufen, ATHX Maximalkraft und die Fähigkeit, mehrmals am Tag Leistung zu bringen."),
        ("Hilft mir HYROX Training bei ATHX?", "In der Ausdauerzone und im MetCon ja. Maximalkraft an der Hantel musst du separat trainieren."),
        ("Womit anfangen, ATHX oder HYROX?", "Als Einsteiger empfehlen wir HYROX. Es gibt mehr Rennen, sie sind näher und geben dir eine Basis, auf der du ATHX aufbaust."),
    ],
    related=["athx", "prehled", "crossfit"],
)

A["xenom"] = dict(
    draft=False, slug="/de/artikel/xenom-erklaert/", date="2026-12-09",
    title="XENOM erklärt: Der Zehnkampf der Fitness, Disziplinen und Vorbereitung | STR2G",
    desc="XENOM erklärt: zehn Disziplinen an zwei Tagen, Wertung, Kategorien und wie du für XENOM trainierst. Gewichtheben, Turnen und Motor in einem Plan.",
    eyebrow="XENOM", h1=("XENOM", "Zehn Disziplinen. Zwei Tage. Kein Verstecken."),
    nav="Was ist XENOM",
    lead="XENOM nennt sich der Zehnkampf der Fitness. Und das passt. An zwei Tagen gehst du durch zehn Tests, vom maximalen Reißen über Turnen bis zu langem Ski und Laufen. Hier gewinnt nicht, wer in einer Sache der Beste ist. Hier gewinnt, wer keine Lücke hat.",
    sections=[
        ("So sieht der Wettkampf aus", """<p class="lp-p">Zehn Tests verteilen sich auf zwei Tage. Jeder Test hat eine Referenzleistung, die 1000 Punkte wert ist. Übertriffst du sie, bekommst du mehr, bleibst du darunter, weniger. Am Ende werden die Punkte addiert.</p>
<table class="lp-table"><thead><tr><th>Was getestet wird</th><th>Beispiel aus bisherigen Events</th></tr></thead><tbody>
<tr><td>Maximalkraft und Technik</td><td>Maximum im Reißen, Umsetz-Leiter</td></tr>
<tr><td>Turnen</td><td>Wall Walks, Seilklettern, Toes to Bar, Muscle-ups, Handstand Push-ups</td></tr>
<tr><td>Kurzer Motor</td><td>Maximale Kalorien auf dem Echo Bike in 60 Sekunden</td></tr>
<tr><td>Langer Motor</td><td>2 km SkiErg + 3 km Laufen ohne Pause</td></tr>
<tr><td>Langhantel unter Ermüdung</td><td>Barbell Cycling: Kreuzheben, Kniebeugen, Schulter-über-Kopf, Thruster</td></tr>
</tbody></table>
<p class="lp-p">Neben der Elite-Kategorie gibt es Foundations, eine skalierte Version für Erststarter, und eintägige Varianten mit fünf Tests. Die Disziplinen können sich von Event zu Event ändern. Die aktuellen Regeln findest du auf RULES:xenom.</p>"""),
        ("Für wen XENOM ist", """<ul class="lp-list">
<li><b>Für CrossFitter,</b> die einen Wettkampf mit klaren Regeln und Wertung wollen.</li>
<li><b>Für HYROX Athleten,</b> die einen Motor haben und Hantel und Turnen dazunehmen wollen. Rechne aber damit, dass hier auch Skill gewertet wird.</li>
<li><b>Für vielseitige Athleten,</b> die nicht in einer Sache die Besten sein wollen, sondern in allem gut.</li>
</ul>"""),
        ("Wo Punkte verloren gehen", """<ul class="lp-list">
<li><b>Fehlender Skill.</b> Ohne Muscle-up oder Handstand ist eine ganze Disziplin für dich fast null. Skills baut man über Monate auf, nicht zwei Wochen vor dem Wettkampf.</li>
<li><b>Schwache Technik im Reißen und Umsetzen.</b> Beim Maximum und in der Leiter unter Ermüdung lässt sich das nicht verstecken.</li>
<li><b>Ein kaputter zweiter Tag.</b> Wer am ersten Tag übers Limit geht, hat am zweiten nichts mehr. Erholung zwischen den Tagen gehört zur Vorbereitung.</li>
<li><b>Langer Motor.</b> CrossFitter unterschätzen oft Ski und Laufen. 2 km + 3 km sind echte Ausdauerarbeit.</li>
</ul>"""),
        ("So bereitest du dich in 12 Wochen vor", """<ol class="lp-steps">
<li><b>Skills jede Woche.</b> Turn-Progressionen von Wall Walks über Toes to Bar bis zu Muscle-ups. Kurz, aber oft.</li>
<li><b>Gewichtheben auf zwei Spuren.</b> Technik mit leichter Hantel und ein Kraftblock für Reißen und Umsetzen.</li>
<li><b>Motor in zwei Längen.</b> Kurze Intervalle auf Echo Bike und SkiErg und längeres Ski und Laufen im Tempo.</li>
<li><b>Zwei-Tages-Simulationen.</b> In den letzten Wochen probierst du ganze Wettkampftage hintereinander, inklusive Essen und Erholung.</li>
</ol>"""),
    ],
    picks=["xenom-basic", "xenom-advanced", "xenom-competitor"],
    picks_h="Programme für XENOM",
    faq=[
        ("Was ist XENOM?", "Ein Fitness-Wettkampf, der als Zehnkampf der Fitness bezeichnet wird. Zehn Tests an zwei Tagen: Gewichtheben, Turnen, kurzer und langer Motor und kombinierte Workouts. Jeder Test wird einzeln gewertet."),
        ("Schaffe ich XENOM ohne Muscle-ups?", "In der skalierten Kategorie Foundations ja. In der Elite-Kategorie verlierst du ohne sie in mehreren Disziplinen die meisten Punkte."),
        ("Wie unterscheidet sich XENOM von einem CrossFit-Wettkampf?", "Das Format ist fest vorgegeben und die Disziplinen decken alle Bereiche ab. Die Wertung basiert auf Referenzleistungen, nicht auf Platzierungen in einzelnen Workouts."),
        ("Wie lange sollte ich mich auf XENOM vorbereiten?", "Für das erste Event etwa 12 Wochen strukturiertes Training. Skills wie Muscle-up oder Handstand baust du aber langfristig auf."),
    ],
    related=["xenom-z-hyroxu", "crossfit", "prehled"],
)

A["xenom-z-hyroxu"] = dict(
    draft=False, slug="/de/artikel/von-hyrox-zu-xenom/", date="2026-12-09",
    title="Von HYROX zu XENOM: Was du hast, was dir fehlt und wie du es aufholst | STR2G",
    desc="Wechselst du von HYROX zu XENOM? Was aus dem HYROX Training bleibt, wo du Punkte verlierst (Gewichtheben, Turnen) und wie du die Vorbereitung aufbaust, ohne kaputtzugehen.",
    eyebrow="XENOM für HYROX Athleten", h1=("Von HYROX zu XENOM", "Motor hast du. Jetzt Skill."),
    nav="Von HYROX zu XENOM",
    lead="Viele HYROX Athleten schauen gerade auf XENOM. Das macht Sinn: Motor und Kopf aus HYROX sind nützlich. Aber XENOM wertet auch Dinge, die du bei HYROX nie brauchst, und genau dort gehen die meisten Punkte verloren.",
    sections=[
        ("Was du aus HYROX mitbringst", """<ul class="lp-list">
<li><b>Langer Motor.</b> Die Disziplin mit SkiErg und Laufen ist dein Spielfeld.</li>
<li><b>Arbeit unter Ermüdung.</b> Du kannst atmen und das Tempo halten, wenn es wehtut.</li>
<li><b>Kraftausdauer.</b> Beine und Rumpf aus Schlitten und Ausfallschritten helfen auch an der Hantel.</li>
<li><b>Pacing.</b> Du weißt, dass das Rennen nicht in der ersten Minute gewonnen wird.</li>
</ul>"""),
        ("Wo du verlieren wirst", """<ul class="lp-list">
<li><b>Gewichtheben.</b> Reißen und Umsetzen sind Technik. Mit Kraft allein geht das nicht.</li>
<li><b>Turnen.</b> Muscle-ups, Handstände, Seilklettern, Toes to Bar. Bei HYROX brauchst du nichts davon, hier sind es ganze Disziplinen.</li>
<li><b>Kurze Maximalintensität.</b> 60 Sekunden voll auf dem Echo Bike ist ein anderer Sport als eine Stunde im Tempo.</li>
<li><b>Zwei Tage.</b> HYROX ist ein Rennen. XENOM will Leistung an zwei Tagen hintereinander.</li>
</ul>"""),
        ("So passt du dein Training an", """<p class="lp-p">Wirf dein HYROX Training nicht weg. Nimm etwas Laufumfang raus und gib die frei gewordene Zeit den Skills und der Hantel.</p>
<ol class="lp-steps">
<li><b>Skill am Anfang der Einheit.</b> 15–20 Minuten Turnen oder Gewichtheben, solange du frisch bist. Unter Ermüdung lernst du keine Technik.</li>
<li><b>Laufen zwei- bis dreimal pro Woche.</b> Den Motor hältst du. Mehr Zeit geht in das, was dir fehlt.</li>
<li><b>Kurze Intervalle auf Maximum.</b> Echo Bike und SkiErg für 30–60 Sekunden mit langer Pause.</li>
<li><b>Zwei-Tages-Simulationen.</b> In der zweiten Hälfte der Vorbereitung zwei harte Tage hintereinander testen und schauen, wie du dich erholst.</li>
</ol>"""),
        ("Realistische Erwartungen", """<p class="lp-p">Wenn du keinen Muscle-up hast, schaffst du ihn in 12 Wochen vielleicht, vielleicht nicht. Das hängt davon ab, wo du startest. Deshalb ist es klug, das erste XENOM in der skalierten Kategorie zu machen und Skills langfristig aufzubauen. Dein HYROX Motor gibt dir dort einen Vorsprung, wo andere zurückfallen.</p>"""),
    ],
    picks=["xenom-basic", "xenom-advanced", "xenom-competitor"],
    picks_h="Programme für XENOM",
    faq=[
        ("Ist HYROX Training gut für XENOM?", "Für die Ausdauerdisziplinen und Arbeit unter Ermüdung ja. Gewichtheben und Turnen musst du separat trainieren, das bringt dir HYROX nicht bei."),
        ("Soll ich XENOM machen oder bei HYROX bleiben?", "Beides geht. Wenn dir Vielseitigkeit und die Hantel Spaß machen, ist XENOM eine gute Herausforderung. Wenn du in einem Rennen am schnellsten sein willst, bleib bei HYROX."),
        ("Welches Programm, wenn ich von HYROX komme?", "Ohne CrossFit-Basis starte mit XENOM Basic. Basic kümmert sich um Technik und Skills, den Motor hast du aus HYROX."),
    ],
    related=["xenom", "athx-vs-hyrox", "prehled"],
)

A["crossfit"] = dict(
    draft=False, slug="/de/artikel/crossfit-trainingsplan/", date="2026-12-09",
    title="CrossFit Trainingsplan: Warum zufällige WODs nicht reichen | STR2G",
    desc="So strukturierst du CrossFit Training, damit du besser wirst: Kraft, Gewichtheben, Turnen und Kondition in einem 12-Wochen-Plan. Für Einsteiger, RX und Wettkämpfer.",
    eyebrow="CrossFit", h1=("CrossFit Plan", "Abwechslungsreich heißt nicht zufällig."),
    nav="CrossFit Trainingsplan",
    lead="CrossFit lebt von Abwechslung. Aber Abwechslung ohne Plan heißt: Du machst jeden Tag etwas Hartes und stehst nach einem halben Jahr da, wo du angefangen hast. Ein zufälliges WOD macht dich müde. Ein Plan bringt dich weiter.",
    sections=[
        ("Warum zufällige WODs nicht funktionieren", """<ul class="lp-list">
<li><b>Die Kraft stagniert.</b> Ohne Zyklen und schrittweise Steigerung drehst du dich bei denselben Zahlen im Kreis.</li>
<li><b>Skills stagnieren.</b> Muscle-up oder Handstand lernst du nicht, wenn sie alle drei Wochen mal vorkommen.</li>
<li><b>Keine Erholung.</b> Jeden Tag Vollgas führt zu Ermüdung, nicht zu Leistung. Und oft zu Verletzungen.</li>
<li><b>Du weißt nicht, ob du besser wirst.</b> Ohne wiederholte Tests hast du keinen Vergleich.</li>
</ul>"""),
        ("Was ein guter Plan enthält", """<ol class="lp-steps">
<li><b>Ein Kraftblock.</b> Kniebeuge, Kreuzheben und Drücken in Zyklen, idealerweise mit einem Test am Ende.</li>
<li><b>Gewichtheben.</b> Technik im Reißen und Umsetzen regelmäßig, nicht nur im WOD unter Ermüdung.</li>
<li><b>Turnen.</b> Progressionen von den Grundlagen zu Muscle-ups, HSPU und Toes to Bar. Kurz und oft.</li>
<li><b>Motor.</b> Intervalle auf Rudergerät, Bike und beim Laufen in verschiedenen Längen.</li>
<li><b>MetCons mit Ziel.</b> Jeder hat seinen Zweck: kurze Intensität, längeres Tempo, Hantel unter Ermüdung.</li>
</ol>"""),
        ("So sieht eine Woche aus", """<table class="lp-table"><thead><tr><th>Tag</th><th>Basic (4 Tage)</th><th>Competitor (6 Tage)</th></tr></thead><tbody>
<tr><td>Mo</td><td>Kraft Unterkörper + kurzer MetCon</td><td>Schweres Gewichtheben + MetCon</td></tr>
<tr><td>Di</td><td>Turnen + Intervalle</td><td>Turn-Umfang + Motor</td></tr>
<tr><td>Mi</td><td>Frei</td><td>Kraft + Heben unter Ermüdung</td></tr>
<tr><td>Do</td><td>Gewichtheben: Technik + MetCon</td><td>Intervalle + Skills</td></tr>
<tr><td>Fr</td><td>Frei</td><td>Gemischte MetCons</td></tr>
<tr><td>Sa</td><td>Längere gemischte Einheit</td><td>Wettkampftag: mehrere Workouts hintereinander</td></tr>
<tr><td>So</td><td>Frei</td><td>Frei</td></tr>
</tbody></table>
<p class="lp-p">Beispielwoche. Sie zeigt das Verhältnis der Einheiten, nicht die genauen Workouts in der App.</p>"""),
        ("Welches Level passt", """<ul class="lp-list">
<li><b>Basic:</b> Du fängst an oder steigst nach einer Pause wieder ein. Eine Stunde, viermal pro Woche.</li>
<li><b>Advanced:</b> Du trainierst regelmäßig und willst Workouts RX machen.</li>
<li><b>Competitor:</b> Du bereitest dich auf einen Wettkampf vor oder jagst Plätze im Leaderboard. Sechs Tage, ca. 90 Minuten.</li>
</ul>"""),
    ],
    picks=["cf-basic", "cf-advanced", "cf-competitor"],
    picks_h="CrossFit Programme",
    faq=[
        ("Wie oft sollte ich CrossFit trainieren?", "Zum Start viermal pro Woche etwa eine Stunde. Wettkämpfer trainieren fünf bis sechs Tage. Mehr ist nicht besser, wenn du dich nicht erholst."),
        ("Kann ich CrossFit im normalen Gym trainieren?", "Teilweise. Du brauchst eine Langhantel mit Scheiben, eine Klimmzugstange und idealerweise ein Rudergerät oder Bike. Wenn etwas fehlt, lassen sich Übungen ersetzen."),
        ("Hilft mir CrossFit bei HYROX?", "Bei Kraft und Arbeit unter Ermüdung ja. Für HYROX brauchst du aber viel Laufen und stationsspezifisches Training. Dafür haben wir HYROX Programme."),
    ],
    related=["xenom", "athx", "prehled"],
)

A["prehled"] = dict(
    draft=False, slug="/de/artikel/hyrox-athx-xenom-crossfit/", date="2026-12-09",
    title="HYROX, ATHX, XENOM oder CrossFit? Welches Format passt zu dir | STR2G",
    desc="Vergleich hybrider Fitness-Wettkämpfe: HYROX, ATHX, XENOM und CrossFit. Format, was sie testen, für wen sie sind und wie du dafür trainierst. Von Coaches, die selbst starten.",
    eyebrow="Überblick", h1=("Welcher Wettkampf?", "HYROX, ATHX, XENOM, CrossFit."),
    nav="Wettkampf-Vergleich",
    lead="Es kommen immer mehr Fitness-Wettkämpfe dazu, und jeder behauptet, der wahre Test der Vielseitigkeit zu sein. Die Wahrheit: Jeder testet etwas anderes. Hier ist ein Vergleich ohne Marketing, damit du weißt, wohin es dich zieht.",
    sections=[
        ("Der Vergleich in einer Tabelle", """<table class="lp-table"><thead><tr><th></th><th>Was er testet</th><th>Format</th><th>Für wen</th></tr></thead><tbody>
<tr><td><a href="HREF:programs"><b>HYROX</b></a></td><td>Laufen, Kraftausdauer, Arbeit unter Ermüdung</td><td>8 × 1 km + 8 Stationen am Stück</td><td>Für alle, die ein klares Ziel wollen. Der beste Einstieg.</td></tr>
<tr><td><a href="HREF:athx"><b>ATHX</b></a></td><td>Maximalkraft, Motor, MetCon</td><td>3 Tests an einem Tag</td><td>Für alle, die Kraft und Kondition verbinden wollen</td></tr>
<tr><td><a href="HREF:xenom"><b>XENOM</b></a></td><td>Alles: Gewichtheben, Turnen, Motor</td><td>10 Tests an 2 Tagen</td><td>Für vielseitige Athleten und CrossFitter</td></tr>
<tr><td><a href="HREF:crossfit"><b>CrossFit</b></a></td><td>Breite Fitness, Skills, Kraft</td><td>Wettkämpfe mit wechselnden Workouts</td><td>Für alle, die Abwechslung und Skills lieben</td></tr>
</tbody></table>"""),
        ("Wo anfangen", """<p class="lp-p">Wenn du mit Hybrid-Wettkämpfen anfängst, nimm <a href="HREF:programs">HYROX</a>. Die Regeln sind klar und überall gleich, es gibt Rennen in ganz Europa und du kannst dich im normalen Gym vorbereiten. Vor allem gibt es dir eine Basis: Motor, Kraft für die Stationen und den Kopf für Arbeit unter Ermüdung. Die brauchst du in jedem anderen Format auch.</p>
<p class="lp-p">Wenn du eine CrossFit-Basis hast und Hantel und Turnen magst, schau dir XENOM an. Wenn du einen Motor hast und reine Kraft dazunehmen willst, ist ATHX der logische nächste Schritt.</p>"""),
        ("Was alle gemeinsam haben", """<ul class="lp-list">
<li><b>Struktur schlägt Zufall.</b> Jeder dieser Wettkämpfe braucht einen Plan, nicht nur harte Einheiten.</li>
<li><b>Arbeit unter Ermüdung.</b> Überall entscheidet, wie du Technik und Tempo hältst, wenn es wehtut.</li>
<li><b>Kopf.</b> Kräfte einteilen, nicht in Panik geraten, beim Plan bleiben.</li>
<li><b>Erholung.</b> Leistung wächst, wenn dein Körper sie verarbeiten kann. Schlaf und Essen gehören zum Training.</li>
</ul>"""),
        ("Unsere Programme", """<p class="lp-p">Bei uns steht HYROX an erster Stelle. Wir laufen ihn selbst und die meisten unserer Athleten trainieren dafür. Dazu haben wir 12-Wochen-Programme für ATHX, XENOM und CrossFit, jeweils in drei Levels: Basic, Advanced und Competitor. Alles läuft in der Strong Coach App und wird einmalig auf str2g.com bezahlt.</p>"""),
    ],
    picks=["athx-basic", "xenom-basic", "cf-basic"],
    picks_h="Programme für den Einstieg",
    faq=[
        ("Was ist der Unterschied zwischen HYROX und XENOM?", "HYROX ist ein Rennen am Stück mit Laufen und acht Stationen, die schnellste Zeit gewinnt. XENOM hat zehn Disziplinen an zwei Tagen inklusive Gewichtheben und Turnen, jede wird einzeln gewertet."),
        ("Welcher Fitness-Wettkampf ist am besten für Einsteiger?", "HYROX. Klare Regeln, Einsteigerkategorien, viele Rennen in Europa und du kannst im normalen Gym dafür trainieren."),
        ("Kann ich in mehreren Formaten starten?", "Ja, aber such dir für jeden Block von 8–12 Wochen einen Hauptwettkampf aus. Danach richtest du das Training aus. Den Rest siehst du als Bonus."),
    ],
    related=["athx-vs-hyrox", "xenom-z-hyroxu", "crossfit"],
)
