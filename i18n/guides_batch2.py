"""Druhá várka průvodců (prosinec 2026 – leden 2027), podle dotazů ze Search Console.

Každý má draft=True a datum publish: zveřejní je denní GitHub Action (.github/workflows/publikace.yml)
tím, že spustí i18n/build.py. lang určuje jazyk stránky (výchozí en).
"""

RB = '<a href="https://hyrox.com/rulebook/" target="_blank" rel="noopener">HYROX rulebook</a>'

WEIGHTS_EN = """<table class="lp-table"><thead><tr><th>Station</th><th>Women</th><th>Men · Women Pro</th><th>Men Pro</th></tr></thead><tbody>
<tr><td>Sled push (incl. sled)</td><td>102 kg</td><td>152 kg</td><td>202 kg</td></tr>
<tr><td>Sled pull (incl. sled)</td><td>78 kg</td><td>103 kg</td><td>153 kg</td></tr>
<tr><td>Farmers carry</td><td>2 × 16 kg</td><td>2 × 24 kg</td><td>2 × 32 kg</td></tr>
<tr><td>Sandbag lunges</td><td>10 kg</td><td>20 kg</td><td>30 kg</td></tr>
<tr><td>Wall balls</td><td>4 kg</td><td>6 kg</td><td>9 kg</td></tr>
</tbody></table>"""

NEW2 = {
    # ---------------------------------------------------------------- EN 1
    "doubles-rules": dict(
        draft=True, publish="2026-12-08", date="2026-12-08",
        slug="/guides/hyrox-doubles-rules/",
        title="HYROX Doubles Rules: How Doubles Works, Divisions & Weights | STR2G",
        desc="How HYROX Doubles works: both partners run 8 km, you split the stations (you go, I go), Mixed and Pro divisions, weights, running-together rules and penalties.",
        eyebrow="HYROX Doubles",
        h1=("HYROX Doubles rules", "How it actually works."),
        lead="Doubles is HYROX with a partner. You both run every kilometre, then share the work on each station. The format is simple, but a few rules catch teams out on race day. Here is what you need to know before you register.",
        sections=[
            ("The format in one minute", """<ul class="lp-list">
<li><b>Same course as singles:</b> 8 × 1 km run, each followed by one station, in the same order.</li>
<li><b>Both partners run all 8 km.</b> Together, side by side.</li>
<li><b>You split the station work.</b> One works, one rests: the "you go, I go" rule. You decide how much each of you does.</li>
<li><b>You arrive and leave together.</b> You enter and exit every station and the Roxzone as a team.</li>
</ul>"""),
            ("Divisions", """<ul class="lp-list">
<li><b>Women Doubles, Men Doubles, Mixed Doubles</b>: two women, two men, or one woman and one man.</li>
<li><b>Doubles Pro</b> (Women and Men): the heavier Pro weights.</li>
</ul>
<p class="lp-p">Doubles is the most common way into HYROX. The work per person is roughly half of a singles race, but the running is not. Both of you still run the full 8 km.</p>"""),
            ("Weights", WEIGHTS_EN + """
<p class="lp-p"><b>Women Doubles</b> races the Women column. <b>Men Doubles</b> and <b>Mixed Doubles</b> race the Men column. <b>Doubles Pro</b> uses Women Pro or Men Pro. On wall balls each partner throws to the target for their own gender: 2.70 m for women, 3.00 m for men.</p>
<p class="lp-p">SkiErg (1000 m), burpee broad jumps (80 m), rowing (1000 m) and all distances are the same as in singles.</p>"""),
            ("You go, I go: what is allowed", """<ul class="lp-list">
<li><b>Only one partner works at a time.</b> Split metres, lengths or reps any way you like.</li>
<li><b>Sled push:</b> the resting partner walks right behind the sled.</li>
<li><b>Sled pull:</b> the resting partner stays behind and may coach, but must not touch the rope.</li>
<li><b>Farmers carry and lunges:</b> hand the kettlebells or sandbag over sideways or backwards, never forwards.</li>
<li><b>Wall balls:</b> the resting partner stays in the marked area. Hand the ball over or let it drop. Throwing it to your partner mid-squat is a no-rep.</li>
</ul>"""),
            ("Running together and penalties", f"""<p class="lp-p">You must stay together on every run, a few seconds apart at most. Separate on a run or in a station and you get a time penalty. Collect too many and you are out of competition with no official result.</p>
<p class="lp-p">The usual singles penalties also apply: wrong lane or route in the Roxzone, wrong weight, taking the sandbag off your shoulders, missed wall ball reps. Rules are updated every season, so read the current {RB} for your race before you start.</p>"""),
        ],
        picks=["doubles", "basic", "running"],
        faq=[
            ("Do both partners run in HYROX Doubles?", "Yes. Both partners run all 8 × 1 km together. Only the station work is split between you."),
            ("Can both partners work at the same time in HYROX Doubles?", "No. Doubles is you go, I go: one partner works while the other rests. You choose how to split the metres or reps."),
            ("What weights does Mixed Doubles use?", "Mixed Doubles races the Men Open weights: sled push 152 kg, sled pull 103 kg, farmers carry 2 × 24 kg, sandbag 20 kg and a 6 kg wall ball. Each partner throws to the target height for their own gender."),
            ("Is HYROX Doubles easier than singles?", "The station work per person is roughly half, but you both still run the full 8 km. Doubles is a great first race, and at the front it is just as hard as singles."),
        ],
    ),
    # ---------------------------------------------------------------- SK 1
    "sk-ako-sa-pripravit": dict(
        lang="sk", nav="Ako sa pripraviť na HYROX",
        draft=True, publish="2026-12-11", date="2026-12-11",
        slug="/sk/ako-sa-pripravit-na-hyrox/",
        title="Ako sa pripraviť na HYROX: tréningový plán na prvé preteky | STR2G",
        desc="Ako sa pripraviť na HYROX: koľko týždňov, ako vyzerá tréningový týždeň, beh a stanice, najčastejšie chyby a ako si vybrať prvé preteky. Od trénerov, ktorí sami pretekajú.",
        eyebrow="HYROX príprava",
        h1=("Ako sa pripraviť na HYROX", "Plán, nie náhodné tréningy."),
        lead="HYROX nie je náhodný ťažký workout. Je to 8 kilometrov behu a 8 staníc, ktoré robíš unavený. Kto trénuje len \"aby to bolelo\", dobehne. Kto trénuje podľa plánu, dobehne rýchlejšie a s úsmevom.",
        sections=[
            ("Čo ťa na pretekoch čaká", """<p class="lp-p">8 × 1 km behu a po každom kilometri jedna stanica: SkiErg 1000 m, sled push 50 m, sled pull 50 m, burpee broad jumps 80 m, veslovanie 1000 m, farmers carry 200 m, sandbag lunges 100 m a 100 wall balls. Trať je na všetkých pretekoch rovnaká, takže sa dá presne natrénovať.</p>
<p class="lp-p">Väčšinu času strávíš behom. Výkon preto stojí na štyroch veciach: beh, sila, technika na staniciach a schopnosť držať tempo, keď si unavený.</p>"""),
            ("Koľko týždňov potrebuješ", """<ul class="lp-list">
<li><b>Trénuješ pravidelne (behávaš aj cvičíš so záťažou):</b> zhruba 12 týždňov priamo na preteky.</li>
<li><b>Začínaš od nuly alebo po pauze:</b> pridaj 6–8 týždňov na bežeckú základňu a silu. Potom 12 týždňov prípravy.</li>
<li><b>Posledné dva týždne</b> sú vyladenie (taper): menej objemu, rovnaká kvalita. Nie čas na dobiehanie.</li>
</ul>"""),
            ("Ako vyzerá tréningový týždeň", """<ol class="lp-steps">
<li><b>Ľahký beh 40–60 min.</b> Pomalé tempo, pri ktorom sa dá rozprávať. Buduje motor.</li>
<li><b>Sila celého tela.</b> Drep, mŕtvy ťah, výpady, tlaky a príťahy. Silné nohy sú na saniach a výpadoch polovica úspechu.</li>
<li><b>Intervaly behu</b> v pretekovom tempe, napríklad 5 × 1 km s krátkou pauzou.</li>
<li><b>Beh + stanice.</b> Kilometer behu a jedna stanica, opakovane. Toto je srdce HYROX tréningu: beh pod únavou.</li>
<li><b>Voliteľne mobilita a regenerácia.</b> Spánok a jedlo sú súčasťou plánu, nie bonus.</li>
</ol>
<p class="lp-p">Štyri až päť tréningov týždenne stačí. Dôležitejšie než počet je, aby každý tréning mal jasný cieľ.</p>"""),
            ("Najčastejšie chyby", """<ul class="lp-list">
<li><b>Málo behu.</b> Stanice sú zábavnejšie, ale preteky sa vyhrávajú na kilometroch.</li>
<li><b>Každý tréning na doraz.</b> Bez ľahkých dní sa unavíš, nie zlepšíš.</li>
<li><b>Stanice len na čerstvo.</b> Na pretekoch ich robíš po behu. Tak ich aj trénuj.</li>
<li><b>Rýchly štart.</b> Prvé dva kilometre rozhodujú, ako budeš vyzerať na wall balls.</li>
<li><b>Bez znalosti pravidiel.</b> Hĺbka drepu pri wall balls, sandbag celý čas na pleciach, čo je no-rep. Prečítaj si pravidlá pred pretekmi.</li>
</ul>"""),
            ("Ako si vybrať prvé preteky", """<p class="lp-p">Počítaj od pretekov dozadu: na 12-týždňovú prípravu potrebuješ termín aspoň tri mesiace dopredu. Ak si nie si istý, začni v kategórii Doubles: behá sa celých 8 km, ale prácu na staniciach si delíš s partnerom. Prehľad pretekov, kam to máš zo Slovenska najbližšie, nájdeš v článku <a href="/sk/hyrox-preteky-slovensko/">HYROX preteky pre Slovákov</a>.</p>"""),
        ],
        picks=["basic", "raceprep", "singles"],
        faq=[
            ("Ako dlho sa pripravovať na HYROX?", "Pri pravidelnom tréningu zhruba 12 týždňov na konkrétne preteky. Ak začínaš od nuly, pridaj 6–8 týždňov na beh a silu."),
            ("Koľkokrát týždenne trénovať na HYROX?", "Štyri až päť tréningov: ľahký beh, sila, intervaly behu a tréning, kde kombinuješ beh so stanicami."),
            ("Zvládnem HYROX ako začiatočník?", "Áno. Kategória Open a hlavne Doubles sú pre začiatočníkov. Kľúčom je pravidelný beh a rozumné tempo na pretekoch."),
        ],
    ),
    # ---------------------------------------------------------------- EN 2
    "stations-weights": dict(
        draft=True, publish="2026-12-15", date="2026-12-15",
        slug="/guides/hyrox-stations-and-weights/",
        title="HYROX Stations in Order: Distances, Reps & Weights for Every Division | STR2G",
        desc="All 8 HYROX stations in race order with distances, reps and weights for Women, Men, Pro and Doubles: SkiErg, sleds, burpee broad jumps, row, farmers carry, lunges, wall balls.",
        eyebrow="HYROX guide",
        h1=("HYROX stations", "Order, distances and weights."),
        lead="Every HYROX race in the world uses the same course: 8 × 1 km run, each followed by one station, always in the same order. That is what makes it trainable. Here is the full list with the numbers for every division.",
        sections=[
            ("The 8 stations in race order", """<table class="lp-table"><thead><tr><th>#</th><th>Station</th><th>Distance / reps</th></tr></thead><tbody>
<tr><td>1</td><td><a href="/guides/hyrox-skierg/">SkiErg</a></td><td>1000 m</td></tr>
<tr><td>2</td><td><a href="/guides/hyrox-sled-push/">Sled push</a></td><td>50 m (4 × 12.5 m)</td></tr>
<tr><td>3</td><td><a href="/guides/hyrox-sled-pull-technique/">Sled pull</a></td><td>50 m (4 × 12.5 m)</td></tr>
<tr><td>4</td><td><a href="/guides/hyrox-burpee-broad-jumps/">Burpee broad jumps</a></td><td>80 m</td></tr>
<tr><td>5</td><td><a href="/guides/hyrox-rowing/">Rowing</a></td><td>1000 m</td></tr>
<tr><td>6</td><td><a href="/guides/hyrox-farmers-carry/">Farmers carry</a></td><td>200 m</td></tr>
<tr><td>7</td><td><a href="/guides/hyrox-sandbag-lunges/">Sandbag lunges</a></td><td>100 m</td></tr>
<tr><td>8</td><td><a href="/guides/hyrox-wall-balls/">Wall balls</a></td><td>100 reps</td></tr>
</tbody></table>
<p class="lp-p">Before each station you run 1 km. That makes 8 km of running in total, plus the Roxzone, the transition area between the running track and the stations.</p>"""),
            ("Weights by division", WEIGHTS_EN + """
<p class="lp-p">Sled weights include the sled itself. Wall ball targets are 2.70 m for women and 3.00 m for men. SkiErg, rowing and burpee broad jumps have no added weight, and every distance is the same in every division.</p>"""),
            ("Which column is yours", """<ul class="lp-list">
<li><b>Women Open</b> and <b>Women Doubles</b>: Women.</li>
<li><b>Men Open</b>, <b>Men Doubles</b>, <b>Mixed Doubles</b> and <b>Women Pro</b>: Men · Women Pro.</li>
<li><b>Men Pro</b>: Men Pro.</li>
<li><b>Doubles Pro</b>: Women Pro or Men Pro, depending on the team.</li>
</ul>
<p class="lp-p">Not sure between Open and Pro? Read <a href="/guides/hyrox-pro-vs-open/">HYROX Pro vs Open</a>.</p>"""),
            ("How to use this in training", """<ul class="lp-list">
<li><b>Train at race weight</b> most of the time, and sometimes one step heavier, so race day feels lighter.</li>
<li><b>Train stations after running</b>, not only fresh. In the race every station starts with tired legs.</li>
<li><b>Learn the standards:</b> wall ball depth, sandbag on the shoulders, no steps between burpees. A no-rep costs more than slow reps.</li>
</ul>
<p class="lp-p">Rules and weights can change between seasons. Check the current <a href="https://hyrox.com/rulebook/" target="_blank" rel="noopener">HYROX rulebook</a> before race day.</p>"""),
        ],
        picks=["basic", "raceprep", "competitor"],
        faq=[
            ("What is the order of HYROX stations?", "SkiErg 1000 m, sled push 50 m, sled pull 50 m, burpee broad jumps 80 m, rowing 1000 m, farmers carry 200 m, sandbag lunges 100 m and 100 wall balls, each after a 1 km run."),
            ("How heavy is the HYROX sled push?", "Including the sled: 102 kg for Women Open, 152 kg for Men Open and Women Pro, 202 kg for Men Pro."),
            ("What weight are the HYROX sandbag lunges?", "10 kg for Women Open, 20 kg for Men Open and Women Pro, 30 kg for Men Pro, over 100 m."),
            ("How heavy are the HYROX farmers carry kettlebells?", "2 × 16 kg for Women Open, 2 × 24 kg for Men Open and Women Pro, 2 × 32 kg for Men Pro, over 200 m."),
        ],
    ),
    # ---------------------------------------------------------------- SK 2
    "sk-preteky": dict(
        lang="sk", nav="HYROX preteky pre Slovákov",
        draft=True, publish="2026-12-18", date="2026-12-18",
        slug="/sk/hyrox-preteky-slovensko/",
        title="HYROX preteky 2026/27 najbližšie Slovensku: Viedeň, Katovice a ďalšie | STR2G",
        desc="Kde pretekať na HYROX zo Slovenska v sezóne 2026/27: Viedeň, Katovice, Varšava, Krakov. Termíny, koľko týždňov máš na prípravu a ako si vybrať kategóriu.",
        eyebrow="HYROX preteky",
        h1=("HYROX preteky 2026/27", "Najbližšie zo Slovenska."),
        lead="Najbližšie HYROX preteky pre Slovákov sú pár hodín autom. Z Bratislavy je to do Viedne kúsok, zo severu Slovenska do Katovíc. Tu je prehľad termínov a koľko času ti zostáva na prípravu.",
        sections=[
            ("Kalendár pretekov v okolí", """<table class="lp-table"><thead><tr><th>Mesto</th><th>Termín</th><th>Pre koho najbližšie</th></tr></thead><tbody>
<tr><td><b>Viedeň</b></td><td><b>19.–21. 2. 2027</b></td><td>Bratislava, západné Slovensko (Messe Wien)</td></tr>
<tr><td><b>Katovice</b></td><td><b>19.–21. 2. 2027</b></td><td>Žilina, sever Slovenska</td></tr>
<tr><td>Varšava</td><td>7.–11. 4. 2027</td><td>PGE Narodowy</td></tr>
<tr><td>Krakov</td><td>7.–9. 5. 2027</td><td>sever a východ Slovenska (EXPO Kraków)</td></tr>
</tbody></table>
<p class="lp-p">Prvé HYROX preteky v Budapešti boli 17. 10. 2026 v Hungexpo. Ďalší termín sleduj na hyrox.com. Zdroj: <a href="https://hyrox.com/find-my-race/" target="_blank" rel="noopener">HYROX Find My Race</a> a stránky jednotlivých pretekov, stav k decembru 2026. Termíny a vstupenky si vždy over na hyrox.com. Obľúbené kategórie sa vypredávajú rýchlo.</p>"""),
            ("Koľko času máš na prípravu", """<ul class="lp-list">
<li><b>Viedeň a Katovice (február):</b> zhruba 9 týždňov od konca decembra. Ak trénuješ pravidelne, je to tesne, ale dá sa.</li>
<li><b>Varšava (apríl):</b> skoro 4 mesiace. Dobrá voľba na prvé preteky.</li>
<li><b>Krakov (máj):</b> 5 mesiacov. Ideálne, ak začínaš alebo sa vraciaš po pauze.</li>
</ul>
<p class="lp-p">Ako postaviť prípravu krok za krokom, popisujeme v článku <a href="/sk/ako-sa-pripravit-na-hyrox/">Ako sa pripraviť na HYROX</a>.</p>"""),
            ("Ktorú kategóriu zvoliť", """<ul class="lp-list">
<li><b>Open</b>: štandardné váhy, pre väčšinu pretekárov.</li>
<li><b>Doubles</b>: dvojica, obaja bežia celých 8 km, stanice si delíte. Najlepší vstup do HYROX.</li>
<li><b>Pro</b>: ťažšie váhy. Pre skúsených, ktorí už Open zvládajú bez problémov.</li>
<li><b>Relay</b>: štafeta štyroch, každý odbehne 2 km a dve stanice.</li>
</ul>"""),
            ("Na čo myslieť pri výbere", """<ol class="lp-steps">
<li><b>Počítaj od pretekov dozadu.</b> Posledný týždeň je vyladenie, nie ťažký tréning.</li>
<li><b>Čas štartu uvidíš až po registrácii.</b> Na veľkých pretekoch idú vlny od rána do večera.</li>
<li><b>Ubytovanie rieš hneď.</b> Pretekový víkend znamená tisíce ľudí v jednom meste.</li>
<li><b>Prečítaj si pravidlá novej sezóny.</b> Menia sa každý rok.</li>
</ol>"""),
        ],
        picks=["raceprep", "basic", "singles"],
        faq=[
            ("Kde sú najbližšie HYROX preteky zo Slovenska?", "V sezóne 2026/27 sú najbližšie Viedeň a Katovice, obe 19.–21. februára 2027. Na jar potom Varšava a Krakov."),
            ("Kedy je HYROX Viedeň 2027?", "19.–21. februára 2027 v Messe Wien. Termíny a vstupenky si vždy over na hyrox.com."),
            ("Ako dlho sa pripravovať na HYROX?", "Pri pravidelnom tréningu zhruba 12 týždňov na konkrétne preteky. Ak začínaš od nuly, pridaj pár týždňov na beh a silu."),
        ],
    ),
    # ---------------------------------------------------------------- EN 3
    "doubles-strategy": dict(
        draft=True, publish="2026-12-22", date="2026-12-22",
        slug="/guides/hyrox-doubles-strategy/",
        title="HYROX Doubles Strategy: How to Split Every Station With Your Partner | STR2G",
        desc="HYROX Doubles strategy station by station: how to split SkiErg, sleds, burpee broad jumps, row, farmers carry, lunges and wall balls, plus pacing and hand-over tips.",
        eyebrow="HYROX Doubles",
        h1=("Doubles strategy", "Split it smart, not 50/50."),
        lead="Two equally fit teams can finish minutes apart. The difference is the plan: who does what, how often you switch, and whether you run as one. Here is how we split every station when we race Mixed Doubles.",
        sections=[
            ("Three rules before the stations", """<ul class="lp-list">
<li><b>The slower runner sets the pace.</b> You run all 8 km together. If one of you blows up on the runs, the whole race goes.</li>
<li><b>Short turns beat long turns.</b> Fresh hands and legs move faster. Hand-overs cost seconds; dying on a long set costs minutes.</li>
<li><b>Play to strengths, but not to exhaustion.</b> The stronger partner can do more on the sleds, just not so much that they can't run the next kilometre.</li>
</ul>"""),
            ("Station by station", """<ul class="lp-list">
<li><b>SkiErg 1000 m:</b> switch every 100–250 m. Swaps on a machine are fast, so keep the pieces short and hard.</li>
<li><b>Sled push 50 m:</b> switch every length (12.5 m). A heavy pusher can take three lengths, but keep it one-for-one if you're close in strength.</li>
<li><b>Sled pull 50 m:</b> switch every length. The resting partner can tidy the rope and call the pace.</li>
<li><b>Burpee broad jumps 80 m:</b> 10–20 m each. Short sections keep the rhythm and the heart rate in check.</li>
<li><b>Rowing 1000 m:</b> like the SkiErg, 100–250 m pieces. The rower sets the damper once and leaves it.</li>
<li><b>Farmers carry 200 m:</b> switch at course markers. Grip fades fast, so short and frequent wins.</li>
<li><b>Sandbag lunges 100 m:</b> 10–25 m each. Hand the bag over sideways or backwards, never forwards.</li>
<li><b>Wall balls 100 reps:</b> sets of 10–15. Hand the ball over or let it drop. Never throw it to your partner.</li>
</ul>"""),
            ("Hand-overs that save time", """<ul class="lp-list">
<li><b>Agree the split before race day</b> and write it down. Nobody makes good decisions at minute 50.</li>
<li><b>Call the switch out loud:</b> "five more", "last one". The partner is ready before the hand-over.</li>
<li><b>The resting partner rests actively:</b> breathe, shake out the arms, get into position.</li>
<li><b>Practise the hand-overs in training.</b> Kettlebells, sandbag, wall ball. They are part of the race.</li>
</ul>"""),
            ("A Doubles session to try", """<ol class="lp-steps">
<li>4 rounds: 1 km run together at race pace + one station split as planned.</li>
<li>Rotate the stations each week so you test every split.</li>
<li>Time each station. After four weeks you know exactly where your plan works and where it doesn't.</li>
</ol>
<p class="lp-p">New to the format? Start with <a href="/guides/hyrox-doubles-rules/">HYROX Doubles rules</a> and <a href="/guides/hyrox-doubles-training/">HYROX Doubles training</a>.</p>"""),
        ],
        picks=["doubles", "running", "basic"],
        faq=[
            ("How should we split the stations in HYROX Doubles?", "Short turns: 100–250 m on SkiErg and row, one length at a time on the sleds, 10–20 m on burpee broad jumps and lunges, and wall balls in sets of 10–15."),
            ("Should the stronger partner do more work in Doubles?", "On strength stations like the sleds, yes, a bit more. But both of you run every kilometre, so never so much that the stronger partner can't keep the running pace."),
            ("Who sets the running pace in HYROX Doubles?", "The slower runner. You must run together, and a partner who blows up on the runs costs the team far more than any station."),
        ],
    ),
    # ---------------------------------------------------------------- EN 4
    "12-week-plan": dict(
        draft=True, publish="2026-12-29", date="2026-12-29",
        slug="/guides/12-week-hyrox-training-plan/",
        title="12-Week HYROX Training Plan: Phases, Weekly Structure & Key Sessions | STR2G",
        desc="How a 12-week HYROX training plan is built: base, build, race-specific and taper phases, a sample training week and the key sessions that make you faster on race day.",
        eyebrow="HYROX training plan",
        h1=("12-week HYROX plan", "One block, one race."),
        lead="Twelve weeks is the sweet spot for a HYROX race: long enough to build real fitness, short enough to stay focused. The plan below is how we structure race preparation for our athletes, phase by phase.",
        sections=[
            ("The four phases", """<table class="lp-table"><thead><tr><th>Weeks</th><th>Phase</th><th>Focus</th></tr></thead><tbody>
<tr><td>1–4</td><td>Base</td><td>Easy running volume, full-body strength, station technique</td></tr>
<tr><td>5–8</td><td>Build</td><td>Race-pace running, running after stations, heavier station work</td></tr>
<tr><td>9–11</td><td>Race-specific</td><td>Race simulations, pacing, transitions, hitting your splits</td></tr>
<tr><td>12</td><td>Taper</td><td>Less volume, same intensity, fresh legs on race day</td></tr>
</tbody></table>"""),
            ("A typical training week", """<ol class="lp-steps">
<li><b>Easy run</b> 40–60 min, conversational pace. The engine everything else stands on.</li>
<li><b>Strength:</b> squat, deadlift, lunges, push and pull. Strong legs make the sleds and lunges manageable.</li>
<li><b>Running intervals</b> at race pace, for example 5 × 1 km with short rest.</li>
<li><b>Compromised running:</b> 1 km run + station, repeated. This is the HYROX session.</li>
<li><b>Optional fifth day:</b> long easy run or a second strength session, depending on your weak spot.</li>
</ol>
<p class="lp-p">Four to five sessions a week is enough for most people. Every session needs a clear job. Random hard workouts make you tired, not faster.</p>"""),
            ("Key sessions by phase", """<ul class="lp-list">
<li><b>Base:</b> 3 × 10 min easy run with 2 min station technique between.</li>
<li><b>Build:</b> 6 × (1 km run at race pace + 1 station at race weight), 2 min rest.</li>
<li><b>Race-specific:</b> half simulation (4 km + 4 stations) in week 9, full simulation in week 10 at 90% effort.</li>
<li><b>Taper:</b> 3 × 1 km at race pace + short station pieces. Sharp, not tired.</li>
</ul>
<p class="lp-p">How to handle the final two weeks is covered in <a href="/guides/hyrox-taper/">HYROX taper</a>. Why running after stations matters so much is in <a href="/guides/hyrox-compromised-running/">compromised running</a>.</p>"""),
            ("When 12 weeks isn't right", """<ul class="lp-list">
<li><b>Starting from zero:</b> add 6–8 weeks of base running and strength before the 12-week block.</li>
<li><b>Race in 8 weeks:</b> skip most of the base phase and start with build.</li>
<li><b>Race in 2 weeks:</b> it's taper time. You can't build fitness now, only protect it.</li>
</ul>"""),
        ],
        picks=["raceprep", "advanced", "singles"],
        faq=[
            ("Is 12 weeks enough to prepare for HYROX?", "Yes, if you already train regularly. If you start from zero, add 6–8 weeks of base running and strength first."),
            ("How many days a week should I train for HYROX?", "Four to five: easy running, strength, running intervals and at least one session that combines running with stations."),
            ("When should I do a full HYROX simulation?", "Around three weeks before the race, at about 90% effort. Closer to the race it costs more recovery than it's worth."),
        ],
    ),
    # ---------------------------------------------------------------- EN 5
    "pro-vs-open": dict(
        draft=True, publish="2027-01-05", date="2027-01-05",
        slug="/guides/hyrox-pro-vs-open/",
        title="HYROX Pro vs Open: Weights, Differences & When to Move Up | STR2G",
        desc="HYROX Pro vs Open explained: what changes in Pro (heavier sleds, kettlebells, sandbag and wall ball), what stays the same, and how to know you're ready to race Pro.",
        eyebrow="HYROX guide",
        h1=("Pro vs Open", "Same course, heavier race."),
        lead="Pro and Open run the same 8 km and the same eight stations. The difference is the weight. On paper it looks like a few kilos. On race day it changes how you pace the whole race.",
        sections=[
            ("What changes in Pro", """<table class="lp-table"><thead><tr><th>Station</th><th>Women Open → Pro</th><th>Men Open → Pro</th></tr></thead><tbody>
<tr><td>Sled push (incl. sled)</td><td>102 → 152 kg</td><td>152 → 202 kg</td></tr>
<tr><td>Sled pull (incl. sled)</td><td>78 → 103 kg</td><td>103 → 153 kg</td></tr>
<tr><td>Farmers carry</td><td>2 × 16 → 2 × 24 kg</td><td>2 × 24 → 2 × 32 kg</td></tr>
<tr><td>Sandbag lunges</td><td>10 → 20 kg</td><td>20 → 30 kg</td></tr>
<tr><td>Wall balls</td><td>4 → 6 kg</td><td>6 → 9 kg</td></tr>
</tbody></table>
<p class="lp-p">Women Pro races the Men Open weights. Distances, reps, the SkiErg, rowing and burpee broad jumps are identical in both divisions.</p>"""),
            ("What it means in the race", """<ul class="lp-list">
<li><b>The sleds decide it.</b> 50 kg more on the push changes it from a hard station into a strength test.</li>
<li><b>Your running suffers more.</b> Heavier stations leave heavier legs for the next kilometre.</li>
<li><b>Grip and lunges hurt late.</b> Heavier kettlebells and sandbag come at stations 6 and 7, when you're already tired.</li>
<li><b>Wall balls get long.</b> A 9 kg ball for men is a different movement than 6 kg after 7 km.</li>
</ul>"""),
            ("Are you ready for Pro?", """<ul class="lp-list">
<li>You push and pull the Pro sled at race weight for four lengths without long stops.</li>
<li>You carry Pro kettlebells 200 m and lunge 100 m with the Pro sandbag in training, after running.</li>
<li>You do 100 wall balls with the Pro ball in big sets.</li>
<li>Your Open race felt controlled, and the stations, not the running, were your strength.</li>
</ul>
<p class="lp-p">If two of these are missing, race Open and get faster. A strong Open race teaches you more than a Pro race spent walking the sleds.</p>"""),
            ("How to train for Pro", """<ul class="lp-list">
<li><b>Heavy sled work</b> once a week, with running straight after.</li>
<li><b>Strength first:</b> squat, deadlift and lunges are your base for the heavier stations.</li>
<li><b>Train late-race stations tired:</b> farmers carry, lunges and wall balls after running.</li>
</ul>
<p class="lp-p">All weights by division are in <a href="/guides/hyrox-stations-and-weights/">HYROX stations and weights</a>.</p>"""),
        ],
        picks=["pro", "competitor", "raceprep"],
        faq=[
            ("What is the difference between HYROX Pro and Open?", "Only the weights. Pro uses heavier sleds, kettlebells, sandbag and wall ball. The running, distances and reps are the same."),
            ("Do Women Pro and Men Open use the same weights?", "Yes. Women Pro races the Men Open weights: sled push 152 kg, sled pull 103 kg, 2 × 24 kg farmers carry, 20 kg sandbag and 6 kg wall ball."),
            ("Should I race HYROX Pro?", "Race Pro when you can handle the Pro weights at race pace in training after running, and your Open race felt controlled. Otherwise, get faster in Open first."),
        ],
    ),
    # ---------------------------------------------------------------- FR
    "fr-exercices": dict(
        lang="fr", nav="Les 8 exercices HYROX",
        draft=True, publish="2027-01-08", date="2027-01-08",
        slug="/fr/exercices-hyrox/",
        title="Exercices HYROX : les 8 ateliers, l'ordre, les charges et comment s'entraîner | STR2G",
        desc="Les 8 exercices HYROX dans l'ordre de la course : distances, charges par catégorie, technique et séances pour s'entraîner. Par des coachs HYROX qui courent eux-mêmes.",
        eyebrow="Entraînement HYROX",
        h1=("Exercices HYROX", "8 ateliers, toujours dans le même ordre."),
        lead="Une course HYROX, c'est 8 × 1 km de course à pied, chaque kilomètre suivi d'un atelier. Le parcours est le même partout dans le monde. C'est pour ça qu'on peut s'y préparer avec précision.",
        sections=[
            ("Les 8 ateliers dans l'ordre", """<table class="lp-table"><thead><tr><th>#</th><th>Atelier</th><th>Distance / répétitions</th></tr></thead><tbody>
<tr><td>1</td><td>SkiErg</td><td>1000 m</td></tr>
<tr><td>2</td><td>Sled push (poussée de traîneau)</td><td>50 m</td></tr>
<tr><td>3</td><td>Sled pull (tirage de traîneau)</td><td>50 m</td></tr>
<tr><td>4</td><td>Burpee broad jumps</td><td>80 m</td></tr>
<tr><td>5</td><td>Rameur</td><td>1000 m</td></tr>
<tr><td>6</td><td>Farmers carry</td><td>200 m</td></tr>
<tr><td>7</td><td>Fentes avec sandbag</td><td>100 m</td></tr>
<tr><td>8</td><td>Wall balls</td><td>100 répétitions</td></tr>
</tbody></table>"""),
            ("Les charges par catégorie", """<table class="lp-table"><thead><tr><th>Atelier</th><th>Femmes</th><th>Hommes · Femmes Pro</th><th>Hommes Pro</th></tr></thead><tbody>
<tr><td>Sled push (traîneau compris)</td><td>102 kg</td><td>152 kg</td><td>202 kg</td></tr>
<tr><td>Sled pull (traîneau compris)</td><td>78 kg</td><td>103 kg</td><td>153 kg</td></tr>
<tr><td>Farmers carry</td><td>2 × 16 kg</td><td>2 × 24 kg</td><td>2 × 32 kg</td></tr>
<tr><td>Fentes sandbag</td><td>10 kg</td><td>20 kg</td><td>30 kg</td></tr>
<tr><td>Wall balls</td><td>4 kg</td><td>6 kg</td><td>9 kg</td></tr>
</tbody></table>
<p class="lp-p">En Doubles mixte, ce sont les charges Hommes. Les règles peuvent changer d'une saison à l'autre : vérifie toujours le <a href="https://hyrox.com/rulebook/" target="_blank" rel="noopener">règlement HYROX</a> avant la course.</p>"""),
            ("Technique : l'essentiel par atelier", """<ul class="lp-list">
<li><b>SkiErg et rameur :</b> la force vient des jambes et des hanches, pas des bras. Pars à un rythme que tu peux tenir.</li>
<li><b>Traîneaux :</b> corps bas, petits pas rapides au push. Au pull, recule avec les jambes, les bras ne font que tenir la corde.</li>
<li><b>Burpee broad jumps :</b> un seul rythme du début à la fin. Des sauts moyens, pas des sauts maximaux.</li>
<li><b>Farmers carry :</b> épaules basses, gainage, petits pas. Pose les kettlebells avant que la prise lâche.</li>
<li><b>Fentes :</b> buste droit, même longueur de pas, le genou arrière touche le sol à chaque fente.</li>
<li><b>Wall balls :</b> ce sont les jambes qui lancent. Prévois tes séries avant la course et respecte-les.</li>
</ul>"""),
            ("Comment s'entraîner", """<ol class="lp-steps">
<li><b>Course facile</b> 40–60 min : c'est la base de tout.</li>
<li><b>Force :</b> squat, soulevé de terre, fentes, poussées et tirages.</li>
<li><b>Fractionné</b> à l'allure de course, par exemple 5 × 1 km.</li>
<li><b>Course + ateliers :</b> 1 km puis un atelier, plusieurs fois. C'est la séance clé HYROX : courir fatigué.</li>
</ol>
<p class="lp-p">Quatre à cinq séances par semaine suffisent. Pour un plan complet, regarde notre <a href="/fr/programme-hyrox/">programme HYROX</a>.</p>"""),
        ],
        picks=["basic", "raceprep", "singles"],
        faq=[
            ("Quels sont les exercices HYROX ?", "SkiErg 1000 m, sled push 50 m, sled pull 50 m, burpee broad jumps 80 m, rameur 1000 m, farmers carry 200 m, fentes avec sandbag 100 m et 100 wall balls, chacun après 1 km de course."),
            ("Quel est le poids du sled push en HYROX ?", "Traîneau compris : 102 kg pour les femmes Open, 152 kg pour les hommes Open et les femmes Pro, 202 kg pour les hommes Pro."),
            ("Comment s'entraîner pour HYROX ?", "Course facile, force, fractionné à l'allure de course et au moins une séance qui enchaîne course et ateliers, quatre à cinq fois par semaine."),
        ],
    ),
    # ---------------------------------------------------------------- ES
    "es-estaciones": dict(
        lang="es", nav="Las 8 estaciones de HYROX",
        draft=True, publish="2027-01-12", date="2027-01-12",
        slug="/es/estaciones-hyrox/",
        title="Estaciones HYROX: las 8 pruebas, el orden, los pesos y cómo entrenarlas | STR2G",
        desc="Las 8 estaciones de HYROX en orden de carrera: distancias, pesos por categoría, técnica y entrenamientos para prepararlas. De entrenadores de HYROX que compiten.",
        eyebrow="Entrenamiento HYROX",
        h1=("Estaciones HYROX", "8 pruebas, siempre en el mismo orden."),
        lead="Una carrera HYROX son 8 × 1 km corriendo y, después de cada kilómetro, una estación. El recorrido es igual en todo el mundo. Por eso se puede entrenar con precisión.",
        sections=[
            ("Las 8 estaciones en orden", """<table class="lp-table"><thead><tr><th>#</th><th>Estación</th><th>Distancia / repeticiones</th></tr></thead><tbody>
<tr><td>1</td><td>SkiErg</td><td>1000 m</td></tr>
<tr><td>2</td><td>Sled push (empuje de trineo)</td><td>50 m</td></tr>
<tr><td>3</td><td>Sled pull (arrastre de trineo)</td><td>50 m</td></tr>
<tr><td>4</td><td>Burpee broad jumps</td><td>80 m</td></tr>
<tr><td>5</td><td>Remo</td><td>1000 m</td></tr>
<tr><td>6</td><td>Farmers carry</td><td>200 m</td></tr>
<tr><td>7</td><td>Zancadas con sandbag</td><td>100 m</td></tr>
<tr><td>8</td><td>Wall balls</td><td>100 repeticiones</td></tr>
</tbody></table>"""),
            ("Pesos por categoría", """<table class="lp-table"><thead><tr><th>Estación</th><th>Mujeres</th><th>Hombres · Mujeres Pro</th><th>Hombres Pro</th></tr></thead><tbody>
<tr><td>Sled push (con trineo)</td><td>102 kg</td><td>152 kg</td><td>202 kg</td></tr>
<tr><td>Sled pull (con trineo)</td><td>78 kg</td><td>103 kg</td><td>153 kg</td></tr>
<tr><td>Farmers carry</td><td>2 × 16 kg</td><td>2 × 24 kg</td><td>2 × 32 kg</td></tr>
<tr><td>Zancadas sandbag</td><td>10 kg</td><td>20 kg</td><td>30 kg</td></tr>
<tr><td>Wall balls</td><td>4 kg</td><td>6 kg</td><td>9 kg</td></tr>
</tbody></table>
<p class="lp-p">En Dobles mixto se usan los pesos de Hombres. Las reglas pueden cambiar cada temporada: revisa siempre el <a href="https://hyrox.com/rulebook/" target="_blank" rel="noopener">reglamento de HYROX</a> antes de la carrera.</p>"""),
            ("Técnica: lo esencial de cada estación", """<ul class="lp-list">
<li><b>SkiErg y remo:</b> la fuerza sale de las piernas y la cadera, no de los brazos. Empieza a un ritmo que puedas mantener.</li>
<li><b>Trineos:</b> cuerpo bajo y pasos cortos en el push. En el pull, camina hacia atrás con las piernas; los brazos solo sujetan la cuerda.</li>
<li><b>Burpee broad jumps:</b> un solo ritmo de principio a fin. Saltos medianos, no máximos.</li>
<li><b>Farmers carry:</b> hombros abajo, abdomen firme, pasos cortos. Suelta las kettlebells antes de que falle el agarre.</li>
<li><b>Zancadas:</b> tronco recto, misma longitud de paso, la rodilla de atrás toca el suelo en cada zancada.</li>
<li><b>Wall balls:</b> lanzan las piernas. Planifica tus series antes de la carrera y cúmplelas.</li>
</ul>"""),
            ("Cómo entrenar", """<ol class="lp-steps">
<li><b>Carrera suave</b> de 40–60 min: es la base de todo.</li>
<li><b>Fuerza:</b> sentadilla, peso muerto, zancadas, empujes y tracciones.</li>
<li><b>Series</b> a ritmo de carrera, por ejemplo 5 × 1 km.</li>
<li><b>Carrera + estaciones:</b> 1 km y una estación, varias veces. Es la sesión clave de HYROX: correr cansado.</li>
</ol>
<p class="lp-p">Con cuatro o cinco sesiones a la semana es suficiente. Si quieres un plan completo, mira nuestro <a href="/es/plan-entrenamiento-hyrox/">plan de entrenamiento HYROX</a> o trabaja con un <a href="/es/entrenador-hyrox-online/">entrenador HYROX online</a>.</p>"""),
        ],
        picks=["basic", "raceprep", "coaching"],
        faq=[
            ("¿Cuáles son las estaciones de HYROX?", "SkiErg 1000 m, sled push 50 m, sled pull 50 m, burpee broad jumps 80 m, remo 1000 m, farmers carry 200 m, zancadas con sandbag 100 m y 100 wall balls, cada una después de 1 km corriendo."),
            ("¿Cuánto pesa el sled push en HYROX?", "Con el trineo: 102 kg para mujeres Open, 152 kg para hombres Open y mujeres Pro, 202 kg para hombres Pro."),
            ("¿Cómo entrenar para HYROX?", "Carrera suave, fuerza, series a ritmo de carrera y al menos una sesión que combine carrera y estaciones, de cuatro a cinco veces por semana."),
        ],
    ),
}

NAV2 = {"doubles-rules": "HYROX Doubles rules", "stations-weights": "HYROX stations & weights", "doubles-strategy": "HYROX Doubles strategy",
        "12-week-plan": "12-week HYROX plan", "pro-vs-open": "HYROX Pro vs Open"}
