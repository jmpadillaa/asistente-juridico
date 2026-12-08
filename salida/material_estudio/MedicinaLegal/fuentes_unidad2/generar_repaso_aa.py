# Hoja de repaso para el test del AA de Medicina Legal, unidad 2 (obstetricia y pediatría médico-legal).
# Fuentes: Basile, págs. 605-607, 614-615 y 625-642 (escaneado, leído con OCR); COIP arts. 147-150; diapositiva y clase de la semana 10.
# No es un entregable: es material de estudio personal. Uso: python -I generar_repaso_aa.py <carpeta_salida>
import os, sys
from docx.shared import Pt, RGBColor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docx_util import *

OUT = sys.argv[1]
d = nuevo_doc()

p = par(d, "Medicina Legal · Unidad 2 · Repaso para el test del AA", "c", 15, after=2)
p.runs[0].bold = True
par(d, "Obstetricia y pediatría médico-legal (Basile, págs. 605-607, 614-615 y 625-642; COIP, arts. 147-150)", "c", 10.5, after=4)
par(d, "El test está en el EVA hasta el domingo 13 de diciembre. El docente dijo en la semana 10 que la evaluación de fin de unidad "
       "(14, 15 o 16 de diciembre; probablemente el lunes 14 a las 20:00, sin confirmar) se tomará de la diapositiva del aborto: "
       "aspecto jurídico y aspecto médico forense. Esta hoja sirve para las dos cosas.", "j", 9.5, after=8, color="555555")

# 1
titulo(d, "1. El aborto: conceptos", 1)
tabla(d, [
    ["Concepto", "Qué dice Basile (pág.)"],
    ["Aborto (obstétrico)", "Interrupción del embarazo con muerte del producto de la concepción **antes de los 180 días** de gestación. Desde el sexto mes la obstetricia ya no habla de aborto espontáneo sino de **parto prematuro** (605)."],
    ["Aborto criminal (médico-legal)", "Interrupción **dolosa** del embarazo con muerte del producto de la concepción **en cualquier momento de la gestación**, fuera de las eximentes legales (606)."],
    ["Alcance médico-legal", "Va desde la concepción (fecundación) hasta el nacimiento, sin importar si el feto podía vivir de forma autónoma (606)."],
    ["Requisito común", "La **muerte del producto** es condición *sine qua non*. No es aborto conservar óvulos o embriones en la reproducción asistida (606)."],
    ["Víctima", "El producto de la concepción con vida: huevo, embrión o feto (605)."],
    ["Aborto accidental", "Por causa tóxica o traumática ajena a la voluntad de la mujer o de terceros (incluido el acto médico que ignoraba el embarazo): no se pena, aunque cabe demanda civil por daños (605)."],
], [4.2, 11.8])

titulo(d, "Causas del aborto espontáneo o patológico (607)", 2)
viñetas(d, [
    "**Del producto de la concepción:** infecciones, malformaciones.",
    "**De los anexos ovulares** (amnios, corion, placenta): poli u oligohidramnios, mola hidatiforme, corioepitelioma, desprendimiento normoplacentario, placenta previa.",
    "**De la madre:** clínicas (infecciones virales del primer trimestre, cardiopatías, anemias, disendocrinias), obstétricas (prolapso, flexiones o torsiones uterinas, endometritis, fibromiomas, desgarros del cuello, embarazo ectópico) y tóxicas (medicamentos contraindicados, drogas, alcohol, tabaco).",
])

# 2
titulo(d, "2. COIP, artículos 147 a 150", 1)
tabla(d, [
    ["Art.", "Tipo", "Conducta", "Pena"],
    ["147", "Aborto con muerte", "Los medios usados para hacer abortar causan la **muerte de la mujer**; responde quien los aplicó o indicó.", "**7 a 10 años** si ella consintió; **13 a 16 años** si no consintió."],
    ["148", "Aborto no consentido", "Obligar, forzar o hacer abortar a una mujer que no consintió. Si los medios no tuvieron efecto: **tentativa**.", "**5 a 7 años**."],
    ["149", "Aborto consentido", "Inc. 1: quien hace abortar a la mujer que consintió. Inc. 2: la mujer que causa su aborto o permite que otro se lo cause.", "Tercero: **1 a 3 años**. Mujer: **6 meses a 2 años**."],
    ["150", "Aborto no punible", "Lo practica un **médico u otro profesional de la salud capacitado**, con consentimiento de la mujer (o de cónyuge, pareja, familiares íntimos o representante legal si ella no puede darlo), en dos casos: 1) para evitar un **peligro para la vida o salud** de la mujer que no pueda evitarse de otro modo; 2) embarazo **producto de violación**.", "No hay pena."],
], [1.2, 3.0, 7.8, 4.0], size=9)
par(d, "**Ojo con el art. 150 num. 2.** El texto original (y la copia del COIP de la carpeta, actualizada a febrero de 2021, y la diapositiva) "
       "dice «violación en una mujer que padezca de discapacidad mental». La Corte Constitucional, en la sentencia **34-19-IN/21** "
       "(28 de abril de 2021), declaró inconstitucional esa frase, de modo que hoy cubre a cualquier mujer o niña embarazada por violación. "
       "Después se dictó la Ley Orgánica que regula la interrupción voluntaria del embarazo para niñas, adolescentes y mujeres en caso de "
       "violación (2022), que fija plazos y requisitos. **No verifiqué el texto vigente de esa ley ni sus plazos en ninguna fuente de la carpeta**; "
       "si el test pregunta literalmente por el art. 150, lo más probable es que espere la redacción de la diapositiva, pero conviene saber el cambio.",
    "j", 9.5, after=6)
par(d, "**Cómo ayuda la medicina legal a investigar el aborto criminal** (diapositiva, semana 10):", "j", 10.5, after=2)
viñetas(d, [
    "Establecer si hubo **expulsión violenta** buscando lesiones en el endometrio y el cuello uterino por instrumental quirúrgico (Basile muestra desgarros y perforaciones del útero por cureta de Sims, fig. 58, pág. 606).",
    "Estudiar las **lesiones del cuerpo fetal** que delaten una expulsión violenta.",
    "Si el embarazo era de **poco tiempo**, puede no individualizarse el feto, porque se confunde con los restos; esos restos se analizan en laboratorio buscando medicamentos o sustancias abortivas.",
    "**Determinar el tiempo de embarazo** con estudios del feto y de la madre, para correlacionar todo.",
])

# 3
titulo(d, "3. Edad y talla fetal (614-615)", 1)
tabla(d, [
    ["Método", "Fórmula o dato"],
    ["Balthazard y Dervieux (talla)", "**Fémur:** diáfisis × 5,6 + 8 · **Tibia:** diáfisis × 6,5 + 8 · **Húmero:** diáfisis × 6,5 + 8 = talla en cm. El 8 son los cm del feto cuando empieza la osificación. Exactas **desde el tercer mes**."],
    ["Balthazard y Dervieux (edad)", "**Talla × 5,6 = edad del feto en días.**"],
    ["Método matemático", "Hasta el 5.º mes: mes × mes (1, 4, 9, 16, 25 cm). Desde el 6.º: mes × 5 (30, 35, 40 cm; **9.º mes = 45 cm**, feto de término)."],
    ["8.º mes", "Útero en los 2/3 inferiores del abdomen; feto de unos 40 cm; testículos en el anillo inguinal."],
    ["9.º mes", "Útero llega al apéndice xifoides y luego desciende (encaje); talla 45-50 cm; placenta de 500 g; testículos atraviesan los anillos inguinales."],
], [4.5, 11.5], size=9)
par(d, "Ejemplo: fémur de 7 cm → 7 × 5,6 + 8 = 47,2 cm de talla → 47,2 × 5,6 ≈ 264 días.", "j", 9.5, after=6)

# 4
titulo(d, "4. Pediatría médico-legal (625-629)", 1)
viñetas(d, [
    "**Síndrome de maltrato infantil (SMI):** injuria física o mental, abuso sexual o trato negligente a un menor, causado por quien lo cuida o custodia, que pone en peligro su salud y bienestar (Comité del Hospital de Niños «Ricardo Gutiérrez»). Formas: abuso físico, negligencia, abuso sexual y abuso emocional (626).",
    "El SMI es **subjetivo** cuando solo alerta al profesional sobre una posible existencia, y **objetivo** cuando los signos físicos lo hacen reconocible de inmediato (626).",
    "El **nacimiento** empieza con las primeras contracciones útiles del útero; otros autores lo limitan a la fase expulsiva (627).",
    "**Muerte violenta del recién nacido** (627-628): asfixias (sumersión, sofocación, oclusión oronasal, compresión tóraco-abdominal, estrangulación, ahorcadura, sepultamiento con vida), lesiones contusas (sobre todo en la cabeza; el puñetazo es lo más frecuente), incisas y punzantes, quemaduras (para hacer desaparecer el cadáver; se tamizan las cenizas y los canales de Havers distinguen hueso humano de animal), envenenamiento (raro) y exposición o abandono.",
    "En la estrangulación manual del recién nacido los hematomas digitales y los estigmas ungueales suelen estar en la **parte posterior** del cuello, por su pequeño perímetro. Los «falsos surcos» (pliegues naturales) nunca rodean todo el cuello ni tienen signos vitales.",
    "Recién nacido: no hay definición técnica; se habla de las 2 a 4 primeras semanas, o hasta la caída del cordón (criterio obstétrico), o de 7 a 30 días según autores (629).",
])

# 5
titulo(d, "5. Signos de madurez fetal y recién nacido normal (629-632)", 1)
tabla(d, [
    ["Signo", "Dato"],
    ["Talla y peso", "45-50 cm; unos 3.300 g en varones y algo menos en mujeres (normal 2.500-4.500 g)."],
    ["Perímetros", "Craneal 34 cm · torácico 31 cm · abdominal 37 cm."],
    ["Cordón umbilical", "Unos 80 cm; cae por momificación entre los **3 y 10 días**; fresco: blanco perlado, turgente."],
    ["Peso posnatal", "Baja un 10 % hasta el tercer día y se recupera al sexto."],
    ["Signo de **Béclard**", "Núcleo de osificación en la **epífisis distal del fémur** (unos 0,5 cm): el más destacado para afirmar feto de término."],
    ["Signo de **Billard**", "Cuatro alvéolos dentarios en el área de los incisivos inferiores (Beltrán: nunca menos de tres)."],
    ["Signo de Palma Scala y Bello", "Osificación de la corona del segundo molar temporal."],
    ["Piel", "Unto sebáceo (esmegma fetal), lanugo sobre todo en el tronco; descamación hacia el quinto día."],
    ["Peso de vísceras (orientativo)", "Pulmón derecho 30 g, izquierdo 25 g, corazón 15 g, cada riñón 11 g, hígado 100 g, encéfalo 350 g."],
], [4.5, 11.5], size=9)
par(d, "**Levantamiento del cadáver fetal:** buscar manchas de meconio o unto sebáceo (del feto) y de leche o loquios (de la madre, indican parto reciente). "
       "**Autopsia fetal:** completa; cráneo abierto con tijera por las fontanelas; incisión mentopubiana desviada a la izquierda cerca del ombligo (630).", "j", 9.5)

# 6
titulo(d, "6. Pruebas de vida extrauterina: docimasias (632-642)", 1)
par(d, "Si el feto vivió después de nacer, aunque sea por instantes, **se descarta el aborto** como delito y, si murió después, se trata de muerte natural o violenta del recién nacido (632). "
       "Docimasia significa ensayar o probar: es la prueba que muestra si un órgano funcionó.", "j", 10)
tabla(d, [
    ["Grupo", "Docimasia", "Qué se observa · resultado positivo (hubo vida)"],
    ["Pulmonar", "**Hidrostática** (4 tiempos; Galeno, Swammerdam 1667, Schreyer 1682)", "1) bloque corazón-pulmones en agua; 2) trozos del tamaño de un dado; 3) se comprimen: burbujas iguales y regulares; 4) los trozos comprimidos siguen flotando. Positiva si flota en 1, 2 y 4 y las burbujas son regulares en 3. Se funda en el cambio de peso específico por el aire. **Icard** añadió un 5.º tiempo (ley de Boyle-Mariotte, presión negativa en un matraz) para casos dudosos."],
    ["Pulmonar", "Óptica simple (Bouchut)", "Sin respiración: pulmón retraído, se ve el corazón, rojo, macizo, bordes angulosos. Con respiración: lóbulos expandidos, bordes romos, corazón semicubierto, rosado suave."],
    ["Pulmonar", "Óptica por aplastamiento", "Corte fino entre dos portaobjetos: transparente, rosado y espumoso si respiró; hepatizado si no."],
    ["Pulmonar", "Epimicroscópica (Etienne Martin, 1934)", "Microscopio ultraopak; variantes de Veiga de Carvalho."],
    ["Circulatoria", "Cardiovascular de **Puccinotti**", "Foramen oval (de Botal), válvula de Eustaquio, agujero interventricular, ductus arterioso. Según Bonnet prueba más la duración de la vida que la vida misma."],
    ["Digestiva", "Siálica (Dinitz-Souza, 1932)", "Saliva en el estómago. Macaggi y Barbieri: **sin valor científico**."],
    ["Digestiva", "Gastrointestinal de **Breslau** (1886)", "Flotación del tubo digestivo; aire en yeyuno-íleon ≈ 12 h de vida. Keith Simpson le niega validez; la anulan la putrefacción y la insuflación."],
    ["Ósea", "Punto de Béclard", "Más signo de madurez que de vida. Supervivencia probable con 8 mm y segura con 9 mm (Filomusi)."],
    ["Neurológica", "Óptica de **Mirto** (1903) · bulbar de Moriani", "Mielinización del nervio óptico (del 1.º al 4.º día); útil cuando solo se tiene la cabeza. La de Moriani es poco confiable."],
    ["Oftálmica", "Lagrimal (Sicard)", "Tapón mucoso en el canal lacrimonasal hasta el tercer día."],
    ["Dermatológica", "Descamación, unto sebáceo, lanugo", "Descamación hacia el 5.º día; unto sebáceo se elimina al 3.er día (Bonnet). La **maceración** de la piel indica feto muerto y retenido, antes de la expulsión."],
    ["Urológica", "Úrica de **Budin-Ziegler**", "Infartos de ácido úrico en los tubos de Bellini (primeras 48 h). Vejiga vacía = hubo micción."],
    ["Ponderal (poco confiables)", "Marc-Puccinotti · Plouquet · Orfila", "Pulmón/hígado · pulmón/peso del cuerpo · pulmón/corazón."],
    ["Umbilical", "Aspecto, marchitamiento, cicatrización", "Marchitamiento desde las 2 h; momificación del 1.º al 4.º día; cicatriza a los 10-15 días; obliteración de los vasos indica vida independiente."],
    ["Otológica", "**Wredden-Wendt**", "Se punza el *tegmen tympani* bajo el agua: sale una burbuja si hubo vida (desaparece el tapón mucoso)."],
    ["Radiológica", "**Bordas** (1896) · Ottolenghi-Bouchancourt · Vaillant-Fabre-Jarricot", "Pulmón extraído: imagen pálida y esponjosa si respiró. Cuerpo entero sin abrir. Aire en estómago e intestino."],
], [2.4, 4.6, 9.0], size=8.5)
par(d, "**Causas de error de la hidrostática (635):** vida sin respiración, atelectasia, calor intenso, permanencia en el agua, putrefacción, respiración sin latido, respiración artificial, aspiración de unto sebáceo, congelación, inmersión en líquidos más livianos (alcohol) e insuflación mecánica.", "j", 9.5)
par(d, "**Causas de muerte fetal (642):** fracturas craneales, compresión encefálica o hematomas, problemas del cordón (procidencia, ruptura, circulares) o de la placenta (desprendimiento, placenta previa). Basile dice que es prematuro el nacido vivo que pesa **1.250 g o menos**; así aparece en el texto escaneado, aunque la definición médica usual es otra. Si el test lo pregunta, responde con el dato del libro.", "j", 9.5)

# 7
titulo(d, "7. Preguntas de práctica", 1)
preg = [
    ("¿Cuál es el límite obstétrico del aborto?", "180 días de gestación; después se habla de parto prematuro."),
    ("¿Qué diferencia al aborto criminal del obstétrico?", "Es doloso y puede ocurrir en cualquier momento de la gestación."),
    ("¿Qué es condición sine qua non del aborto?", "La muerte del producto de la concepción."),
    ("Pena del aborto con muerte si la mujer no consintió.", "13 a 16 años (art. 147)."),
    ("Si los medios para un aborto no consentido no tuvieron efecto…", "Se sanciona como tentativa (art. 148)."),
    ("Pena para la mujer que causa su propio aborto.", "6 meses a 2 años (art. 149 inc. 2)."),
    ("¿Quién puede practicar un aborto no punible?", "Un médico u otro profesional de la salud capacitado, con consentimiento (art. 150)."),
    ("Fórmula de talla con el fémur.", "Longitud de la diáfisis × 5,6 + 8."),
    ("Edad fetal en días a partir de la talla.", "Talla × 5,6."),
    ("Talla del feto de término según el método matemático.", "45 cm (9 × 5)."),
    ("¿Qué indica el signo de Béclard?", "Feto de término (núcleo de osificación en la epífisis distal del fémur)."),
    ("¿Qué docimasia usa los cuatro tiempos de flotación?", "La pulmonar hidrostática."),
    ("¿Quién propuso el quinto tiempo y con qué ley?", "Icard, con la ley de Boyle-Mariotte."),
    ("¿Qué docimasia examina el oído medio?", "La de Wredden-Wendt."),
    ("¿Qué docimasia carece de valor científico según Macaggi y Barbieri?", "La siálica de Dinitz-Souza."),
    ("¿Qué docimasia es radiológica con extracción del pulmón?", "La de Bordas (1896)."),
    ("¿Qué demuestra la maceración de la piel del feto?", "Muerte intrauterina con feto retenido; excluye la muerte posparto."),
    ("¿Dónde aparecen las marcas de estrangulación manual en el recién nacido?", "En la parte posterior del cuello."),
    ("Si se prueba que el feto respiró, ¿hay aborto?", "No: se descarta el aborto y se analiza la muerte del recién nacido."),
    ("Cuatro aportes de la medicina legal al investigar un aborto.", "Lesiones uterinas por instrumental, lesiones fetales, análisis de restos, tiempo de embarazo."),
]
tabla(d, [["Pregunta", "Respuesta"]] + [[a, b] for a, b in preg], [8.5, 7.5], size=9)

titulo(d, "Lo que no pude verificar", 2)
viñetas(d, [
    "El PDF de Basile está escaneado; lo leí con reconocimiento de texto. Las cifras (fórmulas, pesos, días) coinciden en todas las páginas, pero si algún dato te parece raro, míralo en el PDF.",
    "La página 614 empieza a mitad del desarrollo fetal mes a mes; las páginas 608-613 no están en el extracto asignado.",
    "El texto vigente del art. 150 después de la sentencia 34-19-IN/21 y de la ley de 2022 (ver la sección 2).",
    "La fecha y hora exactas de la evaluación de fin de unidad: el docente dijo 14, 15 o 16 de diciembre y que la coordinaría.",
])

numeracion_paginas(d)
os.makedirs(OUT, exist_ok=True)
ruta = os.path.join(OUT, "Repaso - Test AA aborto y pediatria medicolegal - Unidad2.docx")
d.save(ruta)
print(ruta)
