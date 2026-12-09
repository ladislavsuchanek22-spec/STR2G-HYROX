"""Artykuły – polski. Teksty i slugi; szablon jest w i18n/clanky.py."""
HUB = "/pl/artykuly/"
LOCALE = "pl_PL"
UI = dict(
    articles="Artykuły", all_articles="Wszystkie artykuły", hyrox_programs="Programy HYROX", programs="Programy",
    store="Sklep", buy="Kup", details="Szczegóły", kind="12 tygodni · {d} {dw} w tygodniu · ok. {m} min",
    days=lambda d: "dni", one_time="jednorazowo",
    note="12 tygodni w aplikacji Strong Coach. Jednorazowa płatność kartą na str2g.com, bez subskrypcji. Płacisz w CZK, kwoty w zł są przybliżone.",
    all_programs="Wszystkie programy", read_more=("Czytaj dalej", "Więcej artykułów"), crumbs="Okruszki", nav="Główna",
    hx_eyebrow="Nasza główna dyscyplina", hx_h=("Przede wszystkim robimy", "HYROX."),
    hx_lead="Sami go startujemy i większość naszych zawodników trenuje właśnie pod niego. Jeśli nie wiesz, od którego formatu zacząć, HYROX to najłatwiejszy start: jasne zasady, zawody w całej Europie i trening, który da się pogodzić z pracą.",
    plan="Plan treningowy HYROX", coach="Trener HYROX online",
    disc="STR2G nie jest oficjalnym partnerem ATHX, XENOM ani CrossFit. Nazw zawodów używamy tylko po to, by opisać, do czego przygotowują programy.",
    privacy=("/privacy/", "Polityka prywatności"),
    hub_title="Artykuły: trening HYROX, ATHX, XENOM i CrossFit | STR2G",
    hub_desc="Artykuły o hybrydowych zawodach fitness od trenerów STR2G: HYROX, ATHX, XENOM i CrossFit. Formaty, porównania i jak się przygotować.",
    hub_h=("Trening na zawody.", "Bez lania wody."),
    hub_lead="Przede wszystkim HYROX, ale też ATHX, XENOM i CrossFit. Jak wyglądają zawody, gdzie traci się czas i punkty i jak się do nich przygotować.",
    hub_start="Zacznij od HYROX", hub_more="Inne formaty", hub_progs=("Programy 12-tygodniowe", "ATHX, XENOM i CrossFit"),
    hub_pay="Jednorazowa płatność kartą na str2g.com.",
    sg="Przewodnik po stacjach HYROX", sg_d="Wszystkie osiem stacji HYROX: technika, błędy, tempo i treningi. Darmowy PDF.",
    plan_d="Jak zbudować trening pod HYROX: bieganie, siła, stacje i praca na zmęczeniu.",
    coach_d="Coaching 1:1: plan tylko dla ciebie i bezpośredni kontakt z trenerem.",
    sf_h="Artykuły",
)
SHORT = {
    "athx-basic": "Pierwszy ATHX albo przejście ze zwykłej siłowni. Siła, kondycja i MetCon obok pracy.",
    "athx-advanced": "Masz bazę. Większe ciężary, dłuższa wytrzymałość, szybsze MetCony na zmęczeniu.",
    "athx-competitor": "Dla zawodników walczących o miejsca. Cykl siłowy, tempo startowe, symulacje.",
    "xenom-basic": "Technika rwania i zarzutu, progresje gimnastyczne i silnik. Baza pod wszystkie dziesięć konkurencji.",
    "xenom-advanced": "Masz bazę z CrossFitu. Cięższa sztanga, więcej gimnastyki, silnik na oba dni.",
    "xenom-competitor": "Wszystkie dziesięć konkurencji, symulacje dni startowych i regeneracja między nimi.",
    "cf-basic": "Zaczynasz albo wracasz. Siła, technika i kondycja. Żadnych przypadkowych WOD-ów.",
    "cf-advanced": "Trenujesz regularnie i chcesz robić treningi na RX. Umiejętności, ciężary, silnik.",
    "cf-competitor": "Objętość i intensywność pod zawody. Dźwiganie na zmęczeniu i dni startowe.",
}
HY = [("STR2G HYROX Basic", "Zacznij porządnie, nie przypadkowo. Program miesięczny."),
      ("12-tygodniowy HYROX Advanced", "Kompletne przygotowanie do pierwszych zawodów."),
      ("STR2G HYROX Competitor", "Startujesz. Teraz szybciej.")]

A = {}

A["athx"] = dict(
    draft=False, slug="/pl/artykuly/athx-co-to-jest/", date="2026-12-09",
    title="ATHX: co to jest, jak wyglądają zawody i jak się przygotować | STR2G",
    desc="ATHX wyjaśnione prosto: trzy testy (siła, wytrzymałość, MetCon X), kategorie, punktacja i jak trenować pod ATHX przez 12 tygodni. Od trenerów, którzy startują.",
    eyebrow="ATHX", h1=("ATHX", "Siła, silnik i MetCon w jeden dzień."),
    nav="Co to jest ATHX",
    lead="ATHX to nowe zawody hybrydowe, o których od roku mówi się prawie w każdym boksie. W przeciwieństwie do HYROX to nie jest jeden długi wyścig od startu do mety. To trzy osobne testy w jeden dzień i każdy mierzy coś innego.",
    sections=[
        ("Jak wyglądają zawody", """<p class="lp-p">Cały dzień jest podzielony na strefy. Między testami masz czas na rozgrzewkę, jedzenie i regenerację, więc każdą część idziesz na maksa. Ocenia się trzy rzeczy:</p>
<table class="lp-table"><thead><tr><th>Test</th><th>Co mierzy</th><th>Jak to mniej więcej wygląda</th></tr></thead><tbody>
<tr><td>Strength</td><td>Siłę maksymalną</td><td>Ciężkie podstawowe ćwiczenia na maksa (wyciskanie, przysiad, martwy ciąg) w oknie czasowym</td></tr>
<tr><td>Endurance</td><td>Silnik i tempo</td><td>Na zmianę bieg i wioślarz, jak najdłuższy dystans w limicie czasu</td></tr>
<tr><td>MetCon X</td><td>Pracę na zmęczeniu</td><td>SkiErg, noszenie, box jump overs, wykroki i burpee broad jumps na czas</td></tr>
</tbody></table>
<p class="lp-p">Startuje się indywidualnie i w parach, w kilku kategoriach (Lite, ATHX, Pro), które różnią się ciężarami i dystansami. Konkretne ćwiczenia i ciężary zmieniają się między sezonami. Aktualne zasady zawsze znajdziesz na RULES:athx.</p>"""),
        ("Co to oznacza dla treningu", """<p class="lp-p">ATHX karze za słaby punkt. Możesz mieć świetny silnik, ale bez siły tracisz punkty już w pierwszej strefie. I odwrotnie: silny zawodnik, który nie umie biegać, męczy się przez 20 minut w Endurance.</p>
<ul class="lp-list">
<li><b>Siła to nie dodatek.</b> Przysiad, martwy ciąg i wyciskanie trenujesz w cyklach i stopniowo zwiększasz ciężar aż do testu maksa.</li>
<li><b>Silnik na progu.</b> Bieg i wioślarz w tempie, które utrzymasz przez dwadzieścia minut. Nie sprint, nie spokojny trucht.</li>
<li><b>MetCon na zmęczeniu.</b> Noszenie, wykroki i skoki po ciężkiej pracy. Tu uczysz się nie rozsypać techniki, kiedy boli.</li>
<li><b>Regeneracja między strefami.</b> Na zawodach robisz trzy testy w jeden dzień. Musisz szybko ochłonąć, zjeść i znowu się nakręcić.</li>
</ul>"""),
        ("Najczęstsze błędy", """<ul class="lp-list">
<li><b>Trenowanie tylko kondycji.</b> Zawodnicy z HYROX przychodzą z dobrym silnikiem i zostawiają większość punktów w strefie siłowej.</li>
<li><b>Maks pierwszy raz dopiero na zawodach.</b> Test maksa musisz przećwiczyć na treningu, razem z rozgrzewką i skokami ciężaru.</li>
<li><b>Za szybki start w Endurance.</b> Pierwsze pięć minut niesie adrenalina, ostatnie pięć decyduje.</li>
<li><b>Przypadkowe WOD-y zamiast planu.</b> Ciężki trening codziennie nie znaczy, że robisz postępy.</li>
</ul>"""),
        ("Jak wygląda 12 tygodni przygotowań", """<ol class="lp-steps">
<li><b>Tygodnie 1–4: baza.</b> Technika głównych ćwiczeń, objętość tlenowa, MetCony w kontrolowanym tempie.</li>
<li><b>Tygodnie 5–8: obciążenie.</b> Cięższy blok siłowy, interwały na progu, dłuższe MetCony na zmęczeniu.</li>
<li><b>Tygodnie 9–11: specyfika.</b> Symulacje pojedynczych stref, potem całego dnia. Dopracowujesz tempo i jedzenie między strefami.</li>
<li><b>Tydzień 12: szlif.</b> Mniej objętości, test maksów i świeże nogi na starcie.</li>
</ol>
<p class="lp-p">Ile dni w tygodniu? Na pierwsze zawody wystarczą cztery. Jeśli chcesz walczyć o miejsce, licz się z pięcioma do sześciu.</p>"""),
    ],
    picks=["athx-basic", "athx-advanced", "athx-competitor"],
    picks_h="Programy pod ATHX",
    faq=[
        ("Co to jest ATHX?", "Hybrydowe zawody fitness, które w jeden dzień testują siłę maksymalną, wytrzymałość (bieg i wioślarz) i MetCon X, czyli pracę na zmęczeniu. Startuje się indywidualnie i w parach."),
        ("Czy dam radę w ATHX jako początkujący?", "Tak. Kategoria Lite ma lżejsze ciężary i prostsze warianty ćwiczeń. Potrzebujesz bazy w przysiadzie, martwym ciągu i wyciskaniu oraz kondycji na około dwadzieścia minut pracy."),
        ("Jak długo przygotowywać się do ATHX?", "Na pierwsze zawody licz około 12 tygodni uporządkowanego treningu cztery razy w tygodniu. Jeśli już trenujesz HYROX albo CrossFit, budujesz na tym, co masz."),
        ("Czy mogę trenować pod ATHX na zwykłej siłowni?", "Zwykle tak. Potrzebujesz sztangi, bieżni albo miejsca do biegania, wioślarza i najlepiej SkiErga. Jeśli czegoś brakuje, podpowiemy zamiennik."),
    ],
    related=["athx-vs-hyrox", "prehled", "xenom"],
)

A["athx-vs-hyrox"] = dict(
    draft=False, slug="/pl/artykuly/athx-vs-hyrox/", date="2026-12-09",
    title="ATHX vs HYROX: różnice w zawodach i treningu, i od czego zacząć | STR2G",
    desc="ATHX czy HYROX? Porównanie formatu, siły, biegania i treningu od trenerów HYROX. Kiedy ATHX ma sens i jak połączyć przygotowania do obu zawodów.",
    eyebrow="Porównanie", h1=("ATHX vs HYROX", "Podobne na pierwszy rzut oka. Inne w szczegółach."),
    nav="ATHX vs HYROX",
    lead="Często pytacie, czy spróbować ATHX, jeśli już robicie HYROX. Krótka odpowiedź: śmiało, ale przygotuj się na inny rodzaj bólu. HYROX to jeden długi wyścig bez przerwy. ATHX to trzy krótsze testy, a jeden z nich to czysta siła.",
    sections=[
        ("Główne różnice", """<table class="lp-table"><thead><tr><th></th><th>HYROX</th><th>ATHX</th></tr></thead><tbody>
<tr><td>Format</td><td>8 × 1 km biegu + 8 stacji bez przerwy</td><td>3 osobne testy w jeden dzień</td></tr>
<tr><td>Czas trwania</td><td>Około 60–120 min bez przerwy</td><td>Krótsze testy z przerwami</td></tr>
<tr><td>Siła</td><td>Wytrzymałość siłowa (sanki, wykroki, wall balls)</td><td>Siła maksymalna na sztandze + MetCon</td></tr>
<tr><td>Bieg</td><td>8 km, decyduje o wyniku</td><td>Część strefy wytrzymałości, razem z wioślarzem</td></tr>
<tr><td>Wynik</td><td>Łączny czas</td><td>Punkty za każdy test</td></tr>
<tr><td>Dostępność</td><td>Zawody w całej Europie, także w Polsce</td><td>Na razie mniej zawodów, głównie UK i USA</td></tr>
</tbody></table>"""),
        ("Co wnosisz z HYROX", """<ul class="lp-list">
<li><b>Silnik.</b> Bieg i wioślarz w tempie masz opanowane. W strefie wytrzymałości będziesz mieć przewagę.</li>
<li><b>Pracę na zmęczeniu.</b> SkiErg, noszenie, wykroki, burpee broad jumps. Ruchy z MetConu X znasz.</li>
<li><b>Głowę.</b> Umiesz rozłożyć siły i nie panikować, kiedy zaczyna boleć.</li>
</ul>"""),
        ("Co musisz nadrobić", """<ul class="lp-list">
<li><b>Siłę maksymalną.</b> HYROX nie nauczy cię ciężkiego przysiadu ani martwego ciągu na maksa. Do tego potrzebny jest osobny blok siłowy.</li>
<li><b>Technikę na sztandze.</b> Przy maksymalnym ciężarze decyduje technika. Bez niej ryzykujesz nieważną próbę albo kontuzję.</li>
<li><b>Restart po przerwie.</b> W HYROX jedziesz bez przerwy. W ATHX musisz po przerwie znowu wejść na pełne obroty.</li>
</ul>"""),
        ("Czy mogę trenować pod oba?", """<p class="lp-p">Tak i to ma sens. Baza siłowa pomoże ci też na sankach w HYROX. Zdecyduj tylko, które zawody są główne, i pod nie zbuduj ostatnie 8–12 tygodni. Dwa główne starty w jednym bloku oznaczają, że żaden nie wyjdzie na maksa.</p>
<p class="lp-p">Nasza rada: jeśli zaczynasz z zawodami hybrydowymi, idź najpierw na HYROX. Jest dostępniejszy, zawodów jest więcej, a zasady są jasne. ATHX dodaj, kiedy będziesz mieć bazę.</p>"""),
    ],
    picks=["athx-basic", "athx-advanced", "athx-competitor"],
    picks_h="Programy pod ATHX",
    faq=[
        ("Czy ATHX jest trudniejszy niż HYROX?", "Nie trudniejszy, inny. HYROX bardziej sprawdza wytrzymałość i bieg, ATHX siłę maksymalną i umiejętność dania z siebie wszystkiego kilka razy w ciągu dnia."),
        ("Czy trening HYROX pomoże mi w ATHX?", "W strefie wytrzymałości i w MetConie tak. Siłę maksymalną na sztandze musisz wytrenować osobno."),
        ("Od czego zacząć, ATHX czy HYROX?", "Jeśli zaczynasz, polecamy HYROX. Zawodów jest więcej, są bliżej i dają ci bazę, na której potem zbudujesz ATHX."),
    ],
    related=["athx", "prehled", "crossfit"],
)

A["xenom"] = dict(
    draft=False, slug="/pl/artykuly/xenom-dziesiecioboj-fitness/", date="2026-12-09",
    title="XENOM: dziesięciobój fitness. Format, konkurencje i jak się przygotować | STR2G",
    desc="XENOM wyjaśniony po polsku: dziesięć konkurencji w dwa dni, punktacja, kategorie i jak trenować pod XENOM. Podnoszenie ciężarów, gimnastyka i silnik w jednym planie.",
    eyebrow="XENOM", h1=("XENOM", "Dziesięć konkurencji. Dwa dni. Nie ma gdzie się schować."),
    nav="Co to jest XENOM",
    lead="XENOM nazywa siebie dziesięciobojem fitness. I to pasuje. W dwa dni przechodzisz dziesięć testów, od maksymalnego rwania przez gimnastykę po długi ski i bieg. Tu nie wygrywa ten, kto jest najlepszy w jednej rzeczy. Wygrywa ten, kto nie ma dziury.",
    sections=[
        ("Jak wyglądają zawody", """<p class="lp-p">Dziesięć testów jest rozłożonych na dwa dni. Każdy test ma wynik referencyjny wart 1000 punktów. Jeśli go przebijesz, dostajesz więcej, jeśli nie dobijesz, mniej. Na końcu punkty się sumuje.</p>
<table class="lp-table"><thead><tr><th>Co jest testowane</th><th>Przykład z dotychczasowych zawodów</th></tr></thead><tbody>
<tr><td>Siła maksymalna i technika</td><td>Maks w rwaniu, drabinka w zarzucie</td></tr>
<tr><td>Gimnastyka</td><td>Wall walki, wspinanie po linie, toes to bar, muscle-upy, pompki w staniu na rękach</td></tr>
<tr><td>Krótki silnik</td><td>Maksimum kalorii na Echo Bike w 60 sekund</td></tr>
<tr><td>Długi silnik</td><td>2 km na SkiErgu + 3 km biegu bez przerwy</td></tr>
<tr><td>Sztanga na zmęczeniu</td><td>Barbell cycling: martwe ciągi, przysiady, wyciskanie nad głowę, thrustery</td></tr>
</tbody></table>
<p class="lp-p">Oprócz kategorii elitarnej jest też Foundations, czyli skalowana wersja dla debiutantów, oraz jednodniowe warianty z pięcioma testami. Konkurencje mogą się zmieniać między zawodami. Aktualne zasady znajdziesz na RULES:xenom.</p>"""),
        ("Dla kogo jest XENOM", """<ul class="lp-list">
<li><b>Dla crossfitowców,</b> którzy chcą zawodów z jasnymi zasadami i punktacją.</li>
<li><b>Dla zawodników HYROX,</b> którzy mają silnik i chcą dodać sztangę i gimnastykę. Licz się z tym, że tu punktuje się też umiejętności.</li>
<li><b>Dla wszechstronnych sportowców,</b> którzy nie chcą być najlepsi w jednej rzeczy, tylko dobrzy we wszystkim.</li>
</ul>"""),
        ("Gdzie traci się punkty", """<ul class="lp-list">
<li><b>Brak umiejętności.</b> Bez muscle-upa albo stania na rękach cała konkurencja to dla ciebie prawie zero. Umiejętności buduje się miesiącami, nie dwa tygodnie przed startem.</li>
<li><b>Słaba technika rwania i zarzutu.</b> Na maksie ani w drabince na zmęczeniu tego nie ukryjesz.</li>
<li><b>Rozbity drugi dzień.</b> Kto pierwszego dnia przekroczy limit, drugiego nie ma z czego brać. Regeneracja między dniami to część przygotowań.</li>
<li><b>Długi silnik.</b> Crossfitowcy często nie doceniają ski i biegu. 2 km + 3 km to porządna praca wytrzymałościowa.</li>
</ul>"""),
        ("Jak się przygotować w 12 tygodni", """<ol class="lp-steps">
<li><b>Umiejętności co tydzień.</b> Progresje gimnastyczne od wall walka przez toes to bar po muscle-upy. Krótko, ale często.</li>
<li><b>Podnoszenie ciężarów na dwóch torach.</b> Technika z lekką sztangą i blok siłowy pod rwanie i zarzut.</li>
<li><b>Silnik w dwóch długościach.</b> Krótkie interwały na Echo Bike i SkiErgu oraz dłuższy ski i bieg w tempie.</li>
<li><b>Symulacje dwóch dni.</b> W ostatnich tygodniach próbujesz całe dni startowe jeden po drugim, razem z jedzeniem i regeneracją.</li>
</ol>"""),
    ],
    picks=["xenom-basic", "xenom-advanced", "xenom-competitor"],
    picks_h="Programy pod XENOM",
    faq=[
        ("Co to jest XENOM?", "Zawody fitness nazywane dziesięciobojem fitness. Dziesięć testów w dwa dni: podnoszenie ciężarów, gimnastyka, krótki i długi silnik oraz łączone workouty. Każdy test jest punktowany osobno."),
        ("Czy dam radę w XENOM bez muscle-upów?", "W skalowanej kategorii Foundations tak. W kategorii elitarnej bez nich stracisz większość punktów w kilku konkurencjach."),
        ("Czym XENOM różni się od zawodów CrossFit?", "Format jest stały, a konkurencje obejmują wszystkie obszary. Punktacja opiera się na wynikach referencyjnych, a nie na miejscach w poszczególnych workoutach."),
        ("Jak długo przygotowywać się do XENOM?", "Na pierwsze zawody około 12 tygodni uporządkowanego treningu. Umiejętności jak muscle-up czy stanie na rękach buduj jednak długofalowo."),
    ],
    related=["xenom-z-hyroxu", "crossfit", "prehled"],
)

A["xenom-z-hyroxu"] = dict(
    draft=False, slug="/pl/artykuly/z-hyrox-na-xenom/", date="2026-12-09",
    title="Z HYROX na XENOM: co masz, czego ci brakuje i jak to nadrobić | STR2G",
    desc="Przechodzisz z HYROX na XENOM? Co zostaje z treningu HYROX, gdzie stracisz punkty (podnoszenie ciężarów, gimnastyka) i jak zbudować przygotowania, żeby się nie rozsypać.",
    eyebrow="XENOM dla zawodników HYROX", h1=("Z HYROX na XENOM", "Silnik masz. Teraz umiejętności."),
    nav="Z HYROX na XENOM",
    lead="Wielu zawodników HYROX spogląda teraz na XENOM. To ma sens: silnik i głowa z HYROX się przydają. Ale XENOM punktuje też rzeczy, których w HYROX nigdy nie potrzebujesz, i właśnie tam traci się najwięcej.",
    sections=[
        ("Co wnosisz z HYROX", """<ul class="lp-list">
<li><b>Długi silnik.</b> Konkurencja ze SkiErgiem i biegiem to twoje boisko.</li>
<li><b>Pracę na zmęczeniu.</b> Umiesz oddychać i trzymać tempo, kiedy boli.</li>
<li><b>Wytrzymałość siłową.</b> Nogi i core z sanek i wykroków przydają się też przy sztandze.</li>
<li><b>Tempo.</b> Wiesz, że zawodów nie wygrywa się w pierwszej minucie.</li>
</ul>"""),
        ("Gdzie będziesz tracić", """<ul class="lp-list">
<li><b>Podnoszenie ciężarów.</b> Rwanie i zarzut to technika. Samą siłą tego nie zrobisz.</li>
<li><b>Gimnastyka.</b> Muscle-upy, stanie na rękach, lina, toes to bar. W HYROX nic z tego nie potrzebujesz, tu to całe konkurencje.</li>
<li><b>Krótka maksymalna intensywność.</b> 60 sekund na maksa na Echo Bike to inny sport niż godzina w tempie.</li>
<li><b>Dwa dni.</b> HYROX to jeden start. XENOM wymaga formy dwa dni z rzędu.</li>
</ul>"""),
        ("Jak zmienić trening", """<p class="lp-p">Nie wyrzucaj treningu HYROX do kosza. Zmniejsz objętość biegową, a zaoszczędzony czas daj umiejętnościom i sztandze.</p>
<ol class="lp-steps">
<li><b>Umiejętności na początku treningu.</b> 15–20 minut gimnastyki albo podnoszenia ciężarów, póki jesteś świeży. Na zmęczeniu techniki się nie nauczysz.</li>
<li><b>Bieganie dwa, trzy razy w tygodniu.</b> Silnik utrzymasz. Więcej czasu dasz temu, czego ci brakuje.</li>
<li><b>Krótkie interwały na maksa.</b> Echo Bike i SkiErg po 30–60 sekund z długą przerwą.</li>
<li><b>Symulacje dwóch dni.</b> W drugiej połowie przygotowań spróbuj dwóch ciężkich dni z rzędu i obserwuj, jak się regenerujesz.</li>
</ol>"""),
        ("Realistyczne oczekiwania", """<p class="lp-p">Jeśli nie masz muscle-upa, w 12 tygodni może go zrobisz, a może nie. Zależy, skąd zaczynasz. Dlatego dobrze jest pójść na pierwszy XENOM w kategorii skalowanej i budować umiejętności długofalowo. Silnik z HYROX da ci przewagę tam, gdzie inni zostają w tyle.</p>"""),
    ],
    picks=["xenom-basic", "xenom-advanced", "xenom-competitor"],
    picks_h="Programy pod XENOM",
    faq=[
        ("Czy trening HYROX nadaje się pod XENOM?", "Pod konkurencje wytrzymałościowe i pracę na zmęczeniu tak. Podnoszenie ciężarów i gimnastykę musisz wytrenować osobno, HYROX cię tego nie nauczy."),
        ("Iść na XENOM czy zostać przy HYROX?", "Jedno i drugie się da. Jeśli lubisz wszechstronność i sztangę, XENOM to dobre wyzwanie. Jeśli chcesz być najszybszy w jednym wyścigu, zostań przy HYROX."),
        ("Jaki program wybrać, jeśli przychodzę z HYROX?", "Bez bazy z CrossFitu zacznij od XENOM Basic. Basic zajmuje się techniką i umiejętnościami, silnik masz z HYROX."),
    ],
    related=["xenom", "athx-vs-hyrox", "prehled"],
)

A["crossfit"] = dict(
    draft=False, slug="/pl/artykuly/plan-treningowy-crossfit/", date="2026-12-09",
    title="Plan treningowy CrossFit: dlaczego przypadkowe WOD-y nie wystarczą | STR2G",
    desc="Jak ułożyć trening CrossFit, żeby robić postępy: siła, podnoszenie ciężarów, gimnastyka i kondycja w jednym 12-tygodniowym planie. Dla początkujących, RX i zawodników.",
    eyebrow="CrossFit", h1=("Plan CrossFit", "Różnorodny nie znaczy przypadkowy."),
    nav="Plan treningowy CrossFit",
    lead="CrossFit stoi na różnorodności. Ale różnorodność bez planu oznacza, że codziennie robisz coś ciężkiego, a po pół roku jesteś tam, gdzie byłeś. Przypadkowy WOD cię zmęczy. Plan cię rozwinie.",
    sections=[
        ("Dlaczego przypadkowe WOD-y nie działają", """<ul class="lp-list">
<li><b>Siła nie rośnie.</b> Bez cykli i stopniowego dokładania ciężaru kręcisz się wokół tych samych liczb.</li>
<li><b>Umiejętności stoją w miejscu.</b> Muscle-upa ani stania na rękach się nie nauczysz, jeśli trafiasz na nie raz na trzy tygodnie.</li>
<li><b>Brak regeneracji.</b> Codziennie na maksa prowadzi do zmęczenia, nie do formy. I często do kontuzji.</li>
<li><b>Nie wiesz, czy robisz postępy.</b> Bez powtarzanych testów nie masz porównania.</li>
</ul>"""),
        ("Co powinien zawierać dobry plan", """<ol class="lp-steps">
<li><b>Blok siłowy.</b> Przysiad, martwy ciąg i wyciskania w cyklach, najlepiej zakończonych testem.</li>
<li><b>Podnoszenie ciężarów.</b> Technika rwania i zarzutu regularnie, nie tylko w WOD-zie na zmęczeniu.</li>
<li><b>Gimnastyka.</b> Progresje od podstaw do muscle-upów, HSPU i toes to bar. Krótko i często.</li>
<li><b>Silnik.</b> Interwały na wioślarzu, rowerze i w biegu o różnej długości.</li>
<li><b>MetCony z celem.</b> Każdy ma swoje zadanie: krótka intensywność, dłuższe tempo, sztanga na zmęczeniu.</li>
</ol>"""),
        ("Jak wygląda tydzień", """<table class="lp-table"><thead><tr><th>Dzień</th><th>Basic (4 dni)</th><th>Competitor (6 dni)</th></tr></thead><tbody>
<tr><td>Pon</td><td>Siła dół ciała + krótki MetCon</td><td>Ciężkie podnoszenie + MetCon</td></tr>
<tr><td>Wt</td><td>Gimnastyka + interwały</td><td>Objętość gimnastyczna + silnik</td></tr>
<tr><td>Śr</td><td>Wolne</td><td>Siła + podnoszenie na zmęczeniu</td></tr>
<tr><td>Czw</td><td>Podnoszenie: technika + MetCon</td><td>Interwały + umiejętności</td></tr>
<tr><td>Pt</td><td>Wolne</td><td>Mieszane MetCony</td></tr>
<tr><td>Sob</td><td>Dłuższy mieszany trening</td><td>Dzień zawodów: kilka workoutów z rzędu</td></tr>
<tr><td>Nd</td><td>Wolne</td><td>Wolne</td></tr>
</tbody></table>
<p class="lp-p">Przykładowy tydzień. Pokazuje proporcje treningów, nie dokładne treningi w aplikacji.</p>"""),
        ("Który poziom wybrać", """<ul class="lp-list">
<li><b>Basic:</b> zaczynasz albo wracasz po przerwie. Godzina, cztery razy w tygodniu.</li>
<li><b>Advanced:</b> trenujesz regularnie i chcesz robić treningi na RX.</li>
<li><b>Competitor:</b> przygotowujesz się do zawodów albo walczysz o miejsca w rankingu. Sześć dni, ok. 90 minut.</li>
</ul>"""),
    ],
    picks=["cf-basic", "cf-advanced", "cf-competitor"],
    picks_h="Programy CrossFit",
    faq=[
        ("Jak często trenować CrossFit?", "Na początek cztery razy w tygodniu po około godzinie. Zawodnicy trenują pięć do sześciu dni. Więcej nie znaczy lepiej, jeśli nie nadążasz z regeneracją."),
        ("Czy mogę trenować CrossFit na zwykłej siłowni?", "Częściowo. Potrzebujesz sztangi z talerzami, drążka i najlepiej wioślarza albo roweru. Jeśli czegoś brakuje, ćwiczenia da się zastąpić."),
        ("Czy CrossFit pomoże mi w HYROX?", "Siłą i pracą na zmęczeniu tak. Ale HYROX wymaga dużo biegania i treningu pod konkretne stacje. Do tego mamy programy HYROX."),
    ],
    related=["xenom", "athx", "prehled"],
)

A["prehled"] = dict(
    draft=False, slug="/pl/artykuly/hyrox-athx-xenom-crossfit/", date="2026-12-09",
    title="HYROX, ATHX, XENOM czy CrossFit? Który format jest dla ciebie | STR2G",
    desc="Porównanie hybrydowych zawodów fitness: HYROX, ATHX, XENOM i CrossFit. Format, co testują, dla kogo są i jak do nich trenować. Od trenerów, którzy startują.",
    eyebrow="Przegląd", h1=("Które zawody?", "HYROX, ATHX, XENOM, CrossFit."),
    nav="Porównanie zawodów",
    lead="Zawodów fitness przybywa i każde twierdzą, że są prawdziwym testem wszechstronności. Prawda jest taka, że każde testują coś trochę innego. Oto porównanie bez marketingu, żebyś wiedział, co cię ciągnie.",
    sections=[
        ("Porównanie w jednej tabeli", """<table class="lp-table"><thead><tr><th></th><th>Co testuje</th><th>Format</th><th>Dla kogo</th></tr></thead><tbody>
<tr><td><a href="HREF:programs"><b>HYROX</b></a></td><td>Bieg, wytrzymałość siłowa, praca na zmęczeniu</td><td>8 × 1 km + 8 stacji bez przerwy</td><td>Dla każdego, kto chce jasnego celu. Najlepszy start.</td></tr>
<tr><td><a href="HREF:athx"><b>ATHX</b></a></td><td>Siła maksymalna, silnik, MetCon</td><td>3 testy w jeden dzień</td><td>Dla tych, którzy chcą połączyć siłę i kondycję</td></tr>
<tr><td><a href="HREF:xenom"><b>XENOM</b></a></td><td>Wszystko: podnoszenie ciężarów, gimnastyka, silnik</td><td>10 testów w 2 dni</td><td>Dla wszechstronnych sportowców i crossfitowców</td></tr>
<tr><td><a href="HREF:crossfit"><b>CrossFit</b></a></td><td>Szeroka kondycja, umiejętności, siła</td><td>Zawody z różnymi workoutami</td><td>Dla tych, którzy kochają różnorodność i umiejętności</td></tr>
</tbody></table>"""),
        ("Od czego zacząć", """<p class="lp-p">Jeśli zaczynasz z zawodami hybrydowymi, idź na <a href="HREF:programs">HYROX</a>. Zasady są jasne i wszędzie takie same, zawody są w całej Europie, także w Polsce, a przygotujesz się na zwykłej siłowni. Przede wszystkim da ci bazę: silnik, siłę na stacje i głowę do pracy na zmęczeniu. Przyda ci się w każdym innym formacie.</p>
<p class="lp-p">Jeśli masz bazę z CrossFitu i lubisz sztangę i gimnastykę, spójrz na XENOM. Jeśli masz silnik i chcesz dodać czystą siłę, ATHX to logiczny kolejny krok.</p>"""),
        ("Co je łączy", """<ul class="lp-list">
<li><b>Struktura wygrywa z przypadkiem.</b> Każde z tych zawodów wymagają planu, nie tylko ciężkich treningów.</li>
<li><b>Praca na zmęczeniu.</b> Wszędzie decyduje, jak trzymasz technikę i tempo, kiedy boli.</li>
<li><b>Głowa.</b> Rozłożyć siły, nie panikować, trzymać się planu.</li>
<li><b>Regeneracja.</b> Forma rośnie, kiedy ciało nadąża ją przetworzyć. Sen i jedzenie to część treningu.</li>
</ul>"""),
        ("Nasze programy", """<p class="lp-p">U nas najważniejszy jest HYROX. Sami go startujemy i pod niego trenuje większość naszych zawodników. Do tego mamy 12-tygodniowe programy pod ATHX, XENOM i CrossFit, każdy na trzech poziomach: Basic, Advanced i Competitor. Wszystko działa w aplikacji Strong Coach, a płacisz jednorazowo na str2g.com.</p>"""),
    ],
    picks=["athx-basic", "xenom-basic", "cf-basic"],
    picks_h="Programy na start",
    faq=[
        ("Jaka jest różnica między HYROX a XENOM?", "HYROX to jeden wyścig bez przerwy z bieganiem i ośmioma stacjami, wygrywa czas. XENOM ma dziesięć konkurencji w dwa dni, w tym podnoszenie ciężarów i gimnastykę, i każda jest punktowana osobno."),
        ("Które zawody fitness są najlepsze dla początkującego?", "HYROX. Jasne zasady, kategorie dla początkujących, dużo zawodów w Europie i można do niego trenować na zwykłej siłowni."),
        ("Czy mogę startować w kilku formatach?", "Tak, ale wybierz jeden główny start na blok 8–12 tygodni. Pod niego zbuduj trening. Resztę traktuj jako bonus."),
    ],
    related=["athx-vs-hyrox", "xenom-z-hyroxu", "crossfit"],
)
