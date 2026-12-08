"""Články – slovenčina. Texty a slugy; šablóna je v i18n/clanky.py."""
HUB = "/sk/clanky/"
LOCALE = "sk_SK"
UI = dict(
    articles="Články", all_articles="Všetky články", hyrox_programs="HYROX programy", programs="Programy",
    store="Obchod", buy="Kúpiť", details="Detail", kind="12 týždňov · {d} {dw} v týždni · cca {m} min",
    days=lambda d: "dni" if d < 5 else "dní", one_time="jednorazovo",
    note="12 týždňov v aplikácii Strong Coach. Jednorazová platba kartou priamo na str2g.com, žiadne predplatné.",
    all_programs="Všetky programy", read_more=("Čítaj ďalej", "Ďalšie články"), crumbs="Navigácia", nav="Hlavná",
    hx_eyebrow="Naša hlavná disciplína", hx_h=("Hlavne robíme", "HYROX."),
    hx_lead="Sami ho pretekáme a väčšina našich športovcov trénuje práve naň. Ak váhaš, ktorým formátom začať, HYROX je najdostupnejší štart: jasné pravidlá, preteky po celej Európe a tréning, ktorý sa dá postaviť popri práci.",
    plan="HYROX tréningový plán", coach="Online HYROX tréner",
    disc="STR2G nie je oficiálnym partnerom ATHX, XENOM ani CrossFit. Názvy pretekov používame len na opis toho, na čo programy pripravujú.",
    privacy=("/cs/ochrana-osobnich-udaju/", "Ochrana osobných údajov"),
    hub_title="Články: HYROX, ATHX, XENOM a CrossFit tréning | STR2G",
    hub_desc="Články o hybridných fitness pretekoch od trénerov STR2G: HYROX, ATHX, XENOM a CrossFit. Formáty, porovnania a ako sa na ne pripraviť.",
    hub_h=("Tréning na preteky", "bez omáčky."),
    hub_lead="Hlavne HYROX, ale aj ATHX, XENOM a CrossFit. Ako preteky vyzerajú, kde sa stráca čas a body a ako sa na ne pripraviť.",
    hub_start="Začni HYROXom", hub_more="Ďalšie formáty", hub_progs=("12-týždňové programy", "ATHX, XENOM a CrossFit"),
    hub_pay="Jednorazová platba kartou priamo na str2g.com.",
    sg="HYROX sprievodca stanicami", sg_d="Všetkých osem HYROX staníc: technika, chyby, tempo a tréningy.",
    plan_d="Ako postaviť tréning na HYROX: beh, sila, stanice a práca pod únavou.",
    coach_d="Individuálny 1:1 koučing: plán len pre teba a priamy kontakt s trénerom.",
    sf_h="Články k programom",
)
SHORT = {
    "athx-basic": "Prvý ATHX alebo prechod z bežného fitka. Sila, kondícia a MetCon popri práci.",
    "athx-advanced": "Máš základ. Ťažšie váhy, dlhšia vytrvalosť, rýchlejšie MetCony pod únavou.",
    "athx-competitor": "Pre pretekárov, ktorí chcú bojovať o umiestnenie. Silový cyklus, tempo, simulácie.",
    "xenom-basic": "Technika trhu a prehodenia, gymnastické progresie a motor. Základy pre všetkých desať disciplín.",
    "xenom-advanced": "Crossfitový základ máš. Ťažšia činka, viac gymnastiky, motor na oba dni.",
    "xenom-competitor": "Všetkých desať eventov, simulácie pretekových dní a regenerácia medzi nimi.",
    "cf-basic": "Začínaš alebo sa vraciaš. Sila, technika a kondícia. Žiadne náhodné WODy.",
    "cf-advanced": "Trénuješ pravidelne a chceš robiť tréningy na RX. Skilly, váhy, motor.",
    "cf-competitor": "Objem a intenzita na súťaž. Vzpieranie pod únavou a súťažné dni.",
}
HY = [("STR2G HYROX Basic", "Začni poriadne, nie náhodne. Mesačný program."),
      ("12-týždňový HYROX Advanced", "Kompletná príprava na prvé preteky."),
      ("STR2G HYROX Competitor", "Pretekáš. Teraz rýchlejšie.")]

A = {}

A["athx"] = dict(
    draft=False, slug="/sk/clanky/athx-co-to-je/", date="2026-12-09",
    title="ATHX: čo to je, ako preteky prebiehajú a ako sa na ne pripraviť | STR2G",
    desc="ATHX vysvetlené jednoducho: tri testy (sila, vytrvalosť, MetCon X), kategórie, bodovanie a ako na ATHX trénovať 12 týždňov. Od trénerov, ktorí pretekajú.",
    eyebrow="ATHX", h1=("ATHX", "Sila, motor a MetCon v jednom dni."),
    nav="Čo je ATHX",
    lead="ATHX sú nové hybridné preteky, o ktorých sa za posledný rok hovorí skoro v každom boxe. Na rozdiel od HYROXu to nie sú jedny dlhé preteky od štartu do cieľa. Sú to tri samostatné testy v jednom dni a každý meria niečo iné.",
    sections=[
        ("Ako preteky vyzerajú", """<p class="lp-p">Celý deň je rozdelený do zón. Medzi testami máš čas na rozcvičenie, jedlo a regeneráciu, takže každú časť ideš naplno. Hodnotia sa tri veci:</p>
<table class="lp-table"><thead><tr><th>Test</th><th>Čo meria</th><th>Ako to zhruba vyzerá</th></tr></thead><tbody>
<tr><td>Strength</td><td>Maximálnu silu</td><td>Ťažké základné cviky na maximum (tlak, drep, mŕtvy ťah) v časovom okne</td></tr>
<tr><td>Endurance</td><td>Motor a tempo</td><td>Striedanie behu a vesla na čo najdlhšiu vzdialenosť v limite</td></tr>
<tr><td>MetCon X</td><td>Prácu pod únavou</td><td>Kombinácia SkiErgu, nosenia, box jump overs, výpadov a burpee broad jumps na čas</td></tr>
</tbody></table>
<p class="lp-p">Preteká sa jednotlivo aj vo dvojiciach a v niekoľkých kategóriách (Lite, ATHX, Pro), ktoré sa líšia váhami a vzdialenosťami. Konkrétne cviky a váhy sa medzi sezónami menia. Aktuálne pravidlá nájdeš vždy na RULES:athx.</p>"""),
        ("Čo z toho plynie pre tréning", """<p class="lp-p">ATHX trestá slabé miesto. Môžeš mať skvelý motor, ale keď nemáš silu, stratíš body hneď v prvej zóne. A naopak: silák, ktorý nevie bežať, sa v Endurance trápi 20 minút.</p>
<ul class="lp-list">
<li><b>Sila nie je doplnok.</b> Drep, mŕtvy ťah a tlak musíš trénovať v cykloch a postupne zvyšovať váhu až k testu maxima.</li>
<li><b>Motor na prahu.</b> Beh a veslo v tempe, ktoré vydržíš dvadsať minút. Nie šprint, nie pohodový výklus.</li>
<li><b>MetCon pod únavou.</b> Nosenie, výpady a skoky po ťažkej práci. Tu sa učíš nerozbiť techniku, keď to bolí.</li>
<li><b>Regenerácia medzi zónami.</b> Na pretekoch ideš tri testy za deň. Musíš vedieť rýchlo schladiť, najesť sa a znova sa naštartovať.</li>
</ul>"""),
        ("Najčastejšie chyby", """<ul class="lp-list">
<li><b>Trénovať len kondíciu.</b> Ľudia z HYROXu prídu s dobrým motorom a v silovej zóne nechajú väčšinu bodov.</li>
<li><b>Maximum prvýkrát až na pretekoch.</b> Test maxima si musíš vyskúšať v tréningu, vrátane rozcvičenia a skokov vo váhe.</li>
<li><b>Rozbehnúť Endurance príliš rýchlo.</b> Prvých päť minút ťa nesie adrenalín, posledných päť rozhoduje.</li>
<li><b>Náhodné WODy namiesto plánu.</b> Ťažký tréning každý deň neznamená, že sa zlepšuješ.</li>
</ul>"""),
        ("Ako vyzerá 12 týždňov prípravy", """<ol class="lp-steps">
<li><b>Týždne 1–4: základ.</b> Technika hlavných cvikov, aeróbny objem, MetCony v kontrolovanom tempe.</li>
<li><b>Týždne 5–8: záťaž.</b> Ťažší silový blok, intervaly na prahu, dlhšie MetCony pod únavou.</li>
<li><b>Týždne 9–11: špecifiká.</b> Simulácie jednotlivých zón a potom celého dňa. Ladíš tempo a jedlo medzi zónami.</li>
<li><b>Týždeň 12: vyladenie.</b> Menej objemu, test maxím a čerstvé nohy na štart.</li>
</ol>
<p class="lp-p">Koľko dní v týždni? Na prvé preteky stačia štyri. Keď chceš bojovať o umiestnenie, počítaj s piatimi až šiestimi.</p>"""),
    ],
    picks=["athx-basic", "athx-advanced", "athx-competitor"],
    picks_h="Programy na ATHX",
    faq=[
        ("Čo je ATHX?", "Hybridné fitness preteky, ktoré v jednom dni testujú maximálnu silu, vytrvalosť (beh a veslo) a MetCon X, teda prácu pod únavou. Preteká sa jednotlivo aj vo dvojiciach."),
        ("Zvládnem ATHX ako začiatočník?", "Áno. Kategória Lite má ľahšie váhy a jednoduchšie varianty cvikov. Potrebuješ základ v drepe, mŕtvom ťahu a tlaku a kondíciu na zhruba dvadsať minút práce."),
        ("Ako dlho sa na ATHX pripravovať?", "Na prvé preteky počítaj zhruba s 12 týždňami štruktúrovaného tréningu štyrikrát týždenne. Ak už trénuješ HYROX alebo CrossFit, staviaš na tom, čo máš."),
        ("Môžem na ATHX trénovať v bežnom fitku?", "Väčšinou áno. Potrebuješ činku, bežecký pás alebo vonku, veslo a ideálne SkiErg. Keď ti niečo chýba, poradíme náhradu."),
    ],
    related=["athx-vs-hyrox", "prehled", "xenom"],
)

A["athx-vs-hyrox"] = dict(
    draft=False, slug="/sk/clanky/athx-vs-hyrox/", date="2026-12-09",
    title="ATHX vs. HYROX: rozdiely v pretekoch aj tréningu a čím začať | STR2G",
    desc="ATHX, alebo HYROX? Porovnanie formátu, sily, behu a tréningu od HYROX trénerov. Kedy má zmysel prejsť na ATHX a ako spojiť prípravu na oboje.",
    eyebrow="Porovnanie", h1=("ATHX vs. HYROX", "Podobné na pohľad. Iné v detaile."),
    nav="ATHX vs. HYROX",
    lead="Často sa pýtate, či skúsiť ATHX, keď už robíte HYROX. Krátka odpoveď: pokojne, ale priprav sa na iný druh bolesti. HYROX sú jedny dlhé preteky v kuse. ATHX sú tri kratšie testy a jeden z nich je čistá sila.",
    sections=[
        ("Hlavné rozdiely", """<table class="lp-table"><thead><tr><th></th><th>HYROX</th><th>ATHX</th></tr></thead><tbody>
<tr><td>Formát</td><td>8 × 1 km behu + 8 staníc v kuse</td><td>3 samostatné testy v jednom dni</td></tr>
<tr><td>Dĺžka</td><td>Zhruba 60–120 min bez prestávky</td><td>Kratšie testy, medzi nimi prestávka</td></tr>
<tr><td>Sila</td><td>Silová vytrvalosť (sane, výpady, wall balls)</td><td>Maximálna sila na činke + MetCon</td></tr>
<tr><td>Beh</td><td>8 km, rozhoduje</td><td>Súčasť vytrvalostnej zóny spolu s veslom</td></tr>
<tr><td>Výsledok</td><td>Celkový čas</td><td>Body za každý test</td></tr>
<tr><td>Dostupnosť</td><td>Preteky po celej Európe</td><td>Zatiaľ hlavne v zahraničí</td></tr>
</tbody></table>"""),
        ("Čo si z HYROXu odnesieš", """<ul class="lp-list">
<li><b>Motor.</b> Beh a veslo v tempe vieš. Vo vytrvalostnej zóne budeš mať náskok.</li>
<li><b>Prácu pod únavou.</b> SkiErg, nosenie, výpady, burpee broad jumps. Pohyby z MetConu X poznáš.</li>
<li><b>Hlavu.</b> Vieš si rozložiť sily a nepanikáriť, keď to začne bolieť.</li>
</ul>"""),
        ("Čo budeš musieť dohnať", """<ul class="lp-list">
<li><b>Maximálnu silu.</b> HYROX ťa nenaučí zdvihnúť ťažký drep alebo mŕtvy ťah na maximum. Toto chce samostatný silový blok.</li>
<li><b>Techniku na činke.</b> Na maximálnej váhe rozhoduje technika. Kto ju nemá, riskuje neplatný pokus alebo zranenie.</li>
<li><b>Reštart po prestávke.</b> V HYROXe ideš v kuse. V ATHX musíš po prestávke znova naštartovať výkon.</li>
</ul>"""),
        ("Môžem trénovať na oboje?", """<p class="lp-p">Áno a dáva to zmysel. Silový základ ti pomôže aj na saniach v HYROXe. Len sa rozhodni, ktoré preteky sú tie hlavné, a podľa nich postav posledných 8–12 týždňov. Dvoje hlavné preteky v jednom bloku znamenajú, že ani jedny nebudú naplno.</p>
<p class="lp-p">Náš tip: ak s hybridnými pretekmi začínaš, choď najprv na HYROX. Je dostupnejší, pretekov je viac a pravidlá sú jasné. ATHX pridaj, až budeš mať základ.</p>"""),
    ],
    picks=["athx-basic", "athx-advanced", "athx-competitor"],
    picks_h="Programy na ATHX",
    faq=[
        ("Je ATHX ťažšie ako HYROX?", "Nie je ťažšie, je iné. HYROX viac preverí vytrvalosť a beh, ATHX maximálnu silu a schopnosť podať výkon niekoľkokrát za deň."),
        ("Pomôže mi tréning na HYROX na ATHX?", "Vo vytrvalostnej zóne a v MetCone áno. Maximálnu silu na činke si ale musíš natrénovať zvlášť."),
        ("Čím začať, ATHX, alebo HYROX?", "Keď začínaš, odporúčame HYROX. Pretekov je viac, sú bližšie a dajú ti základ, na ktorom potom ATHX postavíš."),
    ],
    related=["athx", "prehled", "crossfit"],
)

A["xenom"] = dict(
    draft=False, slug="/sk/clanky/xenom-desatboj-fitness/", date="2026-12-09",
    title="XENOM: desaťboj fitness. Formát, disciplíny a ako sa pripraviť | STR2G",
    desc="XENOM vysvetlený po slovensky: desať disciplín za dva dni, bodovanie, kategórie a ako na XENOM trénovať. Vzpieranie, gymnastika a motor v jednom pláne.",
    eyebrow="XENOM", h1=("XENOM", "Desať disciplín. Dva dni. Žiadne schovávanie."),
    nav="Čo je XENOM",
    lead="XENOM si hovorí desaťboj fitness. A sedí to. Za dva dni prejdeš desať testov od maximálneho trhu cez gymnastiku až po dlhý ski a beh. Tu nevyhrá ten, kto je najlepší v jednej veci. Vyhrá ten, kto nemá dieru.",
    sections=[
        ("Ako preteky vyzerajú", """<p class="lp-p">Desať testov je rozdelených do dvoch dní. Každý test má referenčný výkon za 1000 bodov. Keď ho prekonáš, dostaneš viac, keď nedosiahneš, menej. Nakoniec sa body sčítajú.</p>
<table class="lp-table"><thead><tr><th>Čo sa testuje</th><th>Príklad z doterajších pretekov</th></tr></thead><tbody>
<tr><td>Maximálna sila a technika</td><td>Maximum v trhu, rebrík v prehodení</td></tr>
<tr><td>Gymnastika</td><td>Wall walky, šplh, toes to bar, muscle-upy, stojky</td></tr>
<tr><td>Krátky motor</td><td>Maximum kalórií na Echo Bike za 60 sekúnd</td></tr>
<tr><td>Dlhý motor</td><td>2 km na SkiErgu + 3 km behu bez prestávky</td></tr>
<tr><td>Práca s činkou pod únavou</td><td>Barbell cycling: mŕtve ťahy, drepy, nadhody, thrustery</td></tr>
</tbody></table>
<p class="lp-p">Okrem elitnej kategórie je tu aj Foundations, teda škálovaná verzia pre tých, ktorí idú pretekať prvýkrát, a jednodňové varianty s piatimi testami. Konkrétne disciplíny sa môžu medzi pretekmi meniť. Aktuálne pravidlá nájdeš na RULES:xenom.</p>"""),
        ("Pre koho je XENOM", """<ul class="lp-list">
<li><b>Pre crossfiterov,</b> ktorí chcú preteky s jasnými pravidlami a bodovaním.</li>
<li><b>Pre HYROX pretekárov,</b> ktorí majú motor a chcú pridať činku a gymnastiku. Počítaj ale s tým, že tu sa boduje aj za skill.</li>
<li><b>Pre všestranných športovcov,</b> ktorí nechcú byť najlepší v jednej veci, ale dobrí vo všetkom.</li>
</ul>"""),
        ("Kde sa strácajú body", """<ul class="lp-list">
<li><b>Chýbajúci skill.</b> Keď nemáš muscle-up alebo stojku, celá disciplína je pre teba skoro nula. Skilly sa stavajú mesiace, nie dva týždne pred pretekmi.</li>
<li><b>Slabá technika trhu a prehodenia.</b> Na maxime ani v rebríku pod únavou sa to neschová.</li>
<li><b>Rozbitý druhý deň.</b> Kto ide prvý deň cez limit, druhý deň nemá z čoho brať. Regenerácia medzi dňami je súčasť prípravy.</li>
<li><b>Dlhý motor.</b> Ľudia z CrossFitu často podcenia ski a beh. 2 km + 3 km je poriadna vytrvalostná práca.</li>
</ul>"""),
        ("Ako sa pripraviť za 12 týždňov", """<ol class="lp-steps">
<li><b>Skilly každý týždeň.</b> Gymnastické progresie od wall walku cez toes to bar po muscle-upy. Krátko, ale často.</li>
<li><b>Vzpieranie v dvoch stopách.</b> Technika s ľahkou činkou a silový blok na trh a prehodenie.</li>
<li><b>Motor v dvoch dĺžkach.</b> Krátke intervaly na Echo Bike a SkiErgu a dlhší ski a beh v tempe.</li>
<li><b>Simulácia dvoch dní.</b> Posledných pár týždňov skúšaš celé pretekové dni za sebou, vrátane jedla a regenerácie.</li>
</ol>"""),
    ],
    picks=["xenom-basic", "xenom-advanced", "xenom-competitor"],
    picks_h="Programy na XENOM",
    faq=[
        ("Čo je XENOM?", "Fitness preteky, ktorým sa hovorí desaťboj fitness. Desať testov za dva dni: vzpieranie, gymnastika, krátky aj dlhý motor a kombinované workouty. Každý test sa boduje zvlášť."),
        ("Zvládnem XENOM bez muscle-upov?", "V škálovanej kategórii Foundations áno. V elitnej kategórii bez nich v niekoľkých disciplínach prídeš o väčšinu bodov."),
        ("Ako sa XENOM líši od CrossFit súťaže?", "Formát je pevne daný a disciplíny pokrývajú všetky oblasti. Bodovanie je postavené na referenčných výkonoch, nie na poradí v jednotlivých workoutoch."),
        ("Ako dlho sa na XENOM pripravovať?", "Na prvé preteky zhruba 12 týždňov štruktúrovaného tréningu. Skilly ako muscle-up alebo stojku ale stavaj dlhodobo."),
    ],
    related=["xenom-z-hyroxu", "crossfit", "prehled"],
)

A["xenom-z-hyroxu"] = dict(
    draft=False, slug="/sk/clanky/z-hyroxu-na-xenom/", date="2026-12-09",
    title="Z HYROXu na XENOM: čo máš, čo ti chýba a ako to dohnať | STR2G",
    desc="Prechádzaš z HYROXu na XENOM? Čo ti z HYROX tréningu zostane, kde budeš strácať body (vzpieranie, gymnastika) a ako postaviť prípravu, aby si sa nerozbil.",
    eyebrow="XENOM pre HYROX pretekárov", h1=("Z HYROXu na XENOM", "Motor máš. Teraz skill."),
    nav="Z HYROXu na XENOM",
    lead="Veľa HYROX pretekárov sa teraz pozerá po XENOMe. Dáva to zmysel: motor a hlava z HYROXu sa hodia. Lenže XENOM boduje aj veci, ktoré na HYROXe nepotrebuješ, a práve tam sa najviac stráca.",
    sections=[
        ("Čo si z HYROXu prinesieš", """<ul class="lp-list">
<li><b>Dlhý motor.</b> Disciplína so SkiErgom a behom je tvoje ihrisko.</li>
<li><b>Prácu pod únavou.</b> Vieš dýchať a udržať tempo, keď to bolí.</li>
<li><b>Silovú vytrvalosť.</b> Nohy a stred tela zo saní a výpadov sa hodia aj k činke.</li>
<li><b>Tempo.</b> Vieš, že preteky sa nevyhrávajú v prvej minúte.</li>
</ul>"""),
        ("Kde budeš strácať", """<ul class="lp-list">
<li><b>Vzpieranie.</b> Trh a prehodenie sú technika. Silou to neuhráš.</li>
<li><b>Gymnastika.</b> Muscle-upy, stojky, šplh, toes to bar. Na HYROXe nič z toho nepotrebuješ, tu sú to celé disciplíny.</li>
<li><b>Krátka maximálna intenzita.</b> 60 sekúnd na Echo Bike naplno je iný šport ako hodina v tempe.</li>
<li><b>Dva dni.</b> HYROX sú jedny preteky. XENOM chce výkon dva dni po sebe.</li>
</ul>"""),
        ("Ako upraviť tréning", """<p class="lp-p">Nehádž HYROX tréning do koša. Uberieš bežecký objem a uvoľnený čas dáš skillom a činke.</p>
<ol class="lp-steps">
<li><b>Skill na začiatok tréningu.</b> 15–20 minút gymnastiky alebo vzpierania, kým si čerstvý. Pod únavou sa techniku nenaučíš.</li>
<li><b>Beh na dva až tri tréningy týždenne.</b> Motor si udržíš. Viac času dáš tomu, čo ti chýba.</li>
<li><b>Krátke intervaly na maximum.</b> Echo Bike a SkiErg na 30–60 sekúnd s dlhou prestávkou.</li>
<li><b>Simulácia dvoch dní.</b> V druhej polovici prípravy skús dva ťažké dni po sebe a sleduj, ako sa zotavíš.</li>
</ol>"""),
        ("Realistické očakávania", """<p class="lp-p">Keď nemáš muscle-up, za 12 týždňov ho možno dáš, možno nie. Záleží na tom, odkiaľ začínaš. Preto je dobré ísť na prvý XENOM v škálovanej kategórii a skilly stavať dlhodobo. Motor z HYROXu ti zatiaľ dá náskok tam, kde ostatní zaostávajú.</p>"""),
    ],
    picks=["xenom-basic", "xenom-advanced", "xenom-competitor"],
    picks_h="Programy na XENOM",
    faq=[
        ("Hodí sa HYROX tréning na XENOM?", "Na vytrvalostné disciplíny a prácu pod únavou áno. Vzpieranie a gymnastiku si ale musíš natrénovať zvlášť, HYROX ťa ich nenaučí."),
        ("Mám ísť na XENOM, alebo zostať pri HYROXe?", "Oboje ide. Keď ťa baví všestrannosť a činka, XENOM je dobrá výzva. Keď chceš byť najrýchlejší v jedných pretekoch, zostaň pri HYROXe."),
        ("Ktorý program vybrať, keď prichádzam z HYROXu?", "Keď nemáš crossfitový základ, začni na XENOM Basic. Basic rieši techniku a skilly, motor máš z HYROXu."),
    ],
    related=["xenom", "athx-vs-hyrox", "prehled"],
)

A["crossfit"] = dict(
    draft=False, slug="/sk/clanky/crossfit-treningovy-plan/", date="2026-12-09",
    title="CrossFit tréningový plán: prečo náhodné WODy nestačia | STR2G",
    desc="Ako postaviť CrossFit tréning, aby si sa zlepšoval: sila, vzpieranie, gymnastika a kondícia v jednom pláne na 12 týždňov. Pre začiatočníkov, RX aj súťažných športovcov.",
    eyebrow="CrossFit", h1=("CrossFit plán", "Variabilný neznamená náhodný."),
    nav="CrossFit tréningový plán",
    lead="CrossFit stojí na pestrosti. Lenže pestrosť bez plánu znamená, že každý deň robíš niečo ťažké a po pol roku si stále tam, kde si bol. Náhodný WOD ťa unaví. Plán ťa posunie.",
    sections=[
        ("Prečo náhodné WODy nefungujú", """<ul class="lp-list">
<li><b>Sila nerastie.</b> Bez cyklov a postupného navyšovania váhy sa točíš na rovnakých číslach.</li>
<li><b>Skilly stagnujú.</b> Muscle-up alebo stojku sa nenaučíš, keď na ne narazíš raz za tri týždne.</li>
<li><b>Chýba regenerácia.</b> Každý deň naplno vedie k únave, nie k výkonu. A často k zraneniu.</li>
<li><b>Nevieš, či sa zlepšuješ.</b> Bez opakovaných testov nemáš s čím porovnať.</li>
</ul>"""),
        ("Čo má dobrý plán obsahovať", """<ol class="lp-steps">
<li><b>Silový blok.</b> Drep, mŕtvy ťah a tlaky v cykloch, ideálne zakončených testom.</li>
<li><b>Vzpieranie.</b> Technika trhu a prehodenia pravidelne, nie len vo WODe pod únavou.</li>
<li><b>Gymnastika.</b> Progresie od základov k muscle-upom, HSPU a toes to bar. Krátko a často.</li>
<li><b>Motor.</b> Intervaly na vesle, bike a v behu v rôznych dĺžkach.</li>
<li><b>MetCony s účelom.</b> Každý má svoj cieľ: krátka intenzita, dlhšie tempo, práca s činkou pod únavou.</li>
</ol>"""),
        ("Ako vyzerá týždeň", """<table class="lp-table"><thead><tr><th>Deň</th><th>Basic (4 dni)</th><th>Competitor (6 dní)</th></tr></thead><tbody>
<tr><td>Po</td><td>Sila dolná polovica + krátky MetCon</td><td>Ťažké vzpieranie + MetCon</td></tr>
<tr><td>Ut</td><td>Gymnastika + intervaly</td><td>Gymnastický objem + motor</td></tr>
<tr><td>St</td><td>Voľno</td><td>Sila + vzpieranie pod únavou</td></tr>
<tr><td>Št</td><td>Vzpieranie: technika + MetCon</td><td>Intervaly + skilly</td></tr>
<tr><td>Pi</td><td>Voľno</td><td>Zmiešané MetCony</td></tr>
<tr><td>So</td><td>Dlhší zmiešaný tréning</td><td>Súťažný deň: viac workoutov za sebou</td></tr>
<tr><td>Ne</td><td>Voľno</td><td>Voľno</td></tr>
</tbody></table>
<p class="lp-p">Ukážkový týždeň. Ukazuje pomer tréningov, nie presné tréningy v aplikácii.</p>"""),
        ("Ktorú úroveň vybrať", """<ul class="lp-list">
<li><b>Basic:</b> začínaš alebo sa vraciaš po pauze. Hodina, štyrikrát týždenne.</li>
<li><b>Advanced:</b> trénuješ pravidelne a chceš robiť tréningy na RX.</li>
<li><b>Competitor:</b> chystáš sa na súťaž alebo naháňaš miesta v rebríčku. Šesť dní, cca 90 minút.</li>
</ul>"""),
    ],
    picks=["cf-basic", "cf-advanced", "cf-competitor"],
    picks_h="CrossFit programy",
    faq=[
        ("Ako často trénovať CrossFit?", "Na začiatok štyrikrát týždenne okolo hodiny. Súťažní športovci trénujú päť až šesť dní. Viac neznamená lepšie, keď nestíhaš regenerovať."),
        ("Môžem CrossFit trénovať v bežnom fitku?", "Čiastočne. Potrebuješ činku s kotúčmi, hrazdu a ideálne veslo alebo bike. Keď niečo chýba, cviky sa dajú nahradiť."),
        ("Pomôže mi CrossFit na HYROX?", "Silou a prácou pod únavou áno. Na HYROX ale potrebuješ veľa behu a špecifický tréning na stanice. Na to máme HYROX programy."),
    ],
    related=["xenom", "athx", "prehled"],
)

A["prehled"] = dict(
    draft=False, slug="/sk/clanky/hyrox-athx-xenom-crossfit/", date="2026-12-09",
    title="HYROX, ATHX, XENOM, alebo CrossFit? Ktorý formát je pre teba | STR2G",
    desc="Porovnanie hybridných fitness pretekov: HYROX, ATHX, XENOM a CrossFit. Formát, čo testujú, pre koho sú a ako na ne trénovať. Od trénerov, ktorí pretekajú.",
    eyebrow="Prehľad", h1=("Ktoré preteky?", "HYROX, ATHX, XENOM, CrossFit."),
    nav="Porovnanie pretekov",
    lead="Fitness pretekov pribúda a každé tvrdia, že sú tým pravým testom všestrannosti. Pravda je, že každé testujú niečo trochu iné. Tu je porovnanie bez marketingu, aby si vedel, kam ťa to ťahá.",
    sections=[
        ("Porovnanie v jednej tabuľke", """<table class="lp-table"><thead><tr><th></th><th>Čo testuje</th><th>Formát</th><th>Pre koho</th></tr></thead><tbody>
<tr><td><a href="HREF:programs"><b>HYROX</b></a></td><td>Beh, silová vytrvalosť, práca pod únavou</td><td>8 × 1 km + 8 staníc v kuse</td><td>Pre každého, kto chce jasný cieľ. Najlepší štart.</td></tr>
<tr><td><a href="HREF:athx"><b>ATHX</b></a></td><td>Maximálna sila, motor, MetCon</td><td>3 testy v jednom dni</td><td>Pre tých, ktorí chcú spojiť silu a kondíciu</td></tr>
<tr><td><a href="HREF:xenom"><b>XENOM</b></a></td><td>Všetko: vzpieranie, gymnastika, motor</td><td>10 testov za 2 dni</td><td>Pre všestranných športovcov a crossfiterov</td></tr>
<tr><td><a href="HREF:crossfit"><b>CrossFit</b></a></td><td>Široká kondícia, skilly, sila</td><td>Súťaže s rôznymi workoutmi</td><td>Pre tých, ktorí milujú pestrosť a skilly</td></tr>
</tbody></table>"""),
        ("Kde začať", """<p class="lp-p">Ak s hybridnými pretekmi začínaš, choď na <a href="HREF:programs">HYROX</a>. Pravidlá sú jasné a rovnaké na celom svete, preteky sú po celej Európe a dá sa naň pripraviť v bežnom fitku. Hlavne ti dá základ: motor, silu na stanice a hlavu na prácu pod únavou. Ten sa ti bude hodiť v každom ďalšom formáte.</p>
<p class="lp-p">Keď máš crossfitový základ a baví ťa činka a gymnastika, pozri sa po XENOMe. Keď máš motor a chceš pridať čistú silu, ATHX je logický ďalší krok.</p>"""),
        ("Čo majú všetky spoločné", """<ul class="lp-list">
<li><b>Štruktúra vyhráva nad náhodou.</b> Každé z týchto pretekov potrebujú plán, nie len ťažké tréningy.</li>
<li><b>Práca pod únavou.</b> Vo všetkých rozhoduje, ako držíš techniku a tempo, keď to bolí.</li>
<li><b>Hlava.</b> Rozložiť sily, nepanikáriť, držať plán.</li>
<li><b>Regenerácia.</b> Výkon rastie, keď ho telo stíha spracovať. Spánok a jedlo sú súčasť tréningu.</li>
</ul>"""),
        ("Naše programy", """<p class="lp-p">Hlavný je u nás HYROX. Ten sami pretekáme a trénujeme naň väčšinu športovcov. K tomu máme 12-týždňové programy na ATHX, XENOM a CrossFit, každý v troch úrovniach: Basic, Advanced a Competitor. Všetko beží v aplikácii Strong Coach a platí sa jednorazovo priamo na str2g.com.</p>"""),
    ],
    picks=["athx-basic", "xenom-basic", "cf-basic"],
    picks_h="Programy na začiatok",
    faq=[
        ("Aký je rozdiel medzi HYROXom a XENOMom?", "HYROX sú jedny preteky v kuse s behom a ôsmimi stanicami, vyhráva čas. XENOM má desať disciplín za dva dni vrátane vzpierania a gymnastiky a boduje sa každá zvlášť."),
        ("Ktoré fitness preteky sú najlepšie pre začiatočníka?", "HYROX. Má jasné pravidlá, kategórie pre začiatočníkov, veľa pretekov v Európe a dá sa naň trénovať v bežnom fitku."),
        ("Môžem pretekať vo viacerých formátoch?", "Áno, ale vyber si jedny hlavné preteky na blok 8–12 týždňov. Podľa nich postav tréning. Ostatné ber ako bonus."),
    ],
    related=["athx-vs-hyrox", "xenom-z-hyroxu", "crossfit"],
)
