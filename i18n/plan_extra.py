"""Rozpis 12 týdnů „týden po týdnu“ na stránkách HYROX tréninkový plán (EN, CS, SK, DE, PL).

Volá se z pages.page(). Jazyk, který tu není, sekci prostě nemá.
Sedí na fáze v pages_content (1–4 základ, 5–8 rozvoj, 9–10 závodní, 11–12 taper) a na průvodce 12-week-plan.
"""
from html import escape

UPDATED = "2026-12-21"

X = {
"en": dict(
    title="HYROX Training Plan: 12 Weeks, Week by Week | STR2G",
    desc="A 12-week HYROX training plan week by week: running, strength and the key session for every week, a sample week, plus how to adapt it for 4 days or a first race.",
    h="12-week HYROX plan, week by week",
    p="This is the skeleton we build race preparation on. Add two strength sessions a week until week 10 (squat, deadlift, lunges, push and pull), then one light one in week 11. Race pace means the pace you can hold on the last kilometre too, not only on the first.",
    cols=("Week", "Running", "Key session"),
    rows=[
        ("3 easy runs of 30–40 min", "3 × 10 min easy run, 2 min of station technique between"),
        ("3 easy runs, the longest 50 min", "4 × 1 km controlled, 2 min rest"),
        ("3 easy runs, the longest 60 min", "4 × (500 m SkiErg or row + 600 m run), steady"),
        ("Lighter week, about a third less", "5 km test run. It sets your paces for the next block"),
        ("2 easy runs + 5 × 1 km at race pace", "4 × (25 m sled push + 1 km run), 2 min rest"),
        ("2 easy runs + 6 × 1 km at race pace", "4 × (50 m sandbag lunges + 800 m run)"),
        ("2 easy runs + 3 × 10 min comfortably hard", "6 × (1 km at race pace + 1 station at race weight), 2 min rest"),
        ("Lighter week, about a third less", "3 × (1 km run + 30 wall balls), no rest inside the round"),
        ("2 easy runs + 5 × 1 km at race pace, short rest", "Half simulation: 4 km + 4 stations"),
        ("2 easy runs", "Race-order blocks: 5 × 12 min of running + stations, 3 min rest. Test shoes, food and pacing"),
        ("Volume down by about 40%", "3 × 1 km at race pace + short station pieces"),
        ("2 short easy runs", "A few short efforts at race pace early in the week, then rest. Race"),
    ],
    a_h="How to adapt the plan",
    a=["<b>Only 4 days a week:</b> keep one easy run, one strength session, the race-pace run and the key session. Drop the rest first.",
       "<b>First HYROX:</b> spend 6–8 extra weeks on easy running and basic strength before week 1. Go lighter on the sleds until technique holds.",
       "<b>Race in 8 weeks:</b> start at week 5, if you already train regularly.",
       "<b>No sled in your gym:</b> replace the push with heavy walking lunges and the pull with rows. Find a sled at least once before the race."],
    link="Want every session written out, with paces and weights?", link_a="12-Week HYROX Race Prep", pid="raceprep",
    faq=[("Is 12 weeks enough to prepare for HYROX?", "Yes, if you already run and train regularly. If you start from zero, add 6–8 weeks of easy running and basic strength first."),
         ("Should I do a full HYROX simulation?", "No. One half simulation 3–5 weeks before the race is enough, in this plan it is week 9. A full simulation costs as much recovery as the race itself and eats the quality sessions of the following week.")]),
"cs": dict(
    title="HYROX tréninkový plán na 12 týdnů, týden po týdnu | STR2G",
    desc="HYROX tréninkový plán na 12 týdnů rozepsaný týden po týdnu: běh, síla a klíčový trénink. Ukázkový týden a jak plán upravit na 4 dny nebo na první závod.",
    h="12 týdnů na HYROX, týden po týdnu",
    p="Tohle je kostra, na které stavíme přípravu na závod. Do 10. týdne k tomu přidej dvakrát týdně sílu (dřep, mrtvý tah, výpady, tlaky, tahy), v 11. týdnu už jen jednou a lehce. Závodní tempo je to, které udržíš i na posledním kilometru, ne jen na prvním.",
    cols=("Týden", "Běh", "Klíčový trénink"),
    rows=[
        ("3× volný běh 30–40 min", "3 × 10 min volně, mezi tím 2 min techniky na stanici"),
        ("3× volný běh, nejdelší 50 min", "4 × 1 km pod kontrolou, pauza 2 min"),
        ("3× volný běh, nejdelší 60 min", "4 × (500 m SkiErg nebo veslo + 600 m běh), v klidu"),
        ("Lehčí týden, asi o třetinu míň", "Test na 5 km. Podle něj nastavíš tempa na další blok"),
        ("2× volně + 5 × 1 km v závodním tempu", "4 × (25 m sled push + 1 km běh), pauza 2 min"),
        ("2× volně + 6 × 1 km v závodním tempu", "4 × (50 m výpady se sandbagem + 800 m běh)"),
        ("2× volně + 3 × 10 min svižně", "6 × (1 km v závodním tempu + 1 stanice se závodní váhou), pauza 2 min"),
        ("Lehčí týden, asi o třetinu míň", "3 × (1 km běh + 30 wall balls), v kole bez pauzy"),
        ("2× volně + 5 × 1 km v závodním tempu, krátká pauza", "Půlka závodu: 4 km + 4 stanice"),
        ("2× volně", "Bloky v závodním pořadí: 5 × 12 min běhu a stanic, pauza 3 min. Vyzkoušej boty, jídlo i tempo"),
        ("Objem dolů asi o 40 %", "3 × 1 km v závodním tempu + krátké úseky na stanicích"),
        ("2× krátce a volně", "Na začátku týdne pár krátkých úseků v závodním tempu, pak volno. Závod"),
    ],
    a_h="Jak si plán upravit",
    a=["<b>Máš jen 4 dny v týdnu:</b> nech si jeden volný běh, jednu sílu, běh v závodním tempu a klíčový trénink. Zbytek škrtni jako první.",
       "<b>Jdeš první HYROX:</b> před 1. týden si dej 6–8 týdnů volného běhu a základní síly. Na saních uber váhu, dokud nesedí technika.",
       "<b>Závod máš za 8 týdnů:</b> začni 5. týdnem, pokud už pravidelně trénuješ.",
       "<b>Nemáš v gymu saně:</b> push nahraď těžkými výpady v chůzi, pull přítahy. Aspoň jednou před závodem si ale saně někde vyzkoušej."],
    link="Chceš mít každý trénink rozepsaný, i s tempy a váhami?", link_a="12týdenní HYROX Race Prep", pid="raceprep",
    faq=[("Stačí 12 týdnů na přípravu na HYROX?", "Ano, pokud už pravidelně běháš a posiluješ. Když začínáš od nuly, dej si předtím ještě 6–8 týdnů volného běhu a základní síly."),
         ("Mám dělat celou simulaci závodu?", "Ne. Stačí jedna poloviční simulace 3–5 týdnů před závodem, v tomhle plánu v 9. týdnu. Celá simulace tě stojí stejnou regeneraci jako závod a sebere ti kvalitní tréninky dalšího týdne.")]),
"sk": dict(
    title="HYROX tréningový plán na 12 týždňov, týždeň po týždni | STR2G",
    desc="HYROX tréningový plán na 12 týždňov rozpísaný týždeň po týždni: beh, sila a kľúčový tréning. Ukážkový týždeň a ako plán upraviť na 4 dni alebo na prvé preteky.",
    h="12 týždňov na HYROX, týždeň po týždni",
    p="Toto je kostra, na ktorej staviame prípravu na preteky. Do 10. týždňa k tomu pridaj dvakrát týždenne silu (drep, mŕtvy ťah, výpady, tlaky, ťahy), v 11. týždni už len raz a zľahka. Pretekové tempo je to, ktoré udržíš aj na poslednom kilometri, nielen na prvom.",
    cols=("Týždeň", "Beh", "Kľúčový tréning"),
    rows=[
        ("3× voľný beh 30–40 min", "3 × 10 min voľne, medzi tým 2 min techniky na stanici"),
        ("3× voľný beh, najdlhší 50 min", "4 × 1 km pod kontrolou, pauza 2 min"),
        ("3× voľný beh, najdlhší 60 min", "4 × (500 m SkiErg alebo veslo + 600 m beh), v pokoji"),
        ("Ľahší týždeň, asi o tretinu menej", "Test na 5 km. Podľa neho nastavíš tempá na ďalší blok"),
        ("2× voľne + 5 × 1 km v pretekovom tempe", "4 × (25 m sled push + 1 km beh), pauza 2 min"),
        ("2× voľne + 6 × 1 km v pretekovom tempe", "4 × (50 m výpady so sandbagom + 800 m beh)"),
        ("2× voľne + 3 × 10 min svižne", "6 × (1 km v pretekovom tempe + 1 stanica s pretekovou váhou), pauza 2 min"),
        ("Ľahší týždeň, asi o tretinu menej", "3 × (1 km beh + 30 wall balls), v kole bez pauzy"),
        ("2× voľne + 5 × 1 km v pretekovom tempe, krátka pauza", "Polovica pretekov: 4 km + 4 stanice"),
        ("2× voľne", "Bloky v pretekovom poradí: 5 × 12 min behu a staníc, pauza 3 min. Vyskúšaj topánky, jedlo aj tempo"),
        ("Objem dole asi o 40 %", "3 × 1 km v pretekovom tempe + krátke úseky na staniciach"),
        ("2× krátko a voľne", "Na začiatku týždňa pár krátkych úsekov v pretekovom tempe, potom voľno. Preteky"),
    ],
    a_h="Ako si plán upraviť",
    a=["<b>Máš len 4 dni v týždni:</b> nechaj si jeden voľný beh, jednu silu, beh v pretekovom tempe a kľúčový tréning. Zvyšok škrtni ako prvý.",
       "<b>Ideš prvý HYROX:</b> pred 1. týždeň si daj 6–8 týždňov voľného behu a základnej sily. Na saniach uber váhu, kým nesedí technika.",
       "<b>Preteky máš o 8 týždňov:</b> začni 5. týždňom, ak už pravidelne trénuješ.",
       "<b>Nemáš v gyme sane:</b> push nahraď ťažkými výpadmi v chôdzi, pull príťahmi. Aspoň raz pred pretekmi si však sane niekde vyskúšaj."],
    link="Chceš mať každý tréning rozpísaný, aj s tempami a váhami?", link_a="12-týždňový HYROX Race Prep", pid="raceprep",
    faq=[("Stačí 12 týždňov na prípravu na HYROX?", "Áno, ak už pravidelne beháš a posilňuješ. Ak začínaš od nuly, daj si predtým ešte 6–8 týždňov voľného behu a základnej sily."),
         ("Mám robiť celú simuláciu pretekov?", "Nie. Stačí jedna polovičná simulácia 3–5 týždňov pred pretekmi, v tomto pláne v 9. týždni. Celá simulácia ťa stojí rovnakú regeneráciu ako preteky a zoberie ti kvalitné tréningy ďalšieho týždňa.")]),
"de": dict(
    title="HYROX Trainingsplan: 12 Wochen, Woche für Woche | STR2G",
    desc="HYROX Trainingsplan für 12 Wochen, Woche für Woche: Laufen, Kraft und die wichtigste Einheit. Mit Beispielwoche und Anpassung für 4 Tage oder das erste Rennen.",
    h="12 Wochen HYROX Training, Woche für Woche",
    p="Das ist das Gerüst, auf dem wir die Wettkampfvorbereitung aufbauen. Dazu kommt bis Woche 10 zweimal pro Woche Kraft (Kniebeugen, Kreuzheben, Ausfallschritte, Drücken, Ziehen), in Woche 11 nur noch einmal und leicht. Wettkampftempo ist das Tempo, das du auch auf dem letzten Kilometer hältst, nicht nur auf dem ersten.",
    cols=("Woche", "Laufen", "Wichtigste Einheit"),
    rows=[
        ("3 lockere Läufe, je 30–40 min", "3 × 10 min locker laufen, dazwischen 2 min Stationstechnik"),
        ("3 lockere Läufe, der längste 50 min", "4 × 1 km kontrolliert, 2 min Pause"),
        ("3 lockere Läufe, der längste 60 min", "4 × (500 m SkiErg oder Rudern + 600 m Laufen), ruhig"),
        ("Leichtere Woche, etwa ein Drittel weniger", "5-km-Test. Danach legst du die Tempos für den nächsten Block fest"),
        ("2 × locker + 5 × 1 km im Wettkampftempo", "4 × (25 m Sled Push + 1 km Laufen), 2 min Pause"),
        ("2 × locker + 6 × 1 km im Wettkampftempo", "4 × (50 m Sandbag Lunges + 800 m Laufen)"),
        ("2 × locker + 3 × 10 min zügig", "6 × (1 km im Wettkampftempo + 1 Station mit Wettkampfgewicht), 2 min Pause"),
        ("Leichtere Woche, etwa ein Drittel weniger", "3 × (1 km Laufen + 30 Wall Balls), ohne Pause in der Runde"),
        ("2 × locker + 5 × 1 km im Wettkampftempo, kurze Pause", "Halbe Simulation: 4 km + 4 Stationen"),
        ("2 × locker", "Blöcke in Rennreihenfolge: 5 × 12 min Laufen und Stationen, 3 min Pause. Teste Schuhe, Essen und Tempo"),
        ("Umfang um etwa 40 % runter", "3 × 1 km im Wettkampftempo + kurze Stationsblöcke"),
        ("2 × kurz und locker", "Anfang der Woche ein paar kurze Abschnitte im Wettkampftempo, dann Pause. Rennen"),
    ],
    a_h="So passt du den Plan an",
    a=["<b>Nur 4 Tage pro Woche:</b> Behalte einen lockeren Lauf, eine Krafteinheit, den Lauf im Wettkampftempo und die wichtigste Einheit. Den Rest streichst du zuerst.",
       "<b>Dein erstes HYROX als Anfänger:</b> Bau vor Woche 1 noch 6–8 Wochen mit lockerem Laufen und Grundkraft ein. Nimm beim Sled weniger Gewicht, bis die Technik sitzt.",
       "<b>Rennen in 8 Wochen:</b> Steig in Woche 5 ein, wenn du schon regelmäßig trainierst.",
       "<b>Kein Sled im Gym:</b> Ersetze den Push durch schwere Ausfallschritte im Gehen und den Pull durch Ruderzüge. Probier den Sled aber mindestens einmal vor dem Rennen aus."],
    link="Du willst jede Einheit ausgeschrieben, mit Tempo und Gewicht?", link_a="12-Wochen HYROX Race Prep", pid="raceprep",
    faq=[("Reichen 12 Wochen als Vorbereitung auf HYROX?", "Ja, wenn du schon regelmäßig läufst und Kraft trainierst. Startest du bei null, plane vorher noch 6–8 Wochen mit lockerem Laufen und Grundkraft ein."),
         ("Soll ich eine komplette HYROX Simulation machen?", "Nein. Eine halbe Simulation 3–5 Wochen vor dem Rennen reicht, in diesem Plan in Woche 9. Eine komplette Simulation kostet so viel Regeneration wie das Rennen selbst und frisst die Qualitätseinheiten der Woche danach.")]),
"pl": dict(
    title="Plan treningowy HYROX na 12 tygodni, tydzień po tygodniu | STR2G",
    desc="Plan treningowy HYROX na 12 tygodni, tydzień po tygodniu: bieganie, siła i kluczowy trening. Przykładowy tydzień i wersja na 4 dni albo na pierwsze zawody.",
    h="12 tygodni do HYROX, tydzień po tygodniu",
    p="To szkielet, na którym budujemy przygotowania do zawodów. Do 10. tygodnia dodaj do tego dwa razy w tygodniu siłę (przysiad, martwy ciąg, wykroki, wyciskanie, przyciąganie), w 11. tygodniu już tylko raz i lekko. Tempo startowe to takie, które utrzymasz też na ostatnim kilometrze, a nie tylko na pierwszym.",
    cols=("Tydzień", "Bieganie", "Kluczowy trening"),
    rows=[
        ("3 spokojne biegi po 30–40 min", "3 × 10 min spokojnego biegu, pomiędzy 2 min techniki na stacji"),
        ("3 spokojne biegi, najdłuższy 50 min", "4 × 1 km pod kontrolą, przerwa 2 min"),
        ("3 spokojne biegi, najdłuższy 60 min", "4 × (500 m SkiErg lub wioślarz + 600 m biegu), spokojnie"),
        ("Lżejszy tydzień, około jedną trzecią mniej", "Test na 5 km. Na jego podstawie ustalisz tempa na kolejny blok"),
        ("2 × spokojnie + 5 × 1 km w tempie startowym", "4 × (25 m sled push + 1 km biegu), przerwa 2 min"),
        ("2 × spokojnie + 6 × 1 km w tempie startowym", "4 × (50 m wykroków z sandbagiem + 800 m biegu)"),
        ("2 × spokojnie + 3 × 10 min żwawo", "6 × (1 km w tempie startowym + 1 stacja z ciężarem startowym), przerwa 2 min"),
        ("Lżejszy tydzień, około jedną trzecią mniej", "3 × (1 km biegu + 30 wall balls), bez przerwy w rundzie"),
        ("2 × spokojnie + 5 × 1 km w tempie startowym, krótka przerwa", "Połowa zawodów: 4 km + 4 stacje"),
        ("2 × spokojnie", "Bloki w kolejności zawodów: 5 × 12 min biegu i stacji, przerwa 3 min. Sprawdź buty, jedzenie i tempo"),
        ("Objętość w dół o około 40%", "3 × 1 km w tempie startowym + krótkie odcinki na stacjach"),
        ("2 × krótko i spokojnie", "Na początku tygodnia kilka krótkich odcinków w tempie startowym, potem odpoczynek. Zawody"),
    ],
    a_h="Jak dopasować plan",
    a=["<b>Masz tylko 4 dni w tygodniu:</b> zostaw jeden spokojny bieg, jedną siłę, bieg w tempie startowym i kluczowy trening. Resztę skreśl w pierwszej kolejności.",
       "<b>Pierwszy HYROX, dopiero zaczynasz:</b> przed 1. tygodniem dodaj 6–8 tygodni spokojnego biegania i podstawowej siły. Na sankach zmniejsz ciężar, dopóki technika nie jest pewna.",
       "<b>Zawody za 8 tygodni:</b> zacznij od 5. tygodnia, jeśli już trenujesz regularnie.",
       "<b>Nie masz sanek na siłowni:</b> push zastąp ciężkimi wykrokami w marszu, a pull wiosłowaniem ze sztangą lub hantlami. Przynajmniej raz przed zawodami wypróbuj jednak prawdziwe sanki."],
    link="Chcesz mieć rozpisany każdy trening, z tempem i ciężarem?", link_a="12-tygodniowy HYROX Race Prep", pid="raceprep",
    faq=[("Czy 12 tygodni wystarczy, żeby przygotować się do HYROX?", "Tak, jeśli już regularnie biegasz i trenujesz siłowo. Jeśli zaczynasz od zera, dodaj wcześniej 6–8 tygodni spokojnego biegania i podstawowej siły."),
         ("Czy robić pełną symulację HYROX?", "Nie. Wystarczy jedna połowa symulacji 3–5 tygodni przed zawodami, w tym planie w 9. tygodniu. Pełna symulacja kosztuje tyle regeneracji co same zawody i zabiera jakościowe treningi z kolejnego tygodnia.")]),
}


def apply(T):
    """Titulek, popisek a FAQ stránky s plánem. Volá se jednou po načtení textů."""
    for lang, x in X.items():
        d = T[lang]["plan"]
        d["title"], d["desc"] = x["title"], x["desc"]
        have = {q for q, _ in d["faq"]}
        d["faq"] = [f for f in x["faq"] if f[0] not in have] + list(d["faq"])


def html(lang, shead, prog_url):
    x = X.get(lang)
    if not x:
        return ""
    rows = "".join(f"<tr><td>{i}</td><td>{escape(a)}</td><td>{escape(b)}</td></tr>" for i, (a, b) in enumerate(x["rows"], 1))
    th = "".join(f"<th>{escape(c)}</th>" for c in x["cols"])
    li = "".join(f"<li>{a}</li>" for a in x["a"])
    return f'''
<section id="12-weeks">
  <div class="wrap">
    {shead("12", escape(x["h"]))}
    <p class="lp-p">{escape(x["p"])}</p>
    <table class="lp-table"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table>
    <h3>{escape(x["a_h"])}</h3>
    <ul class="lp-list">{li}</ul>
    <p class="lp-p" style="margin-top:24px">{escape(x["link"])} <a href="{prog_url(lang, x["pid"])}">{escape(x["link_a"])} →</a></p>
  </div>
</section>
'''
