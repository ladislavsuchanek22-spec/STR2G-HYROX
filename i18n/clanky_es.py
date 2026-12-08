"""Artículos – español. Textos y slugs; la plantilla está en i18n/clanky.py."""
HUB = "/es/articulos/"
LOCALE = "es_ES"
UI = dict(
    articles="Artículos", all_articles="Todos los artículos", hyrox_programs="Programas HYROX", programs="Programas",
    store="Tienda", buy="Comprar", details="Detalles", kind="12 semanas · {d} {dw} por semana · aprox. {m} min",
    days=lambda d: "días", one_time="pago único",
    note="12 semanas en la app Strong Coach. Pago único con tarjeta en str2g.com, sin suscripción. Se paga en CZK, los importes en € son aproximados.",
    all_programs="Todos los programas", read_more=("Sigue leyendo", "Más artículos"), crumbs="Migas de pan", nav="Principal",
    hx_eyebrow="Nuestra disciplina principal", hx_h=("Sobre todo, hacemos", "HYROX."),
    hx_lead="Lo competimos nosotros mismos y la mayoría de nuestros atletas entrena para él. Si dudas por qué formato empezar, HYROX es la entrada más fácil: reglas claras, carreras por toda Europa y un entrenamiento que encaja con un trabajo a jornada completa.",
    plan="Plan de entrenamiento HYROX", coach="Entrenador HYROX online",
    disc="STR2G no es socio oficial de ATHX, XENOM ni CrossFit. Usamos los nombres de las competiciones solo para describir para qué preparan los programas.",
    privacy=("/privacy/", "Privacidad"),
    hub_title="Artículos: entrenamiento HYROX, ATHX, XENOM y CrossFit | STR2G",
    hub_desc="Artículos sobre competiciones de fitness híbrido de los coaches de STR2G: HYROX, ATHX, XENOM y CrossFit. Formatos, comparativas y cómo prepararte.",
    hub_h=("Entrenar para competir.", "Sin rodeos."),
    hub_lead="Sobre todo HYROX, pero también ATHX, XENOM y CrossFit. Cómo son las competiciones, dónde se pierden tiempo y puntos y cómo prepararte.",
    hub_start="Empieza por HYROX", hub_more="Otros formatos", hub_progs=("Programas de 12 semanas", "ATHX, XENOM y CrossFit"),
    hub_pay="Pago único con tarjeta en str2g.com.",
    sg="Guía de estaciones HYROX", sg_d="Las ocho estaciones de HYROX: técnica, errores, ritmo y entrenamientos.",
    plan_d="Cómo montar el entrenamiento de HYROX: carrera, fuerza, estaciones y trabajo con fatiga.",
    coach_d="Coaching 1:1: un plan solo para ti y contacto directo con tu entrenador.",
    sf_h="Artículos",
)
SHORT = {
    "athx-basic": "Tu primer ATHX o el paso desde un gimnasio normal. Fuerza, acondicionamiento y MetCon compatibles con el trabajo.",
    "athx-advanced": "Ya tienes base. Más peso, más resistencia, MetCons más rápidos con fatiga.",
    "athx-competitor": "Para atletas que van a por el podio. Ciclo de fuerza, ritmo de competición, simulaciones.",
    "xenom-basic": "Técnica de arrancada y cargada, progresiones de gimnasia y motor. La base para las diez pruebas.",
    "xenom-advanced": "Tienes base de CrossFit. Barra más pesada, más gimnasia, motor para los dos días.",
    "xenom-competitor": "Las diez pruebas, simulaciones de los días de competición y recuperación entre ellos.",
    "cf-basic": "Empiezas o vuelves. Fuerza, técnica y acondicionamiento. Nada de WODs al azar.",
    "cf-advanced": "Entrenas con regularidad y quieres hacer los WODs en RX. Skills, cargas, motor.",
    "cf-competitor": "Volumen e intensidad de competición. Halterofilia con fatiga y días de varios workouts.",
}
HY = [("STR2G HYROX Basic", "Empieza bien, no al azar. Programa mensual."),
      ("HYROX Advanced 12 semanas", "Preparación completa para tu primera carrera."),
      ("STR2G HYROX Competitor", "Ya compites. Ahora más rápido.")]

A = {}

A["athx"] = dict(
    draft=False, slug="/es/articulos/athx-que-es/", date="2026-12-09",
    title="ATHX: qué es, cómo es la competición y cómo prepararte | STR2G",
    desc="ATHX explicado fácil: tres pruebas (fuerza, resistencia, MetCon X), categorías, puntuación y cómo preparar un ATHX en 12 semanas. De coaches que compiten.",
    eyebrow="ATHX", h1=("ATHX", "Fuerza, motor y MetCon en un día."),
    nav="Qué es ATHX",
    lead="ATHX es la nueva competición híbrida de la que se habla en casi todos los box. A diferencia de HYROX, no es una carrera larga de principio a fin. Son tres pruebas separadas en un mismo día y cada una mide algo distinto.",
    sections=[
        ("Cómo es la competición", """<p class="lp-p">El día se divide en zonas. Entre pruebas tienes tiempo para calentar, comer y recuperar, así que vas a tope en cada parte. Se puntúan tres cosas:</p>
<table class="lp-table"><thead><tr><th>Prueba</th><th>Qué mide</th><th>Más o menos cómo es</th></tr></thead><tbody>
<tr><td>Strength</td><td>Fuerza máxima</td><td>Ejercicios básicos pesados al máximo (press, sentadilla, peso muerto) en una ventana de tiempo</td></tr>
<tr><td>Endurance</td><td>Motor y ritmo</td><td>Carrera y remo alternos, la mayor distancia posible dentro del límite</td></tr>
<tr><td>MetCon X</td><td>Trabajo con fatiga</td><td>SkiErg, acarreos, box jump overs, zancadas y burpee broad jumps por tiempo</td></tr>
</tbody></table>
<p class="lp-p">Se compite individual o por parejas, en varias categorías (Lite, ATHX, Pro) que cambian cargas y distancias. Los ejercicios y pesos concretos cambian de una temporada a otra. Consulta siempre las reglas actuales en RULES:athx.</p>"""),
        ("Qué implica para el entrenamiento", """<p class="lp-p">ATHX castiga tu punto débil. Puedes tener un gran motor, pero sin fuerza pierdes puntos ya en la primera zona. Y al revés: el fuerte que no sabe correr sufre 20 minutos en Endurance.</p>
<ul class="lp-list">
<li><b>La fuerza no es un extra.</b> Sentadilla, peso muerto y press se entrenan por ciclos, subiendo la carga hasta el test de máximo.</li>
<li><b>Motor en el umbral.</b> Carrera y remo a un ritmo que aguantes veinte minutos. Ni sprint ni trote suave.</li>
<li><b>MetCon con fatiga.</b> Acarreos, zancadas y saltos después de trabajo pesado. Aquí aprendes a no romper la técnica cuando duele.</li>
<li><b>Recuperar entre zonas.</b> En competición haces tres pruebas en un día. Tienes que bajar pulsaciones, comer y volver a arrancar rápido.</li>
</ul>"""),
        ("Errores más comunes", """<ul class="lp-list">
<li><b>Entrenar solo acondicionamiento.</b> La gente de HYROX llega con buen motor y deja la mayoría de puntos en la zona de fuerza.</li>
<li><b>Probar el máximo por primera vez en competición.</b> El test de máximo se ensaya en el entrenamiento, con calentamiento y saltos de peso incluidos.</li>
<li><b>Salir demasiado rápido en Endurance.</b> Los primeros cinco minutos te lleva la adrenalina, los últimos cinco deciden.</li>
<li><b>WODs al azar en lugar de un plan.</b> Entrenar duro cada día no significa que mejores.</li>
</ul>"""),
        ("Cómo son 12 semanas de preparación", """<ol class="lp-steps">
<li><b>Semanas 1–4: base.</b> Técnica de los ejercicios principales, volumen aeróbico, MetCons a ritmo controlado.</li>
<li><b>Semanas 5–8: carga.</b> Bloque de fuerza más pesado, intervalos en el umbral, MetCons más largos con fatiga.</li>
<li><b>Semanas 9–11: específico.</b> Simulaciones de cada zona y luego del día completo. Ajustas ritmo y comida entre zonas.</li>
<li><b>Semana 12: puesta a punto.</b> Menos volumen, test de máximos y piernas frescas en la salida.</li>
</ol>
<p class="lp-p">¿Cuántos días por semana? Para tu primera competición bastan cuatro. Si quieres pelear por un puesto, cuenta con cinco o seis.</p>"""),
    ],
    picks=["athx-basic", "athx-advanced", "athx-competitor"],
    picks_h="Programas para ATHX",
    faq=[
        ("¿Qué es ATHX?", "Una competición de fitness híbrido que en un día pone a prueba la fuerza máxima, la resistencia (carrera y remo) y el MetCon X, es decir, el trabajo con fatiga. Se compite individual o por parejas."),
        ("¿Puede un principiante hacer ATHX?", "Sí. La categoría Lite tiene cargas más ligeras y variantes más sencillas. Necesitas base en sentadilla, peso muerto y press y forma para unos veinte minutos de trabajo."),
        ("¿Cuánto tiempo prepararse para ATHX?", "Para tu primera competición, unas 12 semanas de entrenamiento estructurado, cuatro días por semana. Si ya entrenas HYROX o CrossFit, partes de lo que tienes."),
        ("¿Puedo preparar ATHX en un gimnasio normal?", "Normalmente sí. Necesitas barra, cinta o un sitio donde correr, remo e idealmente un SkiErg. Si te falta algo, te proponemos una alternativa."),
    ],
    related=["athx-vs-hyrox", "prehled", "xenom"],
)

A["athx-vs-hyrox"] = dict(
    draft=False, slug="/es/articulos/athx-vs-hyrox/", date="2026-12-09",
    title="ATHX vs HYROX: diferencias en competición y entrenamiento, y por cuál empezar | STR2G",
    desc="¿ATHX o HYROX? Comparativa de formato, fuerza, carrera y entrenamiento de coaches de HYROX. Cuándo tiene sentido ATHX y cómo combinar la preparación de ambos.",
    eyebrow="Comparativa", h1=("ATHX vs HYROX", "Parecidos a simple vista. Distintos en el detalle."),
    nav="ATHX vs HYROX",
    lead="Nos preguntáis a menudo si probar ATHX cuando ya hacéis HYROX. Respuesta corta: adelante, pero prepárate para otro tipo de dolor. HYROX es una carrera larga de un tirón. ATHX son tres pruebas más cortas y una de ellas es fuerza pura.",
    sections=[
        ("Las principales diferencias", """<table class="lp-table"><thead><tr><th></th><th>HYROX</th><th>ATHX</th></tr></thead><tbody>
<tr><td>Formato</td><td>8 × 1 km de carrera + 8 estaciones de un tirón</td><td>3 pruebas separadas en un día</td></tr>
<tr><td>Duración</td><td>Unos 60–120 min sin pausa</td><td>Pruebas más cortas con descansos</td></tr>
<tr><td>Fuerza</td><td>Fuerza-resistencia (trineos, zancadas, wall balls)</td><td>Fuerza máxima con barra + MetCon</td></tr>
<tr><td>Carrera</td><td>8 km, y deciden la carrera</td><td>Parte de la zona de resistencia, junto al remo</td></tr>
<tr><td>Resultado</td><td>Tiempo total</td><td>Puntos por cada prueba</td></tr>
<tr><td>Acceso</td><td>Carreras por toda Europa, también en España</td><td>De momento menos eventos, sobre todo en UK y EE. UU.</td></tr>
</tbody></table>"""),
        ("Lo que te llevas de HYROX", """<ul class="lp-list">
<li><b>Motor.</b> Correr y remar a ritmo lo dominas. En la zona de resistencia tendrás ventaja.</li>
<li><b>Trabajo con fatiga.</b> SkiErg, acarreos, zancadas, burpee broad jumps. Conoces los movimientos del MetCon X.</li>
<li><b>Cabeza.</b> Sabes repartir esfuerzos y no entrar en pánico cuando empieza a doler.</li>
</ul>"""),
        ("Lo que tendrás que recuperar", """<ul class="lp-list">
<li><b>Fuerza máxima.</b> HYROX no te enseña a levantar una sentadilla o un peso muerto pesado al máximo. Eso necesita su propio bloque de fuerza.</li>
<li><b>Técnica con barra.</b> Con el peso máximo decide la técnica. Sin ella te arriesgas a un intento nulo o a una lesión.</li>
<li><b>Arrancar tras la pausa.</b> En HYROX no paras. En ATHX tienes que volver a encenderte después de cada descanso.</li>
</ul>"""),
        ("¿Puedo entrenar para los dos?", """<p class="lp-p">Sí, y tiene sentido. Una base de fuerza también te ayuda en los trineos de HYROX. Solo decide cuál es la competición principal y construye las últimas 8–12 semanas en torno a ella. Dos objetivos principales en un mismo bloque significa que ninguno sale al cien por cien.</p>
<p class="lp-p">Nuestro consejo: si empiezas con las competiciones híbridas, haz primero HYROX. Es más accesible, hay más carreras y las reglas son claras. Añade ATHX cuando tengas la base.</p>"""),
    ],
    picks=["athx-basic", "athx-advanced", "athx-competitor"],
    picks_h="Programas para ATHX",
    faq=[
        ("¿Es ATHX más duro que HYROX?", "No es más duro, es distinto. HYROX pone más a prueba la resistencia y la carrera, ATHX la fuerza máxima y la capacidad de rendir varias veces en un día."),
        ("¿Me ayuda el entrenamiento de HYROX en ATHX?", "En la zona de resistencia y en el MetCon, sí. La fuerza máxima con barra tienes que entrenarla aparte."),
        ("¿Por cuál empiezo, ATHX o HYROX?", "Si empiezas, recomendamos HYROX. Hay más carreras, están más cerca y te dan la base sobre la que luego construir ATHX."),
    ],
    related=["athx", "prehled", "crossfit"],
)

A["xenom"] = dict(
    draft=False, slug="/es/articulos/xenom-que-es/", date="2026-12-09",
    title="XENOM: el decatlón del fitness. Formato, pruebas y cómo prepararte | STR2G",
    desc="XENOM explicado: diez pruebas en dos días, puntuación, categorías y cómo entrenar para XENOM. Halterofilia, gimnasia y motor en un solo plan.",
    eyebrow="XENOM", h1=("XENOM", "Diez pruebas. Dos días. Sin escondite."),
    nav="Qué es XENOM",
    lead="XENOM se llama a sí mismo el decatlón del fitness. Y encaja. En dos días pasas por diez pruebas, desde una arrancada máxima hasta gimnasia y un ski y carrera largos. Aquí no gana quien es mejor en una cosa. Gana quien no tiene agujeros.",
    sections=[
        ("Cómo es la competición", """<p class="lp-p">Las diez pruebas se reparten en dos días. Cada prueba tiene una marca de referencia que vale 1000 puntos. Si la superas, sumas más; si no llegas, menos. Al final se suman los puntos.</p>
<table class="lp-table"><thead><tr><th>Qué se prueba</th><th>Ejemplo de ediciones anteriores</th></tr></thead><tbody>
<tr><td>Fuerza máxima y técnica</td><td>Arrancada máxima, escalera de cargadas</td></tr>
<tr><td>Gimnasia</td><td>Wall walks, subidas a la cuerda, toes to bar, muscle-ups, flexiones en pino</td></tr>
<tr><td>Motor corto</td><td>Máximo de calorías en Echo Bike en 60 segundos</td></tr>
<tr><td>Motor largo</td><td>2 km de SkiErg + 3 km de carrera sin pausa</td></tr>
<tr><td>Barra con fatiga</td><td>Barbell cycling: pesos muertos, sentadillas, hombro a cabeza, thrusters</td></tr>
</tbody></table>
<p class="lp-p">Además de la categoría élite está Foundations, una versión escalada para quien compite por primera vez, y opciones de un solo día con cinco pruebas. Las pruebas pueden cambiar de un evento a otro. Las reglas actuales están en RULES:xenom.</p>"""),
        ("Para quién es XENOM", """<ul class="lp-list">
<li><b>Para crossfiteros</b> que quieren una competición con reglas y puntuación claras.</li>
<li><b>Para atletas de HYROX</b> que tienen motor y quieren añadir barra y gimnasia. Cuenta con que aquí también se puntúa la técnica.</li>
<li><b>Para atletas completos</b> que no quieren ser los mejores en una cosa, sino buenos en todo.</li>
</ul>"""),
        ("Dónde se pierden puntos", """<ul class="lp-list">
<li><b>Una habilidad que falta.</b> Sin muscle-up o sin pino, una prueba entera vale casi cero para ti. Las habilidades se construyen en meses, no dos semanas antes.</li>
<li><b>Técnica floja de arrancada y cargada.</b> No se esconde ni en el máximo ni en una escalera con fatiga.</li>
<li><b>Un segundo día roto.</b> Si te pasas del límite el primer día, el segundo no te queda nada. Recuperar entre días es parte de la preparación.</li>
<li><b>Motor largo.</b> Los crossfiteros suelen subestimar el ski y la carrera. 2 km + 3 km es trabajo de resistencia de verdad.</li>
</ul>"""),
        ("Cómo prepararte en 12 semanas", """<ol class="lp-steps">
<li><b>Habilidades cada semana.</b> Progresiones de gimnasia desde wall walks y toes to bar hasta muscle-ups. Poco, pero a menudo.</li>
<li><b>Halterofilia en dos líneas.</b> Técnica con barra ligera y un bloque de fuerza para arrancada y cargada.</li>
<li><b>Motor en dos duraciones.</b> Intervalos cortos en Echo Bike y SkiErg, y ski y carrera más largos a ritmo.</li>
<li><b>Simulaciones de dos días.</b> En las últimas semanas pruebas días de competición completos seguidos, con comida y recuperación incluidas.</li>
</ol>"""),
    ],
    picks=["xenom-basic", "xenom-advanced", "xenom-competitor"],
    picks_h="Programas para XENOM",
    faq=[
        ("¿Qué es XENOM?", "Una competición de fitness conocida como el decatlón del fitness. Diez pruebas en dos días: halterofilia, gimnasia, motor corto y largo y workouts combinados. Cada prueba se puntúa por separado."),
        ("¿Puedo hacer XENOM sin muscle-ups?", "En la categoría escalada Foundations, sí. En élite, sin ellos pierdes la mayoría de puntos en varias pruebas."),
        ("¿En qué se diferencia XENOM de una competición de CrossFit?", "El formato es fijo y las pruebas cubren todas las áreas. La puntuación se basa en marcas de referencia, no en la posición en cada workout."),
        ("¿Cuánto tiempo prepararse para XENOM?", "Unas 12 semanas de entrenamiento estructurado para tu primer evento. Habilidades como el muscle-up o el pino, constrúyelas a largo plazo."),
    ],
    related=["xenom-z-hyroxu", "crossfit", "prehled"],
)

A["xenom-z-hyroxu"] = dict(
    draft=False, slug="/es/articulos/de-hyrox-a-xenom/", date="2026-12-09",
    title="De HYROX a XENOM: lo que tienes, lo que te falta y cómo recuperarlo | STR2G",
    desc="¿Pasas de HYROX a XENOM? Qué te queda del entrenamiento de HYROX, dónde perderás puntos (halterofilia, gimnasia) y cómo montar la preparación sin romperte.",
    eyebrow="XENOM para atletas de HYROX", h1=("De HYROX a XENOM", "El motor ya lo tienes. Ahora la técnica."),
    nav="De HYROX a XENOM",
    lead="Muchos atletas de HYROX están mirando ahora hacia XENOM. Tiene sentido: el motor y la cabeza de HYROX sirven. Pero XENOM también puntúa cosas que en HYROX nunca necesitas, y justo ahí es donde más puntos se pierden.",
    sections=[
        ("Lo que te llevas de HYROX", """<ul class="lp-list">
<li><b>Motor largo.</b> La prueba de SkiErg y carrera es tu terreno.</li>
<li><b>Trabajo con fatiga.</b> Sabes respirar y mantener el ritmo cuando duele.</li>
<li><b>Fuerza-resistencia.</b> Las piernas y el core de los trineos y las zancadas también sirven con la barra.</li>
<li><b>Ritmo.</b> Sabes que la carrera no se gana en el primer minuto.</li>
</ul>"""),
        ("Dónde vas a perder", """<ul class="lp-list">
<li><b>Halterofilia.</b> La arrancada y la cargada son técnica. A base de fuerza no salen.</li>
<li><b>Gimnasia.</b> Muscle-ups, pinos, cuerda, toes to bar. En HYROX no necesitas nada de eso, aquí son pruebas enteras.</li>
<li><b>Intensidad máxima corta.</b> 60 segundos a tope en Echo Bike es otro deporte que una hora a ritmo.</li>
<li><b>Dos días.</b> HYROX es una carrera. XENOM pide rendimiento dos días seguidos.</li>
</ul>"""),
        ("Cómo ajustar tu entrenamiento", """<p class="lp-p">No tires tu entrenamiento de HYROX. Quita algo de volumen de carrera y dedica ese tiempo a la técnica y a la barra.</p>
<ol class="lp-steps">
<li><b>Técnica al principio de la sesión.</b> 15–20 minutos de gimnasia o halterofilia mientras estás fresco. Con fatiga no se aprende técnica.</li>
<li><b>Correr dos o tres veces por semana.</b> Mantienes el motor. Más tiempo para lo que te falta.</li>
<li><b>Intervalos cortos a tope.</b> Echo Bike y SkiErg de 30–60 segundos con descanso largo.</li>
<li><b>Simulaciones de dos días.</b> En la segunda mitad de la preparación, prueba dos días duros seguidos y observa cómo recuperas.</li>
</ol>"""),
        ("Expectativas realistas", """<p class="lp-p">Si no tienes muscle-up, puede que lo consigas en 12 semanas o puede que no. Depende de dónde partas. Por eso es buena idea hacer tu primer XENOM en la categoría escalada y construir las habilidades a largo plazo. Tu motor de HYROX te dará ventaja donde otros se quedan atrás.</p>"""),
    ],
    picks=["xenom-basic", "xenom-advanced", "xenom-competitor"],
    picks_h="Programas para XENOM",
    faq=[
        ("¿Sirve el entrenamiento de HYROX para XENOM?", "Para las pruebas de resistencia y el trabajo con fatiga, sí. La halterofilia y la gimnasia tienes que entrenarlas aparte, HYROX no te las enseña."),
        ("¿Me paso a XENOM o sigo con HYROX?", "Las dos cosas valen. Si te gusta la versatilidad y la barra, XENOM es un buen reto. Si quieres ser el más rápido en una carrera, quédate con HYROX."),
        ("¿Qué programa elijo si vengo de HYROX?", "Sin base de CrossFit, empieza con XENOM Basic. Basic trabaja técnica y habilidades, el motor ya lo traes de HYROX."),
    ],
    related=["xenom", "athx-vs-hyrox", "prehled"],
)

A["crossfit"] = dict(
    draft=False, slug="/es/articulos/plan-entrenamiento-crossfit/", date="2026-12-09",
    title="Plan de entrenamiento CrossFit: por qué los WODs al azar no bastan | STR2G",
    desc="Cómo estructurar el entrenamiento de CrossFit para seguir mejorando: fuerza, halterofilia, gimnasia y acondicionamiento en un plan de 12 semanas. Para principiantes, RX y competidores.",
    eyebrow="CrossFit", h1=("Plan CrossFit", "Variado no significa al azar."),
    nav="Plan de entrenamiento CrossFit",
    lead="El CrossFit se basa en la variedad. Pero variedad sin plan significa hacer algo duro cada día y, seis meses después, seguir donde estabas. Un WOD al azar te cansa. Un plan te hace avanzar.",
    sections=[
        ("Por qué los WODs al azar no funcionan", """<ul class="lp-list">
<li><b>La fuerza se estanca.</b> Sin ciclos ni progresión de carga, te mueves siempre en los mismos números.</li>
<li><b>Las habilidades se estancan.</b> No aprenderás un muscle-up o el pino si te los encuentras una vez cada tres semanas.</li>
<li><b>No hay recuperación.</b> Ir a tope cada día lleva al cansancio, no al rendimiento. Y a menudo a lesiones.</li>
<li><b>No sabes si mejoras.</b> Sin tests repetidos no tienes con qué comparar.</li>
</ul>"""),
        ("Qué debe incluir un buen plan", """<ol class="lp-steps">
<li><b>Un bloque de fuerza.</b> Sentadilla, peso muerto y presses por ciclos, idealmente terminando con un test.</li>
<li><b>Halterofilia.</b> Técnica de arrancada y cargada con regularidad, no solo dentro de un WOD con fatiga.</li>
<li><b>Gimnasia.</b> Progresiones desde lo básico hasta muscle-ups, HSPU y toes to bar. Poco y a menudo.</li>
<li><b>Motor.</b> Intervalos en remo, bici y carrera de distintas duraciones.</li>
<li><b>MetCons con propósito.</b> Cada uno tiene su objetivo: intensidad corta, ritmo más largo, barra con fatiga.</li>
</ol>"""),
        ("Cómo es una semana", """<table class="lp-table"><thead><tr><th>Día</th><th>Basic (4 días)</th><th>Competitor (6 días)</th></tr></thead><tbody>
<tr><td>Lun</td><td>Fuerza tren inferior + MetCon corto</td><td>Halterofilia pesada + MetCon</td></tr>
<tr><td>Mar</td><td>Gimnasia + intervalos</td><td>Volumen de gimnasia + motor</td></tr>
<tr><td>Mié</td><td>Descanso</td><td>Fuerza + halterofilia con fatiga</td></tr>
<tr><td>Jue</td><td>Halterofilia: técnica + MetCon</td><td>Intervalos + habilidades</td></tr>
<tr><td>Vie</td><td>Descanso</td><td>MetCons mixtos</td></tr>
<tr><td>Sáb</td><td>Sesión mixta más larga</td><td>Día de competición: varios workouts seguidos</td></tr>
<tr><td>Dom</td><td>Descanso</td><td>Descanso</td></tr>
</tbody></table>
<p class="lp-p">Semana de ejemplo. Muestra el reparto de sesiones, no los entrenamientos exactos de la app.</p>"""),
        ("Qué nivel elegir", """<ul class="lp-list">
<li><b>Basic:</b> empiezas o vuelves tras un parón. Una hora, cuatro veces por semana.</li>
<li><b>Advanced:</b> entrenas con regularidad y quieres hacer los WODs en RX.</li>
<li><b>Competitor:</b> preparas una competición o vas a por puestos en el ranking. Seis días, unos 90 minutos.</li>
</ul>"""),
    ],
    picks=["cf-basic", "cf-advanced", "cf-competitor"],
    picks_h="Programas de CrossFit",
    faq=[
        ("¿Con qué frecuencia entrenar CrossFit?", "Para empezar, cuatro veces por semana alrededor de una hora. Los competidores entrenan cinco o seis días. Más no es mejor si no te recuperas."),
        ("¿Puedo hacer CrossFit en un gimnasio normal?", "En parte. Necesitas barra con discos, barra de dominadas e idealmente remo o bici. Si falta algo, los ejercicios se pueden sustituir."),
        ("¿Me ayuda el CrossFit en HYROX?", "En fuerza y trabajo con fatiga, sí. Pero HYROX pide mucha carrera y trabajo específico de estaciones. Para eso tenemos los programas de HYROX."),
    ],
    related=["xenom", "athx", "prehled"],
)

A["prehled"] = dict(
    draft=False, slug="/es/articulos/hyrox-athx-xenom-crossfit/", date="2026-12-09",
    title="¿HYROX, ATHX, XENOM o CrossFit? Qué formato es para ti | STR2G",
    desc="Comparativa de competiciones de fitness híbrido: HYROX, ATHX, XENOM y CrossFit. Formato, qué ponen a prueba, para quién son y cómo entrenar. De coaches que compiten.",
    eyebrow="Resumen", h1=("¿Qué competición?", "HYROX, ATHX, XENOM, CrossFit."),
    nav="Comparativa de competiciones",
    lead="Cada vez hay más competiciones de fitness y todas dicen ser la verdadera prueba de versatilidad. La verdad es que cada una prueba algo un poco distinto. Aquí tienes una comparativa sin marketing para que sepas hacia dónde tirar.",
    sections=[
        ("La comparativa en una tabla", """<table class="lp-table"><thead><tr><th></th><th>Qué pone a prueba</th><th>Formato</th><th>Para quién</th></tr></thead><tbody>
<tr><td><a href="HREF:programs"><b>HYROX</b></a></td><td>Carrera, fuerza-resistencia, trabajo con fatiga</td><td>8 × 1 km + 8 estaciones de un tirón</td><td>Para cualquiera que quiera un objetivo claro. El mejor comienzo.</td></tr>
<tr><td><a href="HREF:athx"><b>ATHX</b></a></td><td>Fuerza máxima, motor, MetCon</td><td>3 pruebas en un día</td><td>Para quien quiere unir fuerza y acondicionamiento</td></tr>
<tr><td><a href="HREF:xenom"><b>XENOM</b></a></td><td>Todo: halterofilia, gimnasia, motor</td><td>10 pruebas en 2 días</td><td>Para atletas completos y crossfiteros</td></tr>
<tr><td><a href="HREF:crossfit"><b>CrossFit</b></a></td><td>Forma física amplia, habilidades, fuerza</td><td>Competiciones con workouts variados</td><td>Para quien ama la variedad y las habilidades</td></tr>
</tbody></table>"""),
        ("Por dónde empezar", """<p class="lp-p">Si empiezas con las competiciones híbridas, ve a por <a href="HREF:programs">HYROX</a>. Las reglas son claras e iguales en todas partes, hay carreras por toda Europa y puedes prepararte en un gimnasio normal. Sobre todo te da una base: motor, fuerza para las estaciones y cabeza para el trabajo con fatiga. La necesitarás en cualquier otro formato.</p>
<p class="lp-p">Si tienes base de CrossFit y te gustan la barra y la gimnasia, échale un ojo a XENOM. Si tienes motor y quieres añadir fuerza pura, ATHX es el siguiente paso lógico.</p>"""),
        ("Lo que tienen en común", """<ul class="lp-list">
<li><b>La estructura gana al azar.</b> Cada una de estas competiciones necesita un plan, no solo sesiones duras.</li>
<li><b>Trabajo con fatiga.</b> En todas decide cómo mantienes técnica y ritmo cuando duele.</li>
<li><b>Cabeza.</b> Repartir esfuerzos, no entrar en pánico, seguir el plan.</li>
<li><b>Recuperación.</b> El rendimiento crece cuando el cuerpo puede asimilarlo. El sueño y la comida son parte del entrenamiento.</li>
</ul>"""),
        ("Nuestros programas", """<p class="lp-p">Para nosotros, HYROX va primero. Lo competimos nosotros mismos y la mayoría de nuestros atletas entrena para él. Además tenemos programas de 12 semanas para ATHX, XENOM y CrossFit, cada uno en tres niveles: Basic, Advanced y Competitor. Todo funciona en la app Strong Coach y se paga una sola vez en str2g.com.</p>"""),
    ],
    picks=["athx-basic", "xenom-basic", "cf-basic"],
    picks_h="Programas para empezar",
    faq=[
        ("¿Qué diferencia hay entre HYROX y XENOM?", "HYROX es una carrera de un tirón con carrera a pie y ocho estaciones, gana el mejor tiempo. XENOM tiene diez pruebas en dos días, incluidas halterofilia y gimnasia, y cada una se puntúa por separado."),
        ("¿Qué competición de fitness es mejor para un principiante?", "HYROX. Reglas claras, categorías para principiantes, muchas carreras en Europa y puedes entrenar para ella en un gimnasio normal."),
        ("¿Puedo competir en varios formatos?", "Sí, pero elige una competición principal por cada bloque de 8–12 semanas. Monta el entrenamiento en torno a ella y toma el resto como un extra."),
    ],
    related=["athx-vs-hyrox", "xenom-z-hyroxu", "crossfit"],
)
