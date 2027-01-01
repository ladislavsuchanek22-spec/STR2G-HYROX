"""Zásady ochrany osobních údajů: /privacy/ (EN) a /cs/ochrana-osobnich-udaju/ (CS).
Generuje i18n/build.py. Text uprav tady a spusť python3 i18n/build.py.
"""
from pathlib import Path

UPDATED = {"en": "1 January 2027", "cs": "1. 1. 2027"}
PATHS = {"en": "/privacy/", "cs": "/cs/ochrana-osobnich-udaju/"}
EMAIL = "info@ladislavsuchanek.cz"

CONTENT = {
"cs": {
"title": "Zásady ochrany osobních údajů | STR2G",
"h1": "Ochrana osobních údajů",
"updated": "Platné od",
"back": "Zpět na STR2G",
"body": f"""
<p class="lead">Tady najdeš, jaké údaje o tobě na str2g.com sbíráme, proč a co s nimi děláme. Píšeme to lidsky, ale platí to v plném rozsahu.</p>

<h2>Kdo tvoje údaje zpracovává</h2>
<p>Správcem osobních údajů je <b>Ladislav Suchánek, IČO 73562769</b>. Web str2g.com provozuji pod značkou STR2G HYROX společně s Riou Suchánek Hrušovskou.</p>
<p>Se vším, co se týká osobních údajů, mi napiš na <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2>Newsletter</h2>
<ul>
<li><b>Jaké údaje:</b> křestní jméno, e-mail, jazyk webu a stránka, ze které ses přihlásil(a).</li>
<li><b>Proč:</b> abychom ti mohli posílat newsletter. Tréninkové tipy, novinky a nabídky STR2G programů.</li>
<li><b>Na jakém základě:</b> tvůj souhlas, který dáváš odesláním formuláře (čl. 6 odst. 1 písm. a) GDPR).</li>
<li><b>Jak dlouho:</b> dokud se neodhlásíš. Odhlásit se můžeš kdykoliv odkazem v každém e-mailu nebo zprávou na {EMAIL}. Po odhlášení si necháme jen e-mail se záznamem o odhlášení, abychom ti omylem znovu nepsali.</li>
</ul>

<h2>Ukázkový týden zdarma</h2>
<ul>
<li><b>Jaké údaje:</b> křestní jméno, e-mail, jazyk webu a program, jehož ukázku sis stáhl(a).</li>
<li><b>Proč:</b> ukázkový týden v PDF dáváme zdarma výměnou za odběr STR2G newsletteru. Tvoje údaje použijeme k zápisu do newsletteru (viz výše) a k přehledu, o které programy je zájem.</li>
<li><b>Na jakém základě:</b> tvůj souhlas, který dáváš zaškrtnutím políčka ve formuláři (čl. 6 odst. 1 písm. a) GDPR). Podmínka odběru je u formuláře jasně napsaná ještě před odesláním.</li>
<li><b>Jak dlouho:</b> dokud se neodhlásíš z newsletteru. Odhlásit se můžeš kdykoliv jedním klikem v každém e-mailu, PDF ti zůstává.</li>
</ul>

<h2>Cookies, měření a reklama</h2>
<p>Analytické a reklamní nástroje (Google Analytics 4, Google Ads, Meta Pixel) spouštíme jen s tvým souhlasem přes cookie lištu. Pomáhají nám zjistit, odkud lidé na web chodí, co je zajímá a které reklamy fungují. Bez souhlasu se Meta Pixel vůbec nenačte. Google tag se načte, ale do souhlasu běží v režimu Consent Mode, který reklamní ani analytické cookies neukládá.</p>
<p>Souhlas můžeš kdykoliv změnit přes <a href="#" onclick="str2gConsentReset();return false;">Nastavení cookies</a>.</p>
<p>Web si navíc ve tvém prohlížeči pamatuje pár technických věcí, třeba zvolený jazyk nebo to, že jsi zavřel(a) okno newsletteru. Tyhle informace zůstávají jen u tebe.</p>

<h2>Nákup programů</h2>
<p>Programy se kupují přímo na str2g.com. Platbu kartou zpracovává Stripe (Stripe Payments Europe, Ltd., Irsko). Údaje o kartě jdou jen do Stripe, my je nevidíme ani neukládáme.</p>
<p>Po zaplacení ti založíme účet v aplikaci Strong Coach, kterou provozujeme my. Tvůj účet a tréninková data (zapsané výsledky, osobní rekordy, zprávy s trenérem) ukládáme v aplikaci Strong Coach, hostované u Supabase v EU.</p>

<h2 id="dotaznik">Vstupní dotazník pro 1:1 atlety</h2>
<ul>
<li><b>Jaké údaje:</b> kontakt, datum narození, míry, cíle, tréninková historie, denní režim, videa pohybu a zdravotní údaje (bolest, zranění, zdravotní screening, léky, zprávy od lékaře nebo fyzia). U atletů pod 18 let i jméno a e-mail rodiče.</li>
<li><b>Proč:</b> abychom ti bezpečně nastavili testovací týden a trénink na míru.</li>
<li><b>Na jakém základě:</b> naše spolupráce (čl. 6 odst. 1 písm. b) GDPR). U zdravotních údajů tvůj výslovný souhlas, který dáváš zaškrtnutím v dotazníku (čl. 9 odst. 2 písm. a) GDPR). U atletů pod 18 let i souhlas rodiče.</li>
<li><b>Kdo je vidí:</b> jen ty a trenéři STR2G, kteří s tebou pracují. Odpovědi může při přípravě plánu zpracovat i AI asistent trenéra. O tréninku vždycky rozhoduje trenér.</li>
<li><b>Kde jsou:</b> v aplikaci Strong Coach (Supabase, servery v EU), soubory v soukromém úložišti. Na stránce dotazníku neběží žádné měření ani reklama.</li>
<li><b>Jak dlouho:</b> dokud spolu trénujeme, nebo dokud souhlas neodvoláš či nepožádáš o smazání. Napiš na {EMAIL} a dotazník i soubory smažeme. Ze záloh zmizí do 30 dnů.</li>
</ul>

<h2>Komu údaje předáváme</h2>
<p>Údaje neprodáváme. Předáváme je jen službám, bez kterých by web a newsletter nefungovaly:</p>
<ul>
<li><b>MailerLite</b> (UAB MailerLite, Litva): rozesílání newsletteru</li>
<li><b>Stripe</b> (Stripe Payments Europe, Ltd., Irsko): platby kartou za programy</li>
<li><b>Supabase</b> (servery v EU): provoz aplikace Strong Coach, tvůj účet a tréninková data</li>
<li><b>Netlify</b> (USA): hosting webu a záloha přihlášek z formuláře</li>
<li><b>Cloudflare</b> (USA): společná databáze přihlášek z formulářů na mých webech</li>
<li><b>Google Workspace</b> (Irsko / USA): e-mail a interní přehled kontaktů</li>
<li><b>GitHub</b> (USA): noční záloha databáze aplikace Strong Coach, maže se po 30 dnech</li>
<li><b>Resend</b> (USA): odesílání e-mailů z aplikace Strong Coach</li>
<li><b>Google</b> (Irsko / USA): měření návštěvnosti a reklama, jen s tvým souhlasem</li>
<li><b>Meta Platforms</b> (Irsko / USA): měření reklamy, jen s tvým souhlasem</li>
</ul>
<p>U služeb se sídlem v USA probíhá předání na základě rámce EU–USA pro ochranu osobních údajů (Data Privacy Framework) nebo standardních smluvních doložek Evropské komise.</p>

<h2>Tvoje práva</h2>
<p>Máš právo:</p>
<ul>
<li>zjistit, jaké údaje o tobě máme, a dostat jejich kopii,</li>
<li>nechat je opravit nebo smazat,</li>
<li>omezit jejich zpracování nebo vznést námitku,</li>
<li>nechat si je předat v běžném formátu,</li>
<li>kdykoliv odvolat souhlas (zpracování před odvoláním tím zůstává v pořádku),</li>
<li>podat stížnost u Úřadu pro ochranu osobních údajů (<a href="https://uoou.gov.cz" target="_blank" rel="noopener">uoou.gov.cz</a>).</li>
</ul>
<p>Stačí napsat na <a href="mailto:{EMAIL}">{EMAIL}</a>. Odpovíme nejpozději do 30 dnů.</p>

<h2>Změny</h2>
<p>Když tyhle zásady změníme, nová verze bude tady na webu s novým datem.</p>
""",
},
"en": {
"title": "Privacy Policy | STR2G",
"h1": "Privacy Policy",
"updated": "Effective",
"back": "Back to STR2G",
"body": f"""
<p class="lead">This page explains what personal data we collect on str2g.com, why, and what we do with it. Written in plain language, binding all the same.</p>

<h2>Who is responsible for your data</h2>
<p>The data controller is <b>Ladislav Suchánek, company ID (IČO) 73562769</b>, Czech Republic. I run str2g.com under the STR2G HYROX brand together with Ria Suchánek Hrušovská.</p>
<p>For anything related to your personal data, email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>

<h2>Newsletter</h2>
<ul>
<li><b>What we collect:</b> your first name, email address, the site language and the page you signed up on.</li>
<li><b>Why:</b> to send you our newsletter. Training tips, news and offers on STR2G programs.</li>
<li><b>Legal basis:</b> your consent, given by submitting the form (Art. 6(1)(a) GDPR).</li>
<li><b>How long:</b> until you unsubscribe. You can do that anytime via the link in every email or by writing to {EMAIL}. After that we only keep your email with an unsubscribe record, so we never contact you again by mistake.</li>
</ul>

<h2>Free sample week</h2>
<ul>
<li><b>What we collect:</b> your first name, email address, the site language and the program whose sample you downloaded.</li>
<li><b>Why:</b> the PDF sample week is free in exchange for subscribing to the STR2G newsletter. We use your details to add you to the newsletter (see above) and to see which programs people are interested in.</li>
<li><b>Legal basis:</b> your consent, given by ticking the box in the form (Art. 6(1)(a) GDPR). The subscription condition is stated clearly next to the form before you submit it.</li>
<li><b>How long:</b> until you unsubscribe from the newsletter. You can do that anytime with one click in every email, and you keep the PDF.</li>
</ul>

<h2>Cookies, analytics and ads</h2>
<p>Analytics and advertising tools (Google Analytics 4, Google Ads, Meta Pixel) only run if you agree in the cookie banner. They show us where visitors come from, what they're interested in and which ads work. Without your consent the Meta Pixel doesn't load at all. The Google tag loads, but until you agree it runs in Consent Mode, which stores no advertising or analytics cookies.</p>
<p>You can change your choice anytime in <a href="#" onclick="str2gConsentReset();return false;">Cookie settings</a>.</p>
<p>The site also remembers a few technical things in your browser, like your language or that you closed the newsletter window. That information stays on your device.</p>

<h2>Buying a program</h2>
<p>Programs are bought directly on str2g.com. Card payments are processed by Stripe (Stripe Payments Europe, Ltd., Ireland). Your card details go only to Stripe; we never see or store them.</p>
<p>After payment we set up your account in the Strong Coach app, which we run ourselves. Your account and training data (logged results, personal records, messages with your coach) are stored in the Strong Coach app, hosted on Supabase in the EU.</p>

<h2 id="intake">Intake questionnaire for 1:1 athletes</h2>
<ul>
<li><b>What we collect:</b> contact details, date of birth, body measurements, goals, training history, daily routine, movement videos and health data (pain, injuries, health screening, medication, reports from your doctor or physio). For athletes under 18, also a parent's name and email.</li>
<li><b>Why:</b> to set up your test week and individual training safely.</li>
<li><b>Legal basis:</b> our coaching agreement (Art. 6(1)(b) GDPR). For health data, your explicit consent, given by ticking the box in the questionnaire (Art. 9(2)(a) GDPR). For athletes under 18, also a parent's consent.</li>
<li><b>Who sees it:</b> only you and the STR2G coaches working with you. The coach's AI assistant may also process your answers when preparing your plan. Decisions about your training are always made by the coach.</li>
<li><b>Where it's stored:</b> in the Strong Coach app (Supabase, EU servers), with files in private storage. There is no analytics or advertising on the questionnaire page.</li>
<li><b>How long:</b> for as long as we work together, or until you withdraw consent or ask us to delete it. Email {EMAIL} and we'll delete the questionnaire and files. They disappear from backups within 30 days.</li>
</ul>

<h2>Who we share data with</h2>
<p>We never sell your data. We only share it with services the site and newsletter can't run without:</p>
<ul>
<li><b>MailerLite</b> (UAB MailerLite, Lithuania): sending the newsletter</li>
<li><b>Stripe</b> (Stripe Payments Europe, Ltd., Ireland): card payments for programs</li>
<li><b>Supabase</b> (EU servers): running the Strong Coach app, your account and training data</li>
<li><b>Netlify</b> (USA): website hosting and a backup of form signups</li>
<li><b>Cloudflare</b> (USA): shared database of form signups from my websites</li>
<li><b>Google Workspace</b> (Ireland / USA): email and our internal contact list</li>
<li><b>GitHub</b> (USA): nightly backup of the Strong Coach app database, deleted after 30 days</li>
<li><b>Resend</b> (USA): sending emails from the Strong Coach app</li>
<li><b>Google</b> (Ireland / USA): analytics and advertising, only with your consent</li>
<li><b>Meta Platforms</b> (Ireland / USA): ad measurement, only with your consent</li>
</ul>
<p>Transfers to US-based services rely on the EU–US Data Privacy Framework or the European Commission's standard contractual clauses.</p>

<h2>Your rights</h2>
<p>You have the right to:</p>
<ul>
<li>know what data we hold about you and get a copy,</li>
<li>have it corrected or deleted,</li>
<li>restrict or object to its processing,</li>
<li>receive it in a common, portable format,</li>
<li>withdraw your consent at any time (this doesn't affect processing before you withdrew),</li>
<li>lodge a complaint with a data protection authority, in the Czech Republic the Office for Personal Data Protection (<a href="https://uoou.gov.cz/en" target="_blank" rel="noopener">uoou.gov.cz</a>), or the one in your own country.</li>
</ul>
<p>Just email <a href="mailto:{EMAIL}">{EMAIL}</a>. We reply within 30 days.</p>

<h2>Changes</h2>
<p>If we change this policy, the new version will be published here with a new date.</p>
""",
},
}

CSS = """
:root{--bg:#050505;--panel:#0F0F0E;--line:#262521;--fg:#fff;--muted:#9A978F;--accent:#C9A950;
--display:"Barlow Condensed","Arial Narrow",Impact,sans-serif;--body:"Archivo","Helvetica Neue",Arial,sans-serif;--mono:"JetBrains Mono",ui-monospace,Menlo,monospace;color-scheme:dark}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font-family:var(--body);font-size:17px;line-height:1.65;-webkit-font-smoothing:antialiased}
.wrap{max-width:760px;margin:0 auto;padding:0 max(20px,env(safe-area-inset-left,0px))}
header{border-bottom:1px solid var(--line)}
header .wrap{display:flex;align-items:center;justify-content:space-between;height:64px;gap:16px}
.logo{font-family:var(--display);font-weight:900;font-style:italic;font-size:28px;color:var(--fg);text-decoration:none}
.logo span{color:var(--accent)}
header a.back{font-family:var(--mono);font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);text-decoration:none}
header a.back:hover{color:var(--fg)}
main{padding:56px 0 80px}
.eyebrow{font-family:var(--mono);font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:var(--accent);margin:0 0 14px}
h1{font-family:var(--display);font-weight:900;font-style:italic;text-transform:uppercase;font-size:clamp(44px,9vw,76px);line-height:.9;margin:0 0 28px}
h2{font-family:var(--display);font-weight:800;font-style:italic;text-transform:uppercase;font-size:30px;line-height:1;margin:44px 0 14px;padding-top:28px;border-top:1px solid var(--line)}
p,li{color:#D6D3CC}
.lead{font-size:19px;color:var(--fg)}
ul{padding-left:20px}
li{margin:0 0 8px}
b{color:var(--fg)}
a{color:var(--accent)}
a:hover{color:var(--fg)}
a:focus-visible{outline:2px solid var(--accent);outline-offset:3px}
footer{border-top:1px solid var(--line);padding:28px 0 40px;font-family:var(--mono);font-size:12px;color:var(--muted)}
"""


# ---------- Vrácení peněz (refund policy): /refund-policy/ (EN) a /cs/vraceni-penez/ (CS)
REFUND_UPDATED = {"en": "27 October 2026", "cs": "27. 10. 2026"}
REFUND_PATHS = {"en": "/refund-policy/", "cs": "/cs/vraceni-penez/"}
REFUND = {
"cs": {
"title": "Vrácení peněz | STR2G",
"h1": "Vrácení peněz",
"updated": "Platné od",
"back": "Zpět na STR2G",
"body": f"""
<p class="lead">STR2G programy jsou digitální obsah. Po zaplacení je máš hned k dispozici v aplikaci Strong Coach. Proto peníze za zakoupené programy nevracíme.</p>
<h2>Jednorázové programy</h2>
<p>Programy placené jednorázově (8týdenní Singles a Doubles, Taper, Running for HYROX, Race Prep, Advanced) nevracíme, jakmile je program zakoupený a zpřístupněný.</p>
<h2>Měsíční předplatné</h2>
<p>Měsíční předplatné (HYROX Basic, STR2G Athlete, individuální program 1:1) můžeš kdykoliv zrušit v aplikaci Strong Coach. Předplatné pak skončí na konci zaplaceného období a další platby se zastaví. Už zaplacené období nevracíme, ani jeho část, i když předplatné ukončíš v jeho průběhu.</p>
<h2>Digitální obsah a odstoupení od smlouvy</h2>
<p>Nákupem souhlasíš s tím, že ti program zpřístupníme hned, a bereš na vědomí, že tím ztrácíš právo odstoupit od smlouvy do 14 dnů.</p>
<p>Celé podmínky nákupu, včetně odstoupení od smlouvy a reklamací, najdeš v <a href="/cs/obchodni-podminky/">obchodních podmínkách</a>.</p>
<h2>Kontakt</h2>
<p>Pokud máš s nákupem nebo přístupem problém, napiš na <a href="mailto:{EMAIL}">{EMAIL}</a>. Vyřešíme to.</p>
""",
},
"en": {
"title": "Refund policy | STR2G",
"h1": "Refund policy",
"updated": "Effective from",
"back": "Back to STR2G",
"body": f"""
<p class="lead">STR2G programs are digital content. You get access in the Strong Coach app right after payment, so we don't offer refunds on purchased programs.</p>
<h2>One-time programs</h2>
<p>Programs paid once (8-Week Singles and Doubles, Taper, Running for HYROX, Race Prep, Advanced) are non-refundable once purchased and unlocked.</p>
<h2>Monthly subscriptions</h2>
<p>You can cancel a monthly subscription (HYROX Basic, STR2G Athlete, Individual Program 1:1) at any time in the Strong Coach app. It then ends at the end of the paid period and future payments stop. Periods already paid are not refunded, in full or in part, even if you cancel mid-period.</p>
<h2>Digital content and withdrawal</h2>
<p>By purchasing, you agree that we give you access immediately and acknowledge that you lose your 14-day right of withdrawal.</p>
<p>The full terms of purchase, including withdrawal and complaints, are in our <a href="/terms/">terms and conditions</a>.</p>
<h2>Contact</h2>
<p>If something is wrong with your purchase or access, email <a href="mailto:{EMAIL}">{EMAIL}</a> and we'll sort it out.</p>
""",
},
}


def build(root, tracking, fonts, icons):
    _build_doc(root, tracking, fonts, icons, CONTENT, PATHS, UPDATED)
    _build_doc(root, tracking, fonts, icons, REFUND, REFUND_PATHS, REFUND_UPDATED)


def _build_doc(root, tracking, fonts, icons, CONTENT, PATHS, UPDATED):
    for lang, c in CONTENT.items():
        home = "/cs/" if lang == "cs" else "/"
        other = "en" if lang == "cs" else "cs"
        html = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
{tracking}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c["title"]}</title>
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="https://str2g.com{PATHS[lang]}">
<link rel="alternate" hreflang="{lang}" href="https://str2g.com{PATHS[lang]}">
<link rel="alternate" hreflang="{other}" href="https://str2g.com{PATHS[other]}">
{icons}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{fonts}">
<style>{CSS}</style>
</head>
<body>
<header><div class="wrap"><a class="logo" href="{home}">STR<span>2</span>G</a><a class="back" href="{home}">← {c["back"]}</a></div></header>
<main><div class="wrap">
<p class="eyebrow">{c["updated"]} {UPDATED[lang]}</p>
<h1>{c["h1"]}</h1>
{c["body"].strip()}
</div></main>
<footer><div class="wrap">© 2026 STR2G · Ladislav Suchánek · IČO 73562769 · <a href="{PATHS[other]}">{"English" if lang == "cs" else "Česky"}</a></div></footer>
</body>
</html>
"""
        out = Path(root) / PATHS[lang].strip("/") / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html, encoding="utf-8")
    print("privacy pages: 2 written")
