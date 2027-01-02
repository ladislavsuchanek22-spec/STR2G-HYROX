"""Video sekce: /videos/ (EN) a /cs/videa/ (CZ).

Videa jsou na YouTube (kanál Ladislav Suchánek), sem se vkládají přes youtube-nocookie až po kliknutí.
Nové video přidáš tak, že u něj doplníš YouTube ID (yt) a spustíš python3 i18n/build.py.
Video bez ID se na webu ukáže jen jako „připravujeme“.
Volá se z i18n/build.py.
"""
import json
from html import escape

from pages import partner_html, BASE, T, shead, NET
import programs
from programs_content import PSLUGS

URLS = {"en": "/videos/", "cs": "/cs/videa/"}
UPDATED = "2027-01-02"

# yt = YouTube ID, sec = délka v sekundách, date = den zveřejnění, prog = program pod videem
VIDEOS = [
    {"key": "programming", "prog": "raceprep", "date": "2026-12-27",
     "cs": {"yt": "UFHq7I3bbeI", "sec": 136, "title": "Proč tě náhodné workouty na HYROX nezrychlí",
            "desc": "Podle jakých priorit stavím HYROX programming: aerobní kapacita, běh pod únavou, regenerace a síla jako podpora.",
            "text": """Náhodně těžký trénink tě unaví. Rychlejším tě ale neudělá. Jsem Láďa ze Stronger Together a ukážu ti, jak stavím HYROX programming.

Nejdřív jedna věc, kterou spousta lidí přehlíží. HYROX je aerobní sport se silovou složkou. Ne naopak. Většinu závodu běžíš, a běžíš unavený. O výsledku nerozhoduje, kolik zvedneš v dřepu. Rozhodují přechody, prvních 200 až 400 metrů po každé stanici a to, jestli udržíš tempo, když už nemůžeš.

Proto mám při plánování jasné pořadí priorit. Na prvním místě je aerobní kapacita. Tedy objem lehkého běhu ve druhé zóně. Na druhém běžecká ekonomika a běh pod únavou. Na třetím regenerace: spánek, jídlo a stres. Až potom síla jako podpora a silová rezerva na stanice. Pak tolerance únavy, stanice v závodní intenzitě a přechody. A nakonec taktika, pacing a hlava.

Výkon je engine krát pacing krát hlava. Když jedna složka chybí, ostatní ji nezachrání. Můžeš mít skvělý motor, a když první kilometr přepálíš, závod je pryč.

Druhá věc. Každý trénink v mém plánu má důvod, který umím říct jednou větou. Když ho říct nedokážu, trénink v plánu není. Žádný náhodný workout jen proto, aby to bolelo.

Třetí věc. Těžké dny jsou opravdu těžké a lehké dny opravdu lehké. Při čtyřech až pěti trénincích týdně je zhruba dvě třetiny až tři čtvrtiny času v lehké intenzitě. Zbytek je kvalita: práh, intervaly, HYROX bloky. Nejčastější chyba, kterou vidím, je šedá zóna. Každý trénink středně těžký. Člověk je pořád unavený, a přitom se nezlepšuje.

A progrese? Nejdřív přidávám frekvenci, pak objem a až nakonec intenzitu. Vždy jen jednu věc. A každý třetí nebo čtvrtý týden je lehčí, aby tělo stíhalo vstřebávat, co natrénuješ."""},
     "en": {"yt": "BmkHwY-dzKU", "sec": 119, "title": "Why Random Workouts Won't Make You Faster at HYROX",
            "desc": "The priority order I use to build HYROX programming: aerobic capacity, running under fatigue, recovery and strength as support.",
            "text": """Random hard workouts make you tired. They don't make you faster. I'm Láďa from Stronger Together, and I'll show you how I build HYROX programming.

First, something most people miss. HYROX is an aerobic sport with a strength component. Not the other way around. Most of the race is running, and you run tired. Your squat doesn't decide your result. The transitions do. The first 200 to 400 meters after every station do. And whether you can hold your pace when you're done.

So when I plan, the priorities are clear. Number one is aerobic capacity: easy running volume in zone two. Number two is running economy and running under fatigue. Number three is recovery: sleep, food and stress. Only then strength, as support and as a reserve for the stations. Then fatigue tolerance, stations at race intensity and transitions. And finally pacing, tactics and mindset.

Performance is engine times pacing times mindset. If one is missing, the others can't save you. You can have a huge engine, and if you blow up the first kilometer, the race is gone.

Second. Every session in my plans has a reason I can say in one sentence. If I can't, it's not in the plan. No random workout just because it hurts.

Third. Hard days are really hard and easy days are really easy. With four or five sessions a week, roughly two thirds to three quarters of the time is easy. The rest is quality: threshold, intervals, HYROX blocks. The most common mistake I see is the grey zone. Every session medium hard. You're always tired, and you're not getting faster.

And progression? First I add frequency, then volume, and only then intensity. One thing at a time. And every third or fourth week is lighter, so your body can absorb the work."""}},
    {"key": "zones", "prog": "running", "date": "2026-12-28",
     "cs": {"yt": "A8deAcIS5Ig", "sec": 132, "title": "220 minus věk? Tvoje zóny jsou nejspíš špatně",
            "desc": "30minutový test, ze kterého spočítáš práh, prahový tep a všechny zóny, a talk test jako denní kontrola.", "text": """Pokud máš tepové zóny spočítané jako 220 minus věk, můžeš se plest o 10 až 20 tepů. A pak trénuješ špatně, i když se poctivě snažíš. Ukážu ti, jak zóny nastavujeme ve Stronger Together.

Základ je třicetiminutový test. Dělá se po lehkém dni, nikdy den po těžkém tréninku. 15 minut rozklus, pár běžeckých abeced a tři rovinky. Pak 30 minut co nejrychleji, ale rovnoměrně. Na pásu se sklonem 1 %, venku po rovině. Ideálně s hrudním pásem.

Co z toho vyjde? Průměrné tempo za celých 30 minut je tvůj práh. A průměrná tepovka za posledních 20 minut je tvůj prahový tep. Z něj počítáme všechny zóny. Druhá zóna, tedy lehký běh, je pod 85 % prahového tepu. Příklad: když máš prahový tep 170, lehký běh je do 144 tepů.

A závodní tempo? U atletů, které vedu jeden na jednoho, je to prahové tempo plus 10 až 20 sekund na kilometr. A hned ho ověřujeme v běhu po stanicích. Když 400 metrů po stanici neuběhneš do 5 sekund od čerstvého tempa, závodní tempo máš nastavené moc rychle.

Třetí věc je talk test. To je tvoje denní kontrola. Když v lehkém běhu neřekneš celou větu, je to moc rychle. Ať hodinky ukazují cokoli. Na lehkém běhu držíš tepovku, ne tempo. A pozor na stroje: na SkiErgu a veslu je tep při stejném úsilí o 5 až 10 tepů nižší než v běhu. Tam se řídíš tempem na 500 metrů.

Každé zadání v našich programech má proto tři čísla najednou: tempo, zónu a pocit úsilí na škále 1 až 10. Ať víš přesně, jak to má být těžké.

Test opakujeme po každém bloku, zhruba po 8 až 12 týdnech, vždy na konci lehčího týdne. A zóny se posunou s tebou."""},
     "en": {"yt": "xeYGKhyJ-AI", "sec": 115, "title": "Your Heart Rate Zones Are Probably Wrong",
            "desc": "The 30-minute test we use to find threshold pace, threshold heart rate and all your zones, plus the talk test.", "text": """If your heart rate zones come from 220 minus your age, they can be off by 10 to 20 beats. Then you train wrong, even when you work hard. Here's how we set zones at Stronger Together.

It starts with a 30-minute test. Do it after an easy day, never the day after a hard session. 15 minutes of easy jogging, some drills and three strides. Then 30 minutes as fast as you can, but even. On a treadmill at 1% incline, or outside on flat ground. Ideally with a chest strap.

What do you get? Your average pace over the full 30 minutes is your threshold pace. Your average heart rate over the last 20 minutes is your threshold heart rate. All zones come from that. Zone 2, your easy running, is below 85% of threshold heart rate. Example: threshold heart rate 170, easy runs stay under 144.

And race pace? For my one-to-one athletes it's threshold pace plus 10 to 20 seconds per kilometer. And we check it straight away in runs after stations. If 400 meters after a station isn't within 5 seconds of your fresh pace, your race pace is set too fast.

Third, the talk test. That's your daily check. If you can't say a full sentence on an easy run, it's too fast, whatever your watch says. On easy runs you hold the heart rate, not the pace. And on the SkiErg and the rower your heart rate is 5 to 10 beats lower at the same effort, so there you go by your split per 500 meters.

That's why every session in our programs has three numbers at once: pace, zone and effort on a scale from 1 to 10. So you know exactly how hard it should feel.

We retest after every block, roughly every 8 to 12 weeks, always at the end of a lighter week. Your zones move with you."""}},
    {"key": "hrv", "prog": "basic", "date": "2026-12-28",
     "cs": {"yt": "zCCF6wGp6js", "sec": 47, "title": "Hodinky vědí, že lehneš dřív než ty (HRV + klidový tep)",
            "desc": "Jak podle HRV a klidového tepu poznat, že na tebe něco leze, a co ten den dělat místo intervalů.",
            "text": """Víš, že ti hodinky můžou říct, že lehneš, dřív než to cítíš?

Sleduj dvě čísla. HRV, tedy variabilitu srdeční frekvence, a klidový tep.

Neporovnávej se s ostatními. Porovnávej se sám se sebou. Důležitý je tvůj normál za poslední týdny.

Když ti HRV dva tři dny po sobě padá pod tvůj normál a klidový tep je o pět a víc úderů výš, tělo bojuje. Často s něčím, co se teprve chystá. Nachlazení, viróza, nebo prostě moc stresu a málo spánku.

V tu chvíli nejedeš intervaly ani těžký Complete. Ubereš. Lehký pohyb, víc spánku, jídlo, pití. Den volna není prohra.

Kdo to ignoruje, ten pak týden leží. Kdo ubere včas, ten často přijde jen o jeden trénink.

Hodinky nejsou doktor. Ale jsou to skvělé varovné světlo. Tak se na něj dívej."""},
     "en": {"yt": "xRqLLpxHYE0", "sec": 42, "title": "Your Watch Knows You're Getting Sick First (HRV + Resting HR)",
            "desc": "How HRV and resting heart rate warn you before you get sick, and what to do that day instead of intervals.",
            "text": """What if your watch could tell you you're getting sick before you feel it?

Track two numbers. HRV, your heart rate variability, and your resting heart rate.

Don't compare yourself to anyone else. Compare yourself to you. What matters is your normal over the last few weeks.

When your HRV drops below your normal for two or three days in a row, and your resting heart rate is five or more beats higher, your body is fighting something. Often something that hasn't hit yet. A cold, a virus, or just too much stress and not enough sleep.

That's not the day for intervals or a hard race sim. Pull back. Easy movement, more sleep, food, fluids. A rest day isn't losing.

Ignore it, and you're out for a week. Pull back early, and you often miss just one session.

Your watch isn't a doctor. But it's a great warning light. So pay attention to it."""}},
    {"key": "roxzone", "prog": "running", "date": "2026-12-29",
     "cs": {"yt": "sWnvJlv2KxY", "sec": 122, "title": "8 minut, které ztrácíš v Roxzone a nevíš o tom",
            "desc": "Jak trénovat běh pod únavou, prvních 200 metrů po stanici a přechody v Roxzone.", "text": """V Roxzone se dá ztratit 8 minut, aniž by sis toho všiml. 30 sekund na každém přechodu. A přechodů je v závodě 16. Pojďme se podívat, jak to natrénovat.

HYROX není 8 kilometrů běhu a 8 stanic zvlášť. Je to běh na unavených nohách. A tomu říkáme compromised running. Stanice, a hned po ní 400 až 1 000 metrů v závodním tempu. A sledujeme jedno číslo: o kolik zpomalíš.

Cíl je jednoduchý. 400 metrů po stanici do 5 sekund od tvého čerstvého tempa na 400 metrů. Když jsi pomalejší, máš dvě možnosti. Buď je tvé závodní tempo nastavené moc rychle. Nebo ti chybí silová vytrvalost na stanicích. Obě věci se dají natrénovat.

Prvních 200 metrů po stanici je nejdůležitější část běhu. Nejdřív dech, pak tempo. 20 až 45 sekund zklidni, dokud nedokážeš říct krátkou větu. Pak zpět do tempa. Krátký krok, vyšší kadence, ramena dolů. Kdo vyběhne ze stanice naplno, zaplatí to na další stanici.

A teď Roxzone. Tam lidé chodí. Kousek se nadechnou, rozhlédnou se, napijí se. A z pár sekund je na konci závodu několik minut. Proto trénujeme přechody stejně jako stanice. Příklad: 8× 200 metrů běhu, pak 25 metrů klusem ke stanici, 10 wall balls a 25 metrů klusem ven. A první opakování musíš začít do 3 sekund od příchodu. Kluseš, nechodíš.

Když pak rozebírám závod, dívám se hlavně na rozdíl 3. a 7. běhu a na čas v Roxzone. To mi řekne víc než celkový čas. Jestli běhy 1 až 7 leží do 10 až 15 sekund na kilometr, pacing funguje.

Běh pod únavou je základ programu Running for HYROX. Je to běžecký plán postavený přímo pro HYROX, ne pro silnici. Odkaz máš pod videem."""},
     "en": {"yt": "g2pKazUBtZE", "sec": 105, "title": "The 8 Minutes You're Losing in the Roxzone",
            "desc": "How to train compromised running, the first 200 meters after a station and your Roxzone transitions.", "text": """You can lose 8 minutes in the Roxzone without noticing. 30 seconds on every transition. And there are 16 of them. Let's look at how to train it.

HYROX isn't 8 kilometers of running and 8 stations. It's running on tired legs. We call it compromised running. A station, then straight into 400 to 1,000 meters at race pace. And we watch one number: how much you slow down.

The target is simple. 400 meters after a station within 5 seconds of your fresh 400 meter pace. If you're slower, one of two things is true. Your race pace is set too fast, or you lack strength endurance on the stations. Both can be trained.

The first 200 meters after a station matter most. Breath first, then pace. Settle for 20 to 45 seconds, until you can say a short sentence. Then back to race pace. Short steps, higher cadence, shoulders down. If you sprint out of a station, you pay for it at the next one.

Now the Roxzone. That's where people walk. A breath, a look around, a sip. And a few seconds turn into minutes by the end of the race. So we train transitions like stations. For example: 8× 200 meters of running, then 25 meters jogging into the station, 10 wall balls, and 25 meters jogging out. You start the first rep within 3 seconds of arriving. You jog, you don't walk.

When I review a race, I look at the gap between run 3 and run 7 and at Roxzone time. That tells me more than the finish time. If runs 1 to 7 sit within 10 to 15 seconds per kilometer, your pacing works.

Running under fatigue is the core of Running for HYROX, a running plan built for HYROX, not for the road. Link below."""}},
    {"key": "simulations", "prog": "raceprep", "date": "2026-12-30",
     "cs": {"yt": "VvoxaL-awVg", "sec": 114, "title": "Přestaň dělat HYROX simulace každý týden",
            "desc": "Co dělat místo toho: bloky v závodním pořadí, overload a maximálně jedna poloviční simulace před závodem.", "text": """Když každý týden děláš celou HYROX simulaci, trénuješ únavu. Ne závod. A vysvětlím ti proč.

Simulace má dvě verze a ani jedna nefunguje jako pravidelný trénink. Když ji děláš pomalu, nedá ti nic. Je to jen dlouhý, středně těžký den. Když ji děláš naplno, stojí tě stejnou regeneraci jako závod. A tím sníš kvalitní tréninky dalšího týdne. Pak jsi pořád unavený a na závod přijdeš vyždímaný.

Co děláme místo toho? Bloky v závodním pořadí. Běh, stanice, běh. Na začátku přípravy krátké, třeba 4–5× 3 minuty. Za 8 týdnů 5–6× 12 minut. Postupně se tak dostaneš k závodní zátěži, aniž by sis musel každý týden dát celý závod.

A druhý nástroj je overload. Na konec prahového běhu dáme jednu věc navíc a přetížíme ji. Třeba 5–6× 12,5 metru těžších saní. Nebo wall balls po minutách. Vždy jen jednu proměnnou, maximálně dvě. Tělo tak dostane přesně ten podnět, který potřebuješ, a ne obecnou únavu.

Kdy tedy simulaci ano? Maximálně jednu poloviční simulaci 3 až 5 týdnů před hlavním závodem. Vyzkoušíš si tempo, jídlo, boty a hlavu. A pořád máš dost času na regeneraci.

Ještě jedno pravidlo, které hlídám. Žádný běh by neměl být o víc než 10 % delší než tvůj nejdelší běh za posledních 30 dní. A simulace s 8 kilometry běhu uvnitř je pro spoustu lidí přesně takový skok. Právě tam vznikají zranění.

Kdo chce závodit dobře, nepotřebuje každý týden kopírovat závod. Potřebuje strukturu, která ho k závodu dovede čerstvého.

Právě takhle je postavený 12týdenní HYROX Race Prep. Odkaz máš pod videem."""},
     "en": {"yt": "H5ZreonEN58", "sec": 97, "title": "Stop Doing Full HYROX Simulations Every Week",
            "desc": "What to do instead: race-order blocks, overload and at most one half simulation before your race.", "text": """If you do a full HYROX simulation every week, you're training fatigue. Not the race. Let me explain why.

A simulation comes in two versions, and neither works as a regular session. Do it slowly and it gives you nothing. It's just a long, medium hard day. Do it all out and it costs you the same recovery as a race. It eats the quality sessions of the next week. You're always tired and you show up to race day empty.

What do we do instead? Race order blocks. Run, station, run. Short at the start of a build, say 4–5× 3 minutes. 8 weeks later, 5–6× 12 minutes. You build up to race load without racing every week.

The second tool is overload. At the end of a threshold run we add one thing and overload it. For example 5–6× 12.5 meters of heavier sled. Or wall balls on the minute. Always one variable, two at most. Your body gets exactly the stimulus you need, not general fatigue.

So when does a simulation make sense? At most one half simulation 3 to 5 weeks before your main race. You test your pacing, your food, your shoes and your head. And you still have time to recover.

One more rule I watch. No run should be more than 10% longer than your longest run in the last 30 days. A simulation with 8 kilometers of running inside is exactly that kind of jump for a lot of people. That's where injuries happen.

If you want to race well, you don't need to copy the race every week. You need a structure that gets you to race day fresh.

That's exactly how the 12-week HYROX Race Prep is built. Link below."""}},
    {"key": "taper", "prog": "taper", "date": "2026-12-31",
     "cs": {"yt": "97eZ7oxP4HM", "sec": 129, "title": "Poslední 2 týdny před HYROX: nezahoď závod",
            "desc": "Taper, závodní týden den po dni a tři pravidla pacingu na závod.", "text": """Poslední 2 týdny před závodem už kondici nepřidáš. Můžeš ji ale zahodit. Ukážu ti, jak vypadá taper a závodní týden ve Stronger Together.

Taper trvá 7 až 14 dní. Objem jde dolů zhruba na polovinu, ale intenzita zůstává v krátkých ostrých úsecích. To je nejdůležitější věta celého videa. Méně, ale ostře. A nic nového. Žádné nové boty, nový gel ani nový trénink, který jsi viděl na Instagramu.

Proč neodpočívat úplně? Protože různé schopnosti mizí různě rychle. Koordinace a cit pro tempo zmizí za 4 až 7 dní. Svalová vytrvalost za týden až 10 dní. Aerobní kondice vydrží déle. Proto běh v závodním týdnu nevynecháváme.

Jak vypadá závodní týden, když závodíš v sobotu? Pondělí volno, nebo lehká síla. Úterý hodina lehce, třeba po 5 minutách kolo, veslo, SkiErg a běh. Středa ostrost na třetinu objemu, třeba 8–10× 400 metrů s krátkou pauzou. Bez těžkých saní, výpadů a wall balls. Čtvrtek 40 minut lehce. Pátek volno, nebo krátký klus s rovinkami. A nic navíc. Žádná zahrada, žádný golf.

A v závodě tři pravidla. První: první 2 běhy na pocit 5 až 6 z 10. Když se ptáš, jestli neběžíš moc rychle, běžíš moc rychle. Druhé: prvních 200 metrů po každé stanici zklidni, dokud nedokážeš říct krátkou větu. Třetí: agresi dávkuj. Na začátku a na SkiErgu kontrola, na saních naplánované pauzy, uprostřed rytmus. A na farmers carry, výpadech a wall balls pusť, co zbylo.

A pozor na halu. Adrenalin ti zvedne tep o 10 až 15 tepů a GPS v hale nefunguje. Závod proto řídíš dechem a pocitem, ne hodinkami.

Celé 2 týdny před závodem máš hotové v programu HYROX Taper. Den po dni, v aplikaci. Odkaz máš pod videem. A hodně štěstí na startu."""},
     "en": {"yt": "-MGDljkkUTU", "sec": 121, "title": "Last 2 Weeks Before HYROX: Don't Ruin Your Race",
            "desc": "The taper, race week day by day and three pacing rules for race day.", "text": """You can't add fitness in the last 2 weeks before a race. You can throw it away. Here's how taper and race week look at Stronger Together.

A taper lasts 7 to 14 days. Volume drops to about half, but intensity stays, in short, sharp efforts. That's the most important sentence of this video. Less, but sharp. And nothing new. No new shoes, no new gel, no new workout you saw on Instagram.

Why not rest completely? Because different qualities fade at different speeds. Coordination and feel for pace fade in 4 to 7 days. Muscular endurance in a week to 10 days. Aerobic fitness lasts longer. That's why we don't skip running in race week.

What does race week look like with a Saturday race? Monday off, or light strength. Tuesday an easy hour, for example 5 minutes each on the bike, rower, SkiErg and run. Wednesday sharpness at a third of the volume, like 8–10× 400 meters with short rest. No heavy sleds, lunges or wall balls. Thursday 40 minutes easy. Friday off, or a short jog with strides. And nothing extra. No gardening, no golf.

On race day, three rules. One: run the first 2 runs at an effort of 5 to 6 out of 10. If you're asking whether you're going too fast, you're going too fast. Two: settle the first 200 meters after every station, until you can say a short sentence. Three: spend your aggression late. Control at the start and on the SkiErg, planned breaks on the sleds, rhythm in the middle. Then on the farmers carry, lunges and wall balls, let it all out.

And watch out in the hall. Adrenaline raises your heart rate by 10 to 15 beats and GPS doesn't work indoors. You race by breath and feel, not by your watch.

The full 2 weeks before your race are ready in the HYROX Taper program. Day by day, in the app. Link below. And good luck on the start line."""}},
    {"key": "stations", "prog": "raceprep", "date": "2027-01-02",
     "cs": {"yt": "K-NhVC-RpC8", "sec": 98, "title": '8 HYROX stanic: kde ztrácíš nejvíc času',
            "desc": 'Jak projít všech 8 stanic tak, aby ti zbyly nohy na běh: tempo, pauzy a série ke každé stanici.', "text": """Na stanicích se HYROX nevyhrává. Ale prohrát se tam dá hodně. Jsem Láďa ze Stronger Together a ukážu ti, jak projít 8 stanic tak, aby ti zbyly nohy na běh.

Pravidlo číslo 1. Každou stanici končíš tak, abys hned mohl běžet. Ne vyčerpaný na zemi.

SkiErg, 1000 metrů. Je první, takže ho skoro všichni přepálí. Táhni z boků, při každém tahu vydechni a drž tempo, které bys dal dvakrát po sobě.

Sled push a sled pull, 50 metrů. Krátké rychlé kroky, boky nízko. Když musíš zastavit, tak na otočce, ne uprostřed délky. U pullu táhni nohama a lano skládej do vymezeného prostoru.

Burpee broad jumps, 80 metrů. Jeden rytmus bez pauz. Kratší skoky v plynulém tempu jsou rychlejší než dlouhé skoky s odpočinkem.

Veslo, 1000 metrů. Nohy, trup, ruce. Damper 5 až 7 a klidný rytmus.

Farmers carry, 200 metrů. Pauzy si naplánuj předem. Každé položení stojí 3 až 5 sekund.

Sandbag lunges, 100 metrů. Zadní koleno musí při každém kroku k zemi. Pomalejší rytmus bez zastavení je rychlejší než sprinty s pauzami.

A wall balls, 100 opakování. Série si rozhodni před závodem, třeba 25, 25, 20, 15, 15. Pauzy krátké a pořád stejné.

Detail ke každé stanici máš zdarma v našem průvodci stanicemi. Odkaz je pod videem."""},
     "en": {"yt": "cRLNBvue5OM", "sec": 87, "title": '8 HYROX Stations: Where You Lose the Most Time',
            "desc": 'How to get through all 8 stations with legs left for the run: pacing, breaks and sets for each station.', "text": """You don't win HYROX on the stations. But you can lose a lot there. I'm Láďa from Stronger Together, and here's how to get through all 8 stations with legs left for the run.

Rule number 1. Finish every station so you can run straight away. Not lying on the floor.

SkiErg, 1000 meters. It's first, so almost everyone goes out too hard. Pull from the hips, breathe out on every stroke and hold a pace you could repeat twice.

Sled push and sled pull, 50 meters. Short, fast steps, hips low. If you have to stop, stop at the turn, never in the middle of a length. On the pull, use your legs and keep the rope in its box.

Burpee broad jumps, 80 meters. One rhythm, no breaks. Shorter jumps at a steady pace beat long jumps with rests.

Rowing, 1000 meters. Legs, body, arms. Damper 5 to 7 and a calm rhythm.

Farmers carry, 200 meters. Plan your breaks before the race. Every put-down costs you 3 to 5 seconds.

Sandbag lunges, 100 meters. Your back knee has to touch the floor on every rep. A slower rhythm without stopping beats sprints with rests.

And wall balls, 100 reps. Decide your sets before the race, for example 25, 25, 20, 15, 15. Short rests, always the same.

The full breakdown of every station is in our free station guide. Link below."""}},
]

C = {
    "cs": dict(
        title="HYROX videa: programming, tempo a taper | STR2G",
        desc="Krátká videa o tom, jak stavíme HYROX trénink ve Stronger Together: priority, zóny, běh pod únavou, simulace a taper. Každé do 3 minut.",
        eyebrow="Stronger Together · videa", h1=("HYROX", "videa"),
        lead="Krátce a k věci: jak stavím HYROX programming a proč. Každé video do 3 minut. Nový díl každé ráno v 7:00.",
        play="Přehrát video", transcript="Přepis videa", prog_btn="Program k videu", yt="Na YouTube",
        soon_h="Připravujeme", soon_eb="Další díly", soon="vyjde", consent="Video se načte z YouTube až po kliknutí.", sub="Odebírat na YouTube",
        locale="cs_CZ", home="/cs/", other="Videos in English", other_url="/videos/",
        months=["", "1.", "2.", "3.", "4.", "5.", "6.", "7.", "8.", "9.", "10.", "11.", "12."]),
    "en": dict(
        title="HYROX Videos: Programming, Pacing and Taper | STR2G",
        desc="Short videos on how we build HYROX training at Stronger Together: priorities, zones, compromised running, simulations and taper. Each under 3 minutes.",
        eyebrow="Stronger Together · videos", h1=("HYROX", "videos"),
        lead="Short and to the point: how I build HYROX programming and why. Every video under 3 minutes. A new one every morning at 7:00 CET.",
        play="Play video", transcript="Transcript", prog_btn="Program for this video", yt="On YouTube",
        soon_h="Coming up", soon_eb="Next episodes", soon="out", consent="The video loads from YouTube only after you click.", sub="Subscribe on YouTube",
        locale="en_US", home="/", other="Videa česky", other_url="/cs/videa/",
        months=["", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]),
}


def _date(lang, iso):
    y, m, d = (int(x) for x in iso.split("-"))
    return f"{d}. {m}. {y}" if lang == "cs" else f"{C['en']['months'][m]} {d}, {y}"


def _dur(sec):
    return f"PT{sec // 60}M{sec % 60}S"


def _mmss(sec):
    return f"{sec // 60}:{sec % 60:02d}"


def live(lang):
    return [v for v in VIDEOS if v[lang]["yt"]]


def page(lang, parts):
    tracking, style, fonts, verify, icons = parts
    c = C[lang]
    url = BASE + URLS[lang]
    home = c["home"]
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{p}">' for l, p in URLS.items()) + f'<link rel="alternate" hreflang="x-default" href="{BASE}{URLS["en"]}">'
    vids = live(lang)
    ld_items = []
    cards = []
    for i, v in enumerate(vids, 1):
        x = v[lang]
        yid = x["yt"]
        purl = PSLUGS[v["prog"]][lang]
        pname = T[lang]["names"].get(v["prog"]) or programs.__dict__.get("NAMES", {}).get(v["prog"]) or v["prog"]
        ld_items.append({"@type": "VideoObject", "@id": f"{url}#{v['key']}", "name": x["title"], "description": x["desc"],
                         "thumbnailUrl": [f"https://i.ytimg.com/vi/{yid}/maxresdefault.jpg", f"https://i.ytimg.com/vi/{yid}/hqdefault.jpg"],
                         "uploadDate": v["date"] + "T07:00:00+01:00", "duration": _dur(x["sec"]), "inLanguage": lang,
                         "embedUrl": f"https://www.youtube.com/embed/{yid}", "url": f"https://www.youtube.com/watch?v={yid}",
                         "author": {"@type": "Person", "@id": "https://www.ladislavsuchanek.cz/#person", "name": "Ladislav Suchánek"},
                         "publisher": {"@id": BASE + "/#org"}})
        paras = "".join(f"<p>{escape(p)}</p>" for p in x["text"].split("\n\n") if p.strip())
        tr = f'<details class="vd-tr"><summary>{escape(c["transcript"])}</summary>{paras}</details>' if paras else ""
        cards.append(f'''<article class="vd" id="{v['key']}">
  <button type="button" class="vd-play" data-yt="{yid}" aria-label="{escape(c["play"])}: {escape(x["title"])}">
    <img src="https://i.ytimg.com/vi/{yid}/hqdefault.jpg" alt="" loading="{'eager' if i == 1 else 'lazy'}" width="480" height="360">
    <span class="vd-btn" aria-hidden="true"></span><span class="vd-len">{_mmss(x["sec"])}</span>
  </button>
  <div class="vd-body">
    <p class="vd-meta">{i:02d} · {escape(_date(lang, v["date"]))}</p>
    <h2 class="vd-h">{escape(x["title"])}</h2>
    <p class="vd-d">{escape(x["desc"])}</p>
    <div class="cta-row"><a class="btn btn-gold" href="{purl}">{escape(c["prog_btn"])}: {escape(pname)}</a><a class="btn btn-ghost" href="https://www.youtube.com/watch?v={yid}" target="_blank" rel="noopener">{escape(c["yt"])}</a></div>
    {tr}
  </div>
</article>''')
    soon = [v for v in VIDEOS if not v[lang]["yt"]]
    soon_html = ""
    if soon:
        lis = "".join(f'<li><span class="vd-sd">{escape(_date(lang, v["date"]))}</span> {escape(v[lang]["title"])}</li>' for v in soon)
        soon_html = f'<section><div class="wrap">{shead(c["soon_eb"], escape(c["soon_h"]))}<ul class="vd-soon">{lis}</ul></div></section>'
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "STR2G HYROX", "item": BASE + home},
            {"@type": "ListItem", "position": 2, "name": " ".join(c["h1"]), "item": url}]},
        {"@type": "CollectionPage", "@id": url, "url": url, "name": c["title"].split(" | ")[0], "description": c["desc"], "inLanguage": lang,
         "isPartOf": {"@id": BASE + "/#web"}, "hasPart": [{"@id": f"{url}#{v['key']}"} for v in vids]},
    ] + ld_items}
    net = "".join(f'<li><a href="{h}" target="_blank" rel="noopener"><b>{escape(t)}</b></a></li>' for h, t in NET[lang])
    progs = programs.footer_programs(lang)
    priv = "/cs/ochrana-osobnich-udaju/" if lang == "cs" else "/privacy/"
    u = T[lang]["ui"]
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
{tracking}
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(c["title"])}</title>
<meta name="description" content="{escape(c["desc"])}">
<meta name="robots" content="index,follow,max-image-preview:large,max-video-preview:-1">
<meta name="theme-color" content="#050505">
{verify}
<link rel="canonical" href="{url}">
{alt}
<meta property="og:type" content="website">
<meta property="og:locale" content="{c["locale"]}">
<meta property="og:site_name" content="STR2G HYROX">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{escape(c["title"])}">
<meta property="og:description" content="{escape(c["desc"])}">
<meta property="og:image" content="{f"https://i.ytimg.com/vi/{vids[0][lang]['yt']}/maxresdefault.jpg" if vids else BASE + "/img/lada-ria-finish-line.jpg"}">
<meta name="twitter:card" content="summary_large_image">
{icons}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{fonts}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{style}</style>
<style>
.vd-list{{display:grid;gap:56px}}
.vd{{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:36px;align-items:start}}
.vd-play,.vd-frame{{position:relative;display:block;width:100%;aspect-ratio:16/9;border:1px solid var(--line);background:#0F0F0E;padding:0;cursor:pointer;overflow:hidden}}
.vd-play img{{width:100%;height:100%;object-fit:cover;display:block;opacity:.92;transition:opacity .2s}}
.vd-play:hover img{{opacity:1}}
.vd-btn{{position:absolute;left:50%;top:50%;width:76px;height:76px;margin:-38px 0 0 -38px;background:var(--accent)}}
.vd-btn::after{{content:"";position:absolute;left:30px;top:22px;border-style:solid;border-width:16px 0 16px 26px;border-color:transparent transparent transparent #050505}}
.vd-len{{position:absolute;right:10px;bottom:10px;background:#050505;color:#fff;font-family:var(--mono);font-size:12px;padding:3px 7px}}
.vd-frame iframe{{position:absolute;inset:0;width:100%;height:100%;border:0}}
.vd-meta{{font-family:var(--mono);font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--accent);margin:0 0 10px}}
.vd-h{{font-family:var(--display);font-weight:900;font-style:italic;text-transform:uppercase;font-size:clamp(30px,4vw,42px);line-height:.95;margin:0 0 14px}}
.vd-d{{color:var(--muted);font-size:17px;line-height:1.55;margin:0 0 20px}}
.vd .cta-row{{flex-wrap:wrap;gap:12px}}
.vd-tr{{margin-top:22px;border-top:1px solid var(--line);padding-top:14px}}
.vd-tr summary{{cursor:pointer;font-family:var(--mono);font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--fg)}}
.vd-tr p{{color:var(--muted);font-size:15px;line-height:1.6}}
.vd-note{{font-family:var(--mono);font-size:12px;color:var(--muted);margin-top:28px}}
.vd-soon{{list-style:none;margin:0;padding:0;display:grid;gap:12px}}
.vd-soon li{{font-size:18px;color:var(--fg);border:1px solid var(--line);background:#0F0F0E;padding:16px 20px}}
.vd-sd{{font-family:var(--mono);font-size:12px;letter-spacing:.12em;color:var(--accent);margin-right:12px}}
@media (max-width:860px){{.vd{{grid-template-columns:1fr;gap:20px}}}}
</style>
</head>
<body>

<nav class="nav" aria-label="Main">
  <div class="wrap">
    <a class="logo" href="{home}" aria-label="STR2G HYROX"><img class="mark" src="/favicon.svg?v=2" alt="" width="34" height="34"><b>STR<span class="gold">2</span>G</b></a>
    <div class="navlinks">
      <a class="txt" href="{c["other_url"]}">{escape(c["other"])}</a>
      <a class="btn btn-gold" href="{home}#programs">{u["programs"]}</a>
    </div>
  </div>
</nav>

<header class="hero lp-hero" id="top">
  <img class="hero-img" src="/img/lada-ria-finish-line.webp" alt="" fetchpriority="high">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="{home}">STR2G HYROX</a><span aria-hidden="true">/</span><span>{escape(" ".join(c["h1"]))}</span></nav>
    <p class="eyebrow">{escape(c["eyebrow"])}</p>
    <h1 class="display">{escape(c["h1"][0])} <span class="gold">{escape(c["h1"][1])}</span></h1>
    <p class="lead">{escape(c["lead"])}</p>
  </div>
</header>

<section>
  <div class="wrap">
    <div class="vd-list">{"".join(cards)}</div>
    <div class="cta-row" style="margin-top:40px"><a class="btn btn-gold" href="https://www.youtube.com/@22segge_coach?sub_confirmation=1" target="_blank" rel="noopener">{escape(c["sub"])}</a></div>
    <p class="vd-note">{escape(c["consent"])}</p>
  </div>
</section>
{soon_html}
<footer>
  <div class="wrap">
    {progs}
    <nav class="net" aria-label="STR2G"><p class="net-h">STR2G</p><ul>{net}</ul></nav>
    {partner_html(lang)}
    <div class="links">
      <a href="https://instagram.com/22segge_coach" target="_blank" rel="noopener">@22segge_coach</a>
      <a href="https://www.youtube.com/@22segge_coach" target="_blank" rel="noopener">YouTube</a>
      <a href="https://instagram.com/riahrusovskaofficial" target="_blank" rel="noopener">@riahrusovskaofficial</a>
      <a href="{priv}">{"Ochrana osobních údajů" if lang == "cs" else "Privacy policy"}</a>
      <a href="#" onclick="str2gConsentReset();return false;">Cookies</a>
    </div>
  </div>
</footer>
<script>
document.querySelectorAll('.vd-play').forEach(function(b){{b.addEventListener('click',function(){{
  var id=b.getAttribute('data-yt'),d=document.createElement('div');d.className='vd-frame';
  d.innerHTML='<iframe src="https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&rel=0" title="YouTube" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>';
  b.replaceWith(d);
}});}});
</script>
</body>
</html>
'''


def build(root, parts):
    out = {}
    for lang, path in URLS.items():
        if not live(lang):
            continue
        f = root / path.strip("/") / "index.html"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(page(lang, parts), encoding="utf-8")
        out[lang] = BASE + path
    print(f"videos: {len(out)} pages, {len(live('cs'))} CZ + {len(live('en'))} EN videos live")
    return out


# Karta s videem na strankach programu a na CZ landing page „HYROX treninkovy plan“ (jen cs a en)
PROG_VIDEO = {"running": "roxzone", "raceprep": "simulations", "taper": "taper", "plan": "programming"}
CARD_T = {"cs": ("Video k tématu", "Přehrát video"), "en": ("Watch the video", "Play video")}


def prog_card(lang, pid):
    key = PROG_VIDEO.get(pid)
    if lang not in URLS or not key:
        return ""
    v = next((x for x in VIDEOS if x["key"] == key), None)
    if not v or not v[lang]["yt"]:
        return ""
    x = v[lang]
    eb, btn = CARD_T[lang]
    href = f"{URLS[lang]}#{key}"
    return f'''
<section id="video">
  <div class="wrap">
    <a href="{href}" style="display:grid;grid-template-columns:minmax(0,320px) minmax(0,1fr);gap:28px;align-items:center;text-decoration:none;color:inherit;border:1px solid var(--line);background:var(--panel);padding:20px">
      <span style="position:relative;display:block;aspect-ratio:16/9;overflow:hidden;background:#000"><img src="https://i.ytimg.com/vi/{x["yt"]}/hqdefault.jpg" alt="" loading="lazy" width="480" height="360" style="width:100%;height:100%;object-fit:cover;display:block"><span aria-hidden="true" style="position:absolute;left:50%;top:50%;width:56px;height:56px;margin:-28px 0 0 -28px;background:var(--accent,#C9A950)"></span><span aria-hidden="true" style="position:absolute;left:50%;top:50%;margin:-12px 0 0 -6px;border-style:solid;border-width:12px 0 12px 20px;border-color:transparent transparent transparent #050505"></span></span>
      <span><span class="eyebrow" style="display:block">{escape(eb)} · {_mmss(x["sec"])}</span><strong style="display:block;font-size:1.35rem;line-height:1.25;margin:8px 0 10px">{escape(x["title"])}</strong><span style="display:block;color:var(--muted)">{escape(x["desc"])}</span><span style="display:inline-block;margin-top:14px;color:var(--accent,#C9A950);font-weight:700">{escape(btn)} →</span></span>
    </a>
  </div>
</section>
<style>@media(max-width:700px){{#video a{{grid-template-columns:1fr!important}}}}</style>
'''
