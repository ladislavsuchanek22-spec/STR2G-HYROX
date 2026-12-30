"""Články k programům mimo HYROX (ATHX, XENOM, CrossFit) ve všech jazycích webu.

Texty a slugy jsou v i18n/clanky_<jazyk>.py, tady je jen šablona.
Nejsou v hlavní navigaci ani na homepage (str2g.com zůstává hlavně HYROX).
Jsou v sitemap.xml (s hreflang), prolinkované mezi sebou, ze storefrontu a na HYROX programy.
Tlačítka vedou do storefrontu na konkrétní program (/storefront/?program=<uuid z appky>).
Ceny se berou z appky (app_programs.json), záložní cena jen když program v datech chybí.

V textech: HREF:<klíč článku> = odkaz na článek ve stejném jazyce, HREF:programs = HYROX programy,
RULES:athx / RULES:xenom = odkaz na oficiální pravidla.
Zveřejnění článku: draft=False a python3 i18n/build.py.
"""
import importlib
import json
import re
from html import escape
from pages import BASE, NET, EXTRA_CSS, SLUGS, faq_html, shead, price
import app_store
from merchant_ld import add_merchant_fields

LANGS = ["cs", "en", "sk", "de", "pl", "fr", "es", "it", "nl"]
LASTMOD = "2026-12-09"  # při úpravě článků posuň
IMG = "/img/str2g-barcelona-run.webp"
IMG_JPG = "/img/lada-ria-finish-line.jpg"
ORDER = ["prehled", "athx", "athx-vs-hyrox", "xenom", "xenom-z-hyroxu", "crossfit"]

# program -> (uuid v appce, název, dny v týdnu, minut, záložní cena Kč)
P = {
    "athx-basic": ("b9619de5-3d04-4ca2-ad90-04d44b376f97", "12-Week ATHX Basic", 5, 60, 1600),
    "athx-advanced": ("5e3d599c-15e2-4967-a95c-15aae1744136", "12-Week ATHX Advanced", 6, 75, 1900),
    "athx-competitor": ("d07ab15a-6271-4f11-b155-ad6e7fb4a885", "12-Week ATHX Competitor", 6, 90, 2300),
    "xenom-basic": ("e0779437-eda2-4f2e-a296-4587b3d55287", "12-Week XENOM Basic", 4, 60, 1600),
    "xenom-advanced": ("5d7ef0fe-d8a7-43a5-ba7c-abe9d989e50a", "12-Week XENOM Advanced", 5, 75, 1900),
    "xenom-competitor": ("3205954d-3907-4812-905f-6365ca980291", "12-Week XENOM Competitor", 6, 90, 2300),
    "cf-basic": ("8a2ffbb6-eae4-4e71-9d51-8d941dc43246", "12-Week CrossFit Basic", 4, 60, 1600),
    "cf-advanced": ("07957532-1f29-4ddb-9e1a-5f648d226a1d", "12-Week CrossFit Advanced", 5, 75, 1900),
    "cf-competitor": ("b4a93724-8e70-4da6-bd8b-511b4ad0c557", "12-Week CrossFit Competitor", 6, 90, 2300),
}
ALL_PICKS = list(P)
# HYROX programy (hlavní nabídka) pro box na konci článků – názvy a popisy v jazykovém souboru (HY)
HYROX_IDS = ["c18b7800-f596-441d-841e-1e81d444d00c", "bf5b8a49-3c35-4fb5-ba06-837f9f40a650", "cb99bf54-d8b4-433e-a08b-d0fe2a138ee5"]

RULES = {
    "athx": '<a href="https://athxgames.com/" target="_blank" rel="noopener">athxgames.com</a>',
    "xenom": '<a href="https://xenom.global/" target="_blank" rel="noopener">xenom.global</a>',
}
SG = {"en": "/station-guide/", "cs": "/cs/pruvodce-stanicemi/", "pl": "/pl/przewodnik-po-stacjach/", "de": "/de/stationen-guide/"}
HYROX_PROGS = {"en": "/programs/", "cs": "/cs/programy/"}

L = {l: importlib.import_module(f"clanky_{l}") for l in LANGS}


def home(lang):
    return "/" if lang == "en" else f"/{lang}/"


def hyrox_progs(lang):
    return HYROX_PROGS.get(lang, home(lang) + "#programs")


def _price(pid):
    uid, _n, _d, _m, czk = P[pid]
    r = app_store.load().get(uid) or {}
    return int(r["price_cents"]) // 100 if r.get("price_cents") else czk


def store(uid):
    return f"/storefront/?program={uid}"


def live(lang):
    return [k for k in ORDER if k in L[lang].A and not L[lang].A[k].get("draft")]


def _fill(lang, s):
    s = s.replace("HREF:programs", hyrox_progs(lang))
    s = re.sub(r"HREF:([a-z-]+)", lambda m: L[lang].A[m.group(1)]["slug"], s)
    return re.sub(r"RULES:(athx|xenom)", lambda m: RULES[m.group(1)], s)


def card(lang, pid):
    m, u = L[lang], L[lang].UI
    uid, name, days, mins, _czk = P[pid]
    czk = _price(pid)
    main, fx = price(lang, czk)
    fx_html = f'<em class="fx">{fx}</em>' if fx else ""
    return (f'<article class="card"><div class="kind">{escape(u["kind"].format(d=days, dw=u["days"](days), m=mins))}</div>'
            f'<h4>{escape(name)}</h4><div class="price"><b>{main}</b><span>{escape(u["one_time"])}</span>{fx_html}</div>'
            f'<p class="card-sub">{escape(m.SHORT[pid])}</p>'
            f'<div class="actions"><a class="btn btn-gold" href="{store(uid)}" data-program="{escape(name)}" data-value="{czk}">{escape(u["buy"])}</a>'
            f'<a class="btn btn-ghost" href="{store(uid)}">{escape(u["details"])}</a></div></article>')



def home_block(lang):
    """Sekce ATHX / XENOM / CrossFit na hlavní stránku (značka STR2G_FORMATS v index.html)."""
    u = L[lang].UI
    k, h = u["hub_progs"]
    return (f'<!--STR2G_FORMATS-->\n    <div class="group-label" id="formats"><h3>{escape(h)}</h3><p>{escape(k)} · {escape(u["one_time"])}</p></div>\n'
            f'    <div class="grid">{"".join(card(lang, p) for p in ALL_PICKS)}</div>\n'
            f'    <p class="fmt-note">{escape(u["disc"])}</p>\n    <!--/STR2G_FORMATS-->')


def hyrox_box(lang):
    m, u = L[lang], L[lang].UI
    items = "".join(f'<li><a href="{store(uid)}"><b>{escape(n)}</b></a> – {escape(s)}</li>' for uid, (n, s) in zip(HYROX_IDS, m.HY))
    return f'''
<section class="hx-box-wrap">
  <div class="wrap">
    <div class="hx-box">
      <p class="eyebrow">{escape(u["hx_eyebrow"])}</p>
      <h2 class="display">{escape(u["hx_h"][0])} <span class="gold">{escape(u["hx_h"][1])}</span></h2>
      <p class="lead">{escape(u["hx_lead"])}</p>
      <ul class="lp-list">{items}</ul>
      <div class="cta-row"><a class="btn btn-gold" href="{hyrox_progs(lang)}">{escape(u["hyrox_programs"])}</a><a class="btn btn-ghost" href="{SLUGS["plan"][lang]}">{escape(u["plan"])}</a></div>
    </div>
  </div>
</section>'''


CSS = """.lp-p a,.lp-list a,.lp-table a{color:var(--gold,#c9a961);text-decoration:underline}
.card-sub{color:var(--muted,#a9a59a);font-size:15px;line-height:1.45;margin:6px 0 14px}
.card .price b{font-size:28px}.card .price span{color:var(--muted,#a9a59a);font-size:14px;margin-left:6px}.card .price .fx{display:block;font-style:normal;color:var(--muted,#a9a59a);font-size:13px}
.hx-box{border:1px solid var(--line);padding:36px 32px;background:rgba(201,169,80,.06)}
.hx-box h2{font-size:clamp(38px,5vw,64px);line-height:.95;margin:6px 0 16px}.hx-box .lead{max-width:680px}
.rel{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.rel a{display:block;border:1px solid var(--line);padding:20px;color:var(--fg);text-decoration:none}
.rel a:hover{border-color:var(--accent)}.rel b{display:block;font-size:19px;margin-bottom:6px}.rel span{color:var(--muted,#a9a59a);font-size:15px}
.lp-table td:first-child{overflow-wrap:normal;word-break:normal;hyphens:manual;min-width:96px;font-weight:600}
@media(max-width:640px){.lp-table{font-size:14px}.lp-table td{padding:10px 10px 10px 0}}
.disc{color:var(--muted,#a9a59a);font-size:13px;margin-top:18px}
.lang-sw{display:flex;flex-wrap:wrap;gap:6px 14px;font-family:var(--mono);font-size:12px;text-transform:uppercase;letter-spacing:.08em;margin:14px 0}
.lang-sw a{color:var(--muted,#a9a59a);text-decoration:none}.lang-sw a:hover,.lang-sw span{color:var(--accent)}"""


def _related(lang, keys):
    A = L[lang].A
    out = []
    for k in keys:
        g = A.get(k)
        if not g or g.get("draft"):
            continue
        out.append(f'<a href="{g["slug"]}"><b>{escape(g["nav"])}</b><span>{escape(g["desc"][:110].rsplit(" ", 1)[0])}…</span></a>')
    return "".join(out)


def _footer_nav(lang):
    m, u = L[lang], L[lang].UI
    links = "".join(f'<a href="{m.A[k]["slug"]}">{escape(m.A[k]["nav"])}</a>' for k in live(lang))
    return (f'<nav class="guides" aria-label="{escape(u["articles"])}"><a href="{m.HUB}">{escape(u["all_articles"])}</a>{links}'
            f'<a href="{hyrox_progs(lang)}">{escape(u["hyrox_programs"])}</a><a href="/storefront/">{escape(u["store"])}</a></nav>')


def _alts(key):
    """hreflang: jazyk -> URL stejné stránky (key=None je rozcestník)."""
    out = {}
    for l in LANGS:
        if key is None:
            out[l] = BASE + L[l].HUB
        elif key in live(l):
            out[l] = BASE + L[l].A[key]["slug"]
    return out


def _lang_switch(alts, lang):
    items = []
    for l in LANGS:
        if l not in alts:
            continue
        items.append(f'<span>{l}</span>' if l == lang else f'<a href="{alts[l].replace(BASE, "")}" hreflang="{l}" lang="{l}">{l}</a>')
    return '<nav class="lang-sw" aria-label="Language">' + "".join(items) + "</nav>"


def _shell(lang, parts, *, url, title, desc, ld, crumbs, hero, body, alts, og_type="article"):
    tracking, style, fonts, verify, icons = parts
    m, u = L[lang], L[lang].UI
    net = "".join(f'<li><a href="{h}" target="_blank" rel="noopener"><b>{escape(t)}</b></a></li>' for h, t in NET[lang])
    hl = "".join(f'\n<link rel="alternate" hreflang="{l}" href="{h}">' for l, h in alts.items())
    if "en" in alts:
        hl += f'\n<link rel="alternate" hreflang="x-default" href="{alts["en"]}">'
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
{tracking}
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#050505">
{verify}
<link rel="canonical" href="{url}">{hl}
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="{m.LOCALE}">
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

<nav class="nav" aria-label="{escape(u["nav"])}">
  <div class="wrap">
    <a class="logo" href="{home(lang)}" aria-label="STR2G HYROX"><img class="mark" src="/favicon.svg?v=2" alt="" width="34" height="34"><b>STR<span class="gold">2</span>G</b></a>
    <div class="navlinks">
      <a class="txt" href="{hyrox_progs(lang)}">{escape(u["hyrox_programs"])}</a>
      <a class="txt" href="{m.HUB}">{escape(u["articles"])}</a>
      <a class="btn btn-gold" href="#pick">{escape(u["programs"])}</a>
    </div>
  </div>
</nav>

<header class="hero lp-hero" id="top">
  <img class="hero-img" src="{IMG}" alt="" fetchpriority="high">
  <div class="wrap">
    <nav class="crumbs" aria-label="{escape(u["crumbs"])}">{crumbs}</nav>
    {hero}
  </div>
</header>
{body}

<footer>
  <div class="wrap">
    {_footer_nav(lang)}
    {_lang_switch(alts, lang)}
    <nav class="net" aria-label="STR2G"><p class="net-h">STR2G</p><ul>{net}</ul></nav>
    <p class="disc">{escape(u["disc"])}</p>
    <div class="links">
      <a href="https://instagram.com/22segge_coach" target="_blank" rel="noopener">@22segge_coach</a>
      <a href="https://instagram.com/riahrusovskaofficial" target="_blank" rel="noopener">@riahrusovskaofficial</a>
      <a href="{u["privacy"][0]}">{escape(u["privacy"][1])}</a>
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


def sport_img(pid):
    """Vlastní STR2G obrázek programu podle sportu (ne loga ATHX/XENOM/CrossFit)."""
    return {"athx": "/img/str2g-athx-program.jpg", "xenom": "/img/str2g-xenom-program.jpg",
            "cf": "/img/str2g-crossfit-program.jpg"}.get(pid.split("-")[0], IMG_JPG)


def _product(pid):
    """Product pro strukturovaná data; Google Merchant vyžaduje image, doručení a vracení."""
    uid = P[pid][0]
    offer = {"@type": "Offer", "price": str(_price(pid)), "priceCurrency": "CZK",
             "availability": "https://schema.org/InStock", "url": BASE + store(uid)}
    add_merchant_fields(offer)
    return {"@type": "Product", "name": P[pid][1], "url": BASE + store(uid), "image": BASE + sport_img(pid),
            "brand": {"@type": "Brand", "name": "STR2G"}, "description": L["en"].SHORT[pid], "offers": offer}


# Odkaz na STR2G TEN (xenomczech.cz) z článků o XENOM.
TEN_KEYS = ("xenom", "xenom-z-hyroxu", "prehled")
TEN_TXT = {
    "cs": ("Chystáš se na XENOM? Všech 10 disciplín, bodování EPI a kalendář závodů najdeš česky na", "xenomczech.cz", ", i s 12týdenní přípravou STR2G TEN."),
    "sk": ("Chystáš sa na XENOM? Všetkých 10 disciplín, bodovanie EPI a kalendár pretekov nájdeš na", "xenomczech.cz", ", aj s 12-týždňovou prípravou STR2G TEN."),
    "en": ("Getting ready for XENOM? All 10 events, EPI scoring and the race calendar are on", "STR2G TEN", ", with 12-week prep plans."),
    "de": ("Du bereitest dich auf XENOM vor? Alle 10 Disziplinen, die EPI-Wertung und den Rennkalender findest du bei", "STR2G TEN", " (Englisch), mit 12-Wochen-Vorbereitung."),
    "pl": ("Przygotowujesz się do XENOM? Wszystkie 10 konkurencji, punktację EPI i kalendarz zawodów znajdziesz na", "STR2G TEN", " (po angielsku), razem z 12-tygodniowym przygotowaniem."),
    "fr": ("Tu prépares XENOM ? Les 10 épreuves, le score EPI et le calendrier des compétitions sont sur", "STR2G TEN", " (en anglais), avec une préparation de 12 semaines."),
    "es": ("¿Te preparas para XENOM? Las 10 pruebas, la puntuación EPI y el calendario de competiciones están en", "STR2G TEN", " (en inglés), con una preparación de 12 semanas."),
    "it": ("Ti prepari per XENOM? Le 10 prove, il punteggio EPI e il calendario delle gare sono su", "STR2G TEN", " (in inglese), con una preparazione di 12 settimane."),
    "nl": ("Bereid je je voor op XENOM? Alle 10 onderdelen, de EPI-score en de wedstrijdkalender staan op", "STR2G TEN", " (Engels), met een voorbereiding van 12 weken."),
}


def ten_note(lang, key):
    if key not in TEN_KEYS or lang not in TEN_TXT:
        return ""
    a, link, b = TEN_TXT[lang]
    href = "https://xenomczech.cz/" if lang in ("cs", "sk") else "https://xenomczech.cz/en/"
    return f'\n    <p class="lp-note">{escape(a)} <a href="{href}">{escape(link)}</a>{escape(b)}</p>'


def fb_group_box(lang):
    """Pozvánka do Facebook skupiny, jen v češtině (skupina je pro CZ/SK)."""
    if lang != "cs":
        return ""
    return f'''
<section>
  <div class="wrap">
    {shead("Facebook skupina zdarma", "Nejsi na to sám")}
    <p>Hledáš parťáka do Doubles, lístek na závod nebo radu k tréninku? Přidej se k lidem z Česka a Slovenska, co jedou HYROX.</p>
    <div class="cta-row"><a class="btn btn-gold" href="https://www.facebook.com/groups/hyroxczsk/" target="_blank" rel="noopener">Přidat se do skupiny</a></div>
  </div>
</section>
'''


def article(lang, key, parts):
    m, u = L[lang], L[lang].UI
    g = m.A[key]
    url = BASE + g["slug"]
    offers = [{"@type": "ListItem", "position": i + 1, "item": _product(p)} for i, p in enumerate(g["picks"])]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "STR2G HYROX", "item": BASE + home(lang)},
            {"@type": "ListItem", "position": 2, "name": u["articles"], "item": BASE + m.HUB},
            {"@type": "ListItem", "position": 3, "name": g["nav"], "item": url}]},
        {"@type": "Article", "headline": g["title"].split(" | ")[0], "description": g["desc"], "inLanguage": lang,
         "mainEntityOfPage": url, "image": BASE + IMG_JPG, "datePublished": g["date"], "dateModified": g.get("updated", g["date"]),
         "author": _authors(), "publisher": {"@type": "Organization", "@id": BASE + "/#org", "name": "STR2G HYROX", "url": BASE + "/"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faq"]]},
        {"@type": "ItemList", "name": g["picks_h"], "itemListElement": offers},
    ]}
    crumbs = (f'<a href="{home(lang)}">STR2G HYROX</a><span aria-hidden="true">/</span><a href="{m.HUB}">{escape(u["articles"])}</a>'
              f'<span aria-hidden="true">/</span><span>{escape(g["nav"])}</span>')
    hero = f'''<p class="eyebrow">{escape(g["eyebrow"])}</p>
    <h1 class="display">{escape(g["h1"][0])}<br><span class="gold">{escape(g["h1"][1])}</span></h1>
    <p class="lead">{escape(g["lead"])}</p>
    <div class="cta-row"><a class="btn btn-gold" href="#pick">{escape(g["picks_h"])}</a></div>'''
    secs = "".join(f'''
<section>
  <div class="wrap">
    {shead(g["eyebrow"], escape(h))}
    {_fill(lang, body)}
  </div>
</section>''' for h, body in g["sections"])
    cards = "".join(card(lang, p) for p in g["picks"])
    body = f'''{secs}

<section id="pick">
  <div class="wrap">
    {shead(u["programs"], escape(g["picks_h"]))}
    <div class="grid">{cards}</div>
    <p class="lp-note">{escape(u["note"])} <a href="/storefront/">{escape(u["all_programs"])} →</a></p>{ten_note(lang, key)}
  </div>
</section>

{faq_html(lang, g["faq"])}
{hyrox_box(lang)}
{fb_group_box(lang)}
<section>
  <div class="wrap">
    {shead(u["read_more"][0], escape(u["read_more"][1]))}
    <div class="rel">{_related(lang, g["related"])}</div>
  </div>
</section>'''
    return _shell(lang, parts, url=url, title=g["title"], desc=g["desc"], ld=ld, crumbs=crumbs, hero=hero, body=body, alts=_alts(key))


def hub(lang, parts):
    m, u = L[lang], L[lang].UI
    url = BASE + m.HUB
    items = live(lang)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "STR2G HYROX", "item": BASE + home(lang)},
            {"@type": "ListItem", "position": 2, "name": u["articles"], "item": url}]},
        {"@type": "CollectionPage", "name": u["hub_title"].split(" | ")[0], "description": u["hub_desc"], "inLanguage": lang, "url": url,
         "hasPart": [{"@type": "Article", "headline": m.A[k]["title"].split(" | ")[0], "url": BASE + m.A[k]["slug"]} for k in items]},
    ]}
    crumbs = f'<a href="{home(lang)}">STR2G HYROX</a><span aria-hidden="true">/</span><span>{escape(u["articles"])}</span>'
    hero = f'''<p class="eyebrow">{escape(u["articles"])}</p>
    <h1 class="display">{escape(u["hub_h"][0])}<br><span class="gold">{escape(u["hub_h"][1])}</span></h1>
    <p class="lead">{escape(u["hub_lead"])}</p>
    <div class="cta-row"><a class="btn btn-gold" href="#pick">{escape(u["programs"])}</a><a class="btn btn-ghost" href="{hyrox_progs(lang)}">{escape(u["hyrox_programs"])}</a></div>'''
    cards = "".join(f'<a href="{m.A[k]["slug"]}"><b>{escape(m.A[k]["title"].split(" | ")[0])}</b><span>{escape(m.A[k]["desc"])}</span></a>' for k in items)
    hx = ""
    if lang in SG:
        hx += f'<a href="{SG[lang]}"><b>{escape(u["sg"])}</b><span>{escape(u["sg_d"])}</span></a>'
    hx += (f'<a href="{SLUGS["plan"][lang]}"><b>{escape(u["plan"])}</b><span>{escape(u["plan_d"])}</span></a>'
           f'<a href="{SLUGS["coach"][lang]}"><b>{escape(u["coach"])}</b><span>{escape(u["coach_d"])}</span></a>')
    allp = "".join(card(lang, p) for p in ALL_PICKS)
    body = f'''
<section>
  <div class="wrap">
    {shead("HYROX", escape(u["hub_start"]))}
    <div class="rel">{hx}</div>
  </div>
</section>

<section>
  <div class="wrap">
    {shead("ATHX · XENOM · CrossFit", escape(u["hub_more"]))}
    <div class="rel">{cards}</div>
  </div>
</section>
{hyrox_box(lang)}

<section id="pick">
  <div class="wrap">
    {shead(u["hub_progs"][0], escape(u["hub_progs"][1]))}
    <div class="grid">{allp}</div>
    <p class="lp-note">{escape(u["hub_pay"])} <a href="/storefront/">{escape(u["all_programs"])} →</a></p>
  </div>
</section>'''
    return _shell(lang, parts, url=url, title=u["hub_title"], desc=u["hub_desc"], ld=ld, crumbs=crumbs, hero=hero, body=body,
                  alts=_alts(None), og_type="website")


def links_html(lang="cs"):
    """Odkazy na články do statického bloku storefrontu: české články + rozcestníky ostatních jazyků."""
    m, u = L[lang], L[lang].UI
    items = "".join(f'<li><a href="{m.A[k]["slug"]}">{escape(m.A[k]["nav"])}</a></li>' for k in live(lang))
    others = "".join(f'<li><a href="{L[l].HUB}" hreflang="{l}" lang="{l}">{escape(L[l].UI["all_articles"])} ({l.upper()})</a></li>'
                     for l in LANGS if l != lang)
    return (f'<nav class="sf-articles" aria-label="{escape(u["articles"])}"><h2>{escape(u["sf_h"])}</h2><ul>'
            f'<li><a href="{m.HUB}">{escape(u["all_articles"])}</a></li>{items}{others}</ul></nav>')


def build(root, parts):
    """Zapíše stránky. Vrací seznam (url, {jazyk: url}) pro sitemapu."""
    out_urls = []

    def _w(path, html):
        f = root / path.strip("/") / "index.html"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(html, encoding="utf-8")

    for lang in LANGS:
        m = L[lang]
        _w(m.HUB, hub(lang, parts))
        out_urls.append((BASE + m.HUB, _alts(None)))
        for k in live(lang):
            _w(m.A[k]["slug"], article(lang, k, parts))
            out_urls.append((BASE + m.A[k]["slug"], _alts(k)))
    print(f"clanky: {len(out_urls)} written")
    return out_urls
