"""Připraví složku dist/ pro Cloudflare z hotového webu. Volá ji build na Cloudflare, ostrý web na Netlify ji nepoužívá.
Generátor webu (i18n/build.py nebo build/build.py) musí běžet před ní."""
import json, pathlib, re, shutil, sys, tomllib
ROOT = pathlib.Path(__file__).resolve().parent.parent
K = json.loads((ROOT / "cf/web.json").read_text(encoding="utf-8"))
DIST = ROOT / "dist"
shutil.rmtree(DIST, ignore_errors=True); DIST.mkdir()
NE = set(K["neverejne"]) | {".git", ".github", ".gitignore", ".wrangler", "node_modules", "dist", "cf", "netlify", "netlify.toml", "wrangler.jsonc",
                            "package.json", "package-lock.json", "README.md", "_redirects", "_headers", "__pycache__"}
for p in sorted(ROOT.iterdir()):
    if p.name in NE: continue
    if p.is_dir(): shutil.copytree(p, DIST / p.name, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))
    else: shutil.copy2(p, DIST / p.name)
# Soubory pro funkce (ukázkové týdny, poukazy): veřejně nedostupné, hlídá je worker
(DIST / "__fn").mkdir()
for v in K["proFunkce"]:
    for p in sorted((ROOT / v).iterdir()): shutil.copy2(p, DIST / "__fn" / p.name)
# Náhradní cesta formulářů: místo Netlify Forms vlastní /api/formular
n = 0
for p in list(DIST.rglob("*.html")) + list(DIST.rglob("*.js")):
    s = p.read_text(encoding="utf-8"); t, k = re.subn(r"fetch\('/', ?\{ ?method: ?'POST'", "fetch('/api/formular', { method: 'POST'", s)
    if k: p.write_text(t, encoding="utf-8"); n += k
assert n >= K["minFormularu"], f"formuláře: přepsáno jen {n}"
if not (DIST / "404.html").exists(): shutil.copy2(ROOT / "cf/404.html", DIST / "404.html")
toml = tomllib.loads((ROOT / "netlify.toml").read_text(encoding="utf-8"))
# Přesměrování. Netlify bere /a i /a/ jako totéž, Cloudflare ne, proto obě varianty.
pevna, hvezdy, videl = [], [], set()
def pridej(src, dst, kod):
    if "*" in src:
        if src not in videl: hvezdy.append(f"{src} {dst} {kod}")
        videl.add(src); return
    for s in ({src, src.rstrip("/"), src.rstrip("/") + "/"} if not src.endswith(".html") else {src}):
        if s and s not in videl and s != dst.split("#")[0]: videl.add(s); pevna.append(f"{s} {dst} {kod}")
pravidla = [(r["from"], r["to"], r.get("status", 301)) for r in toml.get("redirects", [])]
f = ROOT / "_redirects"
if f.exists():
    for l in f.read_text(encoding="utf-8").splitlines():
        c = l.split()
        if c and not c[0].startswith("#"): pravidla.append((c[0], c[1], int(c[2].rstrip("!"))))
vynech = []
for a, b, kod in pravidla:
    if a.startswith("http") or kod not in (301, 302, 307, 308): vynech.append(f"{a} {kod}"); continue
    pridej(a, b, kod)
(DIST / "_redirects").write_text("\n".join(pevna + hvezdy) + "\n", encoding="utf-8")
# Hlavičky + zkušební adresa: mimo vyhledávače a bez měření a reklamních pixelů
h = []
for x in toml.get("headers", []):
    h.append(x["for"]); h += [f"  {k}: {v}" for k, v in x["values"].items()]
h += [f"https://{K['jmeno']}.noisy-water-4a96.workers.dev/*", "  X-Robots-Tag: noindex, nofollow",
      "  Content-Security-Policy: script-src 'self' 'unsafe-inline' https://app.str2g.com https://js.stripe.com"]
(DIST / "_headers").write_text("\n".join(h) + "\n", encoding="utf-8")
print(f"dist: {sum(1 for p in DIST.rglob('*') if p.is_file())} souborů, formuláře {n}, přesměrování {len(pevna)}+{len(hvezdy)}, řeší worker/doména: {vynech}")
