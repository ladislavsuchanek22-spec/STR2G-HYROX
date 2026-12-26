"""SEO dočištění výstupu (26. 12. 2026), spouští se na konci i18n/build.py:
- titulek nad 60 znaků přijde o koncovku „ | STR2G“ (Google by ji stejně utnul)
- popis nad 160 znaků se zkrátí na celou větu / celé slovo
- fotky v hero a pozadí dostanou popis (alt) podle jazyka stránky"""
import re, html
from pathlib import Path

ALT = {
 "lada-ria-finish-line": {"cs": "Láďa a Ria v cíli HYROX závodu", "sk": "Láďa a Ria v cieli pretekov HYROX", "pl": "Láďa i Ria na mecie zawodów HYROX", "de": "Láďa und Ria im Ziel eines HYROX-Rennens", "en": "Láďa and Ria crossing the HYROX finish line"},
 "str2g-barcelona-run": {"cs": "Běh na HYROX Barcelona", "sk": "Beh na HYROX Barcelona", "pl": "Bieg na HYROX Barcelona", "de": "Laufen beim HYROX Barcelona", "en": "Running at HYROX Barcelona"},
 "lada-ria-finish-time": {"cs": "Láďa a Ria s cílovým časem HYROX", "sk": "Láďa a Ria s cieľovým časom HYROX", "pl": "Láďa i Ria z czasem na mecie HYROX", "de": "Láďa und Ria mit ihrer HYROX-Zielzeit", "en": "Láďa and Ria with their HYROX finish time"},
 "lada-ria-race-day": {"cs": "Láďa a Ria v den HYROX závodu", "sk": "Láďa a Ria v deň pretekov HYROX", "pl": "Láďa i Ria w dniu zawodów HYROX", "de": "Láďa und Ria am HYROX-Wettkampftag", "en": "Láďa and Ria on HYROX race day"},
 "lada-finish-help": {"cs": "Láďa pomáhá závodníkovi v cíli HYROX", "sk": "Láďa pomáha pretekárovi v cieli HYROX", "pl": "Láďa pomaga zawodnikowi na mecie HYROX", "de": "Láďa hilft einem Athleten im HYROX-Ziel", "en": "Láďa helping an athlete at the HYROX finish"},
 "ria-coaching-group": {"cs": "Ria vede skupinový HYROX trénink", "sk": "Ria vedie skupinový HYROX tréning", "pl": "Ria prowadzi grupowy trening HYROX", "de": "Ria leitet ein HYROX-Gruppentraining", "en": "Ria coaching a HYROX group session"},
 "ria-class-timer": {"cs": "Ria na HYROX lekci u časomíry", "sk": "Ria na HYROX lekcii pri časomiere", "pl": "Ria na zajęciach HYROX przy zegarze", "de": "Ria in einer HYROX-Stunde an der Uhr", "en": "Ria running a HYROX class on the clock"},
 "str2g-athlete": {"cs": "STR2G Athlete", "sk": "STR2G Athlete", "pl": "STR2G Athlete", "de": "STR2G Athlete", "en": "STR2G Athlete"},
}
LANGS = ("cs", "sk", "pl", "de")
SKIP = {"node_modules", "i18n", "netlify", ".git", "fr", "es", "it", "nl", "storefront", "app"}


def short_desc(d, limit=160):
    if len(d) <= limit:
        return d
    cut = d[:limit]
    m = max(cut.rfind(". "), cut.rfind("! "), cut.rfind("? "))
    if m >= 90:
        return cut[:m + 1]
    return cut[:cut.rfind(" ")].rstrip(",;:–- ") + "…"


def apply(root: Path):
    n = 0
    for f in root.rglob("*.html"):
        rel = f.relative_to(root).parts
        if rel[0] in SKIP or rel == ("index.html",):  # kořenový index.html je zdroj překladů
            continue
        s = f.read_text(encoding="utf-8")
        o = s
        lang = rel[0] if rel[0] in LANGS else "en"

        def t(m):
            raw = html.unescape(m.group(1))
            if len(raw) > 60 and raw.endswith(" | STR2G"):
                return "<title>" + html.escape(raw[:-8], quote=False) + "</title>"
            return m.group(0)
        s = re.sub(r"<title>(.*?)</title>", t, s, count=1, flags=re.S)

        def d(m):
            raw = html.unescape(m.group(2))
            new = short_desc(raw)
            return m.group(0) if new == raw else f'{m.group(1)}{html.escape(new)}"'
        s = re.sub(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")([^"]*)"', d, s)

        def a(m):
            key = m.group(2).split("/")[-1].rsplit(".", 1)[0]
            alt = ALT.get(key, {}).get(lang)
            return f'{m.group(1)}alt="{html.escape(alt)}"' if alt else m.group(0)
        s = re.sub(r'(<img\b[^>]*?src="([^"?]+)[^"]*"[^>]*?)alt=""', a, s)
        if s != o:
            f.write_text(s, encoding="utf-8")
            n += 1
    print(f"seo_polish: {n} stránek upraveno")
