# APE Derecho Procesal II, unidad 2: portafolio jurídico (dos casos, dos demandas, matriz comparativa, argumentación).
# Versiones A y B con casos distintos. Uso: python -I generar_ape.py <carpeta_salida>
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docx_util import *

OUT = sys.argv[1]
ACT = "Aprendizaje práctico experimental (APE 2): estudio de caso"
TIT = "Portafolio jurídico: aplicación del procedimiento ordinario y del procedimiento sumario"

REFS = [
    "Asamblea Nacional. (2015). *Código Orgánico General de Procesos*. Registro Oficial Suplemento 506 (texto consultado con reformas a febrero de 2021, Lexis Finder).",
    "Congreso Nacional. (2005). *Código Civil*. Registro Oficial Suplemento 46 (texto consultado con reformas a enero de 2024, Lexis Finder).",
    "Asamblea Constituyente. (2008). *Constitución de la República del Ecuador*. Registro Oficial 449.",
    "Orosco Aguilar, X. A. (2026, 5 de diciembre). *Semana 10: Orientaciones complementarias y casos de referencia. Actividad: Estudio de caso (Portafolio jurídico)* [Anuncio]. Entorno Virtual de Aprendizaje, Universidad Nacional de Loja.",
    "Ramírez Romero, C. (Ed.). (2015). *Principales cuestiones acerca del Código Orgánico General de Procesos en preguntas y respuestas*. Corte Nacional de Justicia.",
]

ETAPAS_ORD = [
    ["Etapa", "Actuación y sujeto", "Término", "Norma (COGEP)"],
    ["Calificación", "El juzgador revisa los requisitos de la demanda; si faltan, ordena completarla", "5 días (más 5 para completar)", "Art. 146"],
    ["Citación y contestación", "El demandado contesta, propone excepciones previas, anuncia prueba y puede reconvenir", "30 días desde la última citación; 30 días al actor para contestar la reconvención", "Arts. 151 a 155 y 291"],
    ["Convocatoria", "El juzgador convoca a audiencia preliminar, con contestación o sin ella", "3 días; la audiencia, entre 10 y 20 días", "Art. 292"],
    ["Audiencia preliminar", "Excepciones previas, saneamiento, objeto de la controversia, conciliación obligatoria, anuncio y admisión de prueba", "En una sola sesión", "Arts. 293 a 296"],
    ["Audiencia de juicio", "Alegato inicial, práctica de pruebas, alegato final y decisión oral", "Máximo 30 días desde la preliminar", "Art. 297"],
    ["Sentencia", "Decisión oral; sentencia escrita motivada", "Escrita: hasta 10 días", "Arts. 93 y 95"],
    ["Impugnación", "Apelación ante la Corte Provincial", "Según las reglas generales", "Art. 298"],
]

ETAPAS_SUM = [
    ["Etapa", "Actuación y sujeto", "Término", "Norma (COGEP)"],
    ["Calificación e inscripción", "El juzgador califica la demanda y ordena inscribirla en el Registro de la Propiedad antes de citar", "5 días", "Arts. 146 y 333.1 (no cabe reforma)"],
    ["Citación y contestación", "El demandado contesta y anuncia prueba; solo puede reconvenir si la reconvención es conexa", "15 días", "Art. 333.2 y 333.3"],
    ["Audiencia única, primera fase", "Saneamiento, fijación de los puntos en debate y conciliación", "Máximo 30 días desde la contestación", "Art. 333.4"],
    ["Audiencia única, segunda fase", "Debate probatorio, alegato inicial, práctica de pruebas y alegato final; decisión oral", "En la misma audiencia", "Art. 333.4"],
    ["Sentencia", "Sentencia escrita motivada", "Hasta 10 días", "Art. 93"],
    ["Impugnación", "Apelación ante la Corte Provincial", "Según las reglas generales", "Art. 333.6"],
]

MATRIZ_A = [
    ["Criterio", "Procedimiento ordinario", "Procedimiento sumario", "Cómo se ve en mis casos"],
    ["Procedencia", "Toda pretensión sin trámite especial (art. 289); también las acciones colusorias (art. 290)", "Solo las materias del art. 332: posesorias, servidumbres, alimentos, divorcio contencioso, interdicción, honorarios, etc.", "La resolución del contrato de obra no tiene trámite especial; la servidumbre está en el art. 332.2"],
    ["Reforma de la demanda", "Hasta antes de la contestación, o hasta la audiencia preliminar si hay hecho nuevo (art. 148)", "No procede (art. 333.1)", "En la servidumbre hay que definir bien la franja y su valor desde el inicio"],
    ["Término para contestar", "30 días (art. 291)", "15 días (art. 333.3)", "Fausto Ochoa tiene 30 días; los hermanos Ordóñez, 15"],
    ["Reconvención", "Procede en todos los casos salvo excepción legal; 30 días para contestarla (arts. 154 y 291)", "Solo la conexa (art. 333.2)", "Los hermanos Ordóñez solo podrían reconvenir por algo ligado a la servidumbre"],
    ["Audiencias", "Dos: preliminar (arts. 292-296) y de juicio (art. 297)", "Una audiencia única con dos fases (art. 333.4)", "Dos audiencias en el caso 1; una en el caso 2"],
    ["Plazos de las audiencias", "Preliminar entre 10 y 20 días tras la convocatoria; juicio en máximo 30 días", "Audiencia única en máximo 30 días desde la contestación", "El sumario puede resolverse en pocos meses"],
    ["Conciliación", "Obligatoria en la preliminar (art. 294.4)", "En la primera fase de la audiencia única (art. 333.4)", "El procurador del actor necesita cláusula especial para transigir (art. 43)"],
    ["Forma de resolución", "Decisión oral al final de la audiencia de juicio y sentencia escrita en 10 días (arts. 93 y 297.7)", "Decisión oral al final de la audiencia única y sentencia escrita (arts. 93 y 333.4)", "En ambos casos la sentencia se anuncia oralmente"],
    ["Apelación", "Apelación (art. 298); el auto que rechaza excepciones previas, con efecto diferido (art. 296.1)", "Apelables; algunas materias solo en efecto no suspensivo y honorarios sin apelación (art. 333.6)", "Ambas sentencias serían apelables"],
]

MATRIZ_B = [
    ["Aspecto", "Ordinario: caso de las filtraciones", "Sumario: caso de la obra nueva", "Fundamento"],
    ["¿Cuándo procede?", "Por exclusión: la indemnización de daños no tiene trámite especial", "Por enumeración: la acción de obra nueva está en la lista del art. 332.2", "COGEP, arts. 289 y 332"],
    ["¿Se puede reformar la demanda?", "Sí, hasta la contestación (o hasta la audiencia preliminar si hay hecho nuevo)", "No", "Arts. 148 y 333.1"],
    ["Término para contestar", "30 días", "15 días", "Arts. 291 y 333.3"],
    ["¿Cabe reconvención?", "Sí, con 30 días para contestarla", "Solo si es conexa", "Arts. 154, 291 y 333.2"],
    ["Número de audiencias", "Dos: preliminar y de juicio", "Una: audiencia única con dos fases", "Arts. 292 a 297 y 333.4"],
    ["¿Qué pasa en la primera audiencia?", "Excepciones previas, saneamiento, objeto de la controversia, conciliación y admisión de prueba", "Saneamiento, puntos en debate y conciliación (primera fase)", "Arts. 294 y 333.4"],
    ["¿Cuándo se practica la prueba?", "En la audiencia de juicio, máximo 30 días después de la preliminar", "En la segunda fase de la misma audiencia única", "Arts. 159, 297 y 333.4"],
    ["Forma de resolución", "Decisión oral en la audiencia de juicio y sentencia escrita en hasta 10 días", "Decisión oral en la audiencia única y sentencia escrita en hasta 10 días", "Arts. 93 y 297.7"],
    ["Recursos", "Apelación; el auto que rechaza excepciones previas, con efecto diferido", "Apelación; despojo, alimentos y otras materias solo en efecto no suspensivo", "Arts. 296, 298 y 333.6"],
]


# ------------------------------------------------------------------ piezas reutilizables
def bloque_caso(d, num, c):
    titulo(d, f"1.{num}. Caso {num}: {c['titulo']}", 2)
    par(d, "**Supuestos del ejercicio.** Los hechos son hipotéticos, elaborados con base en las tutorías y en el anuncio docente del 5 de diciembre; los datos de identificación van entre corchetes.", size=10)
    tabla(d, [["Dato", "Supuesto"]] + c["supuestos"], [5, 11])
    tabla(d, [["Elemento", "Análisis"]] + [
        ["Problema jurídico", c["problema"]],
        ["Pretensión", c["pretension"]],
        ["Partes procesales", c["partes"]],
        ["Competencia", c["competencia"]],
        ["Procedimiento aplicable", c["procedimiento"]],
        ["Hechos relevantes", c["hechos_rel"]],
        ["Medios probatorios", c["prueba_res"]],
    ], [4, 12])
    par(d, "**Etapas y audiencias que seguiría el proceso:**", "l", keep=True)
    tabla(d, ETAPAS_ORD if c["tipo"] == "ord" else ETAPAS_SUM, [3.2, 6.4, 3.8, 2.6], size=9)
    par(d, "**Instituciones procesales aplicables:**", "l", keep=True)
    for nombre, txt in c["instituciones"]:
        par(d, f"**{nombre}.** {txt}")


def demanda(d, c, dm):
    par(d, dm["encabezado"], "c", 11.5, after=2).runs[0].bold = True
    par(d, dm["sub"], "c", 10, after=10)
    secciones = [
        ("1. Juzgador ante quien se propone", dm["juez"]),
        ("2. Datos de la parte actora", dm["actor"]),
        ("3. Registro Único de Contribuyentes", dm["ruc"]),
        ("4. Datos de la parte demandada y lugar de citación", dm["demandado"]),
    ]
    for t, x in secciones:
        par(d, f"**{t}.** {x}")
    par(d, "**5. Hechos.**", "l", keep=True)
    for i, h in enumerate(dm["hechos"], 1):
        par(d, f"**{ORD[i]}.** {h}", indent=0.5)
    par(d, f"**6. Fundamentos de derecho.** {dm['derecho']}")
    par(d, "**7. Anuncio de los medios de prueba.**", "l", keep=True)
    viñetas(d, dm["prueba"])
    par(d, f"**8. Solicitud de acceso judicial a la prueba.** {dm['acceso']}")
    par(d, f"**9. Pretensión.** {dm['pretension']}")
    par(d, f"**10. Cuantía.** {dm['cuantia']}")
    par(d, f"**11. Procedimiento.** {dm['procedimiento']}")
    for t, x in dm.get("extras", []):
        par(d, f"**{t}.** {x}")
    par(d, f"**12. Notificaciones y firmas.** {dm['firmas']}")
    par(d, f"**13. Requisitos especiales.** {dm['especiales']}")
    par(d, "Loja, [fecha] de diciembre de 2026.", "l", before=8)
    par(d, dm["firma_linea"], "l", before=24)


ORD = ["", "Primero", "Segundo", "Tercero", "Cuarto", "Quinto", "Sexto", "Séptimo", "Octavo", "Noveno", "Décimo"]


def cierre(d):
    referencias(d, REFS, "7. Referencias")
    titulo(d, "Notas sobre las fuentes", 2)
    par(d, "Los casos y los nombres son ficticios; cédulas, correos y direcciones quedan entre corchetes, y los valores en dólares son supuestos del ejercicio. Las demandas son modelos académicos y no deben presentarse en una unidad judicial. El COGEP y el Código Civil se leyeron en los textos de Lexis Finder (2021 y 2024); conviene confirmar su vigencia antes de entregar. Para ordenar el portafolio y redactar el borrador usé un asistente de inteligencia artificial (Claude, de Anthropic); comprobé los artículos citados contra el texto de las normas y revisé el contenido.", size=9.5)


def armar(casos, dems, matriz, matriz_anchos, determinacion, argumentacion, intro, nombre):
    d = nuevo_doc(); numeracion_paginas(d)
    portada(d, ACT, TIT)
    titulo(d, "Presentación")
    for p in intro:
        par(d, p)
    titulo(d, "1. Análisis de los casos")
    for i, c in enumerate(casos, 1):
        bloque_caso(d, i, c)
    titulo(d, "2. Determinación del procedimiento aplicable")
    for p in determinacion:
        par(d, p)
    titulo(d, "3. Demanda en procedimiento ordinario")
    demanda(d, casos[0], dems[0])
    titulo(d, "4. Demanda en procedimiento sumario")
    demanda(d, casos[1], dems[1])
    seccion(d, True)
    titulo(d, "5. Matriz comparativa: procedimiento ordinario y procedimiento sumario")
    tabla(d, matriz, matriz_anchos, size=9)
    seccion(d, False)
    titulo(d, "6. Argumentación jurídica")
    for p in argumentacion:
        par(d, p)
    cierre(d)
    d.save(os.path.join(OUT, nombre))
    print("ok:", nombre)


# =================================================================================== VERSIÓN A
CASO_A1 = dict(
    tipo="ord", titulo="Resolución de un contrato de construcción incumplido",
    supuestos=[
        ["Actora", "Rosa Elvira Jaramillo Torres, docente, domiciliada en Loja, cédula [número]"],
        ["Demandado", "Fausto Ramiro Ochoa Celi, constructor, domiciliado en Loja, cédula [número]"],
        ["Contrato", "Documento privado del 3 de febrero de 2026: vivienda de 90 m² en el lote de la actora (barrio [nombre], Loja), precio único de USD 38.000, materiales a cargo del constructor, plazo de seis meses"],
        ["Pagos", "USD 30.000 por transferencias del 3 de febrero, 10 de abril y 5 de junio de 2026"],
        ["Incumplimiento", "Abandono de la obra desde el 20 de julio de 2026 con un avance aproximado del 45 % y fisuras en vigas y una columna"],
        ["Diligencia previa", "Inspección preparatoria practicada el [fecha] de octubre de 2026, con informe de perito ingeniero civil"],
        ["Riesgo patrimonial", "El demandado ofrece en venta su único inmueble conocido (aviso fotografiado y publicación en redes sociales)"],
    ],
    problema="Si el incumplimiento del constructor permite a la actora pedir la resolución del contrato con indemnización de perjuicios (CC, art. 1505) y cómo asegurar que el demandado tenga bienes para pagar.",
    pretension="Resolución del contrato; restitución de USD 12.900 pagados en exceso sobre la obra ejecutada; indemnización de USD 5.900 (reparación de fisuras y arriendos que la actora sigue pagando); intereses y costas.",
    partes="Actora: Rosa Elvira Jaramillo Torres. Demandado: Fausto Ramiro Ochoa Celi. No hay terceros interesados.",
    competencia="Unidad Judicial Civil con sede en el cantón Loja: domicilio del demandado (COGEP, art. 9) y lugar donde debía cumplirse la obligación (art. 10.1). Además, el juez que ordenó la diligencia preparatoria es competente para la demanda principal (arts. 120 y 123).",
    procedimiento="Ordinario (art. 289): la resolución de un contrato de obra no tiene trámite especial en el COGEP.",
    hechos_rel="Contrato a precio único; pagos que superan lo construido; abandono de la obra; fisuras; requerimiento notarial sin respuesta; intento de vender el único inmueble del deudor.",
    prueba_res="Contrato; comprobantes de transferencia; notificación notarial; acta e informe pericial de la inspección preparatoria; fotografías; testimonios de un vecino y de un albañil; declaración de parte del demandado.",
    instituciones=[
        ("Diligencia preparatoria: inspección preparatoria (COGEP, arts. 120.2 y 122.6)", "La obra quedó expuesta a las lluvias y la actora necesita cubrirla y reparar las fisuras para no perder lo construido. Si lo hace antes del juicio, desaparece la prueba del estado en que la dejó el constructor. La inspección preparatoria anticipa esa prueba urgente que podía perderse. Se pidió con los datos del futuro demandado y la finalidad concreta (art. 121), y el juez que la practicó conocerá también la demanda (art. 123)."),
        ("Providencia preventiva: prohibición de enajenar (COGEP, arts. 124, 126 y 127)", "El crédito por la restitución consta en el contrato y en los comprobantes de pago, y el demandado intenta vender su único inmueble conocido. El art. 126 solo exige prueba del crédito y de que el deudor, al vender, no tendría otros bienes suficientes. Se pide junto con la demanda; el juez convocará a audiencia en 48 horas (art. 127). El demandado podría interrumpirla con caución (art. 128) y solo cabría apelación sin efecto suspensivo (art. 132)."),
        ("Litisconsorcio y procuración judicial: no se aplican", "Hay un solo demandado y la actora vive en Loja y comparecerá personalmente a las audiencias (art. 293)."),
    ],
)

CASO_A2 = dict(
    tipo="sum", titulo="Constitución de una servidumbre de tránsito",
    supuestos=[
        ["Actor", "Jorge Enrique Castillo Valdivieso, agricultor, residente en Murcia (España) desde 2019, cédula [número]"],
        ["Procurador", "Abg. [nombre], con poder especial otorgado ante notario en España y apostillado, con cláusula especial para transigir"],
        ["Predio dominante", "Lote agrícola de 2 ha en la parroquia Taquil, cantón Loja, heredado e inscrito a nombre del actor; no tiene salida al camino público"],
        ["Predio sirviente", "Terreno de los hermanos Marcia Lucía y Víctor Hugo Ordóñez Paqui, copropietarios por herencia y pro indiviso"],
        ["Hechos", "El acceso era un sendero tolerado por el padre de los demandados; en agosto de 2026 lo cerraron con alambrado"],
        ["Franja pedida", "3 m de ancho por 120 m de largo (360 m²) junto al lindero norte; valor estimado de USD 8 por m²"],
    ],
    problema="Si el dueño de un predio sin comunicación con el camino público puede exigir a los vecinos la servidumbre de tránsito (CC, art. 883) y cómo debe conformarse la parte demandada cuando el predio sirviente tiene dos dueños.",
    pretension="Constituir una servidumbre de tránsito de 3 m por 120 m sobre el predio sirviente, previo pago del valor del terreno (USD 2.880) y de los perjuicios que se fijen, e inscribirla en el Registro de la Propiedad.",
    partes="Actor: Jorge Enrique Castillo Valdivieso, por medio de procurador judicial. Demandados: Marcia Lucía y Víctor Hugo Ordóñez Paqui (litisconsorcio pasivo).",
    competencia="Unidad Judicial Civil con sede en el cantón Loja, por estar allí el inmueble: el asunto requiere conocimientos locales e inspección judicial (COGEP, art. 11.2, competencia excluyente).",
    procedimiento="Sumario: el art. 332.2 incluye expresamente la constitución de servidumbres.",
    hechos_rel="Predio enclavado; cierre del único acceso; dos copropietarios del predio sirviente; actor fuera del país.",
    prueba_res="Escritura e inscripción del predio dominante; certificados del Registro de la Propiedad; levantamiento topográfico; informe pericial de avalúo de la franja; inspección judicial; testimonios de dos vecinos; fotografías del alambrado.",
    instituciones=[
        ("Litisconsorcio pasivo (COGEP, art. 51)", "La servidumbre recae sobre un predio que pertenece a los dos hermanos en común. La sentencia que la constituya afectará a ambos, así que deben ser demandados juntos. Si se demanda solo a uno, el otro puede oponer la excepción previa de incompleta conformación del litisconsorcio (art. 153.3), y el juez daría diez días para corregirla (art. 295.3). Cada litisconsorte actúa como litigante separado (art. 52)."),
        ("Procuración judicial (COGEP, arts. 41 a 43)", "El actor vive en España. Otorga poder ante autoridad competente en el extranjero, debidamente apostillado (art. 42.3 e inciso final), a favor de un abogado. El poder debe contener cláusula especial para transigir y recibir la cosa (art. 43), porque en la primera fase de la audiencia única el juez promoverá la conciliación. Si hace falta su declaración personal, se pedirá que comparezca por videoconferencia (art. 41)."),
    ],
)

DEM_A1 = dict(
    encabezado="SEÑORA O SEÑOR JUEZ DE LA UNIDAD JUDICIAL CIVIL CON SEDE EN EL CANTÓN LOJA",
    sub="Procedimiento ordinario · Resolución de contrato e indemnización de perjuicios · Cuantía: USD 18.800,00 · Diligencia preparatoria n.º [número]",
    juez="Unidad Judicial Civil con sede en el cantón Loja, competente por el domicilio del demandado y por ser el lugar donde debía cumplirse la obligación (COGEP, arts. 9 y 10.1), y por haber conocido la diligencia preparatoria n.º [número] (arts. 120 y 123).",
    actor="Rosa Elvira Jaramillo Torres, ecuatoriana, [estado civil], [edad] años, docente, cédula n.º [número], domiciliada en [dirección], Loja, correo [correo]. Defensor: Abg. [nombre], matrícula n.º [número], casillero judicial electrónico [correo].",
    ruc="No se requiere: la actora no demanda en ejercicio de una actividad económica.",
    demandado="Fausto Ramiro Ochoa Celi, constructor, cédula n.º [número]. Se lo citará en [dirección], Loja, y en el correo [correo], que consta en el contrato.",
    hechos=[
        "El 3 de febrero de 2026 celebré con el demandado un contrato privado para la construcción de una vivienda de 90 m² en mi lote ubicado en [dirección], Loja, por el precio único de USD 38.000,00, con materiales a su cargo y un plazo de seis meses que venció el 3 de agosto de 2026.",
        "Pagué USD 30.000,00 en tres transferencias: USD 15.000,00 el 3 de febrero, USD 8.000,00 el 10 de abril y USD 7.000,00 el 5 de junio de 2026.",
        "Desde el 20 de julio de 2026 el demandado abandonó la obra. Solo levantó la estructura y parte de las paredes, sin losa completa ni instalaciones.",
        "El 15 de agosto de 2026 lo requerí por medio de notificación notarial para que reanudara los trabajos. No respondió.",
        "En la diligencia preparatoria de inspección, practicada el [fecha] de octubre de 2026, el perito ingeniero civil [nombre] estableció un avance del 45 %, equivalente a USD 17.100,00, y fisuras en dos vigas y una columna cuya reparación cuesta USD 4.300,00.",
        "Por el retraso sigo pagando un arriendo de USD 320,00 mensuales; de agosto a diciembre de 2026 suman USD 1.600,00.",
        "El demandado ofrece en venta su único inmueble conocido, ubicado en [dirección], según el aviso fotografiado el [fecha] y su publicación en redes sociales.",
    ],
    derecho="Constitución, art. 75 (tutela judicial efectiva). Código Civil: art. 1505 (en los contratos bilaterales va envuelta la condición resolutoria; el contratante cumplido puede pedir la resolución con indemnización de perjuicios), art. 1561 (el contrato es ley para las partes), art. 1572 (la indemnización comprende daño emergente y lucro cesante) y art. 1937 (contratos de construcción por precio único). COGEP: arts. 142 y 143 (requisitos de la demanda), 289 (procedencia del ordinario), 124, 126 y 127 (prohibición de enajenar).",
    prueba=[
        "Documental que acompaño: contrato del 3 de febrero de 2026; comprobantes de las tres transferencias; notificación notarial del 15 de agosto de 2026; contrato de arrendamiento y recibos de arriendo; fotografías de la obra; aviso de venta del inmueble del demandado.",
        "Acta de la diligencia preparatoria n.º [número] e informe del perito ingeniero civil [nombre], acreditado por el Consejo de la Judicatura, que comparecerá a sustentarlo en la audiencia de juicio.",
        "Testimonios de [nombre], vecino, sobre la fecha del abandono, y de [nombre], albañil que trabajó en la obra hasta julio de 2026, sobre el avance y la suspensión de los trabajos.",
        "Declaración de parte del demandado sobre los pagos recibidos y el abandono de la obra.",
    ],
    acceso="Solicito que se oficie al Registro de la Propiedad del cantón Loja para que certifique los bienes inmuebles inscritos a nombre del demandado, información que no puedo obtener directamente.",
    pretension="Que en sentencia se declare resuelto el contrato del 3 de febrero de 2026 por incumplimiento del demandado y se lo condene a pagar: (a) USD 12.900,00 por el valor pagado en exceso sobre la obra ejecutada; (b) USD 4.300,00 por la reparación de las fisuras; (c) USD 1.600,00 por los arriendos pagados; más intereses legales desde la citación, costas y honorarios.",
    cuantia="USD 18.800,00, suma de los valores reclamados (COGEP, art. 144.1).",
    procedimiento="Ordinario (COGEP, art. 289).",
    extras=[("Providencia preventiva", "Con fundamento en los arts. 124, 126 y 127 del COGEP, solicito que se prohíba enajenar el inmueble del demandado ubicado en [dirección], inscrito con el número [número] en el Registro de la Propiedad del cantón Loja, y que se notifique al registrador. Acompaño la prueba del crédito (contrato, transferencias e informe pericial) y el aviso de venta, que muestra que, de venderlo, el demandado no tendría otros bienes conocidos para responder.")],
    firmas="Recibiré notificaciones en el casillero electrónico [correo] de mi defensor.",
    especiales="No hay requisitos especiales adicionales para esta pretensión.",
    firma_linea="Rosa Elvira Jaramillo Torres, actora            Abg. [nombre], matrícula n.º [número]",
)

DEM_A2 = dict(
    encabezado="SEÑORA O SEÑOR JUEZ DE LA UNIDAD JUDICIAL CIVIL CON SEDE EN EL CANTÓN LOJA",
    sub="Procedimiento sumario · Constitución de servidumbre de tránsito · Cuantía: USD 2.880,00",
    juez="Unidad Judicial Civil con sede en el cantón Loja, por encontrarse en este cantón los inmuebles; la competencia es excluyente porque el asunto requiere inspección judicial (COGEP, art. 11.2).",
    actor="Abg. [nombre], matrícula n.º [número], casillero electrónico [correo], en calidad de procurador judicial de Jorge Enrique Castillo Valdivieso, ecuatoriano, [estado civil], [edad] años, agricultor, cédula n.º [número], domiciliado en [dirección], Murcia (España), correo [correo], según poder especial otorgado el [fecha] ante [notario], apostillado (COGEP, art. 42.3).",
    ruc="No se requiere.",
    demandado="Marcia Lucía Ordóñez Paqui, cédula n.º [número], y Víctor Hugo Ordóñez Paqui, cédula n.º [número], copropietarios del predio sirviente. Se los citará en sus domicilios: [dirección] y [dirección], parroquia Taquil, cantón Loja.",
    hechos=[
        "Mi mandante es dueño de un lote agrícola de 2 ha ubicado en [sector], parroquia Taquil, cantón Loja, que adquirió por herencia, inscrito el [fecha] con el número [número] en el Registro de la Propiedad.",
        "El lote está rodeado por otros predios y no tiene comunicación con el camino público Taquil-Loja.",
        "Durante más de veinte años se accedió al lote por un sendero que atravesaba el predio de los demandados, con tolerancia de su padre, ya fallecido.",
        "Los demandados heredaron ese predio y son sus copropietarios pro indiviso. En agosto de 2026 cerraron el sendero con un alambrado, por lo que el lote quedó sin acceso.",
        "La ruta menos gravosa es una franja de 3 m de ancho por 120 m de largo (360 m²) junto al lindero norte del predio sirviente, según el levantamiento topográfico que acompaño. Su valor estimado es de USD 2.880,00.",
    ],
    derecho="Código Civil, art. 883: si un predio carece de comunicación con el camino público, su dueño puede imponer a los otros la servidumbre de tránsito, en cuanto fuere indispensable, pagando el valor del terreno y resarciendo los perjuicios. COGEP: art. 11.2 (competencia), arts. 41 a 43 (procuración judicial), art. 51 (litisconsorcio), art. 146 (inscripción de la demanda), arts. 332.2 y 333 (procedimiento sumario).",
    prueba=[
        "Documental: poder especial apostillado; escritura e inscripción del predio dominante; certificados de propiedad y gravámenes de ambos predios; levantamiento topográfico; fotografías del alambrado.",
        "Pericial: informe de avalúo de la franja elaborado por el perito [nombre], acreditado por el Consejo de la Judicatura.",
        "Inspección judicial de ambos predios, para verificar la falta de acceso y el trazado de la franja (COGEP, art. 228).",
        "Testimonios de [nombre] y [nombre], vecinos del sector, sobre el uso del sendero y su cierre.",
    ],
    acceso="No lo solicito: la prueba documental está en poder de mi mandante.",
    pretension="Que en sentencia se constituya a favor del predio de mi mandante una servidumbre de tránsito de 3 m por 120 m sobre el predio de los demandados, por el trazado del lindero norte, previo pago de USD 2.880,00 o del valor que fije el perito, y de los perjuicios que se determinen; que se ordene su inscripción en el Registro de la Propiedad; y que se condene en costas a los demandados si se oponen sin fundamento.",
    cuantia="USD 2.880,00, valor del terreno de la franja (COGEP, art. 144.2).",
    procedimiento="Sumario (COGEP, art. 332.2). Mi mandante conoce que en este procedimiento no cabe reformar la demanda (art. 333.1).",
    extras=[("Inscripción de la demanda", "Solicito que, antes de la citación, se ordene inscribir esta demanda en el Registro de la Propiedad del cantón Loja, por versar sobre una servidumbre (COGEP, art. 146).")],
    firmas="Recibiré notificaciones en el casillero electrónico [correo].",
    especiales="Se acompaña el poder apostillado que acredita la calidad con la que comparezco (COGEP, art. 143.1).",
    firma_linea="Abg. [nombre], procurador judicial de Jorge Enrique Castillo Valdivieso, matrícula n.º [número]",
)

INTRO_A = [
    "Este portafolio aplica los artículos 289 a 298 y 332 a 333 del COGEP a dos casos hipotéticos de Loja. El primero, un contrato de construcción incumplido, no tiene trámite especial y por eso va al procedimiento ordinario. El segundo, la apertura de un paso para un predio sin salida, es una de las materias que el art. 332 envía al sumario.",
    "Sigo el orden de la sección Producto de la guía: análisis de los casos, determinación del procedimiento, las dos demandas, la matriz comparativa, la argumentación y las referencias.",
]
DET_A = [
    "El art. 289 del COGEP funciona como regla residual: va al ordinario toda pretensión que no tenga un trámite especial. Ramírez Romero (2015) lo describe así: el ordinario se aplica a los procesos de conocimiento que buscan la constitución o declaración de un derecho y a toda pretensión sin otro procedimiento (p. 27). La resolución del contrato de obra (caso 1) no aparece en el art. 332 ni en otro procedimiento especial, así que corresponde al ordinario.",
    "El sumario, en cambio, funciona por enumeración. El art. 332.2 menciona de forma expresa «la constitución, modificación o extinción de servidumbres». Por eso el caso 2 no puede ir al ordinario: si se lo propusiera así, los demandados podrían oponer la excepción previa de inadecuación del procedimiento (art. 153.4).",
]
ARG_A = [
    "**Caso 1: por qué el ordinario es la vía adecuada.** El conflicto exige probar cuánto se construyó, cuánto valía lo construido y qué daños dejó el abandono. El ordinario ofrece dos audiencias con funciones separadas: la preliminar depura el proceso y fija qué se va a probar, y la de juicio se dedica a practicar la prueba. Ramírez Romero (2015) considera la audiencia preliminar la etapa más importante del nuevo proceso, porque allí se sanea el procedimiento, se intenta la conciliación y se decide qué pruebas se admiten (p. 25). La diligencia preparatoria y la prohibición de enajenar no dependen del procedimiento, pero aquí tienen sentido práctico: la primera conserva la prueba de una obra que se deteriora y la segunda evita que el demandado se insolvente durante un proceso que puede durar meses.",
    "**Caso 2: por qué el sumario.** La servidumbre está en la lista del art. 332.2, y la ley la quiere rápida: el dueño del predio enclavado no puede trabajar su tierra mientras dure el juicio. Los términos lo muestran: 15 días para contestar y una audiencia única en máximo 30 días (art. 333). La rapidez tiene costos. No se puede reformar la demanda (art. 333.1), así que la franja, su trazado y su valor deben quedar definidos desde el inicio, con el levantamiento topográfico y el avalúo. Además, el procurador del actor debe llevar cláusula especial para transigir (art. 43), porque la conciliación ocurre en la misma audiencia.",
    "**Lo que muestran los dos casos juntos.** La diferencia no está solo en el número de audiencias, sino en lo que cada procedimiento le exige al abogado antes de presentar la demanda. En el ordinario hay margen para reformar y para reconvenir con amplitud; en el sumario, todo debe estar listo desde el primer escrito. Ramírez Romero (2015) recuerda que el sumario, el monitorio, el voluntario y el ejecutivo tienen una sola audiencia dividida en dos fases (p. 79): esa concentración acelera el proceso, pero castiga la improvisación.",
]

# =================================================================================== VERSIÓN B
CASO_B1 = dict(
    tipo="ord", titulo="Indemnización de daños por filtraciones entre departamentos",
    supuestos=[
        ["Actora", "Patricia Alexandra Rojas Espinosa, ingeniera comercial, propietaria del departamento 2B del edificio [nombre], Loja; trabaja y vive en Quito; cédula [número]"],
        ["Procurador", "Abg. [nombre], con poder especial otorgado ante notario en Quito"],
        ["Demandados", "Héctor Manuel Salinas Vega y Gloria Beatriz Paredes Luna, cónyuges, copropietarios del departamento 3B, que está encima, domiciliados en Loja"],
        ["Hechos", "Desde mayo de 2026, filtraciones por una tubería rota del baño del 3B; el 12 de septiembre de 2026 cayó parte del cielo raso del 2B"],
        ["Daños", "Reparación de cielo raso, pintura y piso: USD 3.900; muebles: USD 1.450; arriendos perdidos de julio a diciembre: 6 × USD 350 = USD 2.100"],
        ["Reclamos previos", "Tres comunicaciones escritas del administrador del edificio y de la actora, sin respuesta"],
    ],
    problema="Si los propietarios del departamento superior deben indemnizar los daños causados por su negligencia al no reparar la tubería (CC, arts. 2214 y 2229) y cómo se demanda a dos personas que responden por el mismo hecho.",
    pretension="Indemnización de USD 7.450 (daño emergente y lucro cesante) y orden de reparar la instalación sanitaria del 3B en quince días, más costas.",
    partes="Actora: Patricia Alexandra Rojas Espinosa, por medio de procurador judicial. Demandados: Héctor Manuel Salinas Vega y Gloria Beatriz Paredes Luna (litisconsorcio pasivo).",
    competencia="Unidad Judicial Civil con sede en el cantón Loja: domicilio de los demandados (COGEP, art. 9) y lugar donde se causaron los daños (art. 10.7).",
    procedimiento="Ordinario (art. 289): la indemnización de daños no tiene trámite especial.",
    hechos_rel="Origen de la filtración en el 3B; daños verificados; reclamos ignorados; pérdida del inquilino; dos copropietarios del departamento superior; actora fuera de Loja.",
    prueba_res="Escrituras de ambos departamentos; informes y comunicaciones del administrador; fotografías y videos; proformas; contrato de arriendo y acta de terminación; informe pericial de ingeniero civil; inspección judicial; testimonios del administrador y del exinquilino; declaración de parte.",
    instituciones=[
        ("Litisconsorcio pasivo (COGEP, art. 51)", "Los dos cónyuges son copropietarios del 3B y el daño nace del mismo hecho: no reparar la tubería. Sus defensas están ligadas por la causa y el objeto, y la sentencia contra uno afecta al otro. Además, el Código Civil hace solidariamente responsables a quienes cometen juntos un cuasidelito (art. 2217). Se los demanda en un mismo proceso; cada uno actuará como litigante separado (art. 52), de modo que el allanamiento de uno no perjudica la defensa del otro."),
        ("Procuración judicial (COGEP, arts. 41 a 43)", "La actora vive en Quito y no puede asistir a todas las diligencias. Otorga poder especial ante notario (art. 42.3) a favor de su abogado, con cláusula especial para transigir y recibir valores (art. 43), porque la audiencia preliminar incluye una conciliación obligatoria (art. 294.4) y el art. 293 exige comparecencia personal salvo que haya procurador con esa autorización."),
        ("Diligencia preparatoria y providencia preventiva: no se aplican", "La prueba ya está documentada por el administrador y no corre riesgo de perderse; y el crédito todavía no es líquido ni hay indicios de que los demandados oculten bienes, como exige el art. 125."),
    ],
)

CASO_B2 = dict(
    tipo="sum", titulo="Acción de obra nueva sobre un terreno poseído",
    supuestos=[
        ["Actor", "Manuel Antonio Ludeña Aguirre, agricultor, poseedor desde 2009 de una finca en la parroquia Vilcabamba, cantón Loja; cédula [número]"],
        ["Demandado", "Darío Fernando Merino Castro, dueño del predio colindante, domiciliado en Vilcabamba"],
        ["Obra", "Desde el 9 de noviembre de 2026 construye un cerramiento de bloque con columnas que ocupa una franja de 1,5 m por 40 m (60 m²) dentro del terreno que el actor posee; retiró los hitos del lindero"],
        ["Posesión", "Cultivo de café, cerca viva y alambrado mantenidos por el actor desde hace más de quince años"],
        ["Diligencia previa", "Inspección preparatoria practicada el 20 de noviembre de 2026"],
        ["Daños", "Destrucción de la cerca viva y de 30 plantas de café: USD 650; valor estimado de la franja: USD 900"],
    ],
    problema="Si el poseedor puede pedir que se prohíba y se deshaga una construcción que el vecino levanta en el suelo que él posee (CC, art. 974) y cómo probar el estado de una obra que avanza cada día.",
    pretension="Prohibir la continuación de la obra, ordenar la demolición de lo construido dentro de la franja poseída, a costa del demandado, e indemnizar USD 650 por los daños.",
    partes="Actor: Manuel Antonio Ludeña Aguirre. Demandado: Darío Fernando Merino Castro.",
    competencia="Unidad Judicial Civil con sede en el cantón Loja, lugar donde está el inmueble; competencia excluyente para las acciones posesorias (COGEP, art. 11.2). El juez de la diligencia preparatoria conoce también la demanda (arts. 120 y 123).",
    procedimiento="Sumario: el art. 332.2 menciona las acciones posesorias especiales y la acción de obra nueva.",
    hechos_rel="Posesión tranquila por más de un año; inicio de la obra el 9 de noviembre de 2026; invasión de una franja de 60 m²; retiro de hitos; destrucción de cultivos.",
    prueba_res="Acta e informe de la inspección preparatoria; escritura e inscripción del predio; fotografías fechadas; testimonios de vecinos sobre la posesión; informe pericial topográfico; inspección judicial.",
    instituciones=[
        ("Diligencia preparatoria: inspección preparatoria (COGEP, arts. 120.2 y 122.6)", "La obra avanza a diario y en pocas semanas el cerramiento estaría terminado, con lo que cambiaría el estado del terreno y desaparecerían las huellas de los hitos retirados. La inspección preparatoria permitió dejar constancia, antes de la demanda, de los cimientos, las columnas levantadas y el lugar exacto de la franja ocupada. Se pidió indicando el nombre y domicilio del vecino, el objeto del futuro proceso y la finalidad de la diligencia (art. 121)."),
        ("Litisconsorcio, procuración y providencias preventivas: no se aplican", "La obra pertenece a una sola persona; el actor vive en Vilcabamba y comparecerá personalmente; y no se reclama un crédito que deba asegurarse con secuestro, retención o prohibición de enajenar (arts. 124 a 126)."),
    ],
)

DEM_B1 = dict(
    encabezado="SEÑORA O SEÑOR JUEZ DE LA UNIDAD JUDICIAL CIVIL CON SEDE EN EL CANTÓN LOJA",
    sub="Procedimiento ordinario · Indemnización de daños y perjuicios · Cuantía: USD 7.450,00",
    juez="Unidad Judicial Civil con sede en el cantón Loja, competente por el domicilio de los demandados y por ser el lugar donde se causaron los daños (COGEP, arts. 9 y 10.7).",
    actor="Abg. [nombre], matrícula n.º [número], casillero electrónico [correo], procurador judicial de Patricia Alexandra Rojas Espinosa, ecuatoriana, [estado civil], [edad] años, ingeniera comercial, cédula n.º [número], domiciliada en [dirección], Quito, correo [correo], según poder especial otorgado el [fecha] ante el notario [número] del cantón Quito (COGEP, art. 42.3).",
    ruc="No se requiere.",
    demandado="Héctor Manuel Salinas Vega, cédula n.º [número], y Gloria Beatriz Paredes Luna, cédula n.º [número], quienes serán citados en el departamento 3B del edificio [nombre], [dirección], Loja.",
    hechos=[
        "Mi mandante es propietaria del departamento 2B del edificio [nombre], en [dirección], Loja. Los demandados son copropietarios del departamento 3B, ubicado inmediatamente encima.",
        "Desde mayo de 2026 aparecieron manchas de humedad en el cielo raso del 2B. El administrador del edificio comprobó que el agua provenía de una tubería rota del baño del 3B y lo comunicó por escrito a los demandados el [fecha], el [fecha] y el [fecha] de 2026.",
        "Los demandados no repararon la tubería. El 12 de septiembre de 2026 se desprendió parte del cielo raso del 2B y se dañaron el piso, un sofá y un clóset.",
        "El inquilino del 2B, que pagaba USD 350,00 mensuales, dio por terminado el arriendo en junio de 2026 por la humedad. El departamento no ha podido arrendarse desde julio.",
        "La reparación del cielo raso, la pintura y el piso cuesta USD 3.900,00 y la de los muebles USD 1.450,00, según las proformas que acompaño. Los arriendos perdidos de julio a diciembre de 2026 suman USD 2.100,00.",
    ],
    derecho="Constitución, art. 75. Código Civil: art. 2214 (quien ha cometido un delito o cuasidelito que ha inferido daño a otro está obligado a la indemnización), art. 2229 (todo daño imputable a malicia o negligencia debe ser reparado), art. 2217 (responsabilidad solidaria cuando el hecho es de dos o más personas) y art. 1572 (daño emergente y lucro cesante). COGEP: arts. 41 a 43 (procuración), 51 (litisconsorcio), 142 y 143 (demanda), 145 (pluralidad de pretensiones) y 289 (procedimiento ordinario).",
    prueba=[
        "Documental: poder especial; escrituras de los departamentos 2B y 3B; comunicaciones del administrador; fotografías y videos de los daños; proformas; contrato de arrendamiento y acta de terminación.",
        "Pericial: informe del ingeniero civil [nombre], acreditado por el Consejo de la Judicatura, sobre el origen de la filtración y el costo de la reparación.",
        "Inspección judicial de los departamentos 2B y 3B (COGEP, art. 228).",
        "Testimonios del administrador [nombre], sobre los reclamos y el origen de la filtración, y del exinquilino [nombre], sobre los motivos de la terminación del arriendo.",
        "Declaración de parte de los demandados sobre los avisos recibidos.",
    ],
    acceso="Solicito que se ordene al administrador del edificio entregar la bitácora de mantenimiento y los registros de reclamos de 2026, que no están en poder de mi mandante (COGEP, arts. 142.8 y 159).",
    pretension="Que en sentencia se condene a los demandados, de forma solidaria, a pagar USD 7.450,00 por daño emergente (USD 5.350,00) y lucro cesante (USD 2.100,00), más intereses desde la citación; que se les ordene reparar la instalación sanitaria del departamento 3B en el término de quince días; y que se los condene en costas.",
    cuantia="USD 7.450,00 (COGEP, art. 144.1).",
    procedimiento="Ordinario (COGEP, art. 289). Las dos pretensiones son compatibles y se tramitan por el mismo procedimiento (art. 145).",
    extras=[],
    firmas="Recibiré notificaciones en el casillero electrónico [correo].",
    especiales="Se acompaña el poder especial que acredita la procuración (COGEP, art. 143.1).",
    firma_linea="Abg. [nombre], procurador judicial de Patricia Alexandra Rojas Espinosa, matrícula n.º [número]",
)

DEM_B2 = dict(
    encabezado="SEÑORA O SEÑOR JUEZ DE LA UNIDAD JUDICIAL CIVIL CON SEDE EN EL CANTÓN LOJA",
    sub="Procedimiento sumario · Acción posesoria de obra nueva · Cuantía: USD 1.550,00 · Diligencia preparatoria n.º [número]",
    juez="Unidad Judicial Civil con sede en el cantón Loja, por estar en este cantón el inmueble; competencia excluyente en acciones posesorias (COGEP, art. 11.2). Esta unidad conoció la diligencia preparatoria n.º [número] (arts. 120 y 123).",
    actor="Manuel Antonio Ludeña Aguirre, ecuatoriano, [estado civil], [edad] años, agricultor, cédula n.º [número], domiciliado en [sector], parroquia Vilcabamba, cantón Loja, correo [correo]. Defensor: Abg. [nombre], matrícula n.º [número], casillero electrónico [correo].",
    ruc="No se requiere.",
    demandado="Darío Fernando Merino Castro, cédula n.º [número], a quien se citará en su domicilio de [sector], parroquia Vilcabamba, cantón Loja.",
    hechos=[
        "Desde 2009 poseo de forma tranquila y no interrumpida una finca de [superficie] ubicada en [sector], parroquia Vilcabamba, inscrita a mi nombre el [fecha]. En ella cultivo café, mantengo una cerca viva y un alambrado en el lindero sur.",
        "El 9 de noviembre de 2026 el demandado, dueño del predio colindante, retiró los hitos del lindero y empezó a construir un cerramiento de bloque con columnas que ocupa una franja de 1,5 m por 40 m (60 m²) dentro del terreno que poseo.",
        "Para abrir los cimientos destruyó la cerca viva y 30 plantas de café, con un perjuicio de USD 650,00.",
        "En la diligencia preparatoria de inspección practicada el 20 de noviembre de 2026 se dejó constancia de los cimientos, de doce columnas levantadas y de la ubicación de la franja ocupada.",
        "Pese a mis reclamos verbales, el demandado continúa la obra.",
    ],
    derecho="Código Civil: art. 974 (el poseedor tiene derecho a pedir que se prohíba toda obra nueva que se trate de construir en el suelo que posee), art. 962 (posesión tranquila y no interrumpida de un año), art. 964 (plazo de un año para las acciones de conservación de la posesión), art. 965 (derecho a ser indemnizado) y art. 969 (prueba de la posesión por hechos positivos). COGEP: arts. 11.2, 120 a 123, 146, 332.2 y 333.",
    prueba=[
        "Documental: escritura e inscripción de la finca; acta de la diligencia preparatoria n.º [número]; fotografías fechadas de la obra y de los cultivos destruidos; facturas de compra de las plantas de café.",
        "Testimonios de [nombre] y [nombre], vecinos, sobre mi posesión desde 2009 y el inicio de la obra.",
        "Pericial: levantamiento topográfico del perito [nombre], acreditado por el Consejo de la Judicatura, que ubique la franja ocupada.",
        "Inspección judicial del predio y de la obra (COGEP, art. 228).",
    ],
    acceso="No lo solicito: la prueba está en mi poder o consta en la diligencia preparatoria.",
    pretension="Que en sentencia se prohíba al demandado continuar la obra en el suelo que poseo; que se ordene demoler, a su costa, lo construido dentro de la franja de 60 m²; y que se lo condene a pagar USD 650,00 por los daños y las costas procesales.",
    cuantia="USD 1.550,00: valor de la franja (USD 900,00) más los daños (USD 650,00) (COGEP, art. 144.2).",
    procedimiento="Sumario (COGEP, art. 332.2). No cabe reformar la demanda (art. 333.1).",
    extras=[("Inscripción de la demanda", "Solicito que se inscriba esta demanda en el Registro de la Propiedad del cantón Loja antes de la citación, por versar sobre la posesión de un inmueble (COGEP, art. 146).")],
    firmas="Recibiré notificaciones en el casillero electrónico [correo] de mi defensor.",
    especiales="La acción se propone dentro del año siguiente al inicio de la obra (Código Civil, art. 964).",
    firma_linea="Manuel Antonio Ludeña Aguirre, actor            Abg. [nombre], matrícula n.º [número]",
)

INTRO_B = [
    "Para este portafolio elegí dos conflictos entre vecinos que, aunque parecidos a primera vista, siguen caminos procesales distintos. En el primero, las filtraciones de un departamento dañan el de abajo y la propietaria afectada pide una indemnización; en el segundo, un vecino construye un cerramiento dentro del terreno que otro posee. El primero va al ordinario y el segundo al sumario, y el análisis muestra por qué.",
    "Los casos son hipotéticos, como permite el anuncio docente del 5 de diciembre, y el documento sigue el orden de la sección Producto de la guía.",
]
DET_B = [
    "Para decidir el procedimiento hago dos preguntas. Primero: ¿la pretensión está en la lista del art. 332 o en otro procedimiento especial? Si la respuesta es sí, va al sumario o al procedimiento especial correspondiente. Segundo: si no lo está, se aplica la regla residual del art. 289 y va al ordinario.",
    "La indemnización por filtraciones (caso 1) no está en el art. 332 ni tiene otro trámite: es ordinario. Ramírez Romero (2015) explica que el ordinario recoge los procesos de conocimiento y toda pretensión que no tenga otro procedimiento de tramitación (p. 27). La acción de obra nueva (caso 2) sí está nombrada en el art. 332.2, junto con las acciones posesorias especiales: es sumario. Proponerla por la vía ordinaria permitiría al demandado alegar la inadecuación del procedimiento como excepción previa (art. 153.4).",
]
ARG_B = [
    "**Las filtraciones: un conflicto que necesita tiempo para probarse.** El debate central del caso 1 es técnico: de dónde vino el agua, desde cuándo y cuánto cuesta reparar. Eso requiere un perito, una inspección de dos departamentos y testigos. El ordinario permite ordenar esa prueba en la audiencia preliminar, donde el juez sanea el proceso, intenta la conciliación y decide qué pruebas admite (art. 294), para practicarlas después en la audiencia de juicio (art. 297). Ramírez Romero (2015) destaca que la audiencia preliminar es la etapa más importante del proceso, porque concentra el saneamiento, la conciliación y la depuración de la prueba (p. 25). Con dos demandados que pueden defenderse por separado (art. 52), esa depuración previa ayuda a que el juicio no se disperse.",
    "**La obra nueva: un conflicto que no puede esperar.** En el caso 2, cada semana que pasa el cerramiento avanza. La ley responde con un procedimiento concentrado: 15 días para contestar y una audiencia única dentro de los 30 días siguientes (art. 333). La diligencia preparatoria cumple aquí un papel decisivo, porque fijó el estado de la obra antes de que siguiera creciendo. A cambio, el actor no puede reformar la demanda (art. 333.1), por lo que la franja y su ubicación debían quedar precisadas desde el primer escrito con el apoyo del levantamiento topográfico.",
    "**Conclusión de la comparación.** El ordinario reparte el proceso en dos audiencias y da más margen a las partes (reforma, reconvención amplia, más tiempo para contestar); el sumario concentra todo en una audiencia y reduce los términos. Ramírez Romero (2015) lo resume al señalar que el ordinario tiene dos audiencias y el sumario una sola dividida en dos fases (p. 79). La elección no depende del abogado sino de la ley, pero el abogado debe preparar la demanda de forma distinta según el camino que la ley le impone.",
]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    base = "APE - Portafolio juridico procedimiento ordinario y sumario - Unidad2 - "
    armar([CASO_A1, CASO_A2], [DEM_A1, DEM_A2], MATRIZ_A, [3.2, 7.4, 7.4, 8.6], DET_A, ARG_A, INTRO_A, base + "A.docx")
    armar([CASO_B1, CASO_B2], [DEM_B1, DEM_B2], MATRIZ_B, [4.0, 8.0, 8.0, 6.6], DET_B, ARG_B, INTRO_B, base + "B.docx")
