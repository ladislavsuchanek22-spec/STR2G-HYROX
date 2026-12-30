"""Road to Warsaw / Berlin: landing page (CZ, EN, DE, PL) a krátký dotazník pro kupující.
Texty jsou v roadto_texts.py, šablona v roadto_template.html, vzhled v roadto.css.
Dotazník ukládá funkce `race-quiz` v Supabase (repo STR2G-coach). Je bez měření a mimo vyhledávače."""
import html, json, re
from pathlib import Path
from roadto_texts import T, W, R, Q, META

HERE = Path(__file__).parent
BASE = "https://str2g.com"
LG = ["cs", "en", "de", "pl"]
URL = {"cs": "/cs/road-to/", "en": "/road-to/", "de": "/de/road-to/", "pl": "/pl/road-to/"}
HOME = {"cs": "/cs/", "en": "/", "de": "/de/", "pl": "/pl/"}
FIRST = {"cs": "warsaw", "en": "warsaw", "de": "berlin", "pl": "warsaw"}
IDS = {"warsaw": "557f79b7-5516-4b1b-8f9b-4ed0a85dfd0b", "berlin": "aebd03e0-e6b0-44bd-bdb5-932554ca0b65"}
UPDATED = "2026-12-30"
QUIZ = "/road-to/questionnaire/"
esc = lambda x: html.escape(x, quote=False)
js = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")

PAGE_JS = """{
const R=%s,$=i=>document.getElementById(i);
const set=k=>{const r=R[k];
 document.querySelectorAll('[data-r]').forEach(e=>{const f=e.dataset.r;e.textContent=f==='short'?'Road to '+r.city:r[f]});
 document.querySelectorAll('[data-race]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.race===k));
 $('bar').innerHTML=r.ph.map(p=>`<i style="flex:${p[0]}"></i>`).join('');
 $('phases').innerHTML=r.ph.map(p=>`<li><div><h3>${p[1]}</h3><time>${p[2]}</time></div><p>${p[3]}</p></li>`).join('');
 $('buy').dataset.program='STR2G Athlete – Road to '+r.city;$('buy').href='/storefront/?program='+r.id};
document.querySelectorAll('[data-race]').forEach(b=>b.addEventListener('click',()=>{set(b.dataset.race);history.replaceState(null,'',location.pathname+location.search+'#'+b.dataset.race)}));
const go=()=>{const h=location.hash.slice(1);if(R[h])set(h)};
go();addEventListener('hashchange',go);
}"""

def _races(i):
    return {k: dict(id=IDS[k], city=r["city"], weeks=f"{r['n']} {W[i]}", date=r["date"][i], pay=r["pay"][i],
                    ph=[[p[0], p[1], p[2][i], p[3][i]] for p in r["ph"]]) for k, r in R.items()}

def _page(l, track):
    i = LG.index(l); race = _races(i); f = race[FIRST[l]]
    b = (HERE / "roadto_template.html").read_text(encoding="utf-8")
    names = {"cs": "Čeština", "en": "English", "de": "Deutsch", "pl": "Polski"}
    fix = {"BUY": f["id"], "WEEKS": f["weeks"], "CITY": f["city"], "HOME": HOME[l],
           "LANGS": "".join(f'<a href="{URL[x]}" hreflang="{x}"{" aria-current=page" if x == l else ""}>{names[x]}</a>' for x in LG)}
    b = re.sub(r"\{\{(\w+)\}\}", lambda m: fix.get(m.group(1)) or esc(T[m.group(1)][i]), b)
    # první závod rovnou v HTML, ať je stránka čitelná i bez skriptu
    b = b.replace('<div class="bar" id="bar" aria-hidden="true"></div>', '<div class="bar" id="bar" aria-hidden="true">' + "".join(f'<i style="flex:{p[0]}"></i>' for p in f["ph"]) + "</div>")
    b = b.replace('<ol class="phases" id="phases"></ol>', '<ol class="phases" id="phases">' + "".join(f"<li><div><h3>{p[1]}</h3><time>{esc(p[2])}</time></div><p>{esc(p[3])}</p></li>" for p in f["ph"]) + "</ol>")
    b = b.replace('<span data-r="date"></span>', f'<span data-r="date">{esc(f["date"])}</span>').replace('<p data-r="pay"></p>', f'<p data-r="pay">{esc(f["pay"])}</p>')
    if FIRST[l] == "berlin":
        b = b.replace('data-race="warsaw" aria-pressed="true"', 'data-race="warsaw" aria-pressed="false"').replace('data-race="berlin" aria-pressed="false"', 'data-race="berlin" aria-pressed="true"')
    alts = "".join(f'<link rel="alternate" hreflang="{x}" href="{BASE}{URL[x]}">\n' for x in LG) + f'<link rel="alternate" hreflang="x-default" href="{BASE}{URL["en"]}">\n'
    ti, de = html.escape(META["title"][i]), html.escape(META["desc"][i])
    return f"""<!DOCTYPE html>
<html lang="{l}">
<head>
<meta charset="utf-8">
{track}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{ti}</title>
<meta name="description" content="{de}">
<meta name="theme-color" content="#050505">
<link rel="canonical" href="{BASE}{URL[l]}">
{alts}<meta property="og:type" content="website">
<meta property="og:title" content="{ti}">
<meta property="og:description" content="{de}">
<meta property="og:url" content="{BASE}{URL[l]}">
<meta property="og:image" content="{BASE}/img/str2g-barcelona-run.webp">
<link rel="icon" href="/favicon.svg?v=2" type="image/svg+xml">
<link rel="preload" as="image" href="/img/str2g-barcelona-run.webp">
<link rel="preconnect" href="https://fonts.googleapis.com/">
<link rel="preconnect" href="https://fonts.gstatic.com/" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;700&family=Barlow+Condensed:ital,wght@0,700;0,800;1,800;1,900&family=JetBrains+Mono:wght@500&display=swap">
<style>
{(HERE / "roadto.css").read_text(encoding="utf-8")}</style>
</head>
<body>
{b.strip()}
<script>{PAGE_JS % js(race)}</script>
</body>
</html>
"""

def _form(i):
    q = lambda k: esc(Q[k][i])
    def ch(name, opts, typ="radio"):
        return '<div class="opts">' + "".join(f'<label class="opt"><input type="{typ}" id="{name}-{v}" name="{name}" value="{v}"><span>{esc(t)}</span></label>' for v, t in opts) + "</div>"
    def fs(k, inner, hint=""):
        return f'<fieldset data-k="{k}"><legend>{q(k)}</legend>' + (f'<p class="hint">{hint}</p>' if hint else "") + inner + "</fieldset>"
    dv = ["Open", "Pro", "Doubles", "Mixed Doubles", "Relay"]
    ek = ["skierg", "rowerg", "sleds", "wall_ball", "sandbag", "kettlebells", "barbell", "treadmill"]
    num = lambda n: [(str(x), str(x) + ("+" if x == n else "")) for x in range(n + 1)]
    return (f'<h1>{q("title")}</h1><p class="lead">{q("sub")}</p><p class="race" id="race"></p><form id="quiz" novalidate>'
        + fs("race_date", f'<select id="race_date" name="race_date" aria-label="{q("race_date")}"></select>')
        + fs("race_division", ch("race_division", [(d.lower().replace(" ", "_"), d) for d in dv]))
        + fs("sex", ch("sex", list(zip(["female", "male"], Q["wm"][i]))))
        + fs("hyrox_count", ch("hyrox_count", num(5)))
        + fs("pr_5k", f'<input id="pr_5k" name="pr_5k" inputmode="numeric" placeholder="24:30" aria-label="{q("pr_5k")}">', q("pr_h"))
        + fs("runs_per_week", ch("runs_per_week", num(6)))
        + fs("equipment", ch("equipment", list(zip(ek, Q["eq"][i])), "checkbox"))
        + fs("program_language", ch("program_language", [("cs", "Čeština"), ("en", "English"), ("de", "Deutsch"), ("pl", "Polski"), ("fr", "Français"), ("it", "Italiano")]))
        + fs("pain", f'<textarea id="injury" name="injury" rows="3" maxlength="1000" aria-label="{q("pain")}"></textarea><label class="cons" id="cons" hidden><input type="checkbox" id="consent" name="consent"><span>{q("consent")}</span></label>', q("pain_h"))
        + f'<p id="err" role="alert" hidden></p><button class="send" type="submit">{q("send")}</button></form>'
        + f'<div id="done" hidden><h1>{q("ok")}</h1><p class="lead">{q("okp")}</p><p><a class="send" href="https://app.str2g.com">{q("app")}</a></p></div>')

QUIZ_CSS = """@font-face{font-family:Inter;font-weight:100 900;font-display:swap;src:url(/dotaznik/vendor/inter-latin-ext.woff2) format('woff2');unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1E00-1E9F}
@font-face{font-family:Inter;src:url(/dotaznik/vendor/inter-latin.woff2) format('woff2');font-weight:100 900;font-display:swap;unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122}
:root{--bg:#050505;--panel:#121211;--line:#33312b;--fg:#fff;--muted:#a9a69d;--accent:#C9A950;color-scheme:dark}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.55 Inter,"Helvetica Neue",Arial,sans-serif}
header{border-bottom:1px solid var(--line)}header div,main{max-width:760px;margin:0 auto;padding:0 20px}header div{display:flex;align-items:center;justify-content:space-between;height:64px}
.logo{font-weight:900;font-style:italic;font-size:24px}.logo b{color:var(--accent)}
.lang{display:flex;gap:4px}.lang button{background:none;border:1px solid var(--line);color:var(--fg);font:inherit;font-size:14px;min-width:42px;min-height:42px;cursor:pointer}.lang button[aria-pressed=true]{background:var(--fg);color:#000}
main{padding-top:40px;padding-bottom:90px}h1{font-weight:900;font-style:italic;font-size:clamp(38px,8vw,64px);line-height:1;margin:0 0 14px;letter-spacing:-.02em}
.lead{color:var(--muted);margin:0 0 22px}.race{font-weight:800;font-size:22px;color:var(--accent);margin:0 0 26px}
fieldset{border:0;border-top:1px solid var(--line);margin:0;padding:22px 0 26px;min-width:0}legend{float:left;width:100%;font-weight:700;font-size:19px;padding:0;margin-bottom:12px}legend+*{clear:both}
.hint{color:var(--muted);font-size:15px;margin:0 0 12px}.opts{display:flex;flex-wrap:wrap;gap:8px}.opt{position:relative}
.opt input{position:absolute;opacity:0;inset:0;width:100%;height:100%;margin:0;cursor:pointer}.opt span{display:block;border:1.5px solid var(--line);background:var(--panel);padding:12px 18px;line-height:1.3}
.opt input:checked+span{background:var(--accent);border-color:var(--accent);color:#000;font-weight:700}.opt input:focus-visible+span{outline:2px solid #fff;outline-offset:2px}
input,select,textarea{font:inherit}select,textarea,#pr_5k{width:100%;background:var(--panel);color:var(--fg);border:1.5px solid var(--line);padding:13px 14px;border-radius:0}
.cons{display:flex;gap:12px;align-items:flex-start;margin-top:14px;font-size:15px}.cons[hidden]{display:none}.cons input{width:22px;height:22px;flex:none;margin:2px 0 0;accent-color:var(--accent)}
#err{color:#ffb4a8}.send{display:inline-block;background:var(--accent);color:#000;border:0;font:inherit;font-weight:800;padding:15px 30px;cursor:pointer;text-decoration:none}.send:disabled{opacity:.6}
:focus-visible{outline:2px solid var(--accent);outline-offset:3px}"""

QUIZ_JS = """{
const P=%s,API='https://nqivuuwnlckgvnohcrlv.supabase.co/functions/v1/race-quiz',$=i=>document.getElementById(i),main=$('main');
const m=/^#([0-9a-f]{64})(?:\\.(cs|en|de|pl))?$/.exec(location.hash),token=m?m[1]:'';
const nav=(navigator.language||'en').slice(0,2);let l=(m&&m[2])||(P[nav]?nav:nav==='sk'?'cs':'en'),race=null,state='load',V={};
const api=b=>fetch(API,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({token,...b})}).then(async r=>{const j=await r.json().catch(()=>({}));if(!r.ok)throw Object.assign(new Error(j.error||r.status),{code:j.error});return j});
const read=()=>{const f=$('quiz');if(!f)return;const v={};f.querySelectorAll('input,select,textarea').forEach(e=>{if(e.type==='radio'){if(e.checked)v[e.name]=e.value}else if(e.type==='checkbox'){if(e.name==='consent')v.consent=e.checked;else if(e.checked)v[e.name]=[...(v[e.name]||[]),e.value]}else v[e.name]=e.value});V=v};
const cons=()=>{$('cons').hidden=!$('injury').value.trim()};
const draw=()=>{document.documentElement.lang=l;document.querySelectorAll('.lang button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.l===l));
 if(state==='load'){main.textContent='…';return}
 if(state==='bad'||state==='neterr'){main.innerHTML='<p class="lead"></p>';main.firstChild.textContent=P[l][state==='bad'?'bad':'fail'];return}
 main.innerHTML=P[l].form;$('race').textContent=race==='berlin'?'HYROX Berlin':'HYROX Warsaw';
 if(state==='done'){main.querySelectorAll(':scope>h1,:scope>.lead,#race').forEach(e=>e.hidden=true);$('quiz').hidden=true;$('done').hidden=false;return}
 const b=race==='berlin',n=b?10:5,f=new Intl.DateTimeFormat(l,{weekday:'long',day:'numeric',month:'long'}),s=$('race_date');
 s.add(new Option(P[l].unk,''));for(let i=0;i<n;i++){const d=(b?21:7)+i;s.add(new Option(f.format(new Date(2027,b?4:3,d)),`2027-0${b?5:4}-${String(d).padStart(2,'0')}`))}
 if(!V.program_language)V.program_language=l;
 $('quiz').querySelectorAll('input,textarea,select').forEach(e=>{if(e.type==='radio')e.checked=V[e.name]===e.value;else if(e.name==='consent')e.checked=!!V.consent;else if(e.type==='checkbox')e.checked=(V[e.name]||[]).includes(e.value);else e.value=V[e.name]||''});cons()};
main.addEventListener('input',()=>{read();cons()});main.addEventListener('change',read);
main.addEventListener('submit',async e=>{e.preventDefault();read();const er=$('err'),btn=main.querySelector('button.send'),say=t=>{er.textContent=t;er.hidden=false};er.hidden=true;
 const miss=['race_division','sex','hyrox_count','runs_per_week','program_language'].filter(k=>!V[k]).map(k=>main.querySelector(`[data-k="${k}"] legend`).textContent);
 if(miss.length)return say(P[l].need+': '+miss.join(', '));
 if((V.injury||'').trim()&&!V.consent)return say(P[l].needc);
 btn.disabled=true;
 try{await api({action:'submit',answers:V});state='done'}catch(x){if(x.code==='submitted')state='done';else{btn.disabled=false;return say(P[l].fail)}}
 draw();scrollTo(0,0)});
document.querySelector('.lang').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;read();if(V.program_language===l)V.program_language=b.dataset.l;l=b.dataset.l;draw()});
draw();
if(!token){state='bad';draw()}else api({action:'open'}).then(r=>{race=r.race;state=r.done?'done':'form';draw()}).catch(x=>{state=x.code==='bad_link'?'bad':'neterr';draw()});
}"""

def _quiz():
    P = {l: dict(form=_form(i), unk=Q["unk"][i], need=Q["need"][i], needc=Q["needc"][i], bad=Q["bad"][i], fail=Q["fail"][i]) for i, l in enumerate(LG)}
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Road to: questionnaire | STR2G</title>
<!-- Osobní dotazník: bez měření, bez cizích skriptů a mimo vyhledávače. -->
<meta name="robots" content="noindex, nofollow">
<meta name="referrer" content="no-referrer">
<meta name="theme-color" content="#050505">
<link rel="icon" href="/favicon.svg?v=2" type="image/svg+xml">
<style>{QUIZ_CSS}</style>
</head>
<body>
<header><div><span class="logo">STR<b>2</b>G</span><span class="lang" role="group" aria-label="Language"><button type="button" data-l="cs">CZ</button><button type="button" data-l="en">EN</button><button type="button" data-l="de">DE</button><button type="button" data-l="pl">PL</button></span></div></header>
<main id="main"></main>
<script>{QUIZ_JS % js(P)}</script>
</body>
</html>
"""

def build(root, track):
    out = {}
    for l in LG:
        d = Path(root) / URL[l].strip("/"); d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(_page(l, track), encoding="utf-8")
        out[l] = BASE + URL[l]
    d = Path(root) / QUIZ.strip("/"); d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(_quiz(), encoding="utf-8")
    print("roadto: 4 stránky + dotazník")
    return out
