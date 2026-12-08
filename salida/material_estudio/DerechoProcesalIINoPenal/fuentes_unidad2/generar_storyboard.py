# Genera las láminas HTML del storyboard jurídico comparativo (AA, Procesal II, unidad 2), versiones A y B.
# Uso: python -I generar_storyboard.py <carpeta>; luego bash capturar_storyboard.sh las pasa a PNG.
import os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
PIE = "Jhonny Mauricio Padilla Alvear · Derecho Procesal II (No Penal) · Unidad 2 · Aprendizaje autónomo · UNL, IV ciclo, paralelo D"
CAMPOS = [("act", "Actuación"), ("suj", "Sujeto"), ("fin", "Finalidad"), ("ter", "Término"), ("dec", "Decisión del juzgador"), ("norma", "Norma")]

# ------------------------------------------------------------------ escenas (COGEP, texto 2021)
ORD = [
    dict(t="Presentación de la demanda", ic="demanda",
         act="La parte actora presenta la demanda escrita con los requisitos del art. 142 y anuncia su prueba.",
         suj="Actor y su abogado.", fin="Iniciar el proceso y fijar la pretensión.",
         ter="Ninguno procesal; solo el plazo de prescripción de la acción.",
         dec="Todavía ninguna: la causa se sortea.", norma="COGEP, arts. 141 a 143 y 289."),
    dict(t="Calificación", ic="califica",
         act="El juzgador revisa los requisitos generales y especiales de la demanda.",
         suj="Juzgador.", fin="Admitir a trámite solo demandas completas.",
         ter="5 días; 5 más si manda completar.",
         dec="Califica y ordena citar, manda completar o archiva (auto apelable).", norma="COGEP, art. 146."),
    dict(t="Citación", ic="cita",
         act="Se hace conocer la demanda al demandado: en persona, por tres boletas o por la prensa.",
         suj="Citador y demandado.", fin="Garantizar el derecho a la defensa.",
         ter="Desde la última citación corre el término para contestar.",
         dec="Ordena la forma de citación.", norma="COGEP, arts. 53 a 56 y 291."),
    dict(t="Contestación y reconvención", ic="contesta",
         act="El demandado contesta, propone excepciones previas, anuncia prueba y puede reconvenir.",
         suj="Demandado; el actor, si es reconvenido.", fin="Fijar la defensa y, si cabe, una contrapretensión.",
         ter="30 días; 30 al actor para contestar la reconvención.",
         dec="Califica la contestación; el silencio vale como negativa de los hechos.", norma="COGEP, arts. 151 a 157 y 291."),
    dict(t="Convocatoria", ic="reloj",
         act="Vencidos los términos, se fija día y hora de la audiencia preliminar.",
         suj="Juzgador.", fin="Pasar a la fase oral del proceso.",
         ter="3 días para convocar; audiencia entre 10 y 20 días después.",
         dec="Convoca, haya o no contestación.", norma="COGEP, art. 292."),
    dict(t="Audiencia preliminar (1): saneamiento y conciliación", ic="audiencia",
         act="Se resuelven las excepciones previas, se sanea el proceso, se fija el objeto de la controversia y se intenta conciliar.",
         suj="Juzgador y partes, en persona o con procurador con cláusula especial.", fin="Depurar el proceso y buscar un acuerdo.",
         ter="En la misma audiencia.",
         dec="Acepta o rechaza excepciones, declara la validez, aprueba la conciliación o deriva a mediación.", norma="COGEP, arts. 293, 294.1-6 y 295."),
    dict(t="Audiencia preliminar (2): prueba", ic="prueba",
         act="Las partes anuncian toda su prueba y objetan la de la contraria.",
         suj="Partes y juzgador.", fin="Decidir qué se probará en el juicio.",
         ter="En la misma audiencia.",
         dec="Admite la prueba conducente, pertinente y útil; excluye la ilegal; puede ordenar prueba de oficio.", norma="COGEP, arts. 294.7 y 296."),
    dict(t="Audiencia de juicio", ic="juicio",
         act="Lectura del acta, alegatos iniciales, práctica de pruebas y alegatos finales con una réplica.",
         suj="Juzgador, partes, testigos y peritos.", fin="Probar los hechos y debatir el fondo.",
         ter="Máximo 30 días desde la audiencia preliminar.",
         dec="Pronuncia la sentencia de forma oral; puede suspender para formar su convicción.", norma="COGEP, arts. 93 y 297."),
    dict(t="Sentencia escrita y apelación", ic="sentencia",
         act="Se notifica la sentencia motivada; la parte vencida puede apelar.",
         suj="Juzgador y parte vencida.", fin="Motivar la decisión y permitir su revisión.",
         ter="Sentencia escrita: 10 días. Apelación: 10 días desde la notificación.",
         dec="Concede la apelación o, si no se apela, la sentencia se ejecutoría.", norma="COGEP, arts. 93, 95, 257 y 298."),
]

SUM = [
    dict(t="Presentación de la demanda", ic="demanda",
         act="Demanda con los requisitos del art. 142 en una materia de la lista del art. 332.",
         suj="Actor y su abogado.", fin="Iniciar un proceso breve.",
         ter="Ninguno procesal. Ojo: después no se podrá reformar.",
         dec="Todavía ninguna: la causa se sortea.", norma="COGEP, arts. 142, 332 y 333.1."),
    dict(t="Calificación e inscripción", ic="califica",
         act="El juzgador revisa los requisitos; si la causa versa sobre inmuebles o servidumbres, ordena inscribir la demanda.",
         suj="Juzgador y registrador de la propiedad.", fin="Admitir la demanda y proteger el resultado frente a terceros.",
         ter="5 días; la inscripción, antes de citar.",
         dec="Califica, manda completar o archiva.", norma="COGEP, art. 146."),
    dict(t="Citación", ic="cita",
         act="Se hace conocer la demanda al demandado.",
         suj="Citador y demandado.", fin="Garantizar el derecho a la defensa.",
         ter="Desde la última citación corre el término para contestar.",
         dec="Ordena la forma de citación.", norma="COGEP, arts. 53 a 56."),
    dict(t="Contestación", ic="contesta",
         act="El demandado contesta y anuncia prueba; solo puede reconvenir si la reconvención es conexa.",
         suj="Demandado.", fin="Fijar la defensa en poco tiempo.",
         ter="15 días (10 en niñez y adolescencia, y despido de embarazadas o dirigentes sindicales).",
         dec="Califica la contestación; rechaza la reconvención que no sea conexa.", norma="COGEP, art. 333.2 y 333.3."),
    dict(t="Convocatoria a audiencia única", ic="reloj",
         act="Se fija día y hora de la única audiencia del proceso.",
         suj="Juzgador.", fin="Concentrar todo el debate en un solo acto.",
         ter="La audiencia, en máximo 30 días desde la contestación.",
         dec="Convoca a la audiencia única.", norma="COGEP, art. 333.4."),
    dict(t="Audiencia única, primera fase", ic="audiencia",
         act="Saneamiento, fijación de los puntos en debate y conciliación.",
         suj="Juzgador y partes.", fin="Depurar el proceso y buscar un acuerdo.",
         ter="En la misma audiencia.",
         dec="Resuelve la validez del proceso, fija los puntos en debate y aprueba la conciliación si la hay.", norma="COGEP, art. 333.4."),
    dict(t="Audiencia única, segunda fase", ic="juicio",
         act="Debate probatorio, alegato inicial, práctica de pruebas y alegato final.",
         suj="Juzgador, partes, testigos y peritos.", fin="Probar los hechos y decidir en el mismo acto.",
         ter="A continuación de la primera fase.",
         dec="Admite o excluye prueba y pronuncia la sentencia de forma oral.", norma="COGEP, arts. 93 y 333.4."),
    dict(t="Sentencia escrita y apelación", ic="sentencia",
         act="Se notifica la sentencia motivada; las resoluciones son apelables.",
         suj="Juzgador y parte vencida.", fin="Motivar la decisión y permitir su revisión.",
         ter="Sentencia escrita: 10 días. Apelación: 10 días.",
         dec="Concede la apelación; en despojo, alimentos, tenencia, visitas y patria potestad, sin efecto suspensivo. En honorarios no hay apelación.", norma="COGEP, arts. 93, 257 y 333.6."),
]

# narración de cada escena según los casos del APE de cada versión
CASO_A = dict(
    ord="Caso: Rosa demanda al constructor Fausto la resolución del contrato de su casa.",
    sum="Caso: el procurador de Jorge pide una servidumbre de tránsito a los hermanos Ordóñez.",
    ord_n=["Rosa entrega la demanda en la ventanilla de la Unidad Judicial Civil de Loja.",
           "La jueza revisa la demanda y la califica.",
           "El citador busca a Fausto en su domicilio y le entrega la demanda.",
           "Fausto contesta: alega que Rosa cambió los planos.",
           "La jueza señala la audiencia preliminar.",
           "Fausto ofrece terminar la obra; Rosa no acepta.",
           "Se admite el informe pericial de la inspección preparatoria.",
           "El perito explica que la obra solo avanzó un 45 %.",
           "La sentencia declara resuelto el contrato; Fausto apela."],
    sum_n=["El abogado de Jorge presenta la demanda con el poder apostillado.",
           "La jueza la califica y manda inscribirla en el Registro de la Propiedad.",
           "Se cita a Marcia y a Víctor, los dos dueños del predio.",
           "Los hermanos contestan: proponen otra ruta para el paso.",
           "La jueza fija la audiencia única.",
           "Se discute la franja; no hay acuerdo sobre el precio.",
           "La inspección judicial y el avalúo confirman la ruta del lindero norte.",
           "Se constituye la servidumbre previo pago del terreno."],
)
CASO_B = dict(
    ord="Caso: Patricia reclama daños a los vecinos del departamento de arriba por las filtraciones.",
    sum="Caso: Manuel pide que se detenga el cerramiento que su vecino construye en su terreno.",
    ord_n=["El procurador de Patricia presenta la demanda.",
           "La jueza la califica.",
           "Se cita a Héctor y a Gloria, los dos copropietarios del 3B.",
           "Héctor y Gloria contestan que la tubería es un bien común del edificio.",
           "La jueza convoca a la audiencia preliminar.",
           "Se rechaza la falta de legitimación; no hay acuerdo.",
           "Se admiten la pericia y la inspección de los dos departamentos.",
           "El administrador declara sobre los tres avisos que nadie atendió.",
           "Se condena a pagar USD 7.450; los demandados apelan."],
    sum_n=["Manuel presenta la demanda de obra nueva.",
           "La jueza la califica y ordena inscribirla.",
           "Se cita a Darío en Vilcabamba.",
           "Darío contesta que el lindero real está más al norte.",
           "La audiencia única se fija dentro de 30 días.",
           "No hay acuerdo sobre el lindero.",
           "Testigos y topografía prueban la posesión de Manuel.",
           "Se prohíbe la obra y se ordena demoler lo construido."],
)

# ------------------------------------------------------------------ ilustraciones SVG
def persona(x, y, ropa="#3b6ea5", piel="#f1c9a5", esc=1.0, toga=False):
    s = esc
    cuerpo = f'<path d="M{x-16*s},{y+58*s} Q{x-16*s},{y+20*s} {x},{y+20*s} Q{x+16*s},{y+20*s} {x+16*s},{y+58*s} Z" fill="{"#222" if toga else ropa}"/>'
    return cuerpo + f'<circle cx="{x}" cy="{y+8*s}" r="{11*s}" fill="{piel}" stroke="#7a5a3a" stroke-width="1"/>'


def doc(x, y, w=26, h=34, c="#fff"):
    l = "".join(f'<line x1="{x+5}" y1="{y+8+i*6}" x2="{x+w-5}" y2="{y+8+i*6}" stroke="#999" stroke-width="1.5"/>' for i in range(4))
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" stroke="#555" stroke-width="1.5" rx="2"/>' + l


def mesa(x, y, w=90, c="#8b5e34"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="10" fill="{c}"/><rect x="{x+6}" y="{y+10}" width="6" height="22" fill="{c}"/><rect x="{x+w-12}" y="{y+10}" width="6" height="22" fill="{c}"/>'


def mazo(x, y):
    return f'<rect x="{x}" y="{y}" width="22" height="10" rx="3" fill="#6b3f1d" transform="rotate(-25 {x+11} {y+5})"/><rect x="{x+9}" y="{y+8}" width="4" height="20" fill="#6b3f1d" transform="rotate(-25 {x+11} {y+5})"/>'


def balanza(x, y, c="#b08a2e"):
    return (f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y+34}" stroke="{c}" stroke-width="3"/><line x1="{x-22}" y1="{y+6}" x2="{x+22}" y2="{y+6}" stroke="{c}" stroke-width="3"/>'
            f'<path d="M{x-30},{y+20} L{x-22},{y+6} L{x-14},{y+20} Z" fill="none" stroke="{c}" stroke-width="2"/><path d="M{x+14},{y+20} L{x+22},{y+6} L{x+30},{y+20} Z" fill="none" stroke="{c}" stroke-width="2"/>'
            f'<rect x="{x-12}" y="{y+34}" width="24" height="4" fill="{c}"/>')


def reloj(x, y, r=22):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#444" stroke-width="3"/><line x1="{x}" y1="{y}" x2="{x}" y2="{y-r+6}" stroke="#444" stroke-width="3"/><line x1="{x}" y1="{y}" x2="{x+r-9}" y2="{y+4}" stroke="#444" stroke-width="3"/>'


def globo(x, y, txt, w=70):
    return f'<rect x="{x}" y="{y}" width="{w}" height="22" rx="10" fill="#fff" stroke="#666"/><text x="{x+w/2}" y="{y+15}" font-size="11" text-anchor="middle" fill="#333">{txt}</text>'


def ilustracion(ic, acento):
    W, H = 260, 110
    if ic == "demanda":
        g = persona(70, 22, acento) + doc(92, 50) + '<rect x="150" y="30" width="90" height="70" fill="#eee" stroke="#888"/><text x="195" y="48" font-size="10" text-anchor="middle" fill="#555">VENTANILLA</text>' + persona(195, 52, "#777", esc=0.7)
    elif ic == "califica":
        g = persona(130, 18, toga=True) + mesa(85, 78) + doc(150, 44) + '<circle cx="190" cy="40" r="13" fill="none" stroke="#2e7d32" stroke-width="3"/><path d="M183,40 l5,6 l10,-12" stroke="#2e7d32" stroke-width="3" fill="none"/>' + balanza(50, 50)
    elif ic == "cita":
        g = '<rect x="150" y="20" width="80" height="80" fill="#e9dfcf" stroke="#8b6b45"/><path d="M145,22 L190,0 L235,22 Z" fill="#a0522d"/><rect x="180" y="62" width="20" height="38" fill="#6b4423"/>' + persona(90, 30, "#555") + doc(108, 58, 22, 28)
    elif ic == "contesta":
        g = persona(80, 22, "#8a5a00") + doc(100, 55) + globo(120, 10, "Me opongo", 76) + doc(190, 48, 26, 34, "#fdf2df")
    elif ic == "reloj":
        g = reloj(80, 55, 30) + '<rect x="140" y="25" width="90" height="70" fill="#fff" stroke="#555"/><rect x="140" y="25" width="90" height="16" fill="' + acento + '"/>' + "".join(f'<rect x="{148+(i%4)*20}" y="{48+(i//4)*14}" width="14" height="9" fill="{"#c0392b" if i==6 else "#ddd"}"/>' for i in range(12))
    elif ic == "audiencia":
        g = persona(130, 4, toga=True) + mesa(95, 60, 70, "#5d3a1a") + persona(45, 40, acento, esc=0.85) + persona(215, 40, "#8a5a00", esc=0.85) + globo(60, 8, "¿Acuerdo?", 62)
    elif ic == "prueba":
        g = persona(130, 4, toga=True) + mesa(95, 60, 70, "#5d3a1a") + doc(30, 50) + doc(62, 56) + '<path d="M200,60 l8,9 l14,-18" stroke="#2e7d32" stroke-width="4" fill="none"/><path d="M200,85 l18,18 M218,85 l-18,18" stroke="#c0392b" stroke-width="4"/>'
    elif ic == "juicio":
        g = persona(130, 4, toga=True) + mesa(95, 60, 70, "#5d3a1a") + mazo(170, 50) + persona(40, 40, acento, esc=0.85) + persona(225, 40, "#2e7d32", esc=0.85) + globo(190, 8, "Testigo", 60)
    else:  # sentencia
        g = doc(70, 25, 40, 56) + '<text x="90" y="20" font-size="11" text-anchor="middle" fill="#333">SENTENCIA</text>' + mazo(125, 50) + '<path d="M180,80 L210,40 L240,80" stroke="' + acento + '" stroke-width="5" fill="none"/><text x="210" y="100" font-size="10" text-anchor="middle" fill="#333">apelación</text>'
    return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">{g}</svg>'


BASE = """
* { box-sizing: border-box }
body { margin: 0; font-family: "Segoe UI", Arial, sans-serif; color: #1d1d1d; background: #fff }
.pg { width: 1600px; position: relative; padding: 22px 26px }
h1 { margin: 0; font-size: 28px }
.sub { font-size: 15px; color: #555; margin-top: 3px }
.pie { margin-top: 14px; font-size: 12px; color: #777 }
"""

# ------------------------------------------------------------------ A: viñetas de cómic
CSS_A = BASE + """
.fila { display: flex; gap: 12px; margin-top: 14px }
.v { flex: 1; border: 3px solid #222; border-radius: 6px; background: #fff; box-shadow: 4px 4px 0 #222; display: flex; flex-direction: column }
.cab { color: #fff; font-weight: 800; font-size: 16px; padding: 6px 10px; display: flex; gap: 8px; align-items: center }
.num { background: #fff; color: #222; border-radius: 50%; width: 26px; height: 26px; display: inline-flex; align-items: center; justify-content: center; font-size: 14px; flex: none }
.dib { height: 112px; display: flex; justify-content: center; border-bottom: 2px solid #222; background: #fafaf5 }
.nar { font-style: italic; font-size: 13.4px; background: #fff7c2; padding: 6px 9px; border-bottom: 2px solid #222; min-height: 46px }
.campos { padding: 6px 9px; font-size: 13.6px; line-height: 1.32 }
.campos div { margin-bottom: 4px }
.campos b { color: #333 }
.flecha { align-self: center; font-size: 30px; color: #555 }
"""


def vineta_A(i, e, narr, color):
    campos = "".join(f'<div><b>{lab}:</b> {e[k]}</div>' for k, lab in CAMPOS)
    return (f'<div class="v"><div class="cab" style="background:{color}"><span class="num">{i}</span>{e["t"]}</div>'
            f'<div class="dib">{ilustracion(e["ic"], color)}</div><div class="nar">{narr}</div><div class="campos">{campos}</div></div>')


def lamina_A(titulo, sub, escenas, narrs, color, desde, nombre):
    vs = "".join(vineta_A(desde + j, e, n, color) for j, (e, n) in enumerate(zip(escenas, narrs)))
    html = f'<html><head><meta charset="utf-8"><style>{CSS_A}</style></head><body><div class="pg"><h1 style="color:{color}">{titulo}</h1><div class="sub">{sub}</div><div class="fila">{vs}</div><div class="pie">{PIE}</div></div></body></html>'
    open(os.path.join(OUT, nombre), "w", encoding="utf-8").write(html)


CONCL_CSS = BASE + """
table { border-collapse: collapse; width: 100%; margin-top: 14px; font-size: 15px; line-height: 1.35 }
th { color: #fff; padding: 9px; font-size: 17px; text-align: left }
td { border: 1.5px solid #bbb; padding: 8px 10px; vertical-align: top }
td.k { font-weight: 700; background: #f3f3f3; width: 190px }
.idea { margin-top: 14px; border-radius: 10px; padding: 12px 16px; font-size: 16px; line-height: 1.4 }
"""

CONCL_FILAS = [
    ("Procedimiento", "Ordinario", "Ordinario", "Sumario"),
    ("Cuándo se realiza", "Entre 10 y 20 días después de la convocatoria, que se hace 3 días tras vencer el término de contestación (art. 292)", "Máximo 30 días después de terminada la preliminar (art. 297)", "Máximo 30 días después de la contestación (art. 333.4)"),
    ("Para qué sirve", "Preparar el juicio: excepciones previas, saneamiento, objeto de la controversia, conciliación y admisión de prueba (art. 294)", "Practicar la prueba admitida y escuchar los alegatos (art. 297)", "Hacer en un solo acto lo que el ordinario reparte en dos: fase 1 de saneamiento, puntos en debate y conciliación; fase 2 de prueba y alegatos (art. 333.4)"),
    ("Qué decide el juez", "Validez del proceso, excepciones, conciliación (sentencia si es total) y qué pruebas se admiten", "El fondo: sentencia oral al terminar (arts. 93 y 297.7)", "Todo lo anterior y, al final, la sentencia oral"),
    ("Comparecencia", "Personal, o por procurador con cláusula especial para transigir (art. 293)", "Las partes con sus defensores; testigos y peritos solo mientras declaran (art. 297.4)", "Igual que en las anteriores; la conciliación y la prueba ocurren el mismo día"),
]


def conclusion_html(estilo, titulo, idea, nombre, c1="#1f4e79", c2="#7a1f1f", c3="#2e7d32"):
    filas = ""
    for k, a, b, c in CONCL_FILAS:
        if k == "Procedimiento":
            continue
        filas += f'<tr><td class="k">{k}</td><td>{a}</td><td>{b}</td><td>{c}</td></tr>'
    cab = f'<tr><th style="background:#444"></th><th style="background:{c1}">Audiencia preliminar<br><small>ordinario</small></th><th style="background:{c2}">Audiencia de juicio<br><small>ordinario</small></th><th style="background:{c3}">Audiencia única<br><small>sumario</small></th></tr>'
    html = (f'<html><head><meta charset="utf-8"><style>{CONCL_CSS}{estilo}</style></head><body><div class="pg"><h1>{titulo}</h1>'
            f'<div class="sub">Conclusión comparativa: las tres audiencias</div><table>{cab}{filas}</table><div class="idea">{idea}</div><div class="pie">{PIE}</div></div></body></html>')
    open(os.path.join(OUT, nombre), "w", encoding="utf-8").write(html)


def version_A():
    c_o, c_s = "#1f4e79", "#2e7d32"
    lamina_A("Storyboard A · Procedimiento ordinario (1/2)", CASO_A["ord"] + " Escenas 1 a 5: de la demanda a la convocatoria.", ORD[:5], CASO_A["ord_n"][:5], c_o, 1, "sbA_1.html")
    lamina_A("Storyboard A · Procedimiento ordinario (2/2)", "Escenas 6 a 9: dos audiencias y la sentencia.", ORD[5:], CASO_A["ord_n"][5:], c_o, 6, "sbA_2.html")
    lamina_A("Storyboard A · Procedimiento sumario (1/2)", CASO_A["sum"] + " Escenas 1 a 4: de la demanda a la contestación.", SUM[:4], CASO_A["sum_n"][:4], c_s, 1, "sbA_3.html")
    lamina_A("Storyboard A · Procedimiento sumario (2/2)", "Escenas 5 a 8: una sola audiencia y la sentencia.", SUM[4:], CASO_A["sum_n"][4:], c_s, 5, "sbA_4.html")
    conclusion_html(".idea{background:#fff7c2;border:3px solid #222;box-shadow:4px 4px 0 #222}", "Storyboard A · Escena final",
                    "<b>En síntesis:</b> el ordinario separa la preparación (audiencia preliminar) de la prueba (audiencia de juicio), y por eso conviene a conflictos con mucha prueba técnica, como el contrato de obra de Rosa. El sumario junta todo en la audiencia única para resolver rápido asuntos que no pueden esperar, como el paso de Jorge a su terreno. A cambio, en el sumario no se puede reformar la demanda y solo cabe reconvención conexa (art. 333.1 y 333.2).",
                    "sbA_5.html")


# ------------------------------------------------------------------ B: cinta de película con carriles paralelos
CSS_B = BASE + """
body { background: #fff }
.carril { margin-top: 12px; background: #1b1b1b; border-radius: 8px; padding: 18px 12px; position: relative }
.carril:before, .carril:after { content: ""; position: absolute; left: 10px; right: 10px; height: 8px; background: repeating-linear-gradient(90deg, #fff 0 12px, transparent 12px 26px); opacity: .85 }
.carril:before { top: 5px } .carril:after { bottom: 5px }
.et { color: #fff; font-weight: 800; font-size: 15px; letter-spacing: 1px; margin: 0 4px 6px }
.cuadros { display: flex; gap: 10px }
.q { flex: 1; background: #fff; border-radius: 4px; display: flex; flex-direction: column; min-width: 0 }
.qt { font-weight: 800; font-size: 14.5px; padding: 5px 8px; border-bottom: 3px solid }
.qd { display: flex; justify-content: center; height: 110px; background: #f4f1ea }
.qn { font-size: 13px; font-style: italic; padding: 4px 8px; color: #333; background: #eef3f8; min-height: 40px }
.qc { font-size: 12.8px; line-height: 1.3; padding: 5px 8px }
.qc div { margin-bottom: 3px }
.vacio { flex: 1; border: 2px dashed #777; border-radius: 4px; color: #ccc; font-size: 14px; display: flex; align-items: center; justify-content: center; text-align: center; padding: 12px }
"""


def cuadro_B(n, e, narr, color):
    campos = "".join(f'<div><b>{lab}:</b> {e[k]}</div>' for k, lab in CAMPOS)
    return (f'<div class="q"><div class="qt" style="border-color:{color};color:{color}">{n}. {e["t"]}</div><div class="qd">{ilustracion(e["ic"], color)}</div>'
            f'<div class="qn">{narr}</div><div class="qc">{campos}</div></div>')


def lamina_B(titulo, sub, o_idx, s_idx, vacio_txt, nombre):
    co, cs = "#b5651d", "#5b2c83"
    o = "".join(cuadro_B(i + 1, ORD[i], CASO_B["ord_n"][i], co) for i in o_idx)
    cs_ = [cuadro_B(i + 1, SUM[i], CASO_B["sum_n"][i], cs) for i in s_idx]
    if len(s_idx) < len(o_idx):
        cs_.insert(2, f'<div class="vacio">{vacio_txt}</div>')
    s = "".join(cs_)
    html = (f'<html><head><meta charset="utf-8"><style>{CSS_B}</style></head><body><div class="pg"><h1>{titulo}</h1><div class="sub">{sub}</div>'
            f'<div class="carril"><div class="et" style="color:#f0b27a">PROCEDIMIENTO ORDINARIO · {CASO_B["ord"]}</div><div class="cuadros">{o}</div></div>'
            f'<div class="carril"><div class="et" style="color:#c9a6e8">PROCEDIMIENTO SUMARIO · {CASO_B["sum"]}</div><div class="cuadros">{s}</div></div>'
            f'<div class="pie">{PIE}</div></div></body></html>')
    open(os.path.join(OUT, nombre), "w", encoding="utf-8").write(html)


def version_B():
    lamina_B("Storyboard B · Primera toma: la demanda llega al juzgado", "Los dos procedimientos comienzan igual; la diferencia aparece al contestar.", [0, 1, 2], [0, 1, 2], "", "sbB_1.html")
    lamina_B("Storyboard B · Segunda toma: contestación y convocatoria", "El ordinario da el doble de tiempo para contestar y admite cualquier reconvención.", [3, 4], [3, 4], "", "sbB_2.html")
    lamina_B("Storyboard B · Tercera toma: audiencias y sentencia", "El ordinario necesita tres cuadros de audiencia donde el sumario usa dos; ambos terminan con sentencia escrita y apelación.", [5, 6, 7, 8], [5, 6, 7], "En el sumario la prueba no espera a otra audiencia: se practica en la segunda fase del mismo acto.", "sbB_3.html")
    conclusion_html(".idea{background:#1b1b1b;color:#fff} h1{color:#1b1b1b}", "Storyboard B · Cuarta toma: conclusión",
                    "<b>Lo que muestran las dos cintas:</b> el número de audiencias responde a la complejidad que la ley presume. La indemnización de Patricia exige pericias y testigos, y el ordinario le da una audiencia para ordenar esa prueba y otra para practicarla. La obra de Darío avanza cada semana; el sumario lo resuelve en una sola audiencia dentro de los 30 días siguientes a la contestación, con menos margen para reformar o reconvenir.",
                    "sbB_4.html", c1="#b5651d", c2="#8e3b0b", c3="#5b2c83")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    version_A(); version_B()
    print("ok")
