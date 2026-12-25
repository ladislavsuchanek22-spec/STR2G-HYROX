// STR2G vstupní dotazník: všechny otázky a texty na jednom místě. Každý text je [česky, anglicky].
// Z tohohle souboru se generuje i src/lib/intakeSchema.json v appce Strong Coach (záložka Dotazník):
//   node dotaznik/export-schema.mjs ../str2g-coach-app/src/lib/intakeSchema.json
// Klíče (k, v) se ukládají do databáze a čte je AI asistent. Neměnit bez úpravy funkce `intake`.
// Typy: text, email, tel, area, date, num, time, one, many, yesno, scale, repeat, group, files, shot, consent, body, moves

export const UI = {
  doc: ['Vstupní dotazník | STR2G', 'Intake questionnaire | STR2G'],
  title: ['Vstupní dotazník', 'Intake questionnaire'],
  intro: ['Než ti nastavím testovací týden a první plán, potřebuju tě poznat. Odpovídej upřímně, nic z toho není špatně. Zabere to 10–15 minut a můžeš se kdykoli vrátit.',
    'Before I set up your test week and first plan, I need to get to know you. Be honest, there are no wrong answers. It takes 10–15 minutes and you can come back any time.'],
  start: ['Začít', 'Start'], resume: ['Pokračovat', 'Continue'],
  privateNote: ['Odpovědi uvidíš jen ty a tvůj trenér.', 'Only you and your coach will see your answers.'],
  hi: ['Ahoj, {0}', 'Hi {0}'],
  step: ['Krok {0} z 9 · {1}', 'Step {0} of 9 · {1}'],
  why: ['Proč se ptám', 'Why I ask'],
  back: ['Zpět', 'Back'], next: ['Další', 'Next'],
  required: ['povinné', 'required'],
  yes: ['Ano', 'Yes'], no: ['Ne', 'No'], unknown: ['Nevím', 'Not sure'],
  remove: ['Smazat', 'Remove'], addMore: ['Přidat další', 'Add another'],
  saved: ['Uloženo', 'Saved'], saving: ['Ukládám…', 'Saving…'],
  offline: ['Jsi offline. Uložím to, až se připojíš.', 'You’re offline. I’ll save it once you’re back.'],
  saveErr: ['Zatím neuloženo, zkouším znovu.', 'Not saved yet, trying again.'],
  h: ['h', 'h'], m: ['min', 'min'], s: ['s', 's'],
  pick: ['Vyber', 'Choose'],
  skip: ['Přeskočit na obsah', 'Skip to content'],
  language: ['Jazyk', 'Language'],
  // chyby
  eReq: ['Tohle ještě potřebuju vyplnit.', 'I still need this one.'],
  eEmail: ['Tenhle e-mail nevypadá správně.', 'That email doesn’t look right.'],
  eNum: ['Zadej číslo od {0} do {1}.', 'Enter a number from {0} to {1}.'],
  eInt: ['Zadej celé číslo od {0} do {1}.', 'Enter a whole number from {0} to {1}.'],
  eTime: ['Minuty a sekundy můžou být nejvýš 59.', 'Minutes and seconds go up to 59.'],
  eDate: ['Zkontroluj datum.', 'Check the date.'],
  eBirth: ['Zkontroluj datum narození.', 'Check your date of birth.'],
  eFuture: ['Závod musí být v budoucnu.', 'The race has to be in the future.'],
  // rodič
  pTitle: ['Je ti míň než 18, potřebuju souhlas rodiče', 'You’re under 18, so I need a parent’s consent'],
  pName: ['Jméno rodiče nebo zákonného zástupce', 'Parent or guardian’s name'],
  pEmail: ['E-mail rodiče', 'Parent’s email'],
  pOk: ['Jsem rodič nebo zákonný zástupce. Souhlasím s vyplněním dotazníku, se zpracováním údajů včetně zdravotních a s tréninkem pod vedením trenéra.',
    'I’m the parent or legal guardian. I agree to this questionnaire, to the processing of the data including health data, and to training with the coach.'],
  // zdraví
  redNote: ['Díky, že to píšeš. Než začneme testy, budu potřebovat souhlas lékaře. Ozvu se ti.', 'Thanks for telling me. Before we start testing, I’ll need clearance from your doctor. I’ll be in touch.'],
  consentTitle: ['Souhlas se zpracováním zdravotních údajů', 'Consent to process health data'],
  consentText: ['Zdravotní údaje použiju jen k tomu, abych ti bezpečně nastavil testy a trénink. Uvidíme je jen ty a trenéři STR2G, kteří s tebou pracují. Souhlas můžeš kdykoli odvolat a údaje nechám smazat.',
    'I’ll only use your health data to set up your tests and training safely. Only you and the STR2G coaches working with you will see it. You can withdraw consent any time and I’ll have the data deleted.'],
  consentOk: ['Souhlasím se zpracováním svých zdravotních údajů', 'I agree to the processing of my health data'],
  consentLink: ['Zásady ochrany osobních údajů', 'Privacy policy'],
  consentLock: ['Bez souhlasu nejdou zdravotní otázky vyplnit.', 'Health questions are locked until you agree.'],
  consentOff: ['Odvolat souhlas? Zdravotní odpovědi a nahrané zprávy se smažou.', 'Withdraw consent? Your health answers and uploaded reports will be deleted.'],
  // mapa těla
  front: ['Zepředu', 'Front'], backSide: ['Zezadu', 'Back'],
  bodyHint: ['Klepni na místo, které bolí.', 'Tap where it hurts.'],
  bodyList: ['Nebo vyber ze seznamu', 'Or pick from a list'],
  bodyPicked: ['Vybraná místa', 'Selected areas'],
  bodyNone: ['Zatím nic.', 'Nothing yet.'],
  // videa a soubory
  filmTip: ['Telefon polož na zem nebo opři ve výšce kolen, na šířku. Celé tělo v záběru od hlavy po chodidla. Upnuté oblečení, dobré světlo.',
    'Put your phone on the floor or prop it at knee height, landscape. Whole body in frame, head to feet. Fitted clothes, good light.'],
  filmTitle: ['Jak natáčet', 'How to film'],
  mute: ['Videa jsou nepovinná a ukládají se bez zvuku, když to telefon zvládne.', 'Videos are optional and saved without sound when your phone can do it.'],
  upVideo: ['Nahrát video', 'Upload video'], film: ['Natočit', 'Film'], gallery: ['Z galerie', 'From gallery'],
  upPhoto: ['Nahrát fotku', 'Upload photo'], upDoc: ['Nahrát foto nebo PDF', 'Upload photo or PDF'],
  play: ['Přehrát', 'Play'], replace: ['Nahradit', 'Replace'], open: ['Otevřít', 'Open'],
  retry: ['Zkusit znovu', 'Try again'], cancel: ['Zrušit', 'Cancel'],
  shrinking: ['Zmenšuju video', 'Compressing video'], uploading: ['Nahrávám', 'Uploading'], queued: ['Čeká na nahrání', 'Waiting to upload'],
  goOn: ['Klidně pokračuj, nahraje se to na pozadí.', 'Keep going, it uploads in the background.'],
  fFail: ['Nahrávání se nepovedlo. Zkus to znovu nebo na Wi-Fi.', 'Upload failed. Try again or use Wi-Fi.'],
  fLong: ['Video může mít nejvýš 60 sekund. Zkrať ho a nahraj znovu.', 'Videos can be up to 60 seconds. Trim it and upload again.'],
  fBig: ['Video může mít nejvýš 200 MB. Natoč ho kratší.', 'Videos can be up to 200 MB. Film a shorter one.'],
  fShrink: ['Tenhle telefon video nezmenší a je moc velké. Natoč ho kratší, nebo v kvalitě 1080p a 30 fps.', 'This phone can’t compress the video and it’s too big. Film a shorter one, or in 1080p at 30 fps.'],
  fType: ['Tenhle formát neumím. Video mp4, mov nebo webm, fotka jpg, png nebo heic.', 'I can’t read this format. Use mp4, mov or webm video, or a jpg, png or heic photo.'],
  fPdf: ['PDF může mít nejvýš 10 MB.', 'PDFs can be up to 10 MB.'],
  max: ['do {0} s', 'up to {0} s'],
  // rekapitulace
  recap: ['Rekapitulace', 'Review'],
  recapWhy: ['Projdi si to a odešli. Pak už se odpovědi nedají měnit, jen dohrát videa.', 'Check it and send it. After that you can’t change your answers, only add videos.'],
  edit: ['Upravit', 'Edit'], empty: ['nevyplněno', 'not filled in'],
  missT: ['Ještě chybí', 'Still missing'],
  truth: ['Odpovědi jsou pravdivé', 'My answers are true'],
  eTruth: ['Potvrď, že jsou odpovědi pravdivé.', 'Confirm that your answers are true.'],
  send: ['Odeslat', 'Send'], sending: ['Odesílám…', 'Sending…'],
  sendErr: ['Odeslání se nepovedlo. Zkontroluj připojení a zkus to znovu.', 'Sending failed. Check your connection and try again.'],
  upT: ['Video se ještě nahrává', 'A video is still uploading'],
  upWait: ['Počkat na nahrání', 'Wait for the upload'], upLater: ['Odeslat a video dohrát později', 'Send now, add the video later'],
  upWaiting: ['Čekám na video, pak to odešlu.', 'Waiting for the video, then I’ll send it.'],
  // hotovo
  doneT: ['Hotovo', 'Done'],
  done: ['Díky. Projdu to a ozvu se ti s testovacím týdnem.', 'Thanks. I’ll go through it and get back to you with your test week.'],
  nextT: ['Co bude dál', 'What happens next'],
  n1: ['Projdu tvůj dotazník', 'I go through your questionnaire'], n2: ['Testovací týden ve Strong Coach', 'Test week in Strong Coach'], n3: ['První plán', 'Your first plan'],
  openApp: ['Otevřít Strong Coach', 'Open Strong Coach'],
  moreVid: ['Videa pohybu můžeš dohrát tady i teď. Stejný odkaz funguje ještě 14 dní.', 'You can still add movement videos here. The same link works for another 14 days.'],
  moreVidBtn: ['Přidat videa', 'Add videos'], doneBack: ['Hotovo', 'Done'],
  // vstup bez odkazu
  loginT: ['Přihlas se', 'Sign in'],
  login: ['Použij účet ze Strong Coach. Jestli máš od trenéra osobní odkaz, otevři ho a přihlašovat se nemusíš.', 'Use your Strong Coach account. If your coach sent you a personal link, open it and you won’t need to sign in.'],
  email: ['E-mail', 'Email'], pass: ['Heslo', 'Password'], signIn: ['Přihlásit se', 'Sign in'],
  forgot: ['Zapomenuté heslo', 'Forgot password'],
  eLogin: ['E-mail nebo heslo nesedí.', 'Email or password is wrong.'],
  eExpired: ['Odkaz už neplatí. Přihlas se, nebo si řekni trenérovi o nový.', 'This link has expired. Sign in, or ask your coach for a new one.'],
  eLink: ['Tenhle odkaz neznám. Zkopíruj ho celý, nebo se přihlas.', 'I don’t recognise this link. Copy the whole thing, or sign in.'],
  eAthlete: ['Tenhle účet není mezi atlety. Napiš trenérovi.', 'This account isn’t set up as an athlete. Message your coach.'],
  eNet: ['Nejde se připojit. Zkontroluj internet.', 'Can’t connect. Check your internet.'],
  loading: ['Načítám…', 'Loading…'], again: ['Zkusit znovu', 'Try again'],
}

const o = (v, cs, en) => ({ v, l: [cs, en ?? cs] })
const DIV = [o('open', 'Open'), o('pro', 'Pro'), o('doubles', 'Doubles'), o('mixed_doubles', 'Mixed Doubles'), o('relay', 'Relay'), o('adaptive', 'Adaptive')]
const STATIONS = [o('skierg', 'SkiErg'), o('sled_push', 'Sled Push'), o('sled_pull', 'Sled Pull'), o('burpee_broad_jumps', 'Burpee Broad Jumps'), o('row', 'Row'), o('farmers_carry', 'Farmers Carry'), o('sandbag_lunges', 'Sandbag Lunges'), o('wall_balls', 'Wall Balls'), o('run', 'Běh', 'Running'), o('roxzone', 'Roxzone')]
const DAYS = [o('mon', 'Pondělí', 'Monday'), o('tue', 'Úterý', 'Tuesday'), o('wed', 'Středa', 'Wednesday'), o('thu', 'Čtvrtek', 'Thursday'), o('fri', 'Pátek', 'Friday'), o('sat', 'Sobota', 'Saturday'), o('sun', 'Neděle', 'Sunday')]
const pr = (k, cs, en) => ({ k, t: 'time', l: [cs, en], date: true })
const kg = (k, l) => ({ k, t: 'num', l: [l, l], unit: ['kg', 'kg'], min: 1, max: 500, dec: true })
const side = (k, cs, en, front, back) => [o(k + '_l', cs + ' vlevo', 'Left ' + en), o(k + '_r', cs + ' vpravo', 'Right ' + en)].map((x) => ({ ...x, front, back }))

export const AREAS = [
  { ...o('neck', 'Krk', 'Neck'), front: 1, back: 1 },
  ...side('shoulder', 'Rameno', 'shoulder', 1, 1), ...side('elbow', 'Loket', 'elbow', 1, 1), ...side('wrist', 'Zápěstí', 'wrist', 1, 1),
  { ...o('thoracic', 'Hrudní páteř', 'Upper back'), back: 1 }, { ...o('lower_back', 'Bedra', 'Lower back'), back: 1 },
  ...side('hip', 'Kyčel / tříslo', 'hip / groin', 1, 0),
  ...side('thigh_front', 'Stehno vpředu', 'front thigh', 1, 0), ...side('thigh_back', 'Stehno vzadu', 'hamstring', 0, 1),
  ...side('knee', 'Koleno', 'knee', 1, 0), ...side('calf', 'Lýtko / Achillovka', 'calf / Achilles', 0, 1),
  ...side('ankle', 'Kotník / chodidlo', 'ankle / foot', 1, 1),
]

export const MOVES = [
  { k: 'squat', l: ['Dřep s vlastní vahou', 'Bodyweight squat'], h: ['5 opakování. Pár zboku, pak se otoč čelem ke kameře.', '5 reps. A few from the side, then turn to face the camera.'], angle: ['zboku + zepředu', 'side + front'], s: 20 },
  { k: 'lunge', l: ['Výpad v chůzi', 'Walking lunge'], h: ['4 kroky.', '4 steps.'], angle: ['zboku', 'side'], s: 20 },
  { k: 'hinge', l: ['Předklon s rovnými zády', 'Hip hinge'], h: ['Tyč drž podél zad, ať se dotýká hlavy, zad a kostrče.', 'Hold a stick along your back, touching your head, upper back and tailbone.'], angle: ['zboku', 'side'], s: 15 },
  { k: 'overhead', l: ['Ruce nad hlavu s tyčí', 'Overhead reach with a stick'], h: ['Propni lokty a zvedni tyč co nejvýš nad hlavu.', 'Lock your elbows and reach the stick as high as you can.'], angle: ['zboku', 'side'], s: 10 },
  { k: 'single_leg', l: ['Stoj na jedné noze', 'Single-leg stand'], h: ['10 sekund na každé noze.', '10 seconds on each leg.'], angle: ['zepředu', 'front'], s: 25 },
  { k: 'run', l: ['Běh', 'Running'], h: ['15–20 sekund, klidně na pásu.', '15–20 seconds, a treadmill is fine.'], angle: ['zboku a zezadu', 'side and back'], s: 20 },
  { k: 'wall_balls', l: ['Wall Balls', 'Wall Balls'], h: ['5 opakování. Jen když už je děláš.', '5 reps. Only if you already do them.'], angle: ['zboku', 'side'], s: 15 },
]
export const MOVE_OPTS = [o('ok', 'Zvládám', 'No problem'), o('issue', 'S potížemi', 'With difficulty'), o('cannot', 'Nejde', 'Can’t do it')]

const race = (a) => a.goal?.has_race === 'yes'
const woman = (a) => a.basics?.sex !== 'male'

export const SECTIONS = [
  { k: 'basics', l: ['Základ', 'Basics'], why: ['Podle věku, váhy a pohlaví nastavuju váhy, zóny a jak rychle přidávat.', 'Your age, weight and sex tell me what loads and zones to set and how fast to progress.'], q: [
    { k: 'full_name', t: 'text', l: ['Jméno a příjmení', 'Full name'], req: 1, ac: 'name' },
    { k: 'email', t: 'email', l: ['E-mail', 'Email'], req: 1, ac: 'email' },
    { k: 'phone', t: 'tel', l: ['Telefon', 'Phone'], ac: 'tel' },
    { k: 'birth_date', t: 'date', l: ['Datum narození', 'Date of birth'], req: 1, birth: 1, ac: 'bday' },
    { k: 'parent_consent', t: 'parent' },
    { k: 'sex', t: 'one', row: 1, l: ['Pohlaví', 'Sex'], req: 1, opts: [o('female', 'Žena', 'Female'), o('male', 'Muž', 'Male')] },
    { k: 'height_cm', t: 'num', l: ['Výška', 'Height'], unit: ['cm', 'cm'], min: 100, max: 230, req: 1 },
    { k: 'weight_kg', t: 'num', l: ['Váha', 'Weight'], unit: ['kg', 'kg'], min: 30, max: 250, dec: true, req: 1 },
    { k: 'location', t: 'text', l: ['Kde bydlíš a trénuješ', 'Where you live and train'], ph: ['Bydlím v Praze, trénuju na Knížecí', 'I live in Prague and train at Na Knížecí'], req: 1 },
    { k: 'program_language', t: 'one', row: 1, l: ['Jazyk programu', 'Program language'], opts: [o('cs', 'CZ'), o('en', 'EN')] },
  ] },
  { k: 'goal', l: ['Cíl a závod', 'Goal and race'], why: ['Od závodu se počítá celá příprava pozpátku.', 'I plan the whole build backwards from race day.'], q: [
    { k: 'has_race', t: 'one', l: ['Máš konkrétní závod?', 'Do you have a specific race?'], req: 1, opts: [o('yes', 'Ano', 'Yes'), o('no', 'Ne', 'No'), o('choosing', 'Zatím vybírám', 'Still choosing')] },
    { k: 'race_name', t: 'text', l: ['Název a město', 'Race and city'], ph: ['HYROX Vídeň', 'HYROX Vienna'], show: race },
    { k: 'race_date', t: 'date', future: 1, l: ['Datum závodu', 'Race date'], show: race },
    { k: 'race_division', t: 'many', single: 1, l: ['Kategorie', 'Division'], opts: DIV, show: race },
    { k: 'race_format', t: 'one', row: 1, l: ['Jak startuješ?', 'How are you racing?'], opts: [o('single', 'Single', 'Single'), o('partner', 'S parťákem', 'With a partner')], show: race },
    { k: 'partner_name', t: 'text', l: ['Jméno parťáka', 'Partner’s name'], show: (a) => race(a) && a.goal?.race_format === 'partner' },
    { k: 'partner_is_client', t: 'one', l: ['Trénuje taky u mě?', 'Do I coach them too?'], opts: [o('yes', 'Ano', 'Yes'), o('no', 'Ne', 'No'), o('unknown', 'Nevím', 'Not sure')], show: (a) => race(a) && a.goal?.race_format === 'partner' },
    { k: 'target_time', t: 'time', l: ['Cílový čas', 'Target time'], show: race },
    { k: 'success_definition', t: 'area', l: ['Co by pro tebe byl úspěch?', 'What would success look like for you?'], ph: ['Dát to pod 1:20 a neumřít na Wall Balls.', 'Finish under 1:20 without dying on the Wall Balls.'], req: 1 },
    { k: 'other_races', t: 'repeat', l: ['Další závody v sezóně', 'Other races this season'], item: ['Závod', 'Race'], f: [
      { k: 'name', t: 'text', l: ['Název', 'Name'] }, { k: 'date', t: 'date', l: ['Datum', 'Date'] },
      { k: 'importance', t: 'one', l: ['Důležitost', 'Priority'], opts: [o('main', 'Hlavní', 'Main'), o('side', 'Vedlejší', 'Secondary'), o('training', 'Trénink', 'Training')] }] },
    { k: 'motivation', t: 'many', l: ['Proč to děláš', 'Why you do it'], opts: [o('performance', 'Výkon a čas', 'Performance and time'), o('health', 'Zdraví', 'Health'), o('weight_loss', 'Hubnutí', 'Weight loss'), o('community', 'Komunita', 'Community'), o('challenge', 'Výzva', 'Challenge'), o('other', 'Jiné', 'Other')] },
  ] },
  { k: 'history', l: ['Sportovní historie', 'Training history'], why: ['Odkud startuješ, rozhoduje o tom, kolik a jak rychle přidávat.', 'Where you’re starting from decides how much to add and how fast.'], q: [
    { k: 'training_years', t: 'num', l: ['Kolik let pravidelně trénuješ?', 'How many years have you trained regularly?'], unit: ['let', 'years'], min: 0, max: 70, dec: true, req: 1 },
    { k: 'sports_background', t: 'area', l: ['Jaké sporty a jak dlouho', 'Which sports and for how long'], ph: ['Fotbal 10 let, poslední 2 roky posilovna a běh.', 'Football for 10 years, gym and running for the last 2.'], req: 1 },
    { k: 'runs_per_week', t: 'num', l: ['Kolikrát týdně teď běháš', 'Runs per week right now'], unit: ['× týdně', '× a week'], min: 0, max: 14 },
    { k: 'run_km_per_week', t: 'num', l: ['Kolik km týdně naběháš', 'Weekly running distance'], unit: ['km', 'km'], min: 0, max: 250, dec: true },
    { k: 'longest_run_30d', t: 'num', l: ['Nejdelší běh za posledních 30 dní', 'Longest run in the last 30 days'], units: [o('km', 'km'), o('min', 'min')], min: 0, max: 600, dec: true, req: 1 },
    { t: 'head', l: ['Osobní rekordy', 'Personal bests'], h: ['Vyplň jen to, co znáš.', 'Only fill in what you know.'] },
    pr('pr_1k', '1 km', '1 km'), pr('pr_5k', '5 km', '5 km'), pr('pr_10k', '10 km', '10 km'), pr('pr_hm', 'Půlmaraton', 'Half marathon'),
    { k: 'strength_level', t: 'one', l: ['Silový trénink', 'Strength training'], opts: [o('none', 'Žádný', 'None'), o('beginner', 'Začátečník', 'Beginner'), o('advanced', 'Pokročilý', 'Advanced'), o('competitive', 'Soutěžní', 'Competitive')] },
    { k: 'crossfit_years', t: 'num', l: ['CrossFit, kolik let', 'CrossFit, how many years'], unit: ['let', 'years'], min: 0, max: 30, dec: true },
    { k: 'strength_numbers', t: 'group', l: ['Pracovní váhy nebo maxima', 'Working weights or maxes'], h: ['Nepovinné. Stačí odhad.', 'Optional. A rough guess is fine.'], f: [
      kg('back_squat', 'Back Squat'), kg('deadlift', 'Deadlift'), kg('trap_bar_deadlift', 'Trap Bar Deadlift'), kg('bench_press', 'Bench Press'), kg('strict_press', 'Strict Press'),
      { k: 'pull_ups', t: 'num', l: ['Shyby v kuse', 'Pull-ups in a row'], unit: ['×', '×'], min: 0, max: 100 }] },
    { k: 'hyrox_count', t: 'num', l: ['Kolik HYROX závodů máš za sebou', 'HYROX races finished'], unit: ['×', '×'], min: 0, max: 200 },
    { k: 'hyrox_races', t: 'repeat', l: ['Tvoje HYROX závody', 'Your HYROX races'], item: ['HYROX závod', 'HYROX race'], show: (a) => (a.history?.hyrox_count ?? 0) > 0, f: [
      { k: 'city', t: 'text', l: ['Město', 'City'] }, { k: 'date', t: 'date', past: 1, l: ['Datum', 'Date'] }, { k: 'division', t: 'many', single: 1, l: ['Kategorie', 'Division'], opts: DIV },
      { k: 'time', t: 'time', l: ['Čas', 'Time'] }, { k: 'results_url', t: 'text', url: 1, l: ['Odkaz na výsledky', 'Link to results'] }, { k: 'screenshot', t: 'shot', l: ['Screenshot výsledků', 'Results screenshot'] }] },
    { k: 'strongest_station', t: 'select', l: ['Tvoje nejsilnější stanice', 'Your strongest station'], opts: STATIONS },
    { k: 'weakest_station', t: 'select', l: ['Tvoje nejslabší stanice', 'Your weakest station'], opts: STATIONS },
    { k: 'watch_screenshots', t: 'files', l: ['Screenshot z hodinek nebo Stravy', 'Screenshot from your watch or Strava'], h: ['Stačí poslední běh.', 'Your last run is enough.'] },
  ] },
  { k: 'availability', l: ['Čas a vybavení', 'Time and equipment'], why: ['Plán, který se nevejde do tvého týdne, nefunguje.', 'A plan that doesn’t fit your week doesn’t work.'], q: [
    { k: 'days_per_week', t: 'scale', min: 2, max: 7, l: ['Kolik dní týdně reálně trénuješ?', 'How many days a week do you realistically train?'], req: 1 },
    { k: 'available_days', t: 'many', l: ['Které dny', 'Which days'], opts: DAYS, req: 1 },
    { k: 'minutes_per_session', t: 'num', l: ['Kolik minut na trénink', 'Minutes per session'], unit: ['min', 'min'], min: 15, max: 300, req: 1 },
    { k: 'fixed_rest_days', t: 'many', l: ['Dny, kdy určitě ne', 'Days that never work'], opts: DAYS },
    { k: 'classes', t: 'repeat', l: ['Chodíš na STR2G / HYROX lekce?', 'Do you go to STR2G / HYROX classes?'], item: ['Lekce', 'Class'], f: [
      { k: 'club', t: 'text', l: ['Klub', 'Club'] }, { k: 'times_per_week', t: 'num', l: ['Kolikrát týdně', 'Times a week'], unit: ['× týdně', '× a week'], min: 0, max: 14 }] },
    { k: 'gym', t: 'one', l: ['Kde trénuješ', 'Where you train'], opts: [o('form_factory', 'Form Factory'), o('other', 'Jiný gym', 'Another gym'), o('home', 'Doma', 'At home'), o('mix', 'Kombinace', 'A mix')], req: 1 },
    { k: 'gym_name', t: 'text', l: ['Název gymu nebo pobočky', 'Gym or club name'], show: (a) => a.availability?.gym && a.availability.gym !== 'home' },
    { k: 'equipment', t: 'many', l: ['Vybavení, ke kterému máš přístup', 'Equipment you have access to'], req: 1, opts: [o('treadmill', 'Běžecký pás', 'Treadmill'), o('skierg', 'SkiErg'), o('rowerg', 'RowErg'), o('sled_push', 'Saně na push', 'Sled for push'), o('sled_pull', 'Saně na pull s lanem', 'Sled for pull with rope'), o('wall_ball', 'Wall Ball + terč', 'Wall Ball + target'), o('sandbag', 'Sandbag'), o('kettlebells', 'Kettlebelly / jednoručky na Farmers', 'Kettlebells / dumbbells for Farmers'), o('barbell', 'Osa a kotouče', 'Barbell and plates'), o('trap_bar', 'Trap bar'), o('pull_up_bar', 'Hrazda', 'Pull-up bar'), o('bike', 'Bike / airbike')] },
    { k: 'run_surface', t: 'many', l: ['Kde běháš', 'Where you run'], opts: [o('road', 'Silnice', 'Road'), o('track', 'Dráha', 'Track'), o('park', 'Park'), o('treadmill', 'Pás', 'Treadmill')] },
    { k: 'watch', t: 'text', l: ['Hodinky', 'Watch'], ph: ['Garmin Forerunner 265', 'Garmin Forerunner 265'] },
    { k: 'chest_strap', t: 'yesno', l: ['Máš hrudní pás na tep?', 'Do you have a chest strap for heart rate?'], req: 1 },
    { k: 'tracks_rhr_hrv', t: 'yesno', l: ['Měříš klidový tep nebo HRV?', 'Do you track resting heart rate or HRV?'] },
    { k: 'strava_or_garmin', t: 'one', l: ['Strava / Garmin', 'Strava / Garmin'], opts: [o('strava', 'Strava'), o('garmin', 'Garmin'), o('both', 'Obojí', 'Both'), o('none', 'Ani jedno', 'Neither')] },
  ] },
  { k: 'lifestyle', l: ['Život a regenerace', 'Life and recovery'], why: ['Spánek a stres rozhodují, kolik tréninku uneseš.', 'Sleep and stress decide how much training you can handle.'], q: [
    { k: 'job_type', t: 'one', l: ['Práce', 'Work'], opts: [o('sedentary', 'Sedavá', 'Sitting'), o('standing', 'Stojící', 'Standing'), o('physical', 'Fyzická', 'Physical')] },
    { k: 'shift_work', t: 'one', l: ['Směny', 'Shift work'], opts: [o('no', 'Ne', 'No'), o('morning_afternoon', 'Ranní / odpolední', 'Morning / afternoon'), o('night', 'Noční', 'Nights'), o('rotating', 'Střídavé', 'Rotating')], req: 1 },
    { k: 'sleep_hours', t: 'num', l: ['Kolik hodin spíš', 'Hours of sleep'], unit: ['h', 'h'], min: 2, max: 14, dec: true, req: 1 },
    { k: 'sleep_quality', t: 'scale', min: 1, max: 5, l: ['Kvalita spánku', 'Sleep quality'], ends: [['mizerná', 'poor'], ['výborná', 'great']] },
    { k: 'stress_level', t: 'scale', min: 1, max: 10, l: ['Stres za poslední 4 týdny', 'Stress over the last 4 weeks'], ends: [['klid', 'calm'], ['jedu na doraz', 'at my limit']], req: 1 },
    { k: 'family_notes', t: 'area', l: ['Rodina a děti, co ovlivňuje čas a spánek', 'Family and kids, anything affecting time and sleep'], ph: ['Dvě malé děti, v noci vstávám.', 'Two small kids, I’m up at night.'] },
    { k: 'life_events', t: 'repeat', l: ['Velké věci během přípravy', 'Big things during your build'], h: ['Stěhování, dovolená, služebky, svatba…', 'Moving, holidays, work trips, a wedding…'], item: ['Událost', 'Event'], f: [
      { k: 'what', t: 'text', l: ['Co', 'What'] }, { k: 'from', t: 'date', l: ['Od', 'From'] }, { k: 'to', t: 'date', l: ['Do', 'To'] }] },
    { k: 'meals_per_day', t: 'num', l: ['Jídel denně', 'Meals a day'], unit: ['×', '×'], min: 1, max: 12 },
    { k: 'diet_restrictions', t: 'text', l: ['Omezení ve stravě', 'Dietary restrictions'], ph: ['Vegetarián, bez lepku…', 'Vegetarian, gluten-free…'] },
    { k: 'weight_loss_goal', t: 'yesno', l: ['Snažíš se teď hubnout?', 'Are you trying to lose weight right now?'] },
    { k: 'caffeine', t: 'text', l: ['Kofein denně', 'Caffeine per day'], ph: ['2 kávy', '2 coffees'] },
    { k: 'alcohol', t: 'text', l: ['Alkohol', 'Alcohol'], ph: ['Dvě piva o víkendu', 'Two beers at the weekend'] },
    { k: 'smoking', t: 'yesno', l: ['Kouříš?', 'Do you smoke?'] },
  ] },
  { k: 'health', l: ['Zdraví', 'Health'], why: ['Bez tohohle nemůžu bezpečně nastavit testy ani zátěž.', 'I can’t set tests or load safely without this.'], q: [
    { k: 'consent_health', t: 'consent', l: ['Souhlas se zpracováním zdravotních údajů', 'Consent to process health data'], req: 1 },
    { k: 'has_pain', t: 'yesno', l: ['Bolí tě teď něco?', 'Does anything hurt right now?'], req: 1 },
    { k: 'current_injuries', t: 'body', l: ['Kde to bolí', 'Where it hurts'], item: ['Místo', 'Area'], show: (a) => a.health?.has_pain === true, f: [
      { k: 'since', t: 'text', l: ['Od kdy', 'Since when'], ph: ['Asi 3 týdny', 'About 3 weeks'] },
      { k: 'pain_rest', t: 'scale', pain: 1, min: 0, max: 10, l: ['Bolest v klidu', 'Pain at rest'], ends: [['nic', 'none'], ['nejhorší', 'worst']] },
      { k: 'pain_training', t: 'scale', pain: 1, min: 0, max: 10, l: ['Bolest při tréninku', 'Pain when training'], ends: [['nic', 'none'], ['nejhorší', 'worst']] },
      { k: 'worse_with', t: 'text', l: ['Co to zhoršuje', 'What makes it worse'], ph: ['Běh z kopce, dřepy', 'Downhill running, squats'] },
      { k: 'in_treatment', t: 'yesno', l: ['Řeší to fyzio nebo lékař?', 'Is a physio or doctor treating it?'] }] },
    { k: 'past_injuries', t: 'repeat', l: ['Zranění a operace v minulosti', 'Past injuries and surgeries'], item: ['Zranění', 'Injury'], f: [
      { k: 'what', t: 'text', l: ['Co', 'What'] }, { k: 'when', t: 'text', l: ['Kdy', 'When'], ph: ['Podzim 2023', 'Autumn 2023'] }, { k: 'limits_today', t: 'yesno', l: ['Omezuje tě to dnes?', 'Does it limit you today?'] }] },
    { k: 'movement_restrictions', t: 'area', l: ['Pohyby, které nemůžeš nebo nesmíš', 'Movements you can’t or mustn’t do'], ph: ['Skoky kvůli koleni.', 'Jumping, because of my knee.'] },
    { k: 'medical_restrictions', t: 'area', l: ['Omezení od lékaře nebo fyzia', 'Restrictions from a doctor or physio'] },
    { k: 'screening', t: 'group', l: ['Zdravotní screening', 'Health screening'], h: ['Máš nebo měl(a) jsi někdy?', 'Do you have, or have you had?'], req: 1, f: [
      { k: 'chest_pain', t: 'yesno', red: 1, l: ['Bolest nebo tlak na hrudi', 'Chest pain or pressure'] },
      { k: 'dizziness_palpitations', t: 'yesno', red: 1, l: ['Závratě, mdloby, bušení srdce nebo nepřiměřená dušnost', 'Dizziness, fainting, palpitations or unusual shortness of breath'] },
      { k: 'heart_bp_diabetes', t: 'yesno', red: 1, l: ['Srdeční onemocnění, vysoký tlak nebo cukrovka', 'Heart disease, high blood pressure or diabetes'] },
      { k: 'family_cardiac', t: 'yesno', red: 1, l: ['Srdeční onemocnění nebo náhlé úmrtí v rodině před 50 lety věku', 'Heart disease or sudden death in the family before the age of 50'] },
      { k: 'recent_illness', t: 'yesno', red: 1, l: ['Covid nebo vážnější nemoc za posledních 6 měsíců', 'Covid or a serious illness in the last 6 months'] },
      { k: 'asthma', t: 'yesno', l: ['Astma nebo dýchací potíže', 'Asthma or breathing problems'] },
      { k: 'pregnancy', t: 'yesno', red: 1, l: ['Těhotenství nebo do 12 měsíců po porodu', 'Pregnant, or within 12 months of giving birth'], show: woman },
      { k: 'urine_leak', t: 'yesno', opt: 1, l: ['Únik moči při skocích nebo běhu', 'Leaking urine when jumping or running'], h: ['Nepovinné. Je to běžné a dá se s tím pracovat.', 'Optional. It’s common and we can work with it.'], show: (a) => a.basics?.sex === 'female' }] },
    { k: 'medications', t: 'text', l: ['Léky, které ovlivňují tep nebo zátěž', 'Medication that affects heart rate or exercise'], ph: ['Třeba betablokátory', 'Beta blockers, for example'] },
    { k: 'female_health', t: 'group', l: ['Cyklus', 'Cycle'], h: ['Nepovinné. Pomůže mi to s dávkováním zátěže.', 'Optional. It helps me manage your load.'], show: (a) => a.basics?.sex === 'female', f: [
      { k: 'regular_cycle', t: 'yesno', l: ['Máš pravidelný cyklus?', 'Is your cycle regular?'] }, { k: 'missed_period_6m', t: 'yesno', l: ['Vynechala ti menstruace za posledních 6 měsíců?', 'Have you missed a period in the last 6 months?'] }] },
    { k: 'medical_docs', t: 'files', pdf: 1, l: ['Zpráva od lékaře nebo fyzia', 'Report from a doctor or physio'] },
  ] },
  { k: 'movement', l: ['Pohyb a videa', 'Movement and videos'], why: ['Z videa uvidím tvůj pohyb dřív, než přijdeš na testy.', 'Video shows me how you move before you come in for testing.'], q: [{ k: 'movement_checks', t: 'moves', l: ['Pohyby', 'Movements'] }] },
  { k: 'coaching', l: ['Spolupráce', 'Working together'], why: ['Ať vím, jak s tebou pracovat.', 'So I know how to work with you.'], q: [
    { k: 'likes', t: 'area', l: ['Co tě na tréninku baví', 'What you enjoy in training'] },
    { k: 'dislikes', t: 'area', l: ['Co tě nebaví', 'What you don’t enjoy'] },
    { k: 'communication_style', t: 'one', l: ['Jak chceš komunikovat', 'How you want me to communicate'], opts: [o('brief', 'Stručně', 'Keep it short'), o('detailed', 'Víc vysvětlovat', 'Explain more')] },
    { k: 'adherence_barriers', t: 'area', l: ['Co ti dřív bránilo trénovat pravidelně', 'What stopped you training regularly before'], ph: ['Práce, pak mi to dvakrát vypadlo a už jsem se nevrátil.', 'Work. I missed twice and never got back into it.'] },
    { k: 'logging_commitment', t: 'one', l: ['Budeš zapisovat výsledky, RPE a tep do Strong Coach po každém tréninku?', 'Will you log results, RPE and heart rate in Strong Coach after every session?'], opts: [o('yes', 'Ano', 'Yes'), o('mostly', 'Většinou', 'Mostly'), o('rather_not', 'Spíš ne', 'Probably not')], req: 1 },
    { k: 'notes', t: 'area', l: ['Cokoli dalšího', 'Anything else'] },
  ] },
]
