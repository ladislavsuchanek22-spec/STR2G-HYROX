"""Articles – English. Texts and slugs; the template is in i18n/clanky.py."""
HUB = "/articles/"
LOCALE = "en_GB"
UI = dict(
    articles="Articles", all_articles="All articles", hyrox_programs="HYROX programs", programs="Programs",
    store="Shop", buy="Buy", details="Details", kind="12 weeks · {d} {dw} a week · ~{m} min",
    days=lambda d: "days", one_time="one-time",
    note="12 weeks in the Strong Coach app. One-time card payment on str2g.com, no subscription.",
    all_programs="All programs", read_more=("Keep reading", "More articles"), crumbs="Breadcrumb", nav="Main",
    hx_eyebrow="Our main sport", hx_h=("Above all, we do", "HYROX."),
    hx_lead="We race it ourselves and most of our athletes train for it. If you're not sure which format to start with, HYROX is the easiest way in: clear rules, races all over Europe and training you can fit around a full-time job.",
    plan="HYROX training plan", coach="Online HYROX coach",
    disc="STR2G is not an official partner of ATHX, XENOM or CrossFit. We use the event names only to describe what the programs prepare you for.",
    privacy=("/privacy/", "Privacy policy"),
    hub_title="Articles: HYROX, ATHX, XENOM & CrossFit Training | STR2G",
    hub_desc="Articles on hybrid fitness racing from the STR2G coaches: HYROX, ATHX, XENOM and CrossFit. Formats, comparisons and how to prepare.",
    hub_h=("Race training.", "No fluff."),
    hub_lead="Mostly HYROX, plus ATHX, XENOM and CrossFit. What the races look like, where time and points get lost and how to prepare.",
    hub_start="Start with HYROX", hub_more="Other formats", hub_progs=("12-week programs", "ATHX, XENOM & CrossFit"),
    hub_pay="One-time card payment on str2g.com.",
    sg="HYROX station guide", sg_d="All eight HYROX stations: technique, mistakes, pacing and workouts. Free PDF.",
    plan_d="How to build HYROX training: running, strength, stations and work under fatigue.",
    coach_d="1:1 coaching: a plan written for you and direct contact with your coach.",
    sf_h="Articles",
)
SHORT = {
    "athx-basic": "Your first ATHX or moving over from a regular gym. Strength, conditioning and MetCon around a job.",
    "athx-advanced": "You have the base. Heavier lifts, longer endurance, faster MetCons under fatigue.",
    "athx-competitor": "For athletes chasing a podium. Strength cycle, race pace, full simulations.",
    "xenom-basic": "Snatch and clean technique, gymnastics progressions and engine. The base for all ten events.",
    "xenom-advanced": "You have a CrossFit base. Heavier barbell, more gymnastics, an engine for both days.",
    "xenom-competitor": "All ten events, race-day simulations and recovery between days.",
    "cf-basic": "Starting out or coming back. Strength, skill and conditioning. No random WODs.",
    "cf-advanced": "You train regularly and want to go RX. Skills, heavier loads, bigger engine.",
    "cf-competitor": "Competition volume and intensity. Lifting under fatigue and multi-workout days.",
}
HY = [("STR2G HYROX Basic", "Start properly, not randomly. Monthly program."),
      ("12-Week HYROX Advanced", "Complete prep for your first race."),
      ("STR2G HYROX Competitor", "You race. Now faster.")]

A = {}

A["athx"] = dict(
    draft=False, slug="/articles/athx-explained/", date="2026-12-09",
    title="ATHX Explained: Race Format, Divisions and How to Train for It | STR2G",
    desc="ATHX made simple: three tests (strength, endurance, MetCon X), divisions, scoring and how to train for ATHX in 12 weeks. From coaches who race.",
    eyebrow="ATHX", h1=("ATHX", "Strength, engine and MetCon in one day."),
    nav="What is ATHX",
    lead="ATHX is the new hybrid race everyone in the gym is talking about. Unlike HYROX, it isn't one long race from start to finish. It's three separate tests in one day, and each one measures something different.",
    sections=[
        ("What the race looks like", """<p class="lp-p">The day is split into zones. Between the tests you get time to warm up, eat and recover, so you go all out in each one. Three things are scored:</p>
<table class="lp-table"><thead><tr><th>Test</th><th>What it measures</th><th>Roughly what it looks like</th></tr></thead><tbody>
<tr><td>Strength</td><td>Maximal strength</td><td>Heavy basic lifts for a max (press, squat, deadlift) inside a time window</td></tr>
<tr><td>Endurance</td><td>Engine and pacing</td><td>Alternating run and row for as much distance as possible within a cap</td></tr>
<tr><td>MetCon X</td><td>Work under fatigue</td><td>SkiErg, carries, box jump overs, lunges and burpee broad jumps for time</td></tr>
</tbody></table>
<p class="lp-p">You can race solo or in pairs, across several divisions (Lite, ATHX, Pro) that differ in loads and distances. Exact movements and weights change between seasons. Always check the current rules at RULES:athx.</p>"""),
        ("What it means for training", """<p class="lp-p">ATHX punishes your weak spot. You can have a great engine, but without strength you lose points in the first zone. And the other way round: a strong lifter who can't run suffers for 20 minutes in Endurance.</p>
<ul class="lp-list">
<li><b>Strength is not an add-on.</b> Squat, deadlift and press need to be trained in cycles, building load up to a max test.</li>
<li><b>Threshold engine.</b> Running and rowing at a pace you can hold for twenty minutes. Not a sprint, not an easy jog.</li>
<li><b>MetCon under fatigue.</b> Carries, lunges and jumps after heavy work. This is where you learn to keep your technique when it hurts.</li>
<li><b>Recovery between zones.</b> On race day you do three tests. You have to cool down, eat and switch back on quickly.</li>
</ul>"""),
        ("Common mistakes", """<ul class="lp-list">
<li><b>Only training conditioning.</b> HYROX athletes arrive with a good engine and leave most of their points in the strength zone.</li>
<li><b>Testing your max for the first time on race day.</b> Rehearse the max test in training, including warm-up and jumps in weight.</li>
<li><b>Going out too fast in Endurance.</b> Adrenaline carries the first five minutes, the last five decide it.</li>
<li><b>Random WODs instead of a plan.</b> A hard session every day doesn't mean you're getting better.</li>
</ul>"""),
        ("What 12 weeks of prep look like", """<ol class="lp-steps">
<li><b>Weeks 1–4: base.</b> Technique on the main lifts, aerobic volume, MetCons at a controlled pace.</li>
<li><b>Weeks 5–8: load.</b> Heavier strength block, threshold intervals, longer MetCons under fatigue.</li>
<li><b>Weeks 9–11: specifics.</b> Simulate single zones, then the whole day. Dial in pacing and food between zones.</li>
<li><b>Week 12: sharpen.</b> Less volume, a max test and fresh legs on the start line.</li>
</ol>
<p class="lp-p">How many days a week? Four is enough for your first race. To fight for a placing, plan on five to six.</p>"""),
    ],
    picks=["athx-basic", "athx-advanced", "athx-competitor"],
    picks_h="ATHX programs",
    faq=[
        ("What is ATHX?", "A hybrid fitness race that tests maximal strength, endurance (running and rowing) and MetCon X, work under fatigue, in one day. You can race solo or in pairs."),
        ("Can a beginner do ATHX?", "Yes. The Lite division uses lighter loads and simpler movement variations. You need a base in the squat, deadlift and press and enough fitness for about twenty minutes of work."),
        ("How long should I train for ATHX?", "Plan on about 12 weeks of structured training, four days a week, for your first race. If you already train HYROX or CrossFit, you build on what you have."),
        ("Can I train for ATHX in a regular gym?", "Usually yes. You need a barbell, a treadmill or somewhere to run, a rower and ideally a SkiErg. If something is missing, we'll suggest a swap."),
    ],
    related=["athx-vs-hyrox", "prehled", "xenom"],
)

A["athx-vs-hyrox"] = dict(
    draft=False, slug="/articles/athx-vs-hyrox/", date="2026-12-09",
    title="ATHX vs HYROX: Differences in Racing and Training, and Where to Start | STR2G",
    desc="ATHX or HYROX? A comparison of format, strength, running and training from HYROX coaches. When ATHX makes sense and how to combine prep for both.",
    eyebrow="Comparison", h1=("ATHX vs HYROX", "Similar at a glance. Different in the detail."),
    nav="ATHX vs HYROX",
    lead="You often ask whether to try ATHX if you already do HYROX. Short answer: go for it, but expect a different kind of pain. HYROX is one long race in one go. ATHX is three shorter tests, and one of them is pure strength.",
    sections=[
        ("The main differences", """<table class="lp-table"><thead><tr><th></th><th>HYROX</th><th>ATHX</th></tr></thead><tbody>
<tr><td>Format</td><td>8 × 1 km run + 8 stations in one go</td><td>3 separate tests in one day</td></tr>
<tr><td>Duration</td><td>About 60–120 min without a break</td><td>Shorter tests with breaks between</td></tr>
<tr><td>Strength</td><td>Strength endurance (sleds, lunges, wall balls)</td><td>Maximal barbell strength + MetCon</td></tr>
<tr><td>Running</td><td>8 km, and it decides the race</td><td>Part of the endurance zone, together with rowing</td></tr>
<tr><td>Result</td><td>Total time</td><td>Points for each test</td></tr>
<tr><td>Access</td><td>Races all over Europe</td><td>Fewer events so far, mostly UK and US</td></tr>
</tbody></table>"""),
        ("What you bring from HYROX", """<ul class="lp-list">
<li><b>Engine.</b> You know how to run and row at pace. You'll have an edge in the endurance zone.</li>
<li><b>Work under fatigue.</b> SkiErg, carries, lunges, burpee broad jumps. You know the MetCon X movements.</li>
<li><b>Head.</b> You know how to pace and not panic when it starts to hurt.</li>
</ul>"""),
        ("What you'll need to catch up on", """<ul class="lp-list">
<li><b>Maximal strength.</b> HYROX won't teach you to lift a heavy squat or deadlift for a max. That needs its own strength block.</li>
<li><b>Barbell technique.</b> At max weight, technique decides. Without it you risk a no-lift or an injury.</li>
<li><b>Restarting after a break.</b> In HYROX you keep going. In ATHX you have to switch back on after a pause.</li>
</ul>"""),
        ("Can I train for both?", """<p class="lp-p">Yes, and it makes sense. A strength base helps on the HYROX sleds too. Just decide which race is the main one and build the last 8–12 weeks around it. Two main races in one block means neither gets your best.</p>
<p class="lp-p">Our tip: if you're new to hybrid racing, do HYROX first. It's more accessible, there are more races and the rules are clear. Add ATHX once you have the base.</p>"""),
    ],
    picks=["athx-basic", "athx-advanced", "athx-competitor"],
    picks_h="ATHX programs",
    faq=[
        ("Is ATHX harder than HYROX?", "Not harder, different. HYROX tests endurance and running more, ATHX tests maximal strength and your ability to perform several times in one day."),
        ("Will HYROX training help me in ATHX?", "In the endurance zone and the MetCon, yes. Maximal barbell strength you need to train separately."),
        ("Should I start with ATHX or HYROX?", "If you're new, we recommend HYROX. There are more races, they're easier to get to and they give you a base to build ATHX on."),
    ],
    related=["athx", "prehled", "crossfit"],
)

A["xenom"] = dict(
    draft=False, slug="/articles/xenom-explained/", date="2026-12-09",
    title="XENOM Explained: The Decathlon of Fitness, Events and How to Prepare | STR2G",
    desc="XENOM explained: ten events over two days, scoring, divisions and how to train for XENOM. Weightlifting, gymnastics and engine in one plan.",
    eyebrow="XENOM", h1=("XENOM", "Ten events. Two days. Nowhere to hide."),
    nav="What is XENOM",
    lead="XENOM calls itself the decathlon of fitness. Fair enough. Over two days you go through ten tests, from a max snatch through gymnastics to a long ski and run. The winner isn't the best at one thing. The winner is the one with no gaps.",
    sections=[
        ("What the race looks like", """<p class="lp-p">Ten tests are split over two days. Each test has a benchmark worth 1,000 points. Beat it and you score more, fall short and you score less. At the end the points are added up.</p>
<table class="lp-table"><thead><tr><th>What is tested</th><th>Example from past events</th></tr></thead><tbody>
<tr><td>Maximal strength and technique</td><td>Max snatch, clean ladder</td></tr>
<tr><td>Gymnastics</td><td>Wall walks, rope climbs, toes to bar, muscle-ups, handstand push-ups</td></tr>
<tr><td>Short engine</td><td>Max calories on the Echo Bike in 60 seconds</td></tr>
<tr><td>Long engine</td><td>2 km SkiErg + 3 km run without a break</td></tr>
<tr><td>Barbell under fatigue</td><td>Barbell cycling: deadlifts, squats, shoulder to overhead, thrusters</td></tr>
</tbody></table>
<p class="lp-p">Alongside the elite division there's Foundations, a scaled version for first-timers, and one-day entries with five tests. Events can change from race to race. Check the current rules at RULES:xenom.</p>"""),
        ("Who XENOM is for", """<ul class="lp-list">
<li><b>CrossFitters</b> who want a race with clear rules and scoring.</li>
<li><b>HYROX racers</b> who have the engine and want to add the barbell and gymnastics. Be ready to be scored on skill too.</li>
<li><b>All-round athletes</b> who don't want to be the best at one thing, but good at everything.</li>
</ul>"""),
        ("Where points get lost", """<ul class="lp-list">
<li><b>A missing skill.</b> Without a muscle-up or a handstand, a whole event is close to zero for you. Skills take months, not two weeks before the race.</li>
<li><b>Weak snatch and clean technique.</b> It can't hide at a max or in a ladder under fatigue.</li>
<li><b>A broken day two.</b> Go over the limit on day one and there's nothing left on day two. Recovery between days is part of the prep.</li>
<li><b>Long engine.</b> CrossFitters often underestimate the ski and run. 2 km + 3 km is real endurance work.</li>
</ul>"""),
        ("How to prepare in 12 weeks", """<ol class="lp-steps">
<li><b>Skills every week.</b> Gymnastics progressions from wall walks through toes to bar to muscle-ups. Short, but often.</li>
<li><b>Weightlifting on two tracks.</b> Light-bar technique and a strength block for the snatch and clean.</li>
<li><b>Engine at two lengths.</b> Short intervals on the Echo Bike and SkiErg, and a longer ski and run at pace.</li>
<li><b>Two-day simulations.</b> In the last few weeks, rehearse full race days back to back, including food and recovery.</li>
</ol>"""),
    ],
    picks=["xenom-basic", "xenom-advanced", "xenom-competitor"],
    picks_h="XENOM programs",
    faq=[
        ("What is XENOM?", "A fitness competition called the decathlon of fitness. Ten tests over two days: weightlifting, gymnastics, short and long engine and mixed workouts. Each test is scored separately."),
        ("Can I do XENOM without muscle-ups?", "In the scaled Foundations division, yes. In the elite division you'll lose most of the points in several events without them."),
        ("How is XENOM different from a CrossFit competition?", "The format is fixed and the events cover every area. Scoring is based on benchmark performances, not on placings in individual workouts."),
        ("How long should I prepare for XENOM?", "About 12 weeks of structured training for your first event. Build skills like the muscle-up or handstand over the long term."),
    ],
    related=["xenom-z-hyroxu", "crossfit", "prehled"],
)

A["xenom-z-hyroxu"] = dict(
    draft=False, slug="/articles/hyrox-to-xenom/", date="2026-12-09",
    title="From HYROX to XENOM: What You Have, What You're Missing and How to Fix It | STR2G",
    desc="Moving from HYROX to XENOM? What carries over from HYROX training, where you'll lose points (weightlifting, gymnastics) and how to build your prep without breaking down.",
    eyebrow="XENOM for HYROX athletes", h1=("From HYROX to XENOM", "You have the engine. Now the skill."),
    nav="From HYROX to XENOM",
    lead="Plenty of HYROX racers are looking at XENOM now. It makes sense: the engine and the head from HYROX are useful. But XENOM also scores things you never need in HYROX, and that's exactly where most points get lost.",
    sections=[
        ("What you bring from HYROX", """<ul class="lp-list">
<li><b>Long engine.</b> The SkiErg and run event is your playground.</li>
<li><b>Work under fatigue.</b> You know how to breathe and hold pace when it hurts.</li>
<li><b>Strength endurance.</b> Legs and trunk from sleds and lunges help with the barbell too.</li>
<li><b>Pacing.</b> You know the race isn't won in the first minute.</li>
</ul>"""),
        ("Where you'll lose", """<ul class="lp-list">
<li><b>Weightlifting.</b> The snatch and clean are technique. You can't muscle them.</li>
<li><b>Gymnastics.</b> Muscle-ups, handstands, rope climbs, toes to bar. You need none of them in HYROX, here they're whole events.</li>
<li><b>Short max intensity.</b> 60 seconds all out on the Echo Bike is a different sport from an hour at pace.</li>
<li><b>Two days.</b> HYROX is one race. XENOM wants performance two days in a row.</li>
</ul>"""),
        ("How to adjust your training", """<p class="lp-p">Don't throw your HYROX training away. Cut some running volume and give the freed-up time to skills and the barbell.</p>
<ol class="lp-steps">
<li><b>Skill at the start of the session.</b> 15–20 minutes of gymnastics or weightlifting while you're fresh. You can't learn technique under fatigue.</li>
<li><b>Running two to three times a week.</b> You keep your engine. More time goes to what you're missing.</li>
<li><b>Short max intervals.</b> Echo Bike and SkiErg for 30–60 seconds with long rest.</li>
<li><b>Two-day simulations.</b> In the second half of prep, try two hard days back to back and see how you recover.</li>
</ol>"""),
        ("Realistic expectations", """<p class="lp-p">If you don't have a muscle-up, you might get it in 12 weeks, you might not. It depends where you start. That's why it's smart to do your first XENOM in the scaled division and build skills over the long term. Your HYROX engine will give you an edge where others fall behind.</p>"""),
    ],
    picks=["xenom-basic", "xenom-advanced", "xenom-competitor"],
    picks_h="XENOM programs",
    faq=[
        ("Is HYROX training good for XENOM?", "For the endurance events and work under fatigue, yes. Weightlifting and gymnastics you need to train separately, HYROX won't teach you them."),
        ("Should I do XENOM or stick with HYROX?", "Both work. If you enjoy variety and the barbell, XENOM is a great challenge. If you want to be fastest in one race, stay with HYROX."),
        ("Which program should I choose coming from HYROX?", "Without a CrossFit base, start with XENOM Basic. Basic covers technique and skills, you already have the engine from HYROX."),
    ],
    related=["xenom", "athx-vs-hyrox", "prehled"],
)

A["crossfit"] = dict(
    draft=False, slug="/articles/crossfit-training-plan/", date="2026-12-09",
    title="CrossFit Training Plan: Why Random WODs Aren't Enough | STR2G",
    desc="How to structure CrossFit training so you keep improving: strength, weightlifting, gymnastics and conditioning in one 12-week plan. For beginners, RX and competitors.",
    eyebrow="CrossFit", h1=("CrossFit plan", "Varied doesn't mean random."),
    nav="CrossFit training plan",
    lead="CrossFit is built on variety. But variety without a plan means you do something hard every day and six months later you're where you started. A random WOD makes you tired. A plan moves you forward.",
    sections=[
        ("Why random WODs don't work", """<ul class="lp-list">
<li><b>Strength stalls.</b> Without cycles and gradual loading you keep hitting the same numbers.</li>
<li><b>Skills stagnate.</b> You won't learn a muscle-up or a handstand if you meet it once every three weeks.</li>
<li><b>No recovery.</b> Going all out every day leads to fatigue, not performance. And often to injury.</li>
<li><b>You can't tell if you're improving.</b> Without repeated tests you have nothing to compare.</li>
</ul>"""),
        ("What a good plan includes", """<ol class="lp-steps">
<li><b>A strength block.</b> Squat, deadlift and presses in cycles, ideally ending in a test.</li>
<li><b>Weightlifting.</b> Snatch and clean technique regularly, not only inside a WOD under fatigue.</li>
<li><b>Gymnastics.</b> Progressions from the basics to muscle-ups, HSPU and toes to bar. Short and often.</li>
<li><b>Engine.</b> Intervals on the rower, bike and running at different lengths.</li>
<li><b>MetCons with a purpose.</b> Each one has a goal: short intensity, longer pacing, barbell under fatigue.</li>
</ol>"""),
        ("What a week looks like", """<table class="lp-table"><thead><tr><th>Day</th><th>Basic (4 days)</th><th>Competitor (6 days)</th></tr></thead><tbody>
<tr><td>Mon</td><td>Lower-body strength + short MetCon</td><td>Heavy weightlifting + MetCon</td></tr>
<tr><td>Tue</td><td>Gymnastics + intervals</td><td>Gymnastics volume + engine</td></tr>
<tr><td>Wed</td><td>Rest</td><td>Strength + lifting under fatigue</td></tr>
<tr><td>Thu</td><td>Weightlifting technique + MetCon</td><td>Intervals + skills</td></tr>
<tr><td>Fri</td><td>Rest</td><td>Mixed MetCons</td></tr>
<tr><td>Sat</td><td>Longer mixed session</td><td>Competition day: several workouts in a row</td></tr>
<tr><td>Sun</td><td>Rest</td><td>Rest</td></tr>
</tbody></table>
<p class="lp-p">Sample week. It shows the balance of sessions, not the exact workouts in the app.</p>"""),
        ("Which level to choose", """<ul class="lp-list">
<li><b>Basic:</b> you're starting out or coming back after a break. An hour, four times a week.</li>
<li><b>Advanced:</b> you train regularly and want to do workouts RX.</li>
<li><b>Competitor:</b> you're preparing for a competition or chasing a leaderboard spot. Six days, about 90 minutes.</li>
</ul>"""),
    ],
    picks=["cf-basic", "cf-advanced", "cf-competitor"],
    picks_h="CrossFit programs",
    faq=[
        ("How often should I do CrossFit?", "Four times a week for about an hour to start. Competitors train five to six days. More isn't better if you can't recover."),
        ("Can I do CrossFit in a regular gym?", "Partly. You need a barbell with plates, a pull-up bar and ideally a rower or bike. If something is missing, movements can be swapped."),
        ("Will CrossFit help me in HYROX?", "With strength and work under fatigue, yes. But HYROX needs a lot of running and station-specific training. That's what our HYROX programs are for."),
    ],
    related=["xenom", "athx", "prehled"],
)

A["prehled"] = dict(
    draft=False, slug="/articles/hyrox-vs-athx-vs-xenom-vs-crossfit/", date="2026-12-09",
    title="HYROX, ATHX, XENOM or CrossFit? Which Format Is Right for You | STR2G",
    desc="A comparison of hybrid fitness races: HYROX, ATHX, XENOM and CrossFit. Format, what they test, who they're for and how to train for them. From coaches who race.",
    eyebrow="Overview", h1=("Which race?", "HYROX, ATHX, XENOM, CrossFit."),
    nav="Race comparison",
    lead="New fitness races keep appearing and every one claims to be the true test of all-round fitness. The truth is each one tests something a little different. Here's a comparison without the marketing, so you know where you're drawn.",
    sections=[
        ("The comparison in one table", """<table class="lp-table"><thead><tr><th></th><th>What it tests</th><th>Format</th><th>Who it's for</th></tr></thead><tbody>
<tr><td><a href="HREF:programs"><b>HYROX</b></a></td><td>Running, strength endurance, work under fatigue</td><td>8 × 1 km + 8 stations in one go</td><td>Anyone who wants a clear goal. The best place to start.</td></tr>
<tr><td><a href="HREF:athx"><b>ATHX</b></a></td><td>Maximal strength, engine, MetCon</td><td>3 tests in one day</td><td>For those who want to combine strength and conditioning</td></tr>
<tr><td><a href="HREF:xenom"><b>XENOM</b></a></td><td>Everything: weightlifting, gymnastics, engine</td><td>10 tests over 2 days</td><td>For all-round athletes and CrossFitters</td></tr>
<tr><td><a href="HREF:crossfit"><b>CrossFit</b></a></td><td>Broad fitness, skills, strength</td><td>Competitions with varied workouts</td><td>For those who love variety and skills</td></tr>
</tbody></table>"""),
        ("Where to start", """<p class="lp-p">If you're new to hybrid racing, go for <a href="HREF:programs">HYROX</a>. The rules are clear and the same everywhere, races are all over Europe and you can prepare in a regular gym. Above all it gives you a base: engine, strength for the stations and the head for working under fatigue. You'll need that in every other format.</p>
<p class="lp-p">If you have a CrossFit base and love the barbell and gymnastics, look at XENOM. If you have the engine and want to add pure strength, ATHX is the logical next step.</p>"""),
        ("What they all have in common", """<ul class="lp-list">
<li><b>Structure beats randomness.</b> Every one of these races needs a plan, not just hard sessions.</li>
<li><b>Work under fatigue.</b> In all of them it comes down to holding technique and pace when it hurts.</li>
<li><b>Head.</b> Pacing, not panicking, sticking to the plan.</li>
<li><b>Recovery.</b> Performance grows when your body can absorb the work. Sleep and food are part of training.</li>
</ul>"""),
        ("Our programs", """<p class="lp-p">HYROX is our main thing. We race it ourselves and most of our athletes train for it. On top of that we have 12-week programs for ATHX, XENOM and CrossFit, each in three levels: Basic, Advanced and Competitor. Everything runs in the Strong Coach app and is a one-time payment on str2g.com.</p>"""),
    ],
    picks=["athx-basic", "xenom-basic", "cf-basic"],
    picks_h="Programs to start with",
    faq=[
        ("What's the difference between HYROX and XENOM?", "HYROX is one race in one go with running and eight stations, the fastest time wins. XENOM has ten events over two days including weightlifting and gymnastics, and each one is scored separately."),
        ("Which fitness race is best for a beginner?", "HYROX. Clear rules, beginner-friendly divisions, lots of races in Europe and you can train for it in a regular gym."),
        ("Can I compete in more than one format?", "Yes, but pick one main race for each 8–12 week block. Build your training around it and treat the others as a bonus."),
    ],
    related=["athx-vs-hyrox", "xenom-z-hyroxu", "crossfit"],
)
