# APE Medicina Legal, unidad 2: ficha de análisis de caso (violación de una adolescente de 14 años; defensa por transferencia de ADN).
# Sigue el formato de la ficha del docente (ítem | respuesta). Versiones A (prosa) y B (respuesta + fundamento + aplicación).
# Uso: python -I generar_ape.py <carpeta_salida>
import os, sys
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docx_util import *
from docx_util import _runs, _sombra

OUT = sys.argv[1]

PREGUNTAS = [
    "Delito investigado:",
    "Considera que, ¿en este caso es necesario realizar un análisis toxicológico de la víctima? Justifique su respuesta.",
    "¿Es importante para la investigación del delito el hecho que la víctima no se haya cambiado de ropa ni se bañó? Justifique su respuesta.",
    "Indique el procedimiento que se debe realizar con las prendas de vestir en este tipo de investigaciones.",
    "En este caso en particular, ¿es correcto el procedimiento desarrollado con las prendas de vestir? Justifique su respuesta.",
    "¿Por qué es importante la toma de muestras durante el examen médico legal?",
    "Indique si el número de hisopados tomados en este caso es el adecuado. Justifique su respuesta.",
    "¿Las cavidades en las cuales se tomaron los hisopados son suficientes para realizar estudios completos de laboratorio?",
    "¿Cómo se denomina al documento que permite garantizar la trazabilidad de los elementos tomados durante el examen medicolegal y su posterior traslado a los laboratorios correspondientes?",
    "¿Es función del médico legista el estudio de las sábanas, restos de papel higiénico y prendas de vestir recabadas en el lugar de los hechos?",
    "¿Es competencia del médico legista realizar las pruebas genéticas a partir de los elementos biológicos que recabó en el análisis físico de la víctima?",
    "Realice un breve análisis de la teoría del caso presentada por la defensa del sospechoso.",
]

BIBLIO = [
    "Asamblea Nacional. (2014). *Código Orgánico Integral Penal*. Registro Oficial Suplemento 180 (texto consultado con reformas a febrero de 2021, Lexis Finder).",
    "Basile, A. A. (2023). *Tratado de medicina legal para médicos y abogados*. Cathedra Jurídica.",
    "Fiscalía General del Estado. (2014). Resolución No. 073-FGE-2014: Manuales, protocolos, instructivos y formatos del Sistema Especializado Integral de Investigación, Medicina Legal y Ciencias Forenses. *Registro Oficial Suplemento 318*, 25 de agosto de 2014.",
]


def celda(c, texto, size=10, bold=False, fondo=None):
    """Llena una celda con varios párrafos separados por \\n."""
    c.paragraphs[0].text = ""
    for i, trozo in enumerate(texto.split("\n")):
        p = c.paragraphs[0] if i == 0 else c.add_paragraph()
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.08
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT if bold else WD_ALIGN_PARAGRAPH.JUSTIFY
        _runs(p, trozo, size)
        if bold:
            for r in p.runs:
                r.bold = True
    if fondo:
        _sombra(c, fondo)


def ficha(d, respuestas):
    t = d.add_table(rows=2 + len(PREGUNTAS), cols=2)
    t.style = "Table Grid"
    t.autofit = False
    anchos = (Cm(5.2), Cm(10.8))
    m = t.cell(0, 0).merge(t.cell(0, 1))
    celda(m, "Ficha de análisis de caso.", 11, True, "1F3A5A")
    for r in m.paragraphs[0].runs:
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    m.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
    celda(t.cell(1, 0), "Ítem", 10.5, True, "D9E2EC")
    celda(t.cell(1, 1), "Respuesta.", 10.5, True, "D9E2EC")
    for i, (q, a) in enumerate(zip(PREGUNTAS, respuestas)):
        celda(t.cell(i + 2, 0), q, 10, True, "F2F5F9")
        celda(t.cell(i + 2, 1), a, 10)
    for row in t.rows:
        for j, c in enumerate(row.cells):
            c.width = anchos[j]
    d.add_paragraph()


def encabezado(d, version_titulo):
    par(d, "FICHA DE ANÁLISIS DE CASO. APE Unidad 2.", "c", 14, after=2).runs[0].bold = True
    par(d, version_titulo, "c", 11, after=8, color="555555")
    par(d, f"**Estudiante:** {ESTUDIANTE}", "l", after=0)
    par(d, "Carrera de Derecho, cuarto ciclo, paralelo D. Universidad Nacional de Loja, Unidad de Educación a Distancia", "l", after=0)
    par(d, f"Medicina Legal, unidad 2: medicina forense sexológica. Docente: {DOCENTE}", "l", after=0)
    par(d, "Tema: pericias forenses en delitos sexuales. Fecha: diciembre de 2026", "l", after=8)
    par(d, "**Bibliografía.**", "l", after=2)
    for r in sorted(BIBLIO):
        p = par(d, r, "l", 10, after=2)
        p.paragraph_format.left_indent = Cm(1.0)
        p.paragraph_format.first_line_indent = Cm(-1.0)
    d.add_paragraph()


def cierre(d, conclusiones, recomendaciones):
    titulo(d, "Conclusiones", 2)
    viñetas(d, conclusiones)
    titulo(d, "Recomendaciones", 2)
    viñetas(d, recomendaciones)
    par(d, "Nota: las páginas de la Resolución 073-FGE-2014 corresponden a la numeración del Registro Oficial Suplemento 318 (protocolo de peritaje en delitos sexuales, pp. 119-128, e instrucciones del kit, pp. 152-154). Basile describe la legislación argentina en las pp. 579-585; para la tipificación usé el COIP. Los hechos que el caso no menciona (por ejemplo, si se llenó la cadena de custodia o si se hizo un examen toxicológico) se tratan como no realizados o no informados, y así lo indico en cada respuesta.", size=9.5, before=8)
    par(d, "Uso de herramientas digitales: para ordenar la ficha y redactar el borrador usé un asistente de inteligencia artificial (Claude, de Anthropic). Comprobé las citas contra la Resolución 073-FGE-2014, el texto de Basile y el COIP, y revisé el contenido antes de entregarlo.", size=9.5)


# =================================================================================== VERSIÓN A (prosa)
RESP_A = [
    # 1
    "Violación incestuosa, tipificada en el art. 171.1 del COIP, que remite al delito de violación del art. 171: el presunto agresor es el padre de la víctima, es decir, su ascendiente, y por eso la pena es el máximo previsto en el art. 171 (22 años).\n"
    "Hay un detalle que conviene precisar. La víctima tiene 14 años, de modo que no encaja en el numeral 3 del art. 171 («menor de catorce años»). La acusación tendrá que acreditar el numeral 1 (víctima privada del sentido, si la bebida que le dio el padre le alteró la conciencia) o el numeral 2 (violencia, amenaza o intimidación). En cualquier caso, el consentimiento de una persona menor de 18 años es irrelevante (art. 175.5), y el juez debe suspender la patria potestad del procesado como medida cautelar (art. 175.2).",
    # 2
    "Sí. La adolescente relató que la noche anterior su padre le dio de beber algo que la hizo sentir mal, y a la mañana siguiente despertó con fuerte dolor en la zona íntima. Eso hace pensar en una sustancia que pudo anular su capacidad de resistir.\n"
    "El protocolo de la Fiscalía ordena tomar muestras de orina y sangre, rotuladas para análisis toxicológico, cuando la víctima presenta signos de alteración psicopatológica, y permite hacer un screening de drogas (Fiscalía General del Estado [FGE], 2014, p. 153). Además, la sangre y la orina deben mantenerse refrigeradas entre 4 °C y 8 °C, máximo 96 horas (p. 128).\n"
    "La prueba tiene también un efecto jurídico: como la víctima no es menor de 14 años, demostrar que estaba privada del sentido es una de las vías para encuadrar el hecho en el numeral 1 del art. 171 del COIP. Como las sustancias se eliminan con el paso de las horas, la muestra debía tomarse en ese primer examen. El caso no dice que se haya tomado, y esa es una omisión.",
    # 3
    "Sí, y mucho. El cuerpo y la ropa de la víctima son el soporte de los vestigios biológicos del agresor: semen, células epiteliales, pelos. Por eso el kit de peritaje ordena preguntar, antes de empezar, si la víctima se cambió de ropa, se bañó o se lavó alguna parte del cuerpo (FGE, 2014, p. 152), y le prohíbe ir al baño durante todo el examen.\n"
    "Basile (2023) explica que la presencia de esperma en la vagina o el ano es signo de certeza de coito completo y permite investigar el ADN que identifica al agresor (pp. 591, 593), y que la ropa de la víctima puede tener manchas de semen o de sangre (p. 594). Si se hubiera bañado o cambiado, gran parte de esa evidencia se habría perdido. En este caso, que no lo hiciera es lo que permitió obtener el perfil genético masculino del hisopado vaginal.",
    # 4
    "El kit de delitos sexuales de la Fiscalía fija esta secuencia (FGE, 2014, pp. 152-154):\n"
    "1) Se coloca un pliego de papel blanco en el piso donde la víctima se va a desvestir, para que caiga allí cualquier vestigio.\n"
    "2) Se toma una primera fotografía con los datos del caso, el perito, la fecha y la hora, y luego una frontal y otra de cuerpo entero, que muestran el estado de las prendas.\n"
    "3) La víctima se desviste lentamente y por partes: primero extremidades superiores y tronco, luego la parte inferior (calzado, medias, pantalón) y al final la ropa interior.\n"
    "4) Cada prenda y cada accesorio van en una funda de papel de evidencia distinta, y se fotografía cada prenda.\n"
    "5) Las prendas se doblan una a una, protegiendo la muestra, y se secan a la sombra (p. 123).\n"
    "6) Las fundas se cierran, se sellan con cinta de seguridad, se lacran con la firma del perito y llevan el sello de cadena de custodia; el pliego de papel también se dobla y se embala.\n"
    "7) Las evidencias se entregan a la Policía Judicial mediante cadena de custodia (p. 154).",
    # 5
    "No. El perito puso todas las prendas de la víctima en una sola bolsa. El protocolo exige una funda de papel distinta para cada prenda (FGE, 2014, p. 152). Al juntarlas, los fluidos y las células de una prenda pueden pasar a otra (contaminación cruzada), y ya no se puede saber en qué prenda estaba cada mancha. El caso tampoco menciona el papel en el piso, las fotografías de cada prenda ni el secado a la sombra.\n"
    "El error pesa más en este caso porque la defensa basa su teoría precisamente en la transferencia de ADN. Una bolsa con todas las prendas mezcladas le da un argumento para decir que cualquier hallazgo en la ropa pudo venir de otra prenda o de otra superficie. No anula por sí solo el resultado del hisopado vaginal, que se tomó por separado, pero resta valor probatorio a la ropa.",
    # 6
    "Porque permite pasar del relato de la víctima a una prueba científica. Las muestras sirven para dos cosas: demostrar la materialidad del hecho (que hubo acceso carnal) y vincular a una persona concreta. Basile (2023) destaca que en el esperma hallado en las cavidades de la víctima se puede investigar el ADN y los marcadores biológicos que identifican con precisión al agresor (p. 591).\n"
    "Además, muchas de estas evidencias desaparecen rápido: el kit solo se usa en casos flagrantes y hasta 72 horas después del hecho (FGE, 2014, p. 152). Por eso el COIP obliga a conservar los elementos encontrados y entregarlos de inmediato al Sistema especializado integral de investigación, de medicina legal y ciencias forenses (art. 463), y prohíbe repetir el examen salvo que sea imprescindible, para no revictimizar. Si las muestras no se toman bien en ese único examen, no hay otra oportunidad.",
    # 7
    "No. Se tomó un hisopado del canal vaginal y uno del canal anal. El protocolo pide dos hisopados del canal vaginal, de preferencia del fondo de saco vaginal posterior, y uno del canal anal (FGE, 2014, p. 153). El hisopado anal cumple el mínimo; el vaginal no.\n"
    "En la tutoría de la semana 9, el docente recomendó tomar al menos tres hisopados por zona, porque cada análisis consume muestra: uno para la proteína P30 (que confirma la presencia de semen), otro para buscar espermatozoides y otro para obtener el perfil genético. En este caso todo el resultado de ADN salió del único hisopado vaginal. Si la defensa pide una contrapericia o si el laboratorio necesita repetir el análisis para separar perfiles, puede no quedar muestra suficiente.",
    # 8
    "No. Además del canal vaginal y el anal, el protocolo manda tomar muestras de (FGE, 2014, pp. 152-153):\n"
    "a) la cavidad oral, mediante un enjuague con solución salina recogido en un frasco;\n"
    "b) zonas superficiales sin entrar en cavidades: vulva, pliegues anales y vertientes glúteas;\n"
    "c) si hay luces forenses y vestigios: cara interna de los muslos, ingles, glúteos, senos, cuello y lugares de posible eyaculación;\n"
    "d) barrido del vello púbico y del cabello, y limpieza de uñas sobre papel;\n"
    "e) una gota de sangre de la víctima en papel FTA, que sirve como perfil de referencia para separar su ADN del ADN de otras personas en las muestras.\n"
    "A eso se suman la sangre y la orina para el análisis toxicológico. Con solo dos hisopados, el laboratorio no puede hacer un estudio completo, y en este caso la muestra de referencia de la víctima y la toxicología eran especialmente necesarias.",
    # 9
    "Se denomina **cadena de custodia**, y se documenta en el formulario o boleta de cadena de custodia. El art. 456 del COIP la define como el conjunto de registros que garantizan la autenticidad de los elementos de prueba y acreditan su identidad y estado original, las personas que intervienen en su recolección, envío, manejo, análisis y conservación, y los cambios hechos por cada custodio. Empieza donde se obtiene el elemento y termina por orden de autoridad competente.\n"
    "El protocolo de la Fiscalía exige registrar las muestras en las boletas de cadena de custodia (FGE, 2014, p. 123) y colocar el sello de cadena de custodia en cada funda lacrada (p. 153). En el caso se dice que las muestras se entregaron de inmediato a la Policía Judicial, pero no se menciona el formulario; si no se llenó, la defensa podrá cuestionar que el hisopado analizado sea el mismo que se tomó a la víctima.",
    # 10
    "No. El médico legista examina a la persona (la víctima) y toma las muestras de su cuerpo y de la ropa que lleva puesta. Las sábanas, el papel higiénico y las prendas halladas en la casa del sospechoso se recogen en el reconocimiento del lugar de los hechos, que dirige el fiscal con el personal del Sistema especializado integral (COIP, art. 460); esas evidencias entran en cadena de custodia (art. 460.5) y se analizan en los laboratorios de criminalística y genética.\n"
    "El protocolo lo confirma: las unidades de medicina legal hacen los peritajes médico-legales de las víctimas (FGE, 2014, p. 126), y el análisis de muestras lo hace el perito de laboratorio designado por turno (p. 124). El médico legista recibe después una copia de esos resultados para complementar sus conclusiones si hace falta.",
    # 11
    "No. Al médico legista le corresponde identificar, tomar, embalar, rotular, conservar y enviar las muestras al laboratorio respetando la cadena de custodia (FGE, 2014, p. 123), y llenar la hoja de pedido de exámenes con los análisis que solicita (p. 154).\n"
    "Las pruebas genéticas las realiza el laboratorio de ADN o el centro de investigación forense: su coordinador designa por turno al perito que hace el análisis, y ese perito emite su propio informe al fiscal (FGE, 2014, p. 124). Cuando llegan los resultados, el médico legista hace una ampliación o alcance de su informe pericial (p. 154). Cada perito, además, debe estar acreditado por el Consejo de la Judicatura en su especialidad (COIP, art. 511).",
    # 12
    "La defensa sostiene que el ADN del padre estaba en sus sábanas y que el novio de la adolescente lo arrastró hasta la vagina de ella durante una relación sexual en esa cama. Es una teoría de transferencia secundaria, y tiene puntos débiles serios:\n"
    "a) La muestra positiva no viene de las sábanas, sino del canal vaginal. Que el ADN del padre aparezca en su propia cama no prueba nada, porque es su cama. Lo que hay que explicar es por qué su perfil está dentro de la vagina de su hija.\n"
    "b) Si la transferencia hubiera ocurrido como dice la defensa, lo esperable sería una mezcla con predominio del perfil del novio, que fue quien tuvo el contacto directo. El informe reporta un perfil masculino que coincide con el del sospechoso, y no menciona un segundo perfil.\n"
    "c) Un arrastre por contacto con una tela transporta muy poca cantidad de material; un perfil completo dentro de la cavidad vaginal es más compatible con un depósito directo, sobre todo si la muestra contiene semen.\n"
    "d) La teoría se apoya en la vida sexual previa de la víctima. El art. 175.4 del COIP dice que ese comportamiento no se considera dentro del proceso, aunque la defensa podría argumentar que no lo usa para juzgar a la víctima, sino para explicar el origen del ADN; esa discusión la resolverá el juez.\n"
    "e) Hay otros indicios: el relato de la adolescente, el dolor genital al despertar, la bebida que la hizo sentir mal y los signos que pudo encontrar el examen (Basile, 2023, pp. 591-593).\n"
    "La teoría sí aprovecha las fallas del procedimiento: un solo hisopado vaginal, prendas juntas en una bolsa y ninguna muestra de referencia del novio. Por eso, aunque no destruye la prueba de cargo, obliga a la Fiscalía a reforzarla.",
]

CONCL_A = [
    "El hecho encaja en la violación incestuosa (COIP, art. 171.1). Como la víctima tiene 14 años, la Fiscalía debe probar la privación de sentido o la violencia (art. 171, numerales 1 y 2), y para eso el análisis toxicológico era clave.",
    "La víctima conservó la evidencia al no bañarse ni cambiarse, y gracias a eso se obtuvo un perfil genético del hisopado vaginal.",
    "El examen no cumplió el protocolo de la Resolución 073-FGE-2014 en tres puntos: prendas en una sola bolsa, un solo hisopado vaginal y ausencia de muestras oral, superficiales, de uñas, de referencia y toxicológicas.",
    "La teoría de la transferencia es poco plausible frente a un perfil único hallado dentro del canal vaginal, pero las fallas del procedimiento le dan a la defensa margen para cuestionar la prueba.",
]
RECOM_A = [
    "Tomar una muestra de referencia del novio y pedir al laboratorio que informe si el hisopado vaginal tiene uno o varios perfiles y si el material proviene de semen (P30 y espermatozoides).",
    "Analizar las sábanas y prendas del lugar de los hechos por separado, para ver si contienen o no el perfil del novio y en qué cantidad.",
    "Verificar en el expediente los formularios de cadena de custodia del hisopado y de las prendas, desde la toma hasta el laboratorio.",
    "Recibir el testimonio de la adolescente en cámara de Gesell y la valoración psicológica forense, evitando repetir exámenes que la revictimicen (COIP, art. 463).",
    "En futuros peritajes, seguir el kit de delitos sexuales: una funda de papel por prenda, al menos dos hisopados vaginales y muestras toxicológicas cuando la víctima refiere haber ingerido una sustancia.",
]

# =================================================================================== VERSIÓN B (respuesta, fundamento, aplicación)
def rb(resp, fund, caso):
    return f"**Respuesta:** {resp}\n**Fundamento:** {fund}\n**En el caso:** {caso}"


RESP_B = [
    rb("violación incestuosa (COIP, art. 171.1, en relación con el art. 171).",
       "el art. 171.1 sanciona con el máximo de la pena de la violación (22 años) a quien viole a un ascendiente, descendiente o colateral hasta el cuarto grado de consanguinidad. El art. 175.5 declara irrelevante el consentimiento de las personas menores de 18 años, y el art. 175.2 obliga a suspender la patria potestad del agresor como medida cautelar.",
       "el sospechoso es el padre. Como la adolescente tiene 14 años y no es «menor de catorce», no se aplica el numeral 3 del art. 171; la Fiscalía deberá probar que estaba privada del sentido por la sustancia que bebió (numeral 1) o que hubo violencia o intimidación (numeral 2)."),
    rb("sí, es necesario.",
       "el kit de la Fiscalía indica tomar muestras de orina y sangre rotuladas para análisis toxicológico si la víctima presenta signos de alteración psicopatológica, y hacer un screening de drogas si hace falta (Fiscalía General del Estado [FGE], 2014, p. 153). Estas muestras se conservan refrigeradas entre 4 °C y 8 °C, por un máximo de 96 horas (p. 128).",
       "la víctima dice que su padre le dio de beber algo que la hizo sentir mal. Detectar un depresor o un sedante probaría la privación del sentido del art. 171, numeral 1, que es una de las vías de tipificación disponibles por su edad. Como las sustancias se eliminan con el tiempo, debía tomarse en el primer examen; el caso no lo menciona."),
    rb("sí, es muy importante.",
       "el kit ordena preguntar a la víctima si se cambió de ropa, se bañó o se lavó, y le impide ir al baño durante el examen (FGE, 2014, p. 152). Basile (2023) explica que el esperma en la vagina o el ano es signo de certeza de coito completo y permite investigar el ADN del agresor (pp. 591, 593); también señala que la ropa puede conservar manchas de semen, sangre o barro del lugar (p. 594).",
       "gracias a que la adolescente no se bañó ni se cambió, el hisopado vaginal conservó material suficiente para obtener un perfil genético masculino."),
    rb("desvestir a la víctima por partes y embalar cada prenda por separado, en papel.",
       "según el kit de la Fiscalía (FGE, 2014, pp. 123, 152-154): (1) pliego de papel blanco en el piso; (2) fotografía de identificación del caso, frontal y de cuerpo entero; (3) retiro de prendas en orden: parte superior, parte inferior y ropa interior; (4) una funda de papel de evidencia para cada prenda o accesorio, con su fotografía; (5) doblar cada prenda y secarla a la sombra; (6) cerrar, sellar con cinta, lacrar con la firma del perito y colocar el sello de cadena de custodia; (7) entregar a la Policía Judicial con cadena de custodia.",
       "el orden y la separación evitan que un vestigio pase de una prenda a otra o se pierda al quitarse la ropa, como explicó el docente en la tutoría de la semana 9."),
    rb("no.",
       "el protocolo exige una funda de papel distinta para cada prenda (FGE, 2014, p. 152), además del papel en el piso, las fotografías y el secado a la sombra (p. 123).",
       "el perito metió toda la ropa en una sola bolsa. Eso permite la contaminación cruzada y quita la posibilidad de saber de qué prenda proviene cada mancha. Como la defensa alega justamente una transferencia de ADN, este error le da un argumento; no invalida el hisopado vaginal, que se tomó aparte, pero debilita la prueba de la ropa."),
    rb("porque es lo que vincula el hecho con una persona concreta.",
       "Basile (2023) indica que en el esperma hallado en las cavidades de la víctima se investiga el ADN y los marcadores biológicos que permiten la identificación precisa del agresor (p. 591). El COIP obliga a conservar estos elementos y entregarlos de inmediato al Sistema especializado integral, y prohíbe repetir el examen salvo que sea imprescindible (art. 463). El kit solo se usa hasta 72 horas después del hecho (FGE, 2014, p. 152).",
       "sin la muestra vaginal solo habría existido el relato de la adolescente frente a la negativa del padre. La muestra aportó el dato objetivo: un perfil masculino que coincide con el del sospechoso. Como el docente recordó en clase, el semen por sí solo prueba penetración, no la falta de consentimiento; por eso debe valorarse junto con los demás indicios."),
    rb("no es adecuado.",
       "el protocolo pide dos hisopados del canal vaginal (de preferencia del fondo de saco posterior) y uno del canal anal (FGE, 2014, p. 153). El docente recomendó en la tutoría de la semana 9 al menos tres por zona, porque cada prueba consume muestra: P30, búsqueda de espermatozoides y perfil genético.",
       "se tomó un solo hisopado vaginal: está por debajo del mínimo. El anal cumple. Todo el resultado de ADN depende de ese único hisopado, y puede no quedar muestra para una contrapericia o para separar perfiles si la defensa lo pide."),
    rb("no son suficientes.",
       "además de los canales vaginal y anal, el kit incluye (FGE, 2014, pp. 152-153): enjuague de la cavidad oral; hisopado superficial de vulva, pliegues anales y vertientes glúteas; zonas paragenitales con luces forenses (muslos, ingles, glúteos, senos, cuello); barrido de vello púbico y cabello; limpieza de uñas; sangre de la víctima en papel FTA como referencia genética; y sangre y orina si hay alteración psicopatológica.",
       "faltan al menos la muestra oral, las superficiales, las uñas, la muestra de referencia de la víctima y la toxicología. La referencia de la víctima es necesaria para que el laboratorio pueda separar su ADN del ADN masculino en una muestra mezclada."),
    rb("cadena de custodia (formulario o boleta de cadena de custodia).",
       "el art. 456 del COIP la define como el registro que garantiza la autenticidad de los elementos de prueba, su identidad y estado original, quiénes intervienen en su recolección, envío, manejo, análisis y conservación, y los cambios hechos por cada custodio. El protocolo exige las boletas de cadena de custodia (FGE, 2014, p. 123) y el sello de cadena de custodia en cada funda lacrada (p. 153).",
       "el caso dice que las muestras se entregaron de inmediato a la Policía Judicial, pero no menciona el formulario. Sin él, la defensa puede alegar que no hay certeza de que el hisopado analizado sea el mismo que se tomó a la víctima."),
    rb("no.",
       "el médico legista examina a la víctima (FGE, 2014, p. 126). Los objetos del lugar de los hechos se recogen en el reconocimiento que dirige el fiscal con el personal del Sistema especializado integral, y entran en cadena de custodia (COIP, art. 460 y 460.5). Su análisis lo hace el perito de laboratorio designado por turno (FGE, 2014, p. 124).",
       "las sábanas, el papel higiénico y la ropa encontrados en la cama del sospechoso deben ir a los laboratorios de criminalística y genética. El médico legista recibirá una copia de esos resultados para completar sus conclusiones si hace falta."),
    rb("no.",
       "el médico legista toma, embala, rotula y envía las muestras con cadena de custodia, y llena la hoja de pedido de exámenes (FGE, 2014, pp. 123, 154). El análisis genético lo hace el perito del laboratorio de ADN o del centro de investigación forense, que emite su propio informe al fiscal (p. 124). Todo perito debe estar acreditado por el Consejo de la Judicatura en su especialidad (COIP, art. 511).",
       "el informe de ADN fue elaborado por el laboratorio. El médico legista, al recibir ese resultado, debe hacer una ampliación o alcance de su informe pericial (FGE, 2014, p. 154)."),
    "**Lo que plantea la defensa:** el ADN del padre estaba en sus sábanas y el novio de la adolescente lo arrastró hasta la vagina de ella al tener relaciones en esa cama (transferencia secundaria).\n"
    "**Por qué es débil:**\n"
    "- El ADN que incrimina no está en las sábanas, sino dentro del canal vaginal. Que el perfil del padre esté en su propia cama es normal y no explica nada.\n"
    "- Una transferencia por contacto con tela deja poca cantidad de material. Un perfil completo dentro de la cavidad vaginal es más compatible con un depósito directo, sobre todo si se confirma que proviene de semen.\n"
    "- Si el novio hubiera arrastrado el ADN, el perfil esperable sería una mezcla con predominio del novio. El informe habla de un perfil masculino que coincide con el sospechoso.\n"
    "- El relato de la víctima, el dolor genital al despertar y la bebida que la hizo sentir mal apuntan en la misma dirección. A esos indicios se suman los signos genitales y paragenitales que el examen pudo registrar (Basile, 2023, pp. 591-593).\n"
    "- La teoría se basa en la conducta sexual previa de la víctima, que según el art. 175.4 del COIP no se considera en el proceso. La defensa puede responder que solo la usa para explicar el origen del ADN; el juez decidirá si la admite.\n"
    "**Lo que la defensa sí aprovecha:** un solo hisopado vaginal, ropa mezclada en una bolsa, ninguna muestra de referencia del novio y falta de toxicología.\n"
    "**Mi valoración:** la teoría es poco probable, pero no puede descartarse sin las pruebas que faltan. La Fiscalía debe pedir la comparación con el perfil del novio y la confirmación de que el material es semen.",
]

CONCL_B = [
    "Delito: violación incestuosa (COIP, art. 171.1). La edad de 14 años obliga a probar el numeral 1 o 2 del art. 171, y por eso la toxicología era necesaria.",
    "Lo que se hizo bien: preguntar si la víctima se había bañado o cambiado, tomar hisopados vaginal y anal, entregar las muestras de inmediato y recoger evidencias en el lugar de los hechos.",
    "Lo que no siguió el protocolo de la Resolución 073-FGE-2014: ropa en una sola bolsa, un solo hisopado vaginal, ninguna muestra oral, superficial, de uñas, de referencia ni toxicológica, y no consta la cadena de custodia.",
    "La teoría de la transferencia es débil frente a un perfil único dentro del canal vaginal, pero esas omisiones le dan espacio a la defensa.",
]
RECOM_B = [
    "Para la Fiscalía: obtener el perfil del novio, pedir al laboratorio que precise si hay uno o varios perfiles y si proviene de semen, y analizar por separado las sábanas y el papel higiénico.",
    "Para la acusación particular: revisar los formularios de cadena de custodia y pedir el testimonio anticipado de la adolescente en cámara de Gesell, con valoración psicológica forense.",
    "Para el perito: aplicar el kit de delitos sexuales completo (fundas individuales, al menos dos hisopados vaginales, muestras toxicológicas y de referencia) y hacer la ampliación del informe cuando lleguen los resultados del laboratorio.",
]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for v, sub, resp, con, rec in (("A", "Versión A", RESP_A, CONCL_A, RECOM_A), ("B", "Versión B", RESP_B, CONCL_B, RECOM_B)):
        d = nuevo_doc(); numeracion_paginas(d)
        encabezado(d, "Caso: violación de una adolescente de 14 años por su padre; defensa por transferencia de ADN")
        ficha(d, resp)
        cierre(d, con, rec)
        n = sum(len(x.replace("*", "").split()) for x in resp)
        p = os.path.join(OUT, f"APE - Ficha de analisis de caso delitos sexuales - Unidad2 - {v}.docx")
        d.save(p)
        print(v, "palabras en respuestas:", n, os.path.basename(p))
