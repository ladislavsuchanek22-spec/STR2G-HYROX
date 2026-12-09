"""Articoli – italiano. Testi e slug; il modello è in i18n/clanky.py."""
HUB = "/it/articoli/"
LOCALE = "it_IT"
UI = dict(
    articles="Articoli", all_articles="Tutti gli articoli", hyrox_programs="Programmi HYROX", programs="Programmi",
    store="Shop", buy="Acquista", details="Dettagli", kind="12 settimane · {d} {dw} a settimana · ca. {m} min",
    days=lambda d: "giorni", one_time="pagamento unico",
    note="12 settimane nell'app Strong Coach. Pagamento unico con carta su str2g.com, nessun abbonamento. Si paga in CZK, gli importi in € sono indicativi.",
    all_programs="Tutti i programmi", read_more=("Continua a leggere", "Altri articoli"), crumbs="Percorso", nav="Principale",
    hx_eyebrow="La nostra disciplina principale", hx_h=("Prima di tutto, facciamo", "HYROX."),
    hx_lead="Lo gareggiamo noi stessi e la maggior parte dei nostri atleti si allena proprio per questo. Se non sai da quale formato partire, HYROX è l'ingresso più semplice: regole chiare, gare in tutta Europa e un allenamento che si concilia con il lavoro.",
    plan="Programma di allenamento HYROX", coach="Coach HYROX online",
    disc="STR2G non è partner ufficiale di ATHX, XENOM o CrossFit. Usiamo i nomi delle gare solo per descrivere a cosa preparano i programmi.",
    privacy=("/privacy/", "Privacy"),
    hub_title="Articoli: allenamento HYROX, ATHX, XENOM e CrossFit | STR2G",
    hub_desc="Articoli sulle gare di fitness ibrido dai coach STR2G: HYROX, ATHX, XENOM e CrossFit. Formati, confronti e come prepararsi.",
    hub_h=("Allenarsi per gareggiare.", "Senza giri di parole."),
    hub_lead="Soprattutto HYROX, ma anche ATHX, XENOM e CrossFit. Come sono le gare, dove si perdono tempo e punti e come prepararsi.",
    hub_start="Inizia da HYROX", hub_more="Altri formati", hub_progs=("Programmi di 12 settimane", "ATHX, XENOM e CrossFit"),
    hub_pay="Pagamento unico con carta su str2g.com.",
    sg="Guida alle stazioni HYROX", sg_d="Tutte le otto stazioni HYROX: tecnica, errori, ritmo e allenamenti.",
    plan_d="Come costruire l'allenamento HYROX: corsa, forza, stazioni e lavoro sotto fatica.",
    coach_d="Coaching 1:1: un piano solo per te e contatto diretto con il coach.",
    sf_h="Articoli",
)
SHORT = {
    "athx-basic": "Il tuo primo ATHX o il passaggio da una palestra normale. Forza, condizionamento e MetCon accanto al lavoro.",
    "athx-advanced": "Hai la base. Carichi più pesanti, resistenza più lunga, MetCon più veloci sotto fatica.",
    "athx-competitor": "Per atleti che puntano al podio. Ciclo di forza, ritmo gara, simulazioni.",
    "xenom-basic": "Tecnica di strappo e girata, progressioni di ginnastica e motore. La base per tutte e dieci le prove.",
    "xenom-advanced": "Hai una base CrossFit. Bilanciere più pesante, più ginnastica, motore per entrambi i giorni.",
    "xenom-competitor": "Tutte e dieci le prove, simulazioni dei giorni di gara e recupero tra un giorno e l'altro.",
    "cf-basic": "Inizi o riprendi. Forza, tecnica e condizionamento. Niente WOD a caso.",
    "cf-advanced": "Ti alleni con costanza e vuoi fare i WOD in RX. Skill, carichi, motore.",
    "cf-competitor": "Volume e intensità da gara. Sollevamenti sotto fatica e giornate con più workout.",
}
HY = [("STR2G HYROX Basic", "Inizia bene, non a caso. Programma mensile."),
      ("HYROX Advanced 12 settimane", "Preparazione completa per la tua prima gara."),
      ("STR2G HYROX Competitor", "Gareggi già. Ora più veloce.")]

A = {}

A["athx"] = dict(
    draft=False, slug="/it/articoli/athx-cos-e/", date="2026-12-09",
    title="ATHX: cos'è, come si svolge la gara e come prepararsi | STR2G",
    desc="ATHX spiegato in modo semplice: tre prove (forza, resistenza, MetCon X), categorie, punteggio e come preparare un ATHX in 12 settimane. Da coach che gareggiano.",
    eyebrow="ATHX", h1=("ATHX", "Forza, motore e MetCon in un giorno."),
    nav="Cos'è ATHX",
    lead="ATHX è la nuova gara ibrida di cui si parla in quasi ogni box. A differenza di HYROX, non è una lunga gara dalla partenza all'arrivo. Sono tre prove separate nella stessa giornata e ognuna misura qualcosa di diverso.",
    sections=[
        ("Com'è la gara", """<p class="lp-p">La giornata è divisa in zone. Tra una prova e l'altra hai tempo per scaldarti, mangiare e recuperare, così dai il massimo in ogni parte. Si valutano tre cose:</p>
<table class="lp-table"><thead><tr><th>Prova</th><th>Cosa misura</th><th>Più o meno com'è</th></tr></thead><tbody>
<tr><td>Strength</td><td>Forza massima</td><td>Esercizi base pesanti al massimale (distensione, squat, stacco) in una finestra di tempo</td></tr>
<tr><td>Endurance</td><td>Motore e ritmo</td><td>Corsa e vogatore alternati, più distanza possibile entro il limite</td></tr>
<tr><td>MetCon X</td><td>Lavoro sotto fatica</td><td>SkiErg, trasporti, box jump over, affondi e burpee broad jump a tempo</td></tr>
</tbody></table>
<p class="lp-p">Si gareggia da soli o in coppia, in diverse categorie (Lite, ATHX, Pro) che cambiano carichi e distanze. Esercizi e carichi cambiano da una stagione all'altra. Controlla sempre le regole aggiornate su RULES:athx.</p>"""),
        ("Cosa significa per l'allenamento", """<p class="lp-p">ATHX punisce il tuo punto debole. Puoi avere un ottimo motore, ma senza forza perdi punti già nella prima zona. E viceversa: chi è forte ma non sa correre soffre per 20 minuti in Endurance.</p>
<ul class="lp-list">
<li><b>La forza non è un extra.</b> Squat, stacco e distensione si allenano a cicli, aumentando il carico fino al test del massimale.</li>
<li><b>Motore alla soglia.</b> Corsa e vogatore a un ritmo che tieni per venti minuti. Né sprint né corsetta tranquilla.</li>
<li><b>MetCon sotto fatica.</b> Trasporti, affondi e salti dopo lavoro pesante. Qui impari a non perdere la tecnica quando fa male.</li>
<li><b>Recupero tra le zone.</b> In gara fai tre prove in un giorno. Devi saper scendere, mangiare e ripartire in fretta.</li>
</ul>"""),
        ("Gli errori più comuni", """<ul class="lp-list">
<li><b>Allenare solo il condizionamento.</b> Chi arriva da HYROX ha un buon motore e lascia la maggior parte dei punti nella zona forza.</li>
<li><b>Il massimale per la prima volta in gara.</b> Il test del massimale si prova in allenamento, riscaldamento e salti di carico compresi.</li>
<li><b>Partire troppo forte in Endurance.</b> I primi cinque minuti ti porta l'adrenalina, gli ultimi cinque decidono.</li>
<li><b>WOD a caso invece di un piano.</b> Allenarsi duro ogni giorno non significa migliorare.</li>
</ul>"""),
        ("Come sono 12 settimane di preparazione", """<ol class="lp-steps">
<li><b>Settimane 1–4: base.</b> Tecnica degli esercizi principali, volume aerobico, MetCon a ritmo controllato.</li>
<li><b>Settimane 5–8: carico.</b> Blocco di forza più pesante, intervalli alla soglia, MetCon più lunghi sotto fatica.</li>
<li><b>Settimane 9–11: specifico.</b> Simulazioni delle singole zone e poi dell'intera giornata. Metti a punto ritmo e alimentazione tra le zone.</li>
<li><b>Settimana 12: rifinitura.</b> Meno volume, test dei massimali e gambe fresche alla partenza.</li>
</ol>
<p class="lp-p">Quanti giorni a settimana? Per la prima gara ne bastano quattro. Se vuoi lottare per la classifica, conta su cinque o sei.</p>"""),
    ],
    picks=["athx-basic", "athx-advanced", "athx-competitor"],
    picks_h="Programmi per ATHX",
    faq=[
        ("Cos'è ATHX?", "Una gara di fitness ibrido che in un giorno mette alla prova forza massima, resistenza (corsa e vogatore) e MetCon X, cioè il lavoro sotto fatica. Si gareggia da soli o in coppia."),
        ("Un principiante può fare ATHX?", "Sì. La categoria Lite ha carichi più leggeri e varianti più semplici. Ti serve una base in squat, stacco e distensione e una condizione per circa venti minuti di lavoro."),
        ("Quanto tempo serve per prepararsi ad ATHX?", "Per la prima gara, circa 12 settimane di allenamento strutturato, quattro volte a settimana. Se fai già HYROX o CrossFit, parti da quello che hai."),
        ("Posso preparare ATHX in una palestra normale?", "Di solito sì. Ti servono bilanciere, tapis roulant o un posto dove correre, vogatore e idealmente uno SkiErg. Se manca qualcosa, ti suggeriamo un'alternativa."),
    ],
    related=["athx-vs-hyrox", "prehled", "xenom"],
)

A["athx-vs-hyrox"] = dict(
    draft=False, slug="/it/articoli/athx-vs-hyrox/", date="2026-12-09",
    title="ATHX vs HYROX: differenze in gara e in allenamento, e da dove iniziare | STR2G",
    desc="ATHX o HYROX? Confronto di formato, forza, corsa e allenamento da coach HYROX. Quando ATHX ha senso e come combinare la preparazione per entrambe.",
    eyebrow="Confronto", h1=("ATHX vs HYROX", "Simili a prima vista. Diversi nei dettagli."),
    nav="ATHX vs HYROX",
    lead="Ci chiedete spesso se provare ATHX quando fate già HYROX. Risposta breve: provaci, ma preparati a un altro tipo di fatica. HYROX è una lunga gara tutta d'un fiato. ATHX sono tre prove più corte e una è pura forza.",
    sections=[
        ("Le principali differenze", """<table class="lp-table"><thead><tr><th></th><th>HYROX</th><th>ATHX</th></tr></thead><tbody>
<tr><td>Formato</td><td>8 × 1 km di corsa + 8 stazioni tutto d'un fiato</td><td>3 prove separate in un giorno</td></tr>
<tr><td>Durata</td><td>Circa 60–120 min senza pause</td><td>Prove più corte con pause</td></tr>
<tr><td>Forza</td><td>Forza resistente (slitte, affondi, wall ball)</td><td>Forza massima col bilanciere + MetCon</td></tr>
<tr><td>Corsa</td><td>8 km, decide la gara</td><td>Parte della zona di resistenza, insieme al vogatore</td></tr>
<tr><td>Risultato</td><td>Tempo totale</td><td>Punti per ogni prova</td></tr>
<tr><td>Accesso</td><td>Gare in tutta Europa, anche in Italia</td><td>Per ora meno eventi, soprattutto UK e USA</td></tr>
</tbody></table>"""),
        ("Cosa porti da HYROX", """<ul class="lp-list">
<li><b>Motore.</b> Correre e remare a ritmo lo sai fare. Nella zona di resistenza avrai un vantaggio.</li>
<li><b>Lavoro sotto fatica.</b> SkiErg, trasporti, affondi, burpee broad jump. I movimenti del MetCon X li conosci.</li>
<li><b>Testa.</b> Sai dosare le forze e non andare in panico quando inizia a fare male.</li>
</ul>"""),
        ("Cosa dovrai recuperare", """<ul class="lp-list">
<li><b>Forza massima.</b> HYROX non ti insegna a sollevare uno squat o uno stacco pesante al massimale. Serve un blocco di forza dedicato.</li>
<li><b>Tecnica col bilanciere.</b> Al carico massimo decide la tecnica. Senza, rischi un'alzata nulla o un infortunio.</li>
<li><b>Ripartire dopo la pausa.</b> In HYROX vai avanti senza fermarti. In ATHX devi riaccenderti dopo ogni pausa.</li>
</ul>"""),
        ("Posso allenarmi per entrambe?", """<p class="lp-p">Sì, e ha senso. Una base di forza ti aiuta anche sulle slitte di HYROX. Decidi solo qual è la gara principale e costruisci le ultime 8–12 settimane intorno a quella. Due obiettivi principali nello stesso blocco significano che nessuno dei due viene al massimo.</p>
<p class="lp-p">Il nostro consiglio: se inizi con le gare ibride, fai prima HYROX. È più accessibile, ci sono più gare e le regole sono chiare. Aggiungi ATHX quando hai la base.</p>"""),
    ],
    picks=["athx-basic", "athx-advanced", "athx-competitor"],
    picks_h="Programmi per ATHX",
    faq=[
        ("ATHX è più duro di HYROX?", "Non più duro, diverso. HYROX mette più alla prova resistenza e corsa, ATHX la forza massima e la capacità di rendere più volte nella stessa giornata."),
        ("L'allenamento HYROX mi aiuta in ATHX?", "Nella zona di resistenza e nel MetCon sì. La forza massima col bilanciere va allenata a parte."),
        ("Da dove inizio, ATHX o HYROX?", "Se sei all'inizio, consigliamo HYROX. Ci sono più gare, sono più vicine e ti danno la base su cui poi costruire ATHX."),
    ],
    related=["athx", "prehled", "crossfit"],
)

A["xenom"] = dict(
    draft=False, slug="/it/articoli/xenom-cos-e/", date="2026-12-09",
    title="XENOM: il decathlon del fitness. Formato, prove e come prepararsi | STR2G",
    desc="XENOM spiegato: dieci prove in due giorni, punteggio, categorie e come allenarsi per XENOM. Pesistica, ginnastica e motore in un unico piano.",
    eyebrow="XENOM", h1=("XENOM", "Dieci prove. Due giorni. Nessun posto dove nascondersi."),
    nav="Cos'è XENOM",
    lead="XENOM si definisce il decathlon del fitness. E ci sta. In due giorni affronti dieci prove, dallo strappo massimale alla ginnastica fino a un lungo ski e corsa. Qui non vince chi è il migliore in una cosa. Vince chi non ha buchi.",
    sections=[
        ("Com'è la gara", """<p class="lp-p">Le dieci prove sono divise in due giorni. Ogni prova ha una prestazione di riferimento che vale 1000 punti. Se la superi prendi di più, se non ci arrivi di meno. Alla fine i punti si sommano.</p>
<table class="lp-table"><thead><tr><th>Cosa si valuta</th><th>Esempio dalle edizioni passate</th></tr></thead><tbody>
<tr><td>Forza massima e tecnica</td><td>Strappo massimale, scala di girate</td></tr>
<tr><td>Ginnastica</td><td>Wall walk, salita alla fune, toes to bar, muscle-up, piegamenti in verticale</td></tr>
<tr><td>Motore breve</td><td>Massimo delle calorie su Echo Bike in 60 secondi</td></tr>
<tr><td>Motore lungo</td><td>2 km di SkiErg + 3 km di corsa senza pause</td></tr>
<tr><td>Bilanciere sotto fatica</td><td>Barbell cycling: stacchi, squat, spalla sopra la testa, thruster</td></tr>
</tbody></table>
<p class="lp-p">Oltre alla categoria élite c'è Foundations, una versione scalata per chi gareggia per la prima volta, e formule di un giorno con cinque prove. Le prove possono cambiare da un evento all'altro. Le regole aggiornate sono su RULES:xenom.</p>"""),
        ("Per chi è XENOM", """<ul class="lp-list">
<li><b>Per i crossfitter</b> che vogliono una gara con regole e punteggio chiari.</li>
<li><b>Per gli atleti HYROX</b> che hanno il motore e vogliono aggiungere bilanciere e ginnastica. Considera che qui si viene valutati anche sulla tecnica.</li>
<li><b>Per gli atleti completi</b> che non vogliono essere i migliori in una cosa, ma bravi in tutto.</li>
</ul>"""),
        ("Dove si perdono punti", """<ul class="lp-list">
<li><b>Una skill che manca.</b> Senza muscle-up o verticale, un'intera prova vale quasi zero per te. Le skill si costruiscono in mesi, non due settimane prima della gara.</li>
<li><b>Tecnica debole di strappo e girata.</b> Non si nasconde né al massimale né in una scala sotto fatica.</li>
<li><b>Un secondo giorno distrutto.</b> Se il primo giorno vai oltre il limite, il secondo non hai più niente. Il recupero tra i giorni fa parte della preparazione.</li>
<li><b>Motore lungo.</b> I crossfitter spesso sottovalutano ski e corsa. 2 km + 3 km sono vero lavoro di resistenza.</li>
</ul>"""),
        ("Come prepararsi in 12 settimane", """<ol class="lp-steps">
<li><b>Skill ogni settimana.</b> Progressioni di ginnastica dal wall walk ai toes to bar fino ai muscle-up. Poco, ma spesso.</li>
<li><b>Pesistica su due binari.</b> Tecnica con bilanciere leggero e un blocco di forza su strappo e girata.</li>
<li><b>Motore su due durate.</b> Intervalli brevi su Echo Bike e SkiErg, e ski e corsa più lunghi a ritmo.</li>
<li><b>Simulazioni di due giorni.</b> Nelle ultime settimane provi giornate di gara complete una dopo l'altra, alimentazione e recupero compresi.</li>
</ol>"""),
    ],
    picks=["xenom-basic", "xenom-advanced", "xenom-competitor"],
    picks_h="Programmi per XENOM",
    faq=[
        ("Cos'è XENOM?", "Una gara di fitness chiamata il decathlon del fitness. Dieci prove in due giorni: pesistica, ginnastica, motore breve e lungo e workout combinati. Ogni prova ha un punteggio separato."),
        ("Posso fare XENOM senza muscle-up?", "Nella categoria scalata Foundations sì. In élite, senza muscle-up perdi la maggior parte dei punti in diverse prove."),
        ("In cosa XENOM è diverso da una gara CrossFit?", "Il formato è fisso e le prove coprono tutte le aree. Il punteggio si basa su prestazioni di riferimento, non sul piazzamento nei singoli workout."),
        ("Quanto tempo serve per prepararsi a XENOM?", "Circa 12 settimane di allenamento strutturato per il primo evento. Skill come muscle-up o verticale vanno però costruite a lungo termine."),
    ],
    related=["xenom-z-hyroxu", "crossfit", "prehled"],
)

A["xenom-z-hyroxu"] = dict(
    draft=False, slug="/it/articoli/da-hyrox-a-xenom/", date="2026-12-09",
    title="Da HYROX a XENOM: cosa hai, cosa ti manca e come recuperarlo | STR2G",
    desc="Passi da HYROX a XENOM? Cosa ti resta dell'allenamento HYROX, dove perderai punti (pesistica, ginnastica) e come costruire la preparazione senza romperti.",
    eyebrow="XENOM per atleti HYROX", h1=("Da HYROX a XENOM", "Il motore ce l'hai. Ora la tecnica."),
    nav="Da HYROX a XENOM",
    lead="Molti atleti HYROX stanno guardando a XENOM. Ha senso: motore e testa da HYROX servono. Ma XENOM premia anche cose che in HYROX non ti servono mai, ed è proprio lì che si perdono più punti.",
    sections=[
        ("Cosa porti da HYROX", """<ul class="lp-list">
<li><b>Motore lungo.</b> La prova con SkiErg e corsa è il tuo terreno.</li>
<li><b>Lavoro sotto fatica.</b> Sai respirare e tenere il ritmo quando fa male.</li>
<li><b>Forza resistente.</b> Gambe e core da slitte e affondi servono anche col bilanciere.</li>
<li><b>Ritmo.</b> Sai che la gara non si vince nel primo minuto.</li>
</ul>"""),
        ("Dove perderai", """<ul class="lp-list">
<li><b>Pesistica.</b> Strappo e girata sono tecnica. Di sola forza non vengono.</li>
<li><b>Ginnastica.</b> Muscle-up, verticali, fune, toes to bar. In HYROX non ti serve niente di tutto questo, qui sono prove intere.</li>
<li><b>Intensità massima breve.</b> 60 secondi a tutta su Echo Bike sono un altro sport rispetto a un'ora a ritmo.</li>
<li><b>Due giorni.</b> HYROX è una gara. XENOM chiede prestazione per due giorni di fila.</li>
</ul>"""),
        ("Come adattare l'allenamento", """<p class="lp-p">Non buttare via l'allenamento HYROX. Togli un po' di volume di corsa e dai il tempo liberato alla tecnica e al bilanciere.</p>
<ol class="lp-steps">
<li><b>Tecnica a inizio seduta.</b> 15–20 minuti di ginnastica o pesistica finché sei fresco. Sotto fatica la tecnica non si impara.</li>
<li><b>Corsa due o tre volte a settimana.</b> Il motore lo mantieni. Più tempo a quello che ti manca.</li>
<li><b>Intervalli brevi a tutta.</b> Echo Bike e SkiErg per 30–60 secondi con recupero lungo.</li>
<li><b>Simulazioni di due giorni.</b> Nella seconda metà della preparazione prova due giornate dure di fila e guarda come recuperi.</li>
</ol>"""),
        ("Aspettative realistiche", """<p class="lp-p">Se non hai il muscle-up, in 12 settimane forse lo prendi, forse no. Dipende da dove parti. Per questo conviene fare il primo XENOM nella categoria scalata e costruire le skill nel tempo. Il motore da HYROX ti darà un vantaggio dove gli altri restano indietro.</p>"""),
    ],
    picks=["xenom-basic", "xenom-advanced", "xenom-competitor"],
    picks_h="Programmi per XENOM",
    faq=[
        ("L'allenamento HYROX va bene per XENOM?", "Per le prove di resistenza e il lavoro sotto fatica sì. Pesistica e ginnastica vanno allenate a parte, HYROX non te le insegna."),
        ("Passo a XENOM o resto su HYROX?", "Vanno bene entrambe. Se ti piacciono la versatilità e il bilanciere, XENOM è una bella sfida. Se vuoi essere il più veloce in una gara, resta su HYROX."),
        ("Che programma scelgo se arrivo da HYROX?", "Senza base CrossFit, parti da XENOM Basic. Basic lavora su tecnica e skill, il motore ce l'hai già da HYROX."),
    ],
    related=["xenom", "athx-vs-hyrox", "prehled"],
)

A["crossfit"] = dict(
    draft=False, slug="/it/articoli/programma-allenamento-crossfit/", date="2026-12-09",
    title="Programma di allenamento CrossFit: perché i WOD a caso non bastano | STR2G",
    desc="Come strutturare l'allenamento CrossFit per continuare a migliorare: forza, pesistica, ginnastica e condizionamento in un piano di 12 settimane. Per principianti, RX e agonisti.",
    eyebrow="CrossFit", h1=("Programma CrossFit", "Vario non vuol dire casuale."),
    nav="Programma CrossFit",
    lead="Il CrossFit si basa sulla varietà. Ma varietà senza piano significa fare qualcosa di duro ogni giorno e, dopo sei mesi, essere ancora al punto di partenza. Un WOD a caso ti stanca. Un piano ti fa crescere.",
    sections=[
        ("Perché i WOD a caso non funzionano", """<ul class="lp-list">
<li><b>La forza si blocca.</b> Senza cicli e progressione del carico giri sempre sugli stessi numeri.</li>
<li><b>Le skill si fermano.</b> Muscle-up o verticale non li impari se li incontri una volta ogni tre settimane.</li>
<li><b>Manca il recupero.</b> Andare a tutta ogni giorno porta alla stanchezza, non alla prestazione. E spesso all'infortunio.</li>
<li><b>Non sai se migliori.</b> Senza test ripetuti non hai niente con cui confrontarti.</li>
</ul>"""),
        ("Cosa deve contenere un buon piano", """<ol class="lp-steps">
<li><b>Un blocco di forza.</b> Squat, stacco e distensioni a cicli, idealmente chiusi da un test.</li>
<li><b>Pesistica.</b> Tecnica di strappo e girata con regolarità, non solo dentro un WOD sotto fatica.</li>
<li><b>Ginnastica.</b> Progressioni dalle basi a muscle-up, HSPU e toes to bar. Poco e spesso.</li>
<li><b>Motore.</b> Intervalli su vogatore, bike e corsa di diverse durate.</li>
<li><b>MetCon con uno scopo.</b> Ognuno ha il suo obiettivo: intensità breve, ritmo più lungo, bilanciere sotto fatica.</li>
</ol>"""),
        ("Com'è una settimana", """<table class="lp-table"><thead><tr><th>Giorno</th><th>Basic (4 giorni)</th><th>Competitor (6 giorni)</th></tr></thead><tbody>
<tr><td>Lun</td><td>Forza parte bassa + MetCon breve</td><td>Pesistica pesante + MetCon</td></tr>
<tr><td>Mar</td><td>Ginnastica + intervalli</td><td>Volume di ginnastica + motore</td></tr>
<tr><td>Mer</td><td>Riposo</td><td>Forza + pesistica sotto fatica</td></tr>
<tr><td>Gio</td><td>Pesistica: tecnica + MetCon</td><td>Intervalli + skill</td></tr>
<tr><td>Ven</td><td>Riposo</td><td>MetCon misti</td></tr>
<tr><td>Sab</td><td>Seduta mista più lunga</td><td>Giornata di gara: più workout di fila</td></tr>
<tr><td>Dom</td><td>Riposo</td><td>Riposo</td></tr>
</tbody></table>
<p class="lp-p">Settimana di esempio. Mostra la distribuzione delle sedute, non gli allenamenti esatti nell'app.</p>"""),
        ("Quale livello scegliere", """<ul class="lp-list">
<li><b>Basic:</b> inizi o riprendi dopo una pausa. Un'ora, quattro volte a settimana.</li>
<li><b>Advanced:</b> ti alleni con costanza e vuoi fare i WOD in RX.</li>
<li><b>Competitor:</b> prepari una gara o punti alla classifica. Sei giorni, circa 90 minuti.</li>
</ul>"""),
    ],
    picks=["cf-basic", "cf-advanced", "cf-competitor"],
    picks_h="Programmi CrossFit",
    faq=[
        ("Quanto spesso allenarsi con il CrossFit?", "Per iniziare, quattro volte a settimana per circa un'ora. Gli agonisti si allenano cinque o sei giorni. Di più non è meglio se non recuperi."),
        ("Posso fare CrossFit in una palestra normale?", "In parte. Ti servono bilanciere con dischi, sbarra per trazioni e idealmente vogatore o bike. Se manca qualcosa, gli esercizi si possono sostituire."),
        ("Il CrossFit mi aiuta per HYROX?", "Con la forza e il lavoro sotto fatica sì. Ma HYROX richiede molta corsa e un lavoro specifico sulle stazioni. Per questo abbiamo i programmi HYROX."),
    ],
    related=["xenom", "athx", "prehled"],
)

A["prehled"] = dict(
    draft=False, slug="/it/articoli/hyrox-athx-xenom-crossfit/", date="2026-12-09",
    title="HYROX, ATHX, XENOM o CrossFit? Quale formato fa per te | STR2G",
    desc="Confronto tra gare di fitness ibrido: HYROX, ATHX, XENOM e CrossFit. Formato, cosa mettono alla prova, per chi sono e come allenarsi. Da coach che gareggiano.",
    eyebrow="Panoramica", h1=("Quale gara?", "HYROX, ATHX, XENOM, CrossFit."),
    nav="Confronto tra gare",
    lead="Le gare di fitness si moltiplicano e ognuna dice di essere il vero test di completezza. La verità è che ognuna mette alla prova qualcosa di un po' diverso. Ecco un confronto senza marketing, per capire dove ti porta l'istinto.",
    sections=[
        ("Il confronto in una tabella", """<table class="lp-table"><thead><tr><th></th><th>Cosa mette alla prova</th><th>Formato</th><th>Per chi</th></tr></thead><tbody>
<tr><td><a href="HREF:programs"><b>HYROX</b></a></td><td>Corsa, forza resistente, lavoro sotto fatica</td><td>8 × 1 km + 8 stazioni tutto d'un fiato</td><td>Per chiunque voglia un obiettivo chiaro. Il miglior punto di partenza.</td></tr>
<tr><td><a href="HREF:athx"><b>ATHX</b></a></td><td>Forza massima, motore, MetCon</td><td>3 prove in un giorno</td><td>Per chi vuole unire forza e condizionamento</td></tr>
<tr><td><a href="HREF:xenom"><b>XENOM</b></a></td><td>Tutto: pesistica, ginnastica, motore</td><td>10 prove in 2 giorni</td><td>Per atleti completi e crossfitter</td></tr>
<tr><td><a href="HREF:crossfit"><b>CrossFit</b></a></td><td>Forma fisica ampia, skill, forza</td><td>Gare con workout vari</td><td>Per chi ama la varietà e le skill</td></tr>
</tbody></table>"""),
        ("Da dove iniziare", """<p class="lp-p">Se inizi con le gare ibride, vai su <a href="HREF:programs">HYROX</a>. Le regole sono chiare e uguali ovunque, ci sono gare in tutta Europa e ti prepari in una palestra normale. Soprattutto ti dà una base: motore, forza per le stazioni e testa per il lavoro sotto fatica. Ti servirà in ogni altro formato.</p>
<p class="lp-p">Se hai una base CrossFit e ti piacciono bilanciere e ginnastica, guarda XENOM. Se hai il motore e vuoi aggiungere forza pura, ATHX è il passo successivo naturale.</p>"""),
        ("Cosa hanno in comune", """<ul class="lp-list">
<li><b>La struttura batte il caso.</b> Ognuna di queste gare richiede un piano, non solo sedute dure.</li>
<li><b>Lavoro sotto fatica.</b> In tutte decide come tieni tecnica e ritmo quando fa male.</li>
<li><b>Testa.</b> Dosare le forze, non andare in panico, seguire il piano.</li>
<li><b>Recupero.</b> La prestazione cresce quando il corpo riesce ad assorbirla. Sonno e alimentazione fanno parte dell'allenamento.</li>
</ul>"""),
        ("I nostri programmi", """<p class="lp-p">Per noi HYROX viene prima di tutto. Lo gareggiamo noi stessi e la maggior parte dei nostri atleti si allena per questo. In più abbiamo programmi di 12 settimane per ATHX, XENOM e CrossFit, ognuno su tre livelli: Basic, Advanced e Competitor. Tutto funziona nell'app Strong Coach e si paga una sola volta su str2g.com.</p>"""),
    ],
    picks=["athx-basic", "xenom-basic", "cf-basic"],
    picks_h="Programmi per iniziare",
    faq=[
        ("Che differenza c'è tra HYROX e XENOM?", "HYROX è una gara tutta d'un fiato con corsa e otto stazioni, vince il tempo migliore. XENOM ha dieci prove in due giorni, comprese pesistica e ginnastica, e ognuna ha un punteggio separato."),
        ("Qual è la gara di fitness migliore per un principiante?", "HYROX. Regole chiare, categorie per principianti, tante gare in Europa e ti puoi allenare in una palestra normale."),
        ("Posso gareggiare in più formati?", "Sì, ma scegli una gara principale per ogni blocco di 8–12 settimane. Costruisci l'allenamento intorno a quella e considera il resto un extra."),
    ],
    related=["athx-vs-hyrox", "xenom-z-hyroxu", "crossfit"],
)
