# APE Derecho Penal, unidad 2: informe jurídico + matriz de imputación ("El robo en el local comercial").
# Versiones A y B. Uso: python -I generar_ape.py <carpeta_salida>
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docx_util import *

OUT = sys.argv[1]
CUENTA = {"n": 0, "on": False}


def contar(txt):
    if CUENTA["on"]:
        limpio = txt.replace("**", "").replace("*", "")
        CUENTA["n"] += len(limpio.split())


def P(d, t, **kw):
    contar(t)
    return par(d, t, **kw)


def H(d, t, n=1):
    contar(t)
    return titulo(d, t, n)


def L(d, items, numerada=False):
    for it in items:
        contar(it)
    viñetas(d, items, numerada)


def T(d, filas, anchos, **kw):
    for f in filas:
        for c in f:
            contar(c)
    return tabla(d, filas, anchos, **kw)


TITULO = "Informe jurídico: determinación de la responsabilidad penal y grados de participación en el caso «El robo en el local comercial»"
ACT = "Aprendizaje práctico experimental (APE 1): estudio de caso"

REFS = [
    "Albán Gómez, E. (2011). *Manual de derecho penal ecuatoriano: Tomo 1. Parte general*. Ediciones Legales.",
    "Asamblea Constituyente. (2008). *Constitución de la República del Ecuador*. Registro Oficial 449.",
    "Asamblea Nacional. (2014). *Código Orgánico Integral Penal*. Registro Oficial Suplemento 180 (texto consultado con reformas a febrero de 2021, Lexis Finder).",
    "Rodas Mogrovejo, W. R. (2026, 25 de noviembre). *Anuncio académico: Aprendizaje práctico experimental (APE). Caso práctico «El robo en el local comercial»* [Anuncio]. Entorno Virtual de Aprendizaje, Universidad Nacional de Loja.",
    "Roxin, C. (1997). *Derecho penal: Parte general. Tomo I: Fundamentos. La estructura de la teoría del delito* (D.-M. Luzón Peña, M. Díaz y García Conlledo y J. de Vicente Remesal, Trads.). Civitas.",
    "Zaffaroni, E. R., Alagia, A., y Slokar, A. (2002). *Derecho penal: Parte general* (2.ª ed.). Ediar.",
]

CAB = ["Interviniente", "Aporte", "Fase", "Dominio del hecho", "Calificación jurídica", "Norma aplicable"]
ANCHOS_M = [2.3, 5.6, 2.6, 4.2, 5.4, 6.6]

MATRIZ_A = [
    CAB,
    ["**Daniel**", "Acuerda el robo con Sebastián, entra al local y amenaza a Roberto mientras su compañero toma el dinero.", "Preparación (acuerdo) y ejecución", "Dominio funcional: su amenaza es la parte del plan que hace posible el apoderamiento",
     "Coautor del delito de robo consumado", "Arts. 42, num. 3, y 189, inc. 1, del COIP"],
    ["**Sebastián**", "Acuerda el robo con Daniel y sustrae 800 dólares de la caja registradora.", "Preparación (acuerdo) y ejecución", "Dominio funcional: realiza el apoderamiento que el plan le asignó",
     "Coautor del delito de robo consumado", "Arts. 42, num. 3, y 189, inc. 1, del COIP"],
    ["**Andrés**", "Días antes convence a Daniel y Sebastián, que no estaban decididos, de cometer el robo. No interviene en la ejecución.", "Preparación (antes del acuerdo)", "No domina la ejecución; determina la voluntad de los ejecutores, que deciden y actúan libremente",
     "Autor mediato por instigación del delito de robo (en doctrina, instigador)", "Arts. 42, num. 2, lit. a), y 189, inc. 1, del COIP"],
    ["**Carlos**", "Conociendo el plan, entrega voluntariamente una mochila, que se usa para guardar el dinero. No era indispensable.", "Preparación (entrega) con uso en la ejecución", "Ausencia de dominio del hecho: aporte secundario y reemplazable",
     "Cómplice del delito de robo", "Arts. 43 y 189, inc. 1, del COIP"],
    ["**Miguel**", "Conoce el plan y decide no participar. No hace ningún aporte.", "No interviene en ninguna fase", "No aplica",
     "Ausencia de responsabilidad penal: no hay conducta penalmente relevante ni deber jurídico de impedir", "Arts. 22, 23, inc. 2, 28 y 42, num. 1, lit. b), contrario sensu, del COIP"],
    ["**Roberto**", "Empuja a Daniel para repeler la amenaza; Daniel sufre cinco días de incapacidad.", "Durante la ejecución del robo (como víctima)", "Dominio de la acción sobre el empujón; criterio no aplicable al robo, del que es víctima",
     "Lesiones típicas, pero justificadas por legítima defensa: no hay infracción penal", "Arts. 152, num. 1, 29, 30 y 33 del COIP"],
]

MATRIZ_B = [
    CAB,
    ["**Daniel**", "Amenaza al propietario dentro del local, según el reparto de tareas acordado.", "Ejecución (con acuerdo previo)", "Dominio funcional del hecho, compartido con Sebastián",
     "Coautor de robo consumado; responde también por el apoderamiento que hizo su compañero", "COIP, arts. 42 num. 3 y 189 inc. 1"],
    ["**Sebastián**", "Toma los 800 dólares de la caja registradora mientras Daniel amenaza.", "Ejecución (con acuerdo previo)", "Dominio funcional del hecho, compartido con Daniel",
     "Coautor de robo consumado; responde también por la amenaza que hizo su compañero", "COIP, arts. 42 num. 3 y 189 inc. 1"],
    ["**Andrés**", "Hace surgir en ambos la decisión de robar («dinero fácil»); no actúa materialmente.", "Preparación, días antes del hecho", "Sin dominio de la ejecución; ejerce influencia sobre la decisión de los ejecutores",
     "Autor mediato por instigación (art. 42.2.a); misma pena que los coautores", "COIP, arts. 42 num. 2 lit. a) y 189 inc. 1"],
    ["**Carlos**", "Facilita una mochila para guardar el dinero, sabiendo para qué se usaría.", "Acto anterior a la ejecución", "Ausencia de dominio del hecho",
     "Cómplice de robo: acto secundario y doloso sin el cual el robo igual se habría cometido", "COIP, arts. 43 y 189 inc. 1"],
    ["**Miguel**", "Ninguno. Solo conocía la intención de los demás.", "Sin intervención", "No aplica",
     "Sin responsabilidad penal: el conocimiento no es aporte y no tenía posición de garante", "COIP, arts. 22, 23 inc. 2 y 28"],
    ["**Roberto**", "Empuja a Daniel para defenderse; le causa cinco días de incapacidad.", "Simultánea a la ejecución del robo", "No aplica al robo; sobre su propio acto, dominio de la acción",
     "Causa de justificación: legítima defensa; conducta típica de lesiones pero no antijurídica", "COIP, arts. 30, 33 y 152 num. 1"],
]


def cierre(d):
    seccion(d, False)
    referencias(d, REFS)
    titulo(d, "Notas sobre las fuentes", 2)
    par(d, "Los artículos del COIP se leyeron en el texto de Lexis Finder con reformas a febrero de 2021, que es el que está disponible; conviene confirmar en JURLEX (Biblioteca Virtual UNL) que los arts. 29 a 43, 152 y 189 no tienen reformas posteriores antes de entregar. Las páginas de Roxin y de Zaffaroni, Alagia y Slokar son las impresas en cada libro.", size=9.5)
    par(d, "Uso de herramientas digitales: para ordenar el informe y redactar el borrador usé un asistente de inteligencia artificial (Claude, de Anthropic). Comprobé las normas y las páginas citadas contra los textos originales y revisé el contenido antes de entregarlo.", size=9.5)


def matriz(d, filas, titulo_txt):
    CUENTA["on"] = False
    seccion(d, True)
    titulo(d, titulo_txt, 1)
    tabla(d, filas, ANCHOS_M, size=9)


# =========================================================================================== A
def ape_A():
    d = nuevo_doc()
    numeracion_paginas(d)
    portada(d, ACT, TITULO)
    CUENTA["on"] = True; CUENTA["n"] = 0

    H(d, "1. Introducción")
    P(d, "El caso narra un robo cometido el 14 de noviembre de 2026 en un local comercial de Loja, con seis personas de papeles distintos: dos ejecutan el robo, una los convence, otra les presta una mochila, otra lo sabe y no hace nada, y el dueño lesiona a un asaltante al defenderse.")
    P(d, "El problema jurídico es determinar, respecto de cada una de esas personas, si existe un injusto penal (conducta típica y antijurídica), si es culpable y en qué calidad responde: autora, cómplice o sin responsabilidad. La finalidad es individualizar esa responsabilidad conforme a los arts. 18 y 41 a 43 del Código Orgánico Integral Penal (COIP) y fijar la pena. Sigo el análisis escalonado: si una categoría se excluye, no paso a la siguiente.")

    H(d, "2. Reconstrucción de los hechos")
    L(d, [
        "**Días antes del 14 de noviembre.** Andrés convence a Daniel y a Sebastián de robar el local de Roberto («dinero fácil»). Antes ninguno lo había decidido.",
        "**Antes de la ejecución.** Daniel y Sebastián acuerdan el plan. Carlos, que lo conoce, les entrega una mochila. Miguel también lo conoce, pero decide no participar.",
        "**14 de noviembre, hacia las 19h00.** Daniel amenaza a Roberto mientras Sebastián saca 800 dólares de la caja. El dinero va a la mochila, aunque podían llevarlo sin ella.",
        "**Durante la amenaza.** Roberto empuja a Daniel para repeler la agresión; Daniel cae y queda con cinco días de incapacidad. La reacción fue racionalmente necesaria y sin provocación.",
        "**Después.** La Policía Nacional detiene a Daniel y a Sebastián.",
    ], numerada=True)
    P(d, "El caso fija que todos son adultos imputables.")

    H(d, "3. Conducta y tipicidad")
    P(d, "**Conducta.** El art. 22 del COIP considera penalmente relevantes las acciones u omisiones que ponen en peligro o producen resultados lesivos, descriptibles y demostrables. Todos actúan salvo Miguel, cuya inacción solo importaría si tuviera la obligación jurídica de impedir el resultado (art. 23, inc. 2) o estuviera en posición de garante (art. 28). El caso descarta ambas cosas, así que respecto de Miguel el análisis termina aquí.")
    P(d, "**Robo (art. 189, inc. 1).** El tipo objetivo exige sustraer o apoderarse de una cosa mueble ajena mediante amenazas o violencias. Los 800 dólares son muebles y ajenos (pertenecen a Roberto); Daniel aporta la amenaza y Sebastián la sustracción. La suma de ambos actos completa el tipo. El robo está consumado: el dinero salió de la caja y quedó en poder de los autores, que fueron detenidos después, de modo que no se aplica la tentativa del art. 39. En el tipo subjetivo hay dolo (art. 26): conocían que el dinero era ajeno y que usaban amenazas, y actuaron de forma consciente y voluntaria, según el plan.")
    P(d, "**Lesiones (art. 152, num. 1).** Roberto empujó a Daniel y le causó cinco días de incapacidad, lo que encaja en el numeral 1 (daño o incapacidad de cuatro a ocho días). La conducta es típica; su suerte se decide en la antijuridicidad.")

    H(d, "4. Antijuridicidad")
    P(d, "Según el art. 29 del COIP, la conducta es antijurídica cuando amenaza o lesiona, sin justa causa, un bien jurídico protegido. Zaffaroni, Alagia y Slokar (2002) explican que la tipicidad solo indica la antijuridicidad y que la prohibición se confirma cuando no hay un precepto permisivo que ampare la conducta (p. 591).")
    P(d, "El robo lesiona la propiedad de Roberto y su libertad, porque fue amenazado. No hay estado de necesidad (art. 32), porque no había un derecho en peligro sino el deseo de «dinero fácil», ni legítima defensa ni cumplimiento de un deber (art. 30). El hecho principal es antijurídico, y esa antijuridicidad alcanza a quienes participan en él.")
    P(d, "La conducta de Roberto, en cambio, está justificada por legítima defensa (art. 33). Concurren los tres requisitos: (1) agresión actual e ilegítima, porque Daniel lo seguía amenazando en ese momento para robarle; (2) necesidad racional de la defensa, que el caso da por establecida y que se confirma con el medio usado, un empujón; y (3) falta de provocación suficiente. Albán Gómez (2011) señala que en estos casos el acto, aunque típico, se realiza conforme al orden jurídico (p. 109). Por el art. 30, no existe infracción penal, y no hace falta analizar la culpabilidad de Roberto. Tampoco hay exceso (art. 31).")

    H(d, "5. Culpabilidad")
    P(d, "El art. 34 exige que la persona sea imputable y actúe con conocimiento de la antijuridicidad de su conducta. Roxin (1997) explica que actúa culpablemente quien realiza un injusto pese a que le podía alcanzar la llamada de la norma y tenía capacidad suficiente de autocontrol (p. 792), y recuerda que la doctrina agrupa en la culpabilidad la imputabilidad, el conocimiento posible de la antijuridicidad y la exigibilidad de otra conducta (p. 796).")
    P(d, "Solo Daniel, Sebastián, Andrés y Carlos llegan a esta categoría. Son mayores de edad (no rige el art. 38), no presentan trastorno mental (art. 36) y el caso no menciona embriaguez ni intoxicación (art. 37): son imputables. Conocían la ilicitud del robo así que no hay error de prohibición (art. 35.1). Y les era exigible otra conducta: nadie los amenazó ni los presionó; actuaron por un provecho económico. Los cuatro son culpables.")

    H(d, "6. Grados de participación")
    P(d, "El art. 41 distingue autores y cómplices. Uso el dominio del hecho como fundamento doctrinario y encuadro cada conducta en los arts. 42 y 43.")
    P(d, "**Daniel y Sebastián: coautores.** Hay decisión común (acordaron el robo) y división del trabajo en la ejecución (uno amenaza y el otro sustrae). Zaffaroni, Alagia y Slokar (2002) llaman a esto coautoría con dominio funcional del hecho y señalan que es coautor quien hace un aporte necesario en la etapa ejecutiva según el plan concreto, de modo que todos los aportes se imputan de forma mutua (pp. 785-786). Sin la amenaza no habría robo, y sin la sustracción no habría apoderamiento: cada aporte es un acto sin el cual la infracción no habría podido perpetrarse, como exige el art. 42, num. 3. Cada uno responde por el robo completo. Podría sostenerse también la autoría directa del art. 42, num. 1, lit. a), porque cada uno ejecuta un elemento del tipo; la pena es la misma.")
    P(d, "**Andrés: autor mediato por instigación.** El caso dice que ninguno de los dos había decidido cometer el delito antes de hablar con él. Eso es instigar: hacer surgir en el autor la decisión al hecho (Zaffaroni et al., 2002, p. 802). En doctrina el instigador no tiene dominio del hecho, porque quienes ejecutan deciden y actúan libremente; pero el COIP lo trata como autor mediato cuando «se demuestre que tal acción ha determinado su comisión» (art. 42, num. 2, lit. a). En juicio, la fiscalía tendría que probar precisamente eso: que sin la persuasión de Andrés no habría existido la decisión.")
    P(d, "**Carlos: cómplice.** Entregó la mochila sabiendo para qué era, y se usó, pero no era necesaria: podían llevar el dinero sin ella. El art. 43 define al cómplice como quien coopera dolosamente con actos secundarios, anteriores o simultáneos, de tal forma que aun sin esos actos la infracción se habría cometido. Zaffaroni et al. (2002) añaden que la necesidad del aporte se juzga ex ante y según el plan concreto (p. 804). Carlos no tuvo dominio del hecho.")
    P(d, "**Miguel: sin responsabilidad.** Saber que otros van a delinquir no es participar: no aportó nada ni reforzó la decisión de nadie, y no tenía un deber jurídico de impedir el delito (art. 42, num. 1, lit. b). Como no es servidor público, tampoco le alcanza la omisión de denuncia del art. 277.")

    H(d, "7. Consecuencias jurídicas")
    P(d, "**Daniel, Sebastián y Andrés** responden como autores, con la pena del art. 189, inc. 1: privación de libertad de cinco a siete años, más multa de doce a veinte salarios básicos unificados (art. 70, num. 8). Si la fiscalía alega y prueba la agravante de cometer la infracción con participación de dos o más personas (art. 47, num. 5), y no hay atenuantes, el art. 44 obliga a imponer el máximo aumentado en un tercio: nueve años y cuatro meses.")
    P(d, "**Carlos** responde como cómplice, con una pena de un tercio a la mitad de la del autor (art. 43, inc. 4). Sobre la escala de cinco a siete años, eso da entre un año y ocho meses (un tercio del mínimo) y tres años y seis meses (la mitad del máximo).")
    P(d, "**Miguel y Roberto** no reciben pena: el primero porque no hay conducta penalmente relevante y el segundo porque actuó justificado. La lesión de Daniel no agrava el robo, porque el art. 189, inc. 4, solo se refiere a las lesiones del art. 152, num. 5.")

    H(d, "8. Conclusiones")
    L(d, [
        "Daniel y Sebastián: coautores de robo consumado (arts. 42.3 y 189); cinco a siete años.",
        "Andrés: autor mediato por instigación (art. 42.2.a); la misma pena.",
        "Carlos: cómplice (art. 43), aporte doloso pero prescindible; un tercio a la mitad de esa pena.",
        "Miguel: sin responsabilidad; conocer el plan no es participar.",
        "Roberto: lesiones en legítima defensa (art. 33); no hay infracción (art. 30). Es la víctima del robo.",
    ])
    n = CUENTA["n"]
    matriz(d, MATRIZ_A, "Anexo. Matriz de imputación individualizada")
    par(d, "Las calificaciones de la matriz se fundamentan en los apartados 3 a 7 del informe.", size=9.5)
    cierre(d)
    return d, n


# =========================================================================================== B
def ape_B():
    d = nuevo_doc()
    numeracion_paginas(d)
    portada(d, ACT, TITULO)
    CUENTA["on"] = True; CUENTA["n"] = 0

    H(d, "1. Introducción")
    P(d, "El caso «El robo en el local comercial» tiene seis personas: Daniel y Sebastián, que roban 800 dólares a Roberto; Andrés, que los convenció; Carlos, que les dio una mochila; Miguel, que lo sabía todo y no hizo nada; y Roberto, que lesionó a Daniel al defenderse.")
    P(d, "El informe responde tres preguntas: qué infracciones se cometieron, quiénes son culpables de ellas y en qué grado participa cada persona. Para hacerlo aplico la definición de infracción penal del art. 18 del COIP (conducta típica, antijurídica y culpable) en orden, y me detengo cuando una categoría falta. Luego califico la participación con los arts. 41 a 43 y fijo la pena que corresponde.")

    H(d, "2. Reconstrucción de los hechos")
    T(d, [
        ["Momento", "Hecho", "Persona"],
        ["Días antes", "Convence a Daniel y Sebastián de robar el local; ninguno lo había decidido antes", "Andrés"],
        ["Antes del robo", "Acuerdan el plan y se dividen las tareas", "Daniel y Sebastián"],
        ["Antes del robo", "Entrega una mochila, conociendo el plan; no era indispensable", "Carlos"],
        ["Antes del robo", "Conoce el plan, decide no participar y no aporta nada", "Miguel"],
        ["14-nov, 19h00", "Entra al local y amenaza al propietario", "Daniel"],
        ["14-nov, 19h00", "Sustrae 800 dólares de la caja; el dinero va a la mochila", "Sebastián"],
        ["Durante la amenaza", "Empuja a Daniel para repeler la agresión; Daniel queda con cinco días de incapacidad", "Roberto"],
        ["Después", "La policía detiene a los dos ejecutores", "Daniel y Sebastián"],
    ], [3.0, 9.5, 3.5])
    P(d, "El caso fija que la reacción de Roberto fue necesaria y sin provocación, y que todos son adultos imputables.")

    H(d, "3. Conducta y tipicidad")
    P(d, "Antes del tipo hay que verificar la conducta. El art. 22 solo toma en cuenta acciones u omisiones que ponen en peligro o lesionan bienes jurídicos. Miguel no actuó, y su omisión no equivale a causar el resultado porque no tenía la obligación jurídica de impedirlo (art. 23, inc. 2) ni posición de garante (art. 28). Para él no hay conducta penalmente relevante y el análisis se cierra.")
    P(d, "Para los demás se presentan dos tipos penales:")
    T(d, [
        ["Elemento", "Robo (art. 189, inc. 1)", "Lesiones (art. 152, num. 1)"],
        ["Sujeto activo", "Daniel y Sebastián (no calificado)", "Roberto (no calificado)"],
        ["Sujeto pasivo", "Roberto, propietario", "Daniel"],
        ["Conducta", "Apoderamiento de cosa mueble ajena mediante amenazas", "Lesionar a otro"],
        ["Objeto y resultado", "800 dólares de la caja; robo consumado", "Cinco días de incapacidad (rango de 4 a 8 días)"],
        ["Tipo subjetivo", "Dolo (art. 26): actuaron consciente y voluntariamente según el plan", "Empujón voluntario dirigido a repeler la agresión"],
    ], [3.2, 6.6, 6.2])
    P(d, "El robo está consumado porque el dinero salió de la caja y quedó en manos de los autores antes de su detención; no hay tentativa (art. 39). Que la amenaza la haga uno y la sustracción el otro no impide la tipicidad: el tipo se completa con la suma de ambos aportes. Andrés y Carlos no realizan el tipo, pero su conducta es dolosa respecto del robo ajeno: Andrés quiso que lo cometieran y Carlos sabía para qué entregaba la mochila. Por eso se analizan como posibles partícipes.")

    H(d, "4. Antijuridicidad")
    P(d, "El art. 29 del COIP define la antijuridicidad como amenazar o lesionar, sin justa causa, un bien jurídico protegido. Albán Gómez (2011) recuerda que la tipicidad es un indicio de antijuridicidad, pero que puede haber una conducta típica que no sea antijurídica cuando aparece una causa de justificación (p. 109).")
    P(d, "**El robo es antijurídico.** Afectó la propiedad y la libertad de Roberto y ninguna causa del art. 30 lo cubre. Querer «dinero fácil» no es un estado de necesidad: el art. 32 exige un derecho en peligro real y actual, y aquí no lo hay.")
    P(d, "**La lesión de Roberto no lo es.** Los tres requisitos del art. 33 se cumplen:")
    T(d, [
        ["Requisito (art. 33)", "En el caso"],
        ["1. Agresión actual e ilegítima", "Daniel seguía amenazándolo para robarle cuando lo empujó"],
        ["2. Necesidad racional de la defensa", "Establecida por el caso; el medio, un empujón, fue el menos lesivo a su alcance"],
        ["3. Falta de provocación suficiente", "Establecida por el caso"],
    ], [6.0, 10.0])
    P(d, "Zaffaroni, Alagia y Slokar (2002) distinguen la licitud por atipicidad de la licitud por justificación: en la segunda, la conducta es antinormativa, pero un precepto permisivo la reconoce como ejercicio de un derecho (p. 591). Eso es lo que ocurre con Roberto. El art. 30 dice que en ese caso no existe infracción penal, por lo que no se analiza su culpabilidad.")

    H(d, "5. Culpabilidad")
    P(d, "Roxin (1997) concibe la responsabilidad como una valoración que se agrega al injusto y que depende de la culpabilidad del sujeto (p. 791): es culpable quien comete el injusto cuando la norma todavía podía motivarlo y tenía capacidad de autocontrol (p. 792). El art. 34 del COIP pide imputabilidad y conocimiento de la antijuridicidad; la doctrina agrega la exigibilidad de otra conducta (Roxin, 1997, p. 796).")
    T(d, [
        ["Persona", "Imputabilidad (arts. 36 a 38)", "Conocimiento de la antijuridicidad (art. 35.1)", "Exigibilidad"],
        ["Daniel y Sebastián", "Adultos, sin trastorno ni intoxicación", "Sí: el robo es ilícito para cualquiera", "Sí: no hubo coacción ni amenaza"],
        ["Andrés", "Adulto, sin trastorno", "Sí", "Sí: buscaba un provecho económico"],
        ["Carlos", "Adulto, sin trastorno", "Sí: sabía para qué era la mochila", "Sí: nada lo obligaba a entregarla"],
    ], [3.2, 4.4, 4.6, 3.8])
    P(d, "Los cuatro son culpables. Miguel y Roberto no llegan a esta categoría.")

    H(d, "6. Grados de participación")
    P(d, "La pregunta que separa al autor del cómplice es si la persona domina el hecho. En la tutoría del 25 de noviembre el docente lo resumió así: el cómplice esté o no esté, igual se comete el delito; el coautor necesitaba estar. Ese criterio coincide con la letra de los arts. 42, num. 3, y 43 del COIP.")
    P(d, "**Daniel y Sebastián.** Se repartieron la ejecución: uno amenaza, otro toma el dinero. Según Zaffaroni et al. (2002), la coautoría funcional supone una decisión común y su ejecución con división del trabajo (p. 785), y es coautor quien hace un aporte sin el cual el plan concreto habría fracasado (p. 786). Sin la amenaza, Sebastián no podía vaciar la caja; sin la sustracción, la amenaza no conseguía nada. Ambos son coautores (art. 42, num. 3) y a cada uno se le imputa el aporte del otro.")
    P(d, "**Andrés.** No tocó el dinero ni estuvo en el local, pero fue quien hizo nacer la decisión de robar. Para Zaffaroni et al. (2002) eso es instigación, una forma de determinación sin dominio del hecho, que no cabe frente a quien ya estaba decidido (p. 802). Aquí nadie lo estaba. El COIP le da a esta conducta el trato de autoría mediata (art. 42, num. 2, lit. a) y, por tanto, la pena de autor.")
    P(d, "**Carlos.** La mochila facilitó el transporte del dinero, pero el robo se habría cometido igual sin ella. Es un acto secundario y anterior a la ejecución, prestado con dolo: complicidad (art. 43). Su aporte fue aceptado y usado por los autores, que es lo que exige la doctrina para que haya cooperación (Zaffaroni et al., 2002, p. 804).")
    P(d, "**Miguel.** Conocer el plan no es contribuir. No dio ayuda material ni psíquica, y no era policía ni tenía otro deber de impedir el delito (art. 42, num. 1, lit. b). No responde.")
    P(d, "**Roberto.** Es la víctima del robo y actuó amparado por una causa de justificación.")

    H(d, "7. Consecuencias jurídicas")
    T(d, [
        ["Persona", "Pena aplicable", "Fundamento"],
        ["Daniel y Sebastián", "5 a 7 años de privación de libertad y multa de 12 a 20 SBU", "Arts. 189 inc. 1 y 70 num. 8"],
        ["Andrés", "La misma que los coautores", "Art. 42: responde como autor"],
        ["Carlos", "De un tercio a la mitad de la pena del autor: entre 1 año 8 meses y 3 años 6 meses", "Art. 43, inc. 4"],
        ["Miguel", "Ninguna", "Arts. 22 y 28"],
        ["Roberto", "Ninguna", "Arts. 30 y 33"],
    ], [3.2, 7.6, 5.2])
    P(d, "Dos precisiones. Primero, si la fiscalía prueba que la infracción se cometió con participación de dos o más personas (art. 47, num. 5) y no hay atenuantes, la pena de los autores sería el máximo aumentado en un tercio, es decir, nueve años y cuatro meses (art. 44). Segundo, la lesión de Daniel no agrava el robo: el art. 189, inc. 4, solo prevé un aumento cuando se causan las lesiones graves del art. 152, num. 5. Los responsables deben, además, la reparación integral a Roberto.")

    H(d, "8. Conclusiones")
    P(d, "Daniel y Sebastián, coautores con dominio funcional, y Andrés, autor mediato por instigación, responden con la pena del robo, de cinco a siete años. Carlos es cómplice y su pena se reduce a una fracción de esa escala, porque su aporte no era necesario. Miguel no comete delito, porque conocer un plan ajeno sin aportar ni tener deber de impedirlo no es punible. Roberto lesionó a Daniel, pero en legítima defensa, por lo que no existe infracción penal.")
    n = CUENTA["n"]
    matriz(d, MATRIZ_B, "Matriz de imputación individualizada")
    cierre(d)
    return d, n


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    base = "APE - Informe juridico y matriz de imputacion - Robo en el local comercial - Unidad2 - "
    for v, fn in (("A", ape_A), ("B", ape_B)):
        d, n = fn()
        p = os.path.join(OUT, base + v + ".docx")
        d.save(p)
        print(v, "palabras del informe:", n, "->", p)
