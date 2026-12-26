"""Vypnuté jazyky (26. 12. 2026): FR, ES, IT, NL.
Stránky dál existují (kdo má odkaz, neskončí na 404), ale:
- mají noindex, follow
- zmizí z hreflang, z přepínače jazyků a ze sitemap.xml
Spouští se jako poslední krok i18n/build.py."""
import re
from pathlib import Path

OFF = ("fr", "es", "it", "nl")
_alt = re.compile(r'\s*<link rel="alternate" hreflang="(?:%s)" href="[^"]*">' % "|".join(OFF))
_sw = re.compile(r'<a href="[^"]*" hreflang="(?:%s)" lang="(?:%s)"[^>]*>[^<]*</a>' % ("|".join(OFF), "|".join(OFF)))
_rob = re.compile(r'<meta name="robots" content="[^"]*">')


def apply(root: Path):
    n = 0
    for f in root.rglob("*.html"):
        rel = f.relative_to(root).parts
        if rel[0] in ("node_modules", ".git", "netlify", "i18n"):
            continue
        s = f.read_text(encoding="utf-8")
        o = _sw.sub("", _alt.sub("", s))
        if rel[0] in OFF:
            if _rob.search(o):
                o = _rob.sub('<meta name="robots" content="noindex, follow">', o)
            else:
                o = o.replace("<head>", '<head>\n<meta name="robots" content="noindex, follow">', 1)
        if o != s:
            f.write_text(o, encoding="utf-8")
            n += 1
    sm = root / "sitemap.xml"
    s = sm.read_text(encoding="utf-8")
    offu = "|".join(OFF)
    s = re.sub(r'\s*<xhtml:link rel="alternate" hreflang="(?:%s)" href="[^"]*"/>' % offu, "", s)
    s = re.sub(r'\s*<url>\s*<loc>https://str2g\.com/(?:%s)/.*?</url>' % offu, "", s, flags=re.S)
    sm.write_text(s, encoding="utf-8")
    print(f"disable_langs: {n} stránek upraveno, sitemap {s.count('<url>')} URL")
