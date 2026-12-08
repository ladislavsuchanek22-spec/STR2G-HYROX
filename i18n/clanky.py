"""České články k programům mimo HYROX (ATHX, XENOM, CrossFit) – /cs/clanky/.

Nejsou v hlavní navigaci ani na homepage (str2g.com zůstává hlavně HYROX).
Jsou v sitemap.xml, prolinkované mezi sebou, ze storefrontu a na HYROX programy.
Tlačítka vedou do storefrontu na konkrétní program (/storefront/?program=<uuid z appky>).
Ceny se berou z appky (app_programs.json), FALLBACK jen když program v datech chybí.

Zveřejnění: draft=False a python3 i18n/build.py. Koncept (draft=True) se negeneruje.
"""
import json
from html import escape
from pages import BASE, NET, EXTRA_CSS, faq_html, shead
import app_store

HUB = "/cs/clanky/"
LASTMOD = "2026-12-09"  # při úpravě článků posuň
IMG = "/img/str2g-barcelona-run.webp"
IMG_JPG = "/img/lada-ria-finish-line.jpg"

# program -> (uuid v appce, název, dny v týdnu, minut, záložní cena Kč, krátký popis)
P = {
    "athx-basic": ("5d18c46c-45c7-48ce-b1fd-a2cbda99ce7b", "12-Week ATHX Basic", 4, 60, 1600,
                   "První ATHX nebo přechod z běžného fitka. Síla, kondice a MetCon vedle práce."),
    "athx-advanced": ("d9200883-53b9-4d92-bc62-49d9adba4251", "12-Week ATHX Advanced", 5, 75, 1900,
                      "Máš základ. Těžší váhy, delší vytrvalost, rychlejší MetCony pod únavou."),
    "athx-competitor": ("17052466-30c2-4652-a881-5605e9320002", "12-Week ATHX Competitor", 6, 90, 2300,
                        "Pro závodníky, kteří chtějí bojovat o umístění. Silový cyklus, tempo, simulace."),
    "xenom-basic": ("c92fb286-e2f7-49a4-8dce-05bb2aaf358a", "12-Week XENOM Basic", 4, 60, 1600,
                    "Technika trhu a přemístění, gymnastické progrese a motor. Základy pro všech deset disciplín."),
    "xenom-advanced": ("25ff8363-5f75-4c20-aa5b-eff57fa5ed69", "12-Week XENOM Advanced", 5, 75, 1900,
                       "Crossfitový základ máš. Těžší činky, víc gymnastiky, motor na oba dny."),
    "xenom-competitor": ("800b6d44-446f-4ef7-a333-203fad58aecb", "12-Week XENOM Competitor", 6, 90, 2300,
                         "Všech deset eventů, simulace závodních dnů a regenerace mezi nimi."),
    "cf-basic": ("8ce5e2bc-84a9-4a55-9e90-b6941d34f472", "12-Week CrossFit Basic", 4, 60, 1600,
                 "Začínáš nebo se vracíš. Síla, technika a kondice. Žádné náhodné WODy."),
    "cf-advanced": ("3d3204ad-8b6a-45d0-a254-f1c360bedc4b", "12-Week CrossFit Advanced", 5, 75, 1900,
                    "Trénuješ pravidelně a chceš dělat tréninky na RX. Skilly, váhy, motor."),
    "cf-competitor": ("aa1c42dc-2eea-4d0e-8119-0a2cd88ecbe8", "12-Week CrossFit Competitor", 6, 90, 2300,
                      "Objem a intenzita na soutěž. Vzpírání pod únavou a soutěžní dny."),
}

# HYROX programy (hlavní nabídka) pro box na konci článků
HYROX = [
    ("c18b7800-f596-441d-841e-1e81d444d00c", "STR2G HYROX Basic", "Začni pořádně, ne náhodně. Měsíční program."),
    ("bf5b8a49-3c35-4fb5-ba06-837f9f40a650", "12týdenní HYROX Advanced", "Kompletní příprava na první závod."),
    ("4bb39d07-5f72-4c58-b074-b6c2f3d25730", "STR2G HYROX Competitor", "Závodíš. Teď rychleji."),
]

PRAVIDLA = {
    "athx": '<a href="https://athxgames.com/" target="_blank" rel="noopener">athxgames.com</a>',
    "xenom": '<a href="https://xenom.global/" target="_blank" rel="noopener">xenom.global</a>',
}


def _price(pid):
    uid, _n, _d, _m, czk, _s = P[pid]
    r = app_store.load().get(uid) or {}
    if r.get("price_cents"):
        return int(r["price_cents"]) // 100
    return czk


def _kc(n):
    return f"{n:,}".replace(",", " ") + " Kč"


def store(uid):
    return f"/storefront/?program={uid}"


def card(pid):
    uid, name, days, mins, _czk, short = P[pid]
    czk = _price(pid)
    return (f'<article class="card"><div class="kind">12 týdnů · {days} {'dny' if days < 5 else 'dní'} v týdnu · cca {mins} min</div>'
            f'<h4>{escape(name)}</h4><p class="price"><b>{_kc(czk)}</b> <span>jednorázově</span></p>'
            f'<p class="card-sub">{escape(short)}</p>'
            f'<div class="actions"><a class="btn btn-gold" href="{store(uid)}" data-program="{escape(name)}" data-value="{czk}">Koupit</a>'
            f'<a class="btn btn-ghost" href="{store(uid)}">Detail</a></div></article>')


def hyrox_box():
    items = "".join(f'<li><a href="{store(u)}"><b>{escape(n)}</b></a> – {escape(s)}</li>' for u, n, s in HYROX)
    return f'''
<section class="hx-box-wrap">
  <div class="wrap">
    <div class="hx-box">
      <p class="eyebrow">Naše hlavní disciplína</p>
      <h2 class="display">Hlavně děláme <span class="gold">HYROX.</span></h2>
      <p class="lead">Sami ho závodíme a většina našich sportovců trénuje právě na něj. Jestli váháš, kterým formátem začít, HYROX je nejdostupnější start: jasná pravidla, závody po celé Evropě a trénink, který se dá postavit vedle práce.</p>
      <ul class="lp-list">{items}</ul>
      <div class="cta-row"><a class="btn btn-gold" href="/cs/programy/">HYROX programy</a><a class="btn btn-ghost" href="/cs/hyrox-treninkovy-plan/">HYROX tréninkový plán</a></div>
    </div>
  </div>
</section>'''


A = {}

A["athx"] = dict(
    draft=False, slug="/cs/clanky/athx-zavod-co-to-je/", date="2026-12-09",
    title="ATHX: co to je, jak závod probíhá a jak se na něj připravit | STR2G",
    desc="ATHX vysvětlené jednoduše: tři testy (síla, vytrvalost, MetCon X), kategorie, jak se boduje a jak na ATHX trénovat 12 týdnů. Od trenérů, kteří závodí.",
    eyebrow="ATHX", h1=("ATHX", "Síla, motor a MetCon v jednom dni."),
    nav="Co je ATHX",
    lead="ATHX je nový hybridní závod, o kterém se v posledním roce mluví skoro v každém boxu. Na rozdíl od HYROXu to není jeden dlouhý závod od startu do cíle. Jsou to tři samostatné testy v jednom dni a každý měří něco jiného.",
    sections=[
        ("Jak závod vypadá", f"""<p class="lp-p">Celý den je rozdělený do zón. Mezi testy máš čas na rozcvičení, jídlo a regeneraci, takže každou část jdeš naplno. Hodnotí se tři věci:</p>
<table class="lp-table"><thead><tr><th>Test</th><th>Co měří</th><th>Jak to zhruba vypadá</th></tr></thead><tbody>
<tr><td>Strength</td><td>Maximální sílu</td><td>Těžké základní cviky na maximum (tlak, dřep, mrtvý tah) v časovém okně</td></tr>
<tr><td>Endurance</td><td>Motor a tempo</td><td>Střídání běhu a vesla na co nejdelší vzdálenost v limitu</td></tr>
<tr><td>MetCon X</td><td>Práci pod únavou</td><td>Kombinace SkiErgu, nošení, box jump overs, výpadů a burpee broad jumps na čas</td></tr>
</tbody></table>
<p class="lp-p">Závodí se jednotlivě i ve dvojicích a v několika kategoriích (Lite, ATHX, Pro), které se liší váhami a vzdálenostmi. Konkrétní cviky a váhy se mezi sezónami mění. Aktuální pravidla najdeš vždycky na {PRAVIDLA["athx"]}.</p>"""),
        ("Co z toho plyne pro trénink", """<p class="lp-p">ATHX trestá slabé místo. Můžeš mít skvělý motor, ale když nemáš sílu, ztratíš body hned v první zóně. A obráceně: silák, který neumí běžet, se v Endurance trápí 20 minut.</p>
<ul class="lp-list">
<li><b>Síla není doplněk.</b> Dřep, mrtvý tah a tlak potřebuješ trénovat v cyklech a postupně zvyšovat váhu až k testu maxima.</li>
<li><b>Motor na prahu.</b> Běh a veslo v tempu, které vydržíš dvacet minut. Ne sprint, ne pohodový výklus.</li>
<li><b>MetCon pod únavou.</b> Nošení, výpady a skoky po těžké práci. Tady se učíš nerozbít techniku, když bolí.</li>
<li><b>Regenerace mezi zónami.</b> Na závodě jdeš tři testy za den. Musíš umět rychle zchladit, najíst se a znovu se nastartovat.</li>
</ul>"""),
        ("Nejčastější chyby", """<ul class="lp-list">
<li><b>Trénovat jen kondici.</b> Lidi z HYROXu přijdou s dobrým motorem a v silové zóně nechají většinu bodů.</li>
<li><b>Maximum poprvé až na závodě.</b> Test maxima si musíš vyzkoušet v tréninku, včetně rozcvičení a skoků ve váze.</li>
<li><b>Rozjet Endurance moc rychle.</b> Prvních pět minut tě nese adrenalin, posledních pět rozhoduje.</li>
<li><b>Náhodné WODy místo plánu.</b> Těžký trénink každý den neznamená, že se zlepšuješ.</li>
</ul>"""),
        ("Jak vypadá 12 týdnů přípravy", """<ol class="lp-steps">
<li><b>Týdny 1–4: základ.</b> Technika hlavních cviků, aerobní objem, MetCony v kontrolovaném tempu.</li>
<li><b>Týdny 5–8: zatížení.</b> Těžší silový blok, intervaly na prahu, delší MetCony pod únavou.</li>
<li><b>Týdny 9–11: specifika.</b> Simulace jednotlivých zón a pak celého dne. Ladíš tempo a jídlo mezi zónami.</li>
<li><b>Týden 12: vyladění.</b> Méně objemu, test maxim a čerstvé nohy na start.</li>
</ol>
<p class="lp-p">Kolik dní týdně? Na první závod stačí čtyři. Když chceš bojovat o umístění, počítej s pěti až šesti.</p>"""),
    ],
    picks=["athx-basic", "athx-advanced", "athx-competitor"],
    picks_h="Programy na ATHX",
    faq=[
        ("Co je ATHX?", "Hybridní fitness závod, který v jednom dni testuje maximální sílu, vytrvalost (běh a veslo) a MetCon X, tedy práci pod únavou. Závodí se jednotlivě i ve dvojicích."),
        ("Zvládnu ATHX jako začátečník?", "Ano. Kategorie Lite má lehčí váhy a jednodušší varianty cviků. Potřebuješ základ v dřepu, mrtvém tahu a tlaku a kondici na zhruba dvacet minut práce."),
        ("Jak dlouho se na ATHX připravovat?", "Na první závod počítej zhruba s 12 týdny strukturovaného tréninku čtyřikrát týdně. Když už trénuješ HYROX nebo CrossFit, stavíš na tom, co máš."),
        ("Můžu na ATHX trénovat v běžném fitku?", "Většinou ano. Potřebuješ činku, běžecký pás nebo venek, veslo a ideálně SkiErg. Když ti něco chybí, poradíme náhradu."),
    ],
    related=["athx-vs-hyrox", "prehled", "xenom"],
)

A["athx-vs-hyrox"] = dict(
    draft=False, slug="/cs/clanky/athx-vs-hyrox/", date="2026-12-09",
    title="ATHX vs. HYROX: rozdíly v závodě i tréninku a čím začít | STR2G",
    desc="ATHX, nebo HYROX? Srovnání formátu, síly, běhu a tréninku od HYROX trenérů. Kdy dává smysl přejít na ATHX a jak spojit přípravu na oba závody.",
    eyebrow="Srovnání", h1=("ATHX vs. HYROX", "Podobné na pohled. Jiné v detailu."),
    nav="ATHX vs. HYROX",
    lead="Často se ptáte, jestli zkusit ATHX, když už děláte HYROX. Krátká odpověď: klidně, ale připrav se na jiný druh bolesti. HYROX je jeden dlouhý závod v kuse. ATHX jsou tři kratší testy a jeden z nich je čistá síla.",
    sections=[
        ("Hlavní rozdíly", """<table class="lp-table"><thead><tr><th></th><th>HYROX</th><th>ATHX</th></tr></thead><tbody>
<tr><td>Formát</td><td>8 × 1 km běhu + 8 stanic v kuse</td><td>3 samostatné testy v jednom dni</td></tr>
<tr><td>Délka</td><td>Zhruba 60–120 min bez pauzy</td><td>Kratší testy, mezi nimi pauza</td></tr>
<tr><td>Síla</td><td>Silová vytrvalost (saně, výpady, wall balls)</td><td>Maximální síla na čince + MetCon</td></tr>
<tr><td>Běh</td><td>8 km, rozhoduje</td><td>Součást vytrvalostní zóny spolu s veslem</td></tr>
<tr><td>Výsledek</td><td>Celkový čas</td><td>Body za každý test</td></tr>
<tr><td>Dostupnost</td><td>Závody po celé Evropě, i blízko Česka</td><td>Zatím hlavně v zahraničí</td></tr>
</tbody></table>"""),
        ("Co si z HYROXu odneseš", """<ul class="lp-list">
<li><b>Motor.</b> Běh a veslo v tempu umíš. Ve vytrvalostní zóně budeš mít náskok.</li>
<li><b>Práci pod únavou.</b> SkiErg, nošení, výpady, burpee broad jumps. Pohyby z MetConu X znáš.</li>
<li><b>Hlavu.</b> Umíš si rozložit síly a nepanikařit, když to začne bolet.</li>
</ul>"""),
        ("Co budeš muset dohnat", """<ul class="lp-list">
<li><b>Maximální sílu.</b> HYROX tě nenaučí zvednout těžký dřep nebo mrtvý tah na maximum. Tohle chce samostatný silový blok.</li>
<li><b>Techniku na čince.</b> Na maximální váze rozhoduje technika. Kdo ji nemá, riskuje neplatný pokus nebo zranění.</li>
<li><b>Restart po pauze.</b> V HYROXu jedeš v kuse. V ATHX musíš po pauze znovu nastartovat výkon.</li>
</ul>"""),
        ("Můžu trénovat na oba?", """<p class="lp-p">Ano a dává to smysl. Silový základ ti pomůže i na saních v HYROXu. Jen se rozhodni, který závod je ten hlavní, a podle něj postav posledních 8–12 týdnů. Dva hlavní závody v jednom bloku znamenají, že ani jeden nebude naplno.</p>
<p class="lp-p">Náš tip: když s hybridními závody začínáš, jdi nejdřív na HYROX. Je dostupnější, závodů je víc a pravidla jsou jasná. ATHX přidej, až budeš mít základ.</p>"""),
    ],
    picks=["athx-basic", "athx-advanced", "athx-competitor"],
    picks_h="Programy na ATHX",
    faq=[
        ("Je ATHX těžší než HYROX?", "Není těžší, je jiný. HYROX víc prověří vytrvalost a běh, ATHX maximální sílu a schopnost podat výkon několikrát za den."),
        ("Pomůže mi trénink na HYROX na ATHX?", "Ve vytrvalostní zóně a v MetConu ano. Maximální sílu na čince si ale musíš natrénovat zvlášť."),
        ("Čím začít, ATHX, nebo HYROX?", "Když začínáš, doporučujeme HYROX. Závodů je víc, jsou blíž a dají ti základ, na kterém pak ATHX postavíš."),
    ],
    related=["athx", "prehled", "crossfit"],
)

A["xenom"] = dict(
    draft=False, slug="/cs/clanky/xenom-desetiboj-fitness/", date="2026-12-09",
    title="XENOM: desetiboj fitness. Formát, disciplíny a jak se připravit | STR2G",
    desc="XENOM vysvětlený česky: deset disciplín za dva dny, bodování, kategorie a jak na XENOM trénovat. Vzpírání, gymnastika a motor v jednom plánu.",
    eyebrow="XENOM", h1=("XENOM", "Deset disciplín. Dva dny. Žádné schovávání."),
    nav="Co je XENOM",
    lead="XENOM si říká desetiboj fitness. A sedí to. Za dva dny projdeš deset testů od maximálního trhu přes gymnastiku až po dlouhý ski a běh. Tady nevyhraje ten, kdo je nejlepší v jedné věci. Vyhraje ten, kdo nemá díru.",
    sections=[
        ("Jak závod vypadá", f"""<p class="lp-p">Deset testů je rozdělených do dvou dnů. Každý test má referenční výkon za 1000 bodů. Když ho překonáš, dostaneš víc, když nedosáhneš, míň. Nakonec se body sečtou.</p>
<table class="lp-table"><thead><tr><th>Co se testuje</th><th>Příklad z dosavadních závodů</th></tr></thead><tbody>
<tr><td>Maximální síla a technika</td><td>Maximum v trhu, žebřík v přemístění</td></tr>
<tr><td>Gymnastika</td><td>Wall walky, šplh, toes to bar, muscle-upy, stojky</td></tr>
<tr><td>Krátký motor</td><td>Maximum kalorií na Echo Bike za 60 sekund</td></tr>
<tr><td>Dlouhý motor</td><td>2 km na SkiErgu + 3 km běhu bez pauzy</td></tr>
<tr><td>Práce s činkou pod únavou</td><td>Barbell cycling: mrtvé tahy, dřepy, nadhozy, thrustery</td></tr>
</tbody></table>
<p class="lp-p">Kromě elitní kategorie je tu i Foundations, tedy škálovaná verze pro ty, kdo jdou závodit poprvé, a jednodenní varianty s pěti testy. Konkrétní disciplíny se mohou mezi závody měnit. Aktuální pravidla najdeš na {PRAVIDLA["xenom"]}.</p>"""),
        ("Pro koho XENOM je", """<ul class="lp-list">
<li><b>Pro crossfitery,</b> kteří chtějí závod s jasnými pravidly a bodováním.</li>
<li><b>Pro HYROX závodníky,</b> kteří mají motor a chtějí přidat činku a gymnastiku. Počítej ale s tím, že tady se boduje i za skill.</li>
<li><b>Pro všestranné sportovce,</b> kteří nechtějí být nejlepší v jedné věci, ale dobří ve všem.</li>
</ul>"""),
        ("Kde se ztrácí body", """<ul class="lp-list">
<li><b>Chybějící skill.</b> Když nemáš muscle-up nebo stojku, celá disciplína je pro tebe skoro nula. Skilly se staví měsíce, ne dva týdny před závodem.</li>
<li><b>Slabá technika trhu a přemístění.</b> Na maximu ani v žebříku pod únavou se to neschová.</li>
<li><b>Rozbitý druhý den.</b> Kdo jde první den přes limit, druhý den nemá z čeho brát. Regenerace mezi dny je součást přípravy.</li>
<li><b>Dlouhý motor.</b> Lidi z CrossFitu často podcení ski a běh. 2 km + 3 km je pořádná vytrvalostní práce.</li>
</ul>"""),
        ("Jak se připravit za 12 týdnů", """<ol class="lp-steps">
<li><b>Skilly každý týden.</b> Gymnastické progrese od wall walku přes toes to bar po muscle-upy. Krátce, ale často.</li>
<li><b>Vzpírání ve dvou stopách.</b> Technika s lehkou činkou a silový blok na trh a přemístění.</li>
<li><b>Motor ve dvou délkách.</b> Krátké intervaly na Echo Bike a SkiErgu a delší ski a běh v tempu.</li>
<li><b>Simulace dvou dnů.</b> Posledních pár týdnů zkoušíš celé závodní dny za sebou, včetně jídla a regenerace.</li>
</ol>"""),
    ],
    picks=["xenom-basic", "xenom-advanced", "xenom-competitor"],
    picks_h="Programy na XENOM",
    faq=[
        ("Co je XENOM?", "Fitness závod, kterému se říká desetiboj fitness. Deset testů za dva dny: vzpírání, gymnastika, krátký i dlouhý motor a kombinované workouty. Každý test se boduje zvlášť."),
        ("Zvládnu XENOM bez muscle-upů?", "Ve škálované kategorii Foundations ano. V elitní kategorii bez nich v několika disciplínách přijdeš o většinu bodů."),
        ("Jak se XENOM liší od CrossFit soutěže?", "Formát je pevně daný a disciplíny pokrývají všechny oblasti. Bodování je postavené na referenčních výkonech, ne na pořadí v jednotlivých workoutech."),
        ("Jak dlouho se na XENOM připravovat?", "Na první závod zhruba 12 týdnů strukturovaného tréninku. Skilly jako muscle-up nebo stojku ale stav dlouhodobě."),
    ],
    related=["xenom-z-hyroxu", "crossfit", "prehled"],
)

A["xenom-z-hyroxu"] = dict(
    draft=False, slug="/cs/clanky/z-hyroxu-na-xenom/", date="2026-12-09",
    title="Z HYROXu na XENOM: co máš, co ti chybí a jak to dohnat | STR2G",
    desc="Přecházíš z HYROXu na XENOM? Co ti z HYROX tréninku zůstane, kde budeš ztrácet body (vzpírání, gymnastika) a jak postavit přípravu, aby ses nerozbil.",
    eyebrow="XENOM pro HYROX závodníky", h1=("Z HYROXu na XENOM", "Motor máš. Teď skill."),
    nav="Z HYROXu na XENOM",
    lead="Hodně HYROX závodníků teď koukne po XENOMu. Dává to smysl: motor a hlava z HYROXu se hodí. Jenže XENOM boduje i za věci, které na HYROXu nepotřebuješ, a právě tam se nejvíc ztrácí.",
    sections=[
        ("Co si z HYROXu přineseš", """<ul class="lp-list">
<li><b>Dlouhý motor.</b> Disciplína se SkiErgem a během je tvoje hřiště.</li>
<li><b>Práci pod únavou.</b> Umíš dýchat a udržet tempo, když to bolí.</li>
<li><b>Silovou vytrvalost.</b> Nohy a střed těla ze saní a výpadů se hodí i k čince.</li>
<li><b>Tempo.</b> Víš, že závod se nevyhrává v první minutě.</li>
</ul>"""),
        ("Kde budeš ztrácet", """<ul class="lp-list">
<li><b>Vzpírání.</b> Trh a přemístění jsou technika. Silou to neuhraješ.</li>
<li><b>Gymnastika.</b> Muscle-upy, stojky, šplh, toes to bar. Na HYROXu nic z toho nepotřebuješ, tady jsou to celé disciplíny.</li>
<li><b>Krátká maximální intenzita.</b> 60 sekund na Echo Bike naplno je jiný sport než hodina v tempu.</li>
<li><b>Dva dny.</b> HYROX je jeden závod. XENOM chce výkon dva dny po sobě.</li>
</ul>"""),
        ("Jak upravit trénink", """<p class="lp-p">Neházej HYROX trénink do koše. Ubereš běžecký objem a uvolněný čas dáš skillům a čince.</p>
<ol class="lp-steps">
<li><b>Skill na začátek tréninku.</b> 15–20 minut gymnastiky nebo vzpírání, dokud jsi čerstvý. Pod únavou se technika nenaučíš.</li>
<li><b>Běh na dva až tři tréninky týdně.</b> Motor si udržíš. Víc času dáš tomu, co ti chybí.</li>
<li><b>Krátké intervaly na maximum.</b> Echo Bike a SkiErg na 30–60 sekund s dlouhou pauzou.</li>
<li><b>Simulace dvou dnů.</b> Ve druhé polovině přípravy zkus dva těžké dny po sobě a sleduj, jak se zotavíš.</li>
</ol>"""),
        ("Realistické očekávání", """<p class="lp-p">Když nemáš muscle-up, za 12 týdnů ho možná dáš, možná ne. Záleží na tom, odkud začínáš. Proto je dobré jít na první XENOM ve škálované kategorii a skilly stavět dlouhodobě. Motor z HYROXu ti zatím dá náskok tam, kde ostatní zaostávají.</p>"""),
    ],
    picks=["xenom-basic", "xenom-advanced", "xenom-competitor"],
    picks_h="Programy na XENOM",
    faq=[
        ("Hodí se HYROX trénink na XENOM?", "Na vytrvalostní disciplíny a práci pod únavou ano. Vzpírání a gymnastiku si ale musíš natrénovat zvlášť, HYROX tě je nenaučí."),
        ("Mám jít na XENOM, nebo zůstat u HYROXu?", "Obojí jde. Když tě baví všestrannost a činka, XENOM je dobrá výzva. Když chceš být nejrychlejší v jednom závodě, zůstaň u HYROXu."),
        ("Který program vybrat, když přicházím z HYROXu?", "Když nemáš crossfitový základ, začni na XENOM Basic. Basic řeší techniku a skilly, motor máš z HYROXu."),
    ],
    related=["xenom", "athx-vs-hyrox", "prehled"],
)

A["crossfit"] = dict(
    draft=False, slug="/cs/clanky/crossfit-treninkovy-plan/", date="2026-12-09",
    title="CrossFit tréninkový plán: proč náhodné WODy nestačí | STR2G",
    desc="Jak postavit CrossFit trénink, aby ses zlepšoval: síla, vzpírání, gymnastika a kondice v jednom plánu na 12 týdnů. Pro začátečníky, RX i soutěžní sportovce.",
    eyebrow="CrossFit", h1=("CrossFit plán", "Variabilní neznamená náhodný."),
    nav="CrossFit tréninkový plán",
    lead="CrossFit stojí na pestrosti. Jenže pestrost bez plánu znamená, že každý den děláš něco těžkého a po půl roce jsi pořád tam, kde jsi byl. Náhodný WOD tě unaví. Plán tě posune.",
    sections=[
        ("Proč náhodné WODy nefungují", """<ul class="lp-list">
<li><b>Síla neroste.</b> Bez cyklů a postupného navyšování váhy se točíš na stejných číslech.</li>
<li><b>Skilly stagnují.</b> Muscle-up nebo stojku se nenaučíš, když na ně narazíš jednou za tři týdny.</li>
<li><b>Chybí regenerace.</b> Každý den naplno vede k únavě, ne k výkonu. A často ke zranění.</li>
<li><b>Nevíš, jestli se zlepšuješ.</b> Bez opakovaných testů nemáš s čím porovnat.</li>
</ul>"""),
        ("Co má dobrý plán obsahovat", """<ol class="lp-steps">
<li><b>Silový blok.</b> Dřep, mrtvý tah a tlaky v cyklech, ideálně zakončených testem.</li>
<li><b>Vzpírání.</b> Technika trhu a přemístění pravidelně, ne jen ve WODu pod únavou.</li>
<li><b>Gymnastika.</b> Progrese od základů k muscle-upům, HSPU a toes to bar. Krátce a často.</li>
<li><b>Motor.</b> Intervaly na veslu, bike a v běhu v různých délkách.</li>
<li><b>MetCony s účelem.</b> Každý má svůj cíl: krátká intenzita, delší tempo, práce s činkou pod únavou.</li>
</ol>"""),
        ("Jak vypadá týden", """<table class="lp-table"><thead><tr><th>Den</th><th>Basic (4 dny)</th><th>Competitor (6 dní)</th></tr></thead><tbody>
<tr><td>Po</td><td>Síla dolní polovina + krátký MetCon</td><td>Těžké vzpírání + MetCon</td></tr>
<tr><td>Út</td><td>Gymnastika + intervaly</td><td>Gymnastický objem + motor</td></tr>
<tr><td>St</td><td>Volno</td><td>Síla + vzpírání pod únavou</td></tr>
<tr><td>Čt</td><td>Vzpírání: technika + MetCon</td><td>Intervaly + skilly</td></tr>
<tr><td>Pá</td><td>Volno</td><td>Smíšené MetCony</td></tr>
<tr><td>So</td><td>Delší smíšený trénink</td><td>Soutěžní den: víc workoutů za sebou</td></tr>
<tr><td>Ne</td><td>Volno</td><td>Volno</td></tr>
</tbody></table>
<p class="lp-p">Ukázkový týden. Ukazuje poměr tréninků, ne přesné tréninky v aplikaci.</p>"""),
        ("Kterou úroveň vybrat", """<ul class="lp-list">
<li><b>Basic:</b> začínáš nebo se vracíš po pauze. Hodina, čtyřikrát týdně.</li>
<li><b>Advanced:</b> trénuješ pravidelně a chceš dělat tréninky na RX.</li>
<li><b>Competitor:</b> chystáš se na soutěž nebo honíš místa v žebříčku. Šest dní, cca 90 minut.</li>
</ul>"""),
    ],
    picks=["cf-basic", "cf-advanced", "cf-competitor"],
    picks_h="CrossFit programy",
    faq=[
        ("Jak často trénovat CrossFit?", "Na začátek čtyřikrát týdně kolem hodiny. Soutěžní sportovci trénují pět až šest dní. Víc neznamená líp, když nestíháš regenerovat."),
        ("Můžu CrossFit trénovat v běžném fitku?", "Částečně. Potřebuješ činku s kotouči, hrazdu a ideálně veslo nebo bike. Když něco chybí, cviky se dají nahradit."),
        ("Pomůže mi CrossFit na HYROX?", "Silou a prací pod únavou ano. Na HYROX ale potřebuješ hodně běhu a specifický trénink na stanice. Na to máme HYROX programy."),
    ],
    related=["xenom", "athx", "prehled"],
)

A["prehled"] = dict(
    draft=False, slug="/cs/clanky/hyrox-athx-xenom-crossfit/", date="2026-12-09",
    title="HYROX, ATHX, XENOM, nebo CrossFit? Který formát je pro tebe | STR2G",
    desc="Srovnání hybridních fitness závodů: HYROX, ATHX, XENOM a CrossFit. Formát, co testují, pro koho jsou a jak na ně trénovat. Od trenérů, kteří závodí.",
    eyebrow="Přehled", h1=("Který závod?", "HYROX, ATHX, XENOM, CrossFit."),
    nav="Srovnání závodů",
    lead="Fitness závodů přibývá a každý tvrdí, že je ten pravý test všestrannosti. Pravda je, že každý testuje něco trochu jiného. Tady je srovnání bez marketingu, ať víš, kam tě to táhne.",
    sections=[
        ("Srovnání v jedné tabulce", """<table class="lp-table"><thead><tr><th></th><th>Co testuje</th><th>Formát</th><th>Pro koho</th></tr></thead><tbody>
<tr><td><a href="/cs/programy/"><b>HYROX</b></a></td><td>Běh, silová vytrvalost, práce pod únavou</td><td>8 × 1 km + 8 stanic v kuse</td><td>Pro každého, kdo chce jasný cíl. Nejlepší start.</td></tr>
<tr><td><a href="/cs/clanky/athx-zavod-co-to-je/"><b>ATHX</b></a></td><td>Maximální síla, motor, MetCon</td><td>3 testy v jednom dni</td><td>Pro ty, kdo chtějí spojit sílu a kondici</td></tr>
<tr><td><a href="/cs/clanky/xenom-desetiboj-fitness/"><b>XENOM</b></a></td><td>Všechno: vzpírání, gymnastika, motor</td><td>10 testů za 2 dny</td><td>Pro všestranné sportovce a crossfitery</td></tr>
<tr><td><a href="/cs/clanky/crossfit-treninkovy-plan/"><b>CrossFit</b></a></td><td>Široká kondice, skilly, síla</td><td>Soutěže s různými workouty</td><td>Pro ty, kdo milují pestrost a skilly</td></tr>
</tbody></table>"""),
        ("Kde začít", """<p class="lp-p">Když s hybridními závody začínáš, jdi na <a href="/cs/programy/">HYROX</a>. Pravidla jsou jasná a stejná na celém světě, závody jsou i blízko Česka a dá se na něj připravit v běžném fitku. Hlavně ti dá základ: motor, sílu na stanice a hlavu na práci pod únavou. Ten se ti bude hodit v každém dalším formátu.</p>
<p class="lp-p">Když máš crossfitový základ a baví tě činka a gymnastika, koukni po XENOMu. Když máš motor a chceš přidat čistou sílu, ATHX je logický další krok.</p>"""),
        ("Co mají všechny společné", """<ul class="lp-list">
<li><b>Struktura vyhrává nad náhodou.</b> Každý z těch závodů potřebuje plán, ne jen těžké tréninky.</li>
<li><b>Práce pod únavou.</b> Ve všech rozhoduje, jak držíš techniku a tempo, když to bolí.</li>
<li><b>Hlava.</b> Rozložit síly, nepanikařit, držet plán.</li>
<li><b>Regenerace.</b> Výkon roste, když ho tělo stíhá zpracovat. Spánek a jídlo jsou součást tréninku.</li>
</ul>"""),
        ("Naše programy", """<p class="lp-p">Hlavní je u nás HYROX. Ten sami závodíme a trénujeme na něj většinu sportovců. K tomu máme 12týdenní programy na ATHX, XENOM a CrossFit, každý ve třech úrovních: Basic, Advanced a Competitor. Všechno běží v aplikaci Strong Coach a platí se jednorázově přímo na str2g.com.</p>"""),
    ],
    picks=["athx-basic", "xenom-basic", "cf-basic"],
    picks_h="Programy na začátek",
    faq=[
        ("Jaký je rozdíl mezi HYROXem a XENOMem?", "HYROX je jeden závod v kuse s běháním a osmi stanicemi, vyhrává čas. XENOM má deset disciplín za dva dny včetně vzpírání a gymnastiky a boduje se každá zvlášť."),
        ("Který fitness závod je nejlepší pro začátečníka?", "HYROX. Má jasná pravidla, kategorie pro začátečníky, hodně závodů v Evropě a dá se na něj trénovat v běžném fitku."),
        ("Můžu závodit ve více formátech?", "Ano, ale vyber si jeden hlavní závod na blok 8–12 týdnů. Podle něj postav trénink. Ostatní ber jako bonus."),
    ],
    related=["athx-vs-hyrox", "xenom-z-hyroxu", "crossfit"],
)

ORDER = ["prehled", "athx", "athx-vs-hyrox", "xenom", "xenom-z-hyroxu", "crossfit"]

CSS = """.lp-p a,.lp-list a,.lp-table a{color:var(--gold,#c9a961);text-decoration:underline}
.card-sub{color:var(--muted,#a9a59a);font-size:15px;line-height:1.45;margin:6px 0 14px}
.card .price b{font-size:28px}.card .price span{color:var(--muted,#a9a59a);font-size:14px}
.hx-box{border:1px solid var(--line);padding:36px 32px;background:rgba(201,169,80,.06)}
.hx-box h2{font-size:clamp(38px,5vw,64px);line-height:.95;margin:6px 0 16px}.hx-box .lead{max-width:680px}
.rel{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.rel a{display:block;border:1px solid var(--line);padding:20px;color:var(--fg);text-decoration:none}
.rel a:hover{border-color:var(--accent)}.rel b{display:block;font-size:19px;margin-bottom:6px}.rel span{color:var(--muted,#a9a59a);font-size:15px}
.lp-table td:first-child{overflow-wrap:normal;word-break:normal;hyphens:manual;min-width:96px;font-weight:600}
@media(max-width:640px){.lp-table{font-size:14px}.lp-table td{padding:10px 10px 10px 0}}
.disc{color:var(--muted,#a9a59a);font-size:13px;margin-top:18px}"""


def _related(keys):
    out = []
    for k in keys:
        g = A.get(k)
        if not g or g.get("draft"):
            continue
        out.append(f'<a href="{g["slug"]}"><b>{escape(g["nav"])}</b><span>{escape(g["desc"][:110].rsplit(" ", 1)[0])}…</span></a>')
    return "".join(out)


def _footer_nav():
    links = "".join(f'<a href="{A[k]["slug"]}">{escape(A[k]["nav"])}</a>' for k in ORDER if not A[k].get("draft"))
    return f'<nav class="guides" aria-label="Články"><a href="{HUB}">Všechny články</a>{links}<a href="/cs/programy/">HYROX programy</a><a href="/storefront/">Obchod</a></nav>'


def _shell(parts, *, url, title, desc, ld, crumbs, hero, body, og_type="article"):
    tracking, style, fonts, verify, icons = parts
    net = "".join(f'<li><a href="{h}" target="_blank" rel="noopener"><b>{escape(t)}</b></a></li>' for h, t in NET["cs"])
    return f'''<!doctype html>
<html lang="cs">
<head>
<meta charset="utf-8">
{tracking}
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#050505">
{verify}
<link rel="canonical" href="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="cs_CZ">
<meta property="og:site_name" content="STR2G HYROX">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="{BASE}{IMG_JPG}">
<meta name="twitter:card" content="summary_large_image">
{icons}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{fonts}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{style}{EXTRA_CSS}</style>
<style>{CSS}</style>
</head>
<body>

<nav class="nav" aria-label="Hlavní">
  <div class="wrap">
    <a class="logo" href="/cs/" aria-label="STR2G HYROX"><img class="mark" src="/favicon.svg?v=2" alt="" width="34" height="34"><b>STR<span class="gold">2</span>G</b></a>
    <div class="navlinks">
      <a class="txt" href="/cs/programy/">HYROX programy</a>
      <a class="txt" href="{HUB}">Články</a>
      <a class="btn btn-gold" href="#pick">Programy</a>
    </div>
  </div>
</nav>

<header class="hero lp-hero" id="top">
  <img class="hero-img" src="{IMG}" alt="" fetchpriority="high">
  <div class="wrap">
    <nav class="crumbs" aria-label="Drobečková navigace">{crumbs}</nav>
    {hero}
  </div>
</header>
{body}

<footer>
  <div class="wrap">
    {_footer_nav()}
    <nav class="net" aria-label="STR2G"><p class="net-h">STR2G</p><ul>{net}</ul></nav>
    <p class="disc">STR2G není oficiálním partnerem ATHX, XENOM ani CrossFit. Názvy závodů používáme jen k popisu, na co programy připravují.</p>
    <div class="links">
      <a href="https://instagram.com/22segge_coach" target="_blank" rel="noopener">@22segge_coach</a>
      <a href="https://instagram.com/riahrusovskaofficial" target="_blank" rel="noopener">@riahrusovskaofficial</a>
      <a href="/cs/ochrana-osobnich-udaju/">Ochrana osobních údajů</a>
      <a href="#" onclick="str2gConsentReset();return false;">Cookies</a>
    </div>
  </div>
</footer>
</body>
</html>
'''


def _authors():
    return [{"@type": "Person", "@id": "https://www.ladislavsuchanek.cz/#person", "name": "Ladislav Suchánek", "url": "https://www.ladislavsuchanek.cz/"},
            {"@type": "Person", "@id": "https://riahrusovska.cz/#ria", "name": "Ria Suchánek Hrušovská", "url": "https://riahrusovska.cz/"}]


def article(key, parts):
    g = A[key]
    url = BASE + g["slug"]
    offers = [{"@type": "ListItem", "position": i + 1, "item": {"@type": "Product", "name": P[p][1], "url": BASE + store(P[p][0]),
               "offers": {"@type": "Offer", "price": _price(p), "priceCurrency": "CZK", "availability": "https://schema.org/InStock", "url": BASE + store(P[p][0])}}}
              for i, p in enumerate(g["picks"])]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "STR2G HYROX", "item": BASE + "/cs/"},
            {"@type": "ListItem", "position": 2, "name": "Články", "item": BASE + HUB},
            {"@type": "ListItem", "position": 3, "name": g["nav"], "item": url}]},
        {"@type": "Article", "headline": g["title"].split(" | ")[0], "description": g["desc"], "inLanguage": "cs",
         "mainEntityOfPage": url, "image": BASE + IMG_JPG, "datePublished": g["date"], "dateModified": g.get("updated", g["date"]),
         "author": _authors(), "publisher": {"@type": "Organization", "@id": BASE + "/#org", "name": "STR2G HYROX", "url": BASE + "/"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faq"]]},
        {"@type": "ItemList", "name": g["picks_h"], "itemListElement": offers},
    ]}
    crumbs = f'<a href="/cs/">STR2G HYROX</a><span aria-hidden="true">/</span><a href="{HUB}">Články</a><span aria-hidden="true">/</span><span>{escape(g["nav"])}</span>'
    hero = f'''<p class="eyebrow">{escape(g["eyebrow"])}</p>
    <h1 class="display">{escape(g["h1"][0])}<br><span class="gold">{escape(g["h1"][1])}</span></h1>
    <p class="lead">{escape(g["lead"])}</p>
    <div class="cta-row"><a class="btn btn-gold" href="#pick">{escape(g["picks_h"])}</a></div>'''
    secs = "".join(f'''
<section>
  <div class="wrap">
    {shead(g["eyebrow"], escape(h))}
    {body}
  </div>
</section>''' for h, body in g["sections"])
    cards = "".join(card(p) for p in g["picks"])
    body = f'''{secs}

<section id="pick">
  <div class="wrap">
    {shead("Programy", escape(g["picks_h"]))}
    <div class="grid">{cards}</div>
    <p class="lp-note">12 týdnů v aplikaci Strong Coach. Jednorázová platba kartou přímo na str2g.com, žádné předplatné. <a href="/storefront/">Všechny programy →</a></p>
  </div>
</section>

{faq_html("cs", g["faq"])}
{hyrox_box()}

<section>
  <div class="wrap">
    {shead("Čti dál", "Další články")}
    <div class="rel">{_related(g["related"])}</div>
  </div>
</section>'''
    return _shell(parts, url=url, title=g["title"], desc=g["desc"], ld=ld, crumbs=crumbs, hero=hero, body=body)


def hub(parts):
    url = BASE + HUB
    title = "Články: HYROX, ATHX, XENOM a CrossFit trénink | STR2G"
    desc = "Články o hybridních fitness závodech od trenérů STR2G: HYROX, ATHX, XENOM a CrossFit. Formáty, srovnání a jak se na ně připravit."
    items = [k for k in ORDER if not A[k].get("draft")]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "STR2G HYROX", "item": BASE + "/cs/"},
            {"@type": "ListItem", "position": 2, "name": "Články", "item": url}]},
        {"@type": "CollectionPage", "name": title.split(" | ")[0], "description": desc, "inLanguage": "cs", "url": url,
         "hasPart": [{"@type": "Article", "headline": A[k]["title"].split(" | ")[0], "url": BASE + A[k]["slug"]} for k in items]},
    ]}
    crumbs = '<a href="/cs/">STR2G HYROX</a><span aria-hidden="true">/</span><span>Články</span>'
    hero = '''<p class="eyebrow">Články</p>
    <h1 class="display">Trénink na závody<br><span class="gold">bez omáčky.</span></h1>
    <p class="lead">Hlavně HYROX, ale i ATHX, XENOM a CrossFit. Jak závody vypadají, kde se ztrácí čas a body a jak se na ně připravit.</p>
    <div class="cta-row"><a class="btn btn-gold" href="#pick">Programy</a><a class="btn btn-ghost" href="/cs/programy/">HYROX programy</a></div>'''
    cards = "".join(f'<a href="{A[k]["slug"]}"><b>{escape(A[k]["title"].split(" | ")[0])}</b><span>{escape(A[k]["desc"])}</span></a>' for k in items)
    hx = ('<a href="/cs/pruvodce-stanicemi/"><b>HYROX průvodce stanicemi</b><span>Všech osm HYROX stanic: technika, chyby, tempo a tréninky. PDF zdarma.</span></a>'
          '<a href="/cs/hyrox-treninkovy-plan/"><b>HYROX tréninkový plán</b><span>Jak postavit trénink na HYROX: běh, síla, stanice a práce pod únavou.</span></a>'
          '<a href="/cs/online-hyrox-trener/"><b>Online HYROX trenér</b><span>Individuální 1:1 koučink: plán jen pro tebe a přímý kontakt s trenérem.</span></a>')
    allp = "".join(card(p) for p in ["athx-basic", "athx-advanced", "athx-competitor", "xenom-basic", "xenom-advanced", "xenom-competitor", "cf-basic", "cf-advanced", "cf-competitor"])
    body = f'''
<section>
  <div class="wrap">
    {shead("HYROX", "Začni u HYROXu")}
    <div class="rel">{hx}</div>
  </div>
</section>

<section>
  <div class="wrap">
    {shead("ATHX · XENOM · CrossFit", "Další formáty")}
    <div class="rel">{cards}</div>
  </div>
</section>
{hyrox_box()}

<section id="pick">
  <div class="wrap">
    {shead("12týdenní programy", "ATHX, XENOM a CrossFit")}
    <div class="grid">{allp}</div>
    <p class="lp-note">Jednorázová platba kartou přímo na str2g.com. <a href="/storefront/">Všechny programy →</a></p>
  </div>
</section>'''
    return _shell(parts, url=url, title=title, desc=desc, ld=ld, crumbs=crumbs, hero=hero, body=body, og_type="website")


def links_html():
    """Odkazy na články do statického bloku storefrontu."""
    items = "".join(f'<li><a href="{A[k]["slug"]}">{escape(A[k]["nav"])}</a></li>' for k in ORDER if not A[k].get("draft"))
    return f'<nav class="sf-articles" aria-label="Články"><h2>Články k programům</h2><ul><li><a href="{HUB}">Všechny články</a></li>{items}</ul></nav>'


def build(root, parts):
    urls = []
    for k in ORDER:
        g = A[k]
        if g.get("draft"):
            continue
        out = root / g["slug"].strip("/") / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(article(k, parts), encoding="utf-8")
        urls.append(BASE + g["slug"])
    out = root / HUB.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(hub(parts), encoding="utf-8")
    urls.insert(0, BASE + HUB)
    print(f"clanky: {len(urls)} written")
    return urls
