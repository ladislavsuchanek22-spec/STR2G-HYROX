"""Landing page lead magnetu STR2G HYROX Station Guide (PDF, 8 stanic).

/station-guide/ (EN) a /cs/pruvodce-stanicemi/ (CZ). Formulář a stažení řeší i18n/stationguide.html
(Netlify formulář "station-guide"). Odkazy na sem vedou i z ladislavsuchanek.cz a hyrox-prague.eu.
Volá se z i18n/build.py.
"""
import json
from html import escape
from pathlib import Path

from pages import partner_html, BASE, T, card, faq_html, shead, NET
import programs
import guides

URLS = {"en": "/station-guide/", "cs": "/cs/pruvodce-stanicemi/", "pl": "/pl/przewodnik-po-stacjach/", "de": "/de/stationen-guide/"}

STATIONS = [
    # klíč průvodce, EN název, CZ název, vzdálenost, EN popis, CZ popis
    ("skierg", "SkiErg", "SkiErg", "1000 m", "Hip hinge, damper, how not to burn your arms at station one. Quick tip: drive the pull from your hips and breathe out on every stroke. Hold a pace you could repeat twice, because the run after it matters more.", "Práce z boků, damper a jak si hned na první stanici nezničit ruce. Rychlý tip: záběr začni z boků a při každém tahu vydechni. Drž tempo, které bys dal dvakrát po sobě, protože běh po SkiErgu je důležitější."),
    ("sled-push", "Sled push", "Sled push", "50 m", "Body position, short steps and where to rest. Quick tip: arms locked, hips low, short fast steps. If you have to stop, stop at the turn, never in the middle of a length.", "Pozice těla, krátké kroky a kde si odpočinout. Rychlý tip: ruce propnuté, boky nízko, krátké rychlé kroky. Když musíš zastavit, tak na otočce, nikdy uprostřed délky."),
    ("sled-pull", "Sled pull", "Sled pull", "50 m", "Pull with your legs, manage the rope, save your grip. Quick tip: sit low and walk back while pulling, keep the rope in its box so you never trip or get a penalty.", "Táhni nohama, hlídej lano, šetři úchop. Rychlý tip: sedni nízko a při tahu couvej, lano skládej do vymezeného prostoru, ať o něj nezakopneš a nedostaneš trest."),
    ("burpee-broad-jumps", "Burpee broad jumps", "Burpee broad jumps", "80 m", "One rhythm, jump count, no no-reps. Quick tip: shorter jumps in a steady rhythm beat long jumps with breaks. Count in training how many jumps you need for 80 m.", "Jeden rytmus, počet skoků, žádné neplatné opakování. Rychlý tip: kratší skoky v plynulém rytmu jsou rychlejší než dlouhé skoky s pauzami. V tréninku si spočítej, kolik skoků na 80 m potřebuješ."),
    ("rowing", "Rowing", "Veslování", "1000 m", "Legs, body, arms and how to reset at halfway. Quick tip: a damper of 5–7 and 26–28 strokes a minute is faster for most people than a high damper and short pulls.", "Nohy, trup, ruce a jak se v půlce závodu srovnat. Rychlý tip: damper 5–7 a 26–28 záběrů za minutu je pro většinu lidí rychlejší než vysoký odpor a krátké tahy."),
    ("farmers-carry", "Farmers carry", "Farmers carry", "200 m", "Grip, posture and a break plan. Quick tip: plan your breaks before the race. Two longer carries are faster than five short ones, every put-down costs you 3–5 seconds.", "Úchop, držení těla a plán pauz. Rychlý tip: pauzy si naplánuj předem. Dva delší úseky jsou rychlejší než pět krátkých, každé položení stojí 3–5 sekund."),
    ("sandbag-lunges", "Sandbag lunges", "Sandbag lunges", "100 m", "Stride length, standard and a rhythm you can hold. Quick tip: the back knee has to touch the floor on every rep. A slower rhythm without stopping beats sprints with rests.", "Délka kroku, pravidla a rytmus, který udržíš. Rychlý tip: zadní koleno se musí při každém výpadu dotknout země. Pomalejší rytmus bez zastavení je rychlejší než sprinty s pauzami."),
    ("wall-balls", "Wall balls", "Wall balls", "100 reps", "Standards, technique and how to split 100 reps. Quick tip: decide your sets before the race, for example 25-25-20-15-15, and keep the rests short and the same every time.", "Pravidla, technika a jak si rozdělit 100 opakování. Rychlý tip: série si rozhodni před závodem, třeba 25-25-20-15-15, a pauzy drž krátké a pořád stejné."),
]

C = {
    "en": dict(
        title="Free HYROX Station Guide (PDF): All 8 Stations Explained | STR2G",
        desc="Free 64-page HYROX Station Guide by STR2G coaches: technique, common mistakes, race pacing and 12 workouts for every station from SkiErg to Wall Balls.",
        eyebrow="Free PDF · 64 pages",
        h1=("HYROX Station Guide", "All 8 stations. One guide."),
        lead="Technique, the most common mistakes, race pacing and 12 workouts for every HYROX station. From our coaching practice and our own races, in one free PDF.",
        btn="Get the free guide",
        inside_h="What's inside",
        inside_eb="8 chapters",
        per="Every chapter: why the station matters, the race rules, technique step by step, six common mistakes with fixes, how to pace it and 12 workouts, six of them with running.",
        read="Read the short version",
        who_h="Who wrote it",
        who="Ladislav Suchánek and Ria Suchánek Hrušovská, HYROX coaches and active racers behind STR2G. We coach athletes online worldwide and in person in Prague.",
        picks_h="Want the full plan?",
        faq=[
            ("Is the HYROX Station Guide really free?", "Yes. You get the PDF in exchange for subscribing to the STR2G newsletter with HYROX tips and offers. You can unsubscribe anytime with one click."),
            ("What language is the guide in?", "English. A Czech version is available on the Czech page."),
            ("Is it for beginners?", "Yes. Each chapter starts with the rules and basic technique and builds up to pacing and workouts, so it works for a first race and for experienced athletes."),
        ],
        locale="en_GB",
    ),
    "cs": dict(
        title="HYROX Station Guide zdarma (PDF): průvodce všemi 8 stanicemi | STR2G",
        desc="Průvodce všemi 8 HYROX stanicemi zdarma, 64 stran od trenérů STR2G: technika, nejčastější chyby, tempo na závodě a 12 tréninků ke každé stanici.",
        eyebrow="PDF zdarma · 64 stran",
        h1=("HYROX Station Guide", "8 stanic. Jeden průvodce."),
        lead="Technika, nejčastější chyby, tempo na závodě a 12 tréninků ke každé HYROX stanici. Z naší trenérské praxe a vlastních závodů, v jednom PDF zdarma.",
        btn="Chci průvodce zdarma",
        inside_h="Co v něm najdeš",
        inside_eb="8 kapitol",
        per="Každá kapitola: proč na stanici záleží, pravidla závodu, technika krok za krokem, šest nejčastějších chyb a jak je opravit, jak stanici rozvrhnout a 12 tréninků, z toho šest s během.",
        read="Krátká verze (EN)",
        who_h="Kdo ho napsal",
        who="Ladislav Suchánek a Ria Suchánek Hrušovská, HYROX trenéři a aktivní závodníci za značkou STR2G. Trénujeme sportovce online po celém světě i osobně v Praze.",
        picks_h="Chceš celý plán?",
        faq=[
            ("Je průvodce opravdu zdarma?", "Ano. PDF dostaneš výměnou za odběr STR2G newsletteru s tipy na HYROX a nabídkami. Odhlásit se můžeš kdykoli jedním klikem."),
            ("V jakém jazyce průvodce je?", "V češtině. Anglická verze je na anglické stránce."),
            ("Hodí se i pro začátečníky?", "Ano. Každá kapitola začíná pravidly a základní technikou a pokračuje k tempu a tréninkům. Poslouží na první závod i zkušeným závodníkům."),
        ],
        locale="cs_CZ",
    ),
    "pl": dict(
        title="Darmowy HYROX Station Guide (PDF): wszystkie 8 stacji | STR2G",
        desc="Darmowy przewodnik po wszystkich 8 stacjach HYROX, 64 strony od trenerów STR2G: technika, najczęstsze błędy, tempo na zawodach i 12 treningów do każdej stacji.",
        eyebrow="Darmowy PDF · 64 strony",
        h1=("HYROX Station Guide", "8 stacji. Jeden przewodnik."),
        lead="Technika, najczęstsze błędy, tempo na zawodach i 12 treningów do każdej stacji HYROX. Z naszej praktyki trenerskiej i własnych startów, w jednym darmowym PDF.",
        btn="Odbieram przewodnik",
        inside_h="Co jest w środku",
        inside_eb="8 rozdziałów",
        per="Każdy rozdział: dlaczego stacja ma znaczenie, zasady zawodów, technika krok po kroku, sześć najczęstszych błędów i jak je poprawić, jak rozłożyć siły i 12 treningów, w tym sześć z biegiem.",
        read="Krótka wersja (EN)",
        who_h="Kto go napisał",
        who="Ladislav Suchánek i Ria Suchánek Hrušovská, trenerzy HYROX i aktywni zawodnicy stojący za marką STR2G. Trenujemy zawodników online na całym świecie i osobiście w Pradze.",
        picks_h="Chcesz cały plan?",
        faq=[
            ("Czy przewodnik jest naprawdę darmowy?", "Tak. PDF dostajesz w zamian za zapis do newslettera STR2G z poradami HYROX i ofertami. Możesz zrezygnować w każdej chwili jednym kliknięciem."),
            ("W jakim języku jest przewodnik?", "Po polsku. Wersja angielska jest na stronie angielskiej, czeska na czeskiej."),
            ("Czy nadaje się dla początkujących?", "Tak. Każdy rozdział zaczyna się od zasad i podstawowej techniki, a potem przechodzi do tempa i treningów. Przyda się na pierwsze zawody i doświadczonym zawodnikom."),
        ],
        locale="pl_PL",
    ),
    "de": dict(
        title="Gratis HYROX Station Guide (PDF): alle 8 Stationen erklärt | STR2G",
        desc="Gratis Guide zu allen 8 HYROX-Stationen, 64 Seiten von den STR2G-Coaches: Technik, häufigste Fehler, Renntempo und 12 Workouts für jede Station.",
        eyebrow="Gratis PDF · 64 Seiten",
        h1=("HYROX Station Guide", "8 Stationen. Ein Guide."),
        lead="Technik, die häufigsten Fehler, Renntempo und 12 Workouts für jede HYROX-Station. Aus unserer Coaching-Praxis und eigenen Rennen, in einem kostenlosen PDF.",
        btn="Guide gratis holen",
        inside_h="Was drin ist",
        inside_eb="8 Kapitel",
        per="Jedes Kapitel: warum die Station zählt, die Rennregeln, Technik Schritt für Schritt, sechs häufige Fehler und wie du sie behebst, wie du die Station einteilst und 12 Workouts, sechs davon mit Laufen.",
        read="Kurzversion (EN)",
        who_h="Wer ihn geschrieben hat",
        who="Ladislav Suchánek und Ria Suchánek Hrušovská, HYROX-Coaches und aktive Athleten hinter STR2G. Wir coachen Athleten online weltweit und persönlich in Prag.",
        picks_h="Willst du den ganzen Plan?",
        faq=[
            ("Ist der Guide wirklich gratis?", "Ja. Das PDF bekommst du im Austausch für das Abo des STR2G-Newsletters mit HYROX-Tipps und Angeboten. Abmelden kannst du dich jederzeit mit einem Klick."),
            ("In welcher Sprache ist der Guide?", "Auf Deutsch. Die englische Version findest du auf der englischen Seite, die tschechische auf der tschechischen."),
            ("Ist er auch für Einsteiger?", "Ja. Jedes Kapitel beginnt mit den Regeln und der Grundtechnik und geht dann zu Tempo und Workouts. Er hilft beim ersten Rennen genauso wie erfahrenen Athleten."),
        ],
        locale="de_DE",
    ),
}

PL_DESC = {
    "skierg": "Praca z bioder, damper i jak nie spalić rąk już na pierwszej stacji.",
    "sled-push": "Pozycja ciała, krótkie kroki i gdzie odpocząć.",
    "sled-pull": "Ciągnij nogami, pilnuj liny, oszczędzaj chwyt.",
    "burpee-broad-jumps": "Jeden rytm, liczba skoków, zero nieuznanych powtórzeń.",
    "rowing": "Nogi, tułów, ramiona i jak wyrównać się w połowie zawodów.",
    "farmers-carry": "Chwyt, postawa i plan przerw.",
    "sandbag-lunges": "Długość kroku, zasady i rytm, który utrzymasz.",
    "wall-balls": "Zasady, technika i jak rozłożyć 100 powtórzeń.",
}

DE_DESC = {
    "skierg": "Arbeit aus der Hüfte, Damper und wie du dir an Station eins nicht die Arme zerstörst.",
    "sled-push": "Körperposition, kurze Schritte und wo du Pause machst.",
    "sled-pull": "Zieh mit den Beinen, achte aufs Seil, spar den Griff.",
    "burpee-broad-jumps": "Ein Rhythmus, Anzahl Sprünge, keine No-Reps.",
    "rowing": "Beine, Rumpf, Arme und wie du dich zur Halbzeit sortierst.",
    "farmers-carry": "Griff, Haltung und ein Pausenplan.",
    "sandbag-lunges": "Schrittlänge, Regeln und ein Rhythmus, den du hältst.",
    "wall-balls": "Regeln, Technik und wie du 100 Wiederholungen aufteilst.",
}


def page(lang, parts):
    tracking, style, fonts, verify, icons = parts
    c = C[lang]
    u = T[lang]["ui"]
    url = BASE + URLS[lang]
    home = {"en": "/", "cs": "/cs/", "pl": "/pl/", "de": "/de/"}[lang]
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{p}">' for l, p in URLS.items()) + f'<link rel="alternate" hreflang="x-default" href="{BASE}{URLS["en"]}">'
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "STR2G HYROX", "item": BASE + home},
            {"@type": "ListItem", "position": 2, "name": c["h1"][0], "item": url}]},
        {"@type": "WebPage", "@id": url, "url": url, "name": c["title"].split(" | ")[0], "description": c["desc"], "inLanguage": lang,
         "isPartOf": {"@id": BASE + "/#web"}},
        {"@type": "DigitalDocument", "name": "STR2G HYROX Station Guide", "inLanguage": lang, "numberOfPages": 64,
         "isAccessibleForFree": True, "author": [{"@type": "Person", "@id": "https://www.ladislavsuchanek.cz/#person", "name": "Ladislav Suchánek"},
                                                  {"@type": "Person", "@id": "https://riahrusovska.cz/#ria", "name": "Ria Suchánek Hrušovská"}],
         "publisher": {"@id": BASE + "/#org"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]]},
    ]}
    items = []
    for i, (key, en, cz, dist, den, dcz) in enumerate(STATIONS, 1):
        g = guides.GUIDES.get(key)
        link = f' <a href="{g["slug"]}">{escape(c["read"])} →</a>' if g and not g.get("draft") else ""
        name = cz if lang == "cs" else en
        desc = {"en": den, "cs": dcz}.get(lang) or {"pl": PL_DESC, "de": DE_DESC}[lang][key]
        items.append(f'<li><span class="st-no">{i:02d}</span><div><b>{escape(name)}</b> <span class="st-d">{escape(dist)}</span><br>{escape(desc)}{link}</div></li>')
    cards = "".join(card(lang, p, T[lang]["picks"].get(p, "Program")) for p in ["basic", "advanced", "competitor"])
    net = "".join(f'<li><a href="{h}" target="_blank" rel="noopener"><b>{escape(t)}</b></a></li>' for h, t in NET[lang])
    progs = programs.footer_programs(lang)
    sg = (Path(__file__).resolve().parent / "stationguide.html").read_text(encoding="utf-8").rstrip("\n")
    priv = "/cs/ochrana-osobnich-udaju/" if lang == "cs" else "/privacy/"
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
{tracking}
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(c["title"])}</title>
<meta name="description" content="{escape(c["desc"])}">
<meta name="robots" content="index,follow,max-image-preview:large">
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
<meta property="og:image" content="{BASE}/img/lada-ria-finish-line.jpg">
<meta name="twitter:card" content="summary_large_image">
{icons}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{fonts}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{style}</style>
<style>.st-list{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px 40px}}.st-list li{{display:flex;gap:16px;font-size:16px;line-height:1.5;color:var(--muted)}}.st-list b{{color:var(--fg);font-size:18px}}.st-list a{{color:var(--accent);text-decoration:none;font-weight:500}}.st-list a:hover{{text-decoration:underline}}.st-no{{font-family:var(--mono);color:var(--accent);font-size:13px;padding-top:4px}}.st-d{{font-family:var(--mono);font-size:12px;color:var(--accent);margin-left:6px}}.sg-per{{max-width:760px;margin:28px 0 0;font-size:16px;line-height:1.55;color:var(--muted)}}@media (max-width:760px){{.st-list{{grid-template-columns:1fr}}}}</style>
</head>
<body>

<nav class="nav" aria-label="Main">
  <div class="wrap">
    <a class="logo" href="{home}" aria-label="STR2G HYROX"><img class="mark" src="/favicon.svg?v=2" alt="" width="34" height="34"><b>STR<span class="gold">2</span>G</b></a>
    <div class="navlinks">
      <a class="txt" href="{home}#programs">{u["programs"]}</a>
      <button type="button" class="btn btn-gold" data-sg-cta>{escape(c["btn"])}</button>
    </div>
  </div>
</nav>

<header class="hero lp-hero" id="top">
  <img class="hero-img" src="/img/lada-ria-finish-line.webp" alt="" fetchpriority="high">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="{home}">STR2G HYROX</a><span aria-hidden="true">/</span><span>{escape(c["h1"][0])}</span></nav>
    <p class="eyebrow">{escape(c["eyebrow"])}</p>
    <h1 class="display">{escape(c["h1"][0])}<br><span class="gold">{escape(c["h1"][1])}</span></h1>
    <p class="lead">{escape(c["lead"])}</p>
    <div class="cta-row"><button type="button" class="btn btn-gold" data-sg-cta>{escape(c["btn"])}</button></div>
  </div>
</header>

<section>
  <div class="wrap">
    {shead(c["inside_eb"], escape(c["inside_h"]))}
    <ul class="st-list">{"".join(items)}</ul>
    <p class="sg-per">{escape(c["per"])}</p>
    <div class="cta-row" style="margin-top:28px"><button type="button" class="btn btn-gold" data-sg-cta>{escape(c["btn"])}</button></div>
  </div>
</section>

<section>
  <div class="wrap">
    {shead("STR2G", escape(c["who_h"]))}
    <p class="lead" style="max-width:760px">{escape(c["who"])}</p>
  </div>
</section>

<section id="pick">
  <div class="wrap">
    {shead(u["programs"], escape(c["picks_h"]))}
    <div class="grid">{cards}</div>
    <p class="lp-note">{escape(u["pay_note"])} <a href="{home}#programs">{escape(u["all_programs"])} →</a></p>
  </div>
</section>

{faq_html(lang, c["faq"])}

<footer>
  <div class="wrap">
    {progs}
    <nav class="net" aria-label="STR2G"><p class="net-h">STR2G</p><ul>{net}</ul></nav>
    {partner_html(lang)}
    <div class="links">
      <a href="https://instagram.com/22segge_coach" target="_blank" rel="noopener">@22segge_coach</a>
      <a href="https://instagram.com/riahrusovskaofficial" target="_blank" rel="noopener">@riahrusovskaofficial</a>
      <a href="{priv}">{ {"cs": "Ochrana osobních údajů", "pl": "Polityka prywatności", "de": "Datenschutz"}.get(lang, "Privacy policy") }</a>
      <a href="#" onclick="str2gConsentReset();return false;">Cookies</a>
    </div>
  </div>
</footer>
{sg}
</body>
</html>
'''


def build(root, parts):
    out = {}
    for lang, path in URLS.items():
        f = root / path.strip("/") / "index.html"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(page(lang, parts), encoding="utf-8")
        out[lang] = BASE + path
    print(f"station guide landing: {len(out)} written")
    return out
