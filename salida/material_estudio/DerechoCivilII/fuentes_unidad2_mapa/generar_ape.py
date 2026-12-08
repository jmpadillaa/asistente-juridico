# APE Civil II, unidad 2: demanda de prescripción extraordinaria adquisitiva de dominio (A y B).
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from docx_util import *

OUT = sys.argv[1]

REFS = [
    "Asamblea Nacional Constituyente. (2008). *Constitución de la República del Ecuador*. Registro Oficial 449 (texto actualizado a enero de 2021).",
    "Asamblea Nacional del Ecuador. (2009). *Código Orgánico de la Función Judicial*. Registro Oficial Suplemento 544 (texto actualizado a febrero de 2018).",
    "Asamblea Nacional del Ecuador. (2015). *Código Orgánico General de Procesos*. Registro Oficial Suplemento 506 (texto actualizado a febrero de 2021).",
    "Congreso Nacional del Ecuador. (2005). *Código Civil*. Registro Oficial Suplemento 46 (texto actualizado a enero de 2024).",
    "González Pesantes, E. (2012). *Derecho patrimonial*.",
]


def requisitos(d, casos, intro):
    par(d, intro)
    filas = [["Requisito", "Norma", "Cómo se cumple en el caso"]] + casos
    tabla(d, filas, [4.2, 3.3, 8.5], size=9)


# =================================================================== A
def ape_A():
    d = nuevo_doc()
    portada(d, "Aprendizaje práctico experimental (APE)", "Demanda de prescripción extraordinaria adquisitiva de dominio",
            extra=[["Caso:", "Lote rural “El Guabo”, parroquia Malacatos (supuesto)"]])
    titulo(d, "1. Introducción")
    par(d, "El art. 603 del Código Civil reconoce la prescripción como uno de los modos de adquirir el dominio. La prescripción adquisitiva puede ser ordinaria o extraordinaria (art. 2405). La extraordinaria es la que interesa en este trabajo: no necesita título, basta la posesión material con ánimo de señor y dueño durante quince años, y procede incluso contra un título inscrito (arts. 2410 y 2411).")
    par(d, "Como la guía no trae un caso, los hechos se plantean como supuestos y se señalan en la tabla siguiente. Los datos personales que no se conocen van entre corchetes. Con esos hechos se redacta la demanda conforme al art. 142 del Código Orgánico General de Procesos (COGEP).")
    titulo(d, "2. Supuestos del caso")
    tabla(d, [
        ["Dato", "Supuesto"],
        ["Actora", "Rosa Elvira Quizhpe Gualán, 61 años, viuda, agricultora, domiciliada en Malacatos, cantón Loja"],
        ["Inmueble", "Lote rural “El Guabo”, 2.450 m², parroquia Malacatos, cantón Loja, clave catastral [número]"],
        ["Titular inscrito", "Luis Alfonso Jaramillo Ochoa, que compró el lote en 1994 (escritura inscrita en el Registro de la Propiedad de Loja). Emigró a España en 2006 y se desconoce su domicilio"],
        ["Inicio de la posesión", "10 de febrero de 2008: la actora entra al lote abandonado, lo limpia y lo cerca"],
        ["Actos posesorios", "Cerramiento (2008), cultivo de caña y café, casa de bloque de 64 m² (2010), medidor de agua a su nombre (2012), pago del impuesto predial desde 2009"],
        ["Título de mera tenencia", "Ninguno: no fue arrendataria, comodataria ni cuidadora del lote"],
        ["Interrupción", "Nadie ha demandado a la actora por el lote"],
        ["Avalúo catastral 2026", "USD 14.800"],
    ], [4, 12])

    titulo(d, "3. Requisitos de la prescripción extraordinaria")
    requisitos(d, [
        ["Cosa comerciable, no exceptuada", "CC, arts. 2398 y 2410", "Lote de propiedad privada, inscrito a nombre de un particular"],
        ["Posesión material con ánimo de señor y dueño", "CC, arts. 715 y 2410.2", "La actora cercó, cultivó, construyó y paga el predial como dueña"],
        ["Quince años de posesión", "CC, art. 2411", "Más de dieciocho años, desde febrero de 2008"],
        ["Sin interrupción natural ni civil", "CC, arts. 2401 a 2403", "No ha perdido la posesión ni ha sido demandada"],
        ["Posesión no violenta ni clandestina", "CC, arts. 724, 725, 728 y 2410.4", "Entró a un lote abandonado y lo ocupa a la vista de los vecinos"],
        ["Sin título de mera tenencia ni reconocimiento de dominio ajeno", "CC, art. 2410.4", "Nunca reconoció al titular como dueño ni le pagó arriendo"],
    ], "Antes de redactar conviene comprobar que los hechos cumplen cada requisito, porque la demanda debe probarlos todos:")
    par(d, "Un punto de forma: González Pesantes (2012) recuerda que, según la Corte Nacional de Justicia (Registro Oficial 514, 17 de agosto de 2011), la prescripción extraordinaria debe pedirse por demanda o reconvención y no como simple excepción (p. 77). Por eso aquí se plantea como demanda.", size=10)
    salto(d)

    # ---------------- demanda
    titulo(d, "4. Demanda")
    par(d, "**SEÑORA O SEÑOR JUEZ DE LA UNIDAD JUDICIAL CIVIL CON SEDE EN EL CANTÓN LOJA:**", "l")
    par(d, "Rosa Elvira Quizhpe Gualán, por mis propios derechos, presento demanda de prescripción extraordinaria adquisitiva de dominio, en los siguientes términos:")
    titulo(d, "PRIMERO. Juzgador ante quien se propone", 3)
    par(d, "Dirijo esta demanda a la Unidad Judicial Civil con sede en el cantón Loja. Es competente por estar en este cantón el inmueble (COGEP, arts. 10.4 y 11.2, este último porque la causa requiere inspección judicial) y por tratarse de un asunto patrimonial (Código Orgánico de la Función Judicial, art. 240.2).")
    titulo(d, "SEGUNDO. Datos de la actora", 3)
    par(d, "Rosa Elvira Quizhpe Gualán, ecuatoriana, cédula de ciudadanía [número], viuda, de 61 años, agricultora, domiciliada en el sector El Guabo, parroquia Malacatos, cantón Loja, correo electrónico [correo]. Señalo el casillero judicial [número] y el correo electrónico [correo] de mi defensor, abogado [nombre], matrícula [número].")
    titulo(d, "TERCERO. Registro Único de Contribuyentes", 3)
    par(d, "No se requiere, porque no actúo en calidad que lo exija.")
    titulo(d, "CUARTO. Demandados y lugar de citación", 3)
    par(d, "1. Luis Alfonso Jaramillo Ochoa, titular del dominio según el certificado del Registro de la Propiedad. Declaro bajo juramento que he realizado las diligencias a mi alcance y que me es imposible determinar su domicilio actual, porque salió del país en 2006. Pido que se le cite por la prensa (COGEP, art. 56), previa la certificación de la autoridad de Movilidad Humana sobre su registro consular que exige esa misma norma; si consta registrado, que se le cite en la forma consular que ella prevé.")
    par(d, "2. Los posibles interesados y personas desconocidas que se crean con derecho sobre el inmueble, a quienes se citará por la prensa conforme al mismo art. 56.")
    titulo(d, "QUINTO. Hechos", 3)
    for h in [
        "**Primero.** Desde el 10 de febrero de 2008 poseo el lote rural denominado “El Guabo”, ubicado en la parroquia Malacatos, cantón Loja, clave catastral [número], de 2.450 metros cuadrados, con los siguientes linderos: norte, camino vecinal; sur, quebrada El Sauce; este, propiedad de Segundo Torres; oeste, propiedad de Carmen Jiménez.",
        "**Segundo.** Cuando entré al lote estaba abandonado y cubierto de maleza. Lo limpié y en marzo de 2008 levanté un cerramiento de postes y alambre en todo su perímetro.",
        "**Tercero.** Desde entonces cultivo caña y café; en 2010 construí una casa de bloque de 64 metros cuadrados, en la que vivo; en 2012 instalé a mi nombre el medidor de agua de la junta parroquial; y desde 2009 pago cada año el impuesto predial del lote.",
        "**Cuarto.** He poseído el lote en forma pública, pacífica, continua e ininterrumpida, con ánimo de señora y dueña. Los vecinos me conocen como su propietaria.",
        "**Quinto.** Nunca he tenido el lote como arrendataria, comodataria ni cuidadora, ni he reconocido a otra persona como su dueña.",
        "**Sexto.** Según el certificado del Registro de la Propiedad del cantón Loja, el dominio está inscrito a nombre de Luis Alfonso Jaramillo Ochoa, que salió del país en 2006. Nadie, ni él ni otra persona, me ha demandado por este inmueble.",
        "**Séptimo.** A la fecha de esta demanda he poseído el lote por más de dieciocho años, tiempo superior a los quince que exige el art. 2411 del Código Civil.",
    ]:
        par(d, h)
    titulo(d, "SEXTO. Fundamentos de derecho", 3)
    for f in [
        "Constitución de la República, arts. 66.26 y 321, que garantizan el derecho a la propiedad con función social, y art. 75, sobre la tutela judicial efectiva.",
        "Código Civil, art. 603, que reconoce la prescripción como modo de adquirir el dominio, y art. 715, que define la posesión.",
        "Código Civil, arts. 2392 y 2398: por la prescripción se adquiere el dominio de los bienes raíces que están en el comercio y se han poseído con las condiciones legales.",
        "Código Civil, art. 2410: la prescripción extraordinaria procede contra título inscrito, no necesita título alguno, basta la posesión material y en ella se presume de derecho la buena fe.",
        "Código Civil, art. 2411: el tiempo necesario es de quince años contra toda persona, y no se suspende.",
        "Código Civil, art. 2413: la sentencia que declara la prescripción hace las veces de escritura pública y debe inscribirse para valer contra terceros.",
        "COGEP, art. 289: la pretensión se tramita por procedimiento ordinario, porque la ley no le asigna un trámite especial.",
    ]:
        par(d, f, indent=0.5)
    titulo(d, "SÉPTIMO. Anuncio de los medios de prueba", 3)
    par(d, "**Prueba documental**, que adjunto (COGEP, arts. 143 y 159):")
    viñetas(d, [
        "Certificado de historia de dominio y gravámenes del inmueble, emitido por el Registro de la Propiedad del cantón Loja, para probar quién es el titular inscrito.",
        "Certificado de avalúo catastral emitido por el GAD Municipal de Loja, para la cuantía.",
        "Comprobantes de pago del impuesto predial de 2009 a 2026.",
        "Contrato y planillas del servicio de agua a mi nombre desde 2012.",
        "Fotografías del cerramiento, de los cultivos y de la casa.",
    ])
    par(d, "**Prueba testimonial.** Declararán Segundo Torres, [Nombre del segundo testigo] y [Nombre del tercer testigo], vecinos del sector, sobre los siguientes hechos: desde cuándo poseo el lote; los trabajos de cerramiento, cultivo y construcción que he realizado; que lo hago de forma pública y pacífica; y que nadie me ha reclamado el inmueble.")
    par(d, "**Prueba pericial.** Pido que un perito topógrafo acreditado por el Consejo de la Judicatura (COGEP, art. 221) realice el levantamiento planimétrico georreferenciado del lote, determine su superficie y linderos y describa las construcciones y cultivos.")
    par(d, "**Inspección judicial.** Pido que la o el juzgador examine directamente el inmueble (COGEP, art. 228) para verificar la posesión, las mejoras y los linderos.")
    titulo(d, "OCTAVO. Acceso judicial a la prueba", 3)
    par(d, "No se requiere, porque los documentos están en mi poder o se obtienen en las oficinas públicas indicadas.")
    titulo(d, "NOVENO. Pretensión", 3)
    par(d, "Pido que, en sentencia, se declare que he adquirido por prescripción extraordinaria adquisitiva el dominio del lote “El Guabo”, singularizado en el hecho primero, y que se disponga la inscripción de la sentencia en el Registro de la Propiedad del cantón Loja, para que me sirva de título de dominio conforme al art. 2413 del Código Civil.")
    titulo(d, "DÉCIMO. Cuantía", 3)
    par(d, "La cuantía es de USD 14.800, valor del avalúo catastral del inmueble (COGEP, art. 144.2).")
    titulo(d, "UNDÉCIMO. Procedimiento", 3)
    par(d, "La causa se sustanciará por el procedimiento ordinario (COGEP, art. 289).")
    titulo(d, "DUODÉCIMO. Peticiones adicionales", 3)
    par(d, "Pido que se ordene la inscripción de esta demanda en el Registro de la Propiedad del cantón Loja, para que conste ante terceros la existencia del proceso.")
    titulo(d, "DECIMOTERCERO. Notificaciones y firmas", 3)
    par(d, "Recibiré notificaciones en el casillero judicial [número] y en el correo electrónico [correo] de mi defensor, a quien autorizo para que suscriba los escritos necesarios en esta causa.")
    par(d, "Loja, [día] de diciembre de 2026.", "l", before=10)
    par(d, " ", after=30)
    par(d, "Rosa Elvira Quizhpe Gualán\nC. C. [número]", "l", after=20)
    par(d, "Abg. [Nombre del defensor]\nMatrícula [número]", "l")
    salto(d)
    referencias(d, REFS)
    numeracion_paginas(d)
    d.save(os.path.join(OUT, "APE - Demanda de prescripcion extraordinaria adquisitiva de dominio - Unidad2 - A.docx"))


# =================================================================== B
def ape_B():
    d = nuevo_doc()
    portada(d, "Trabajo práctico experimental 2 (APE)", "Demanda de prescripción extraordinaria adquisitiva de dominio",
            extra=[["Caso:", "Casa en el barrio Motupe, ciudad de Loja (supuesto)"]])
    titulo(d, "1. Presentación del caso")
    par(d, "Entre los modos de adquirir el dominio que enumera el art. 603 del Código Civil, la prescripción es el único que convierte el paso del tiempo en propiedad. Este trabajo aplica la prescripción extraordinaria, que el art. 2410 permite aun contra quien tiene el bien inscrito a su nombre, siempre que el poseedor haya tenido la cosa como dueño durante quince años (art. 2411).")
    par(d, "El caso es hipotético. Muestra una situación muy frecuente en Loja: una persona compra un lote por documento privado, nunca obtiene la escritura y construye su casa. Como la tradición de un inmueble solo se hace con la inscripción del título en el Registro de la Propiedad (art. 702), ese comprador no llegó a ser dueño, pero sí poseedor. Los datos que no se conocen van entre corchetes.")
    titulo(d, "2. Hechos que se suponen")
    tabla(d, [
        ["Elemento", "Supuesto"],
        ["Actor", "Manuel Hernán Sarango Cuenca, 54 años, soltero, carpintero, domiciliado en el barrio Motupe, ciudad de Loja"],
        ["Bien", "Lote urbano de 312 m² con casa de dos plantas, barrio Motupe, parroquia El Valle, cantón Loja, clave catastral [número]"],
        ["Titular inscrito", "Julio César Ordóñez Vélez, domiciliado en [dirección], ciudad de Loja"],
        ["Origen de la posesión", "El 15 de junio de 2009 el titular le vendió el lote por documento privado en USD 9.000 y le entregó el terreno; nunca otorgó la escritura"],
        ["Actos de dueño", "Casa de dos plantas (2010-2012), taller de carpintería, cerramiento frontal, luz y agua a su nombre, impuesto predial desde 2010"],
        ["Tiempo", "Diecisiete años y medio a diciembre de 2026"],
        ["Reclamos", "Ninguno: el titular no ha demandado ni ha vuelto al lote"],
        ["Avalúo catastral 2026", "USD 38.600"],
    ], [4, 12])
    titulo(d, "3. Por qué procede la prescripción extraordinaria y no la ordinaria")
    par(d, "La prescripción ordinaria exige posesión regular, es decir, justo título, buena fe y, si el título es traslaticio, tradición (CC, arts. 717 y 2407). El documento privado no se inscribió, así que no hubo tradición (art. 702) y la posesión del actor es irregular (art. 723). Queda la vía extraordinaria, que no pide título y solo exige la posesión material durante quince años (arts. 2410 y 2411).")
    tabla(d, [
        ["Condición legal", "Artículo", "Hecho que la acredita"],
        ["Bien comerciable", "CC, 2398", "Lote urbano privado"],
        ["Posesión con ánimo de dueño", "CC, 715; 2410.2", "Construyó su casa y su taller, y paga servicios e impuestos"],
        ["Quince años o más", "CC, 2411", "Desde el 15 de junio de 2009"],
        ["Posesión no interrumpida", "CC, 2401-2403", "Sin despojo ni demanda en su contra"],
        ["Sin violencia ni clandestinidad", "CC, 724-728", "Recibió el lote del propio titular y lo ocupa a la vista de todos"],
        ["Sin título de mera tenencia", "CC, 2410.4", "Lo recibió como comprador, no como arrendatario ni cuidador"],
    ], [4.5, 3.3, 8.2], size=9)
    salto(d)

    titulo(d, "4. Texto de la demanda")
    par(d, "**SEÑORA JUEZA O SEÑOR JUEZ DE LA UNIDAD JUDICIAL CIVIL DEL CANTÓN LOJA:**", "l")
    par(d, "Yo, Manuel Hernán Sarango Cuenca, comparezco por mis propios derechos y propongo la siguiente demanda de prescripción extraordinaria adquisitiva de dominio:")
    secciones = [
        ("1. Designación del juzgador", ["Me dirijo a la Unidad Judicial Civil del cantón Loja, lugar donde está el inmueble (COGEP, art. 10, num. 4). La causa exige inspección judicial, de modo que la competencia corresponde al juez del lugar de la cosa (art. 11, num. 2). La materia es patrimonial (Código Orgánico de la Función Judicial, art. 240, num. 2)."]),
        ("2. Identificación del actor", ["Manuel Hernán Sarango Cuenca, ecuatoriano, cédula [número], soltero, de 54 años, carpintero, domiciliado en el barrio Motupe, parroquia El Valle, ciudad de Loja, correo [correo]. Mi defensor es el abogado [nombre], matrícula [número], casillero judicial [número], correo [correo]."]),
        ("3. RUC", ["No es necesario para esta acción."]),
        ("4. Demandados y citación", [
            "a) Julio César Ordóñez Vélez, titular inscrito del inmueble, a quien se citará en su domicilio de [dirección], ciudad de Loja, y en el correo [si se conoce].",
            "b) Las personas desconocidas y los posibles interesados que se crean con derecho sobre el bien. Declaro bajo juramento que me es imposible determinar su individualidad y domicilio, y pido que se les cite por la prensa (COGEP, art. 56)."]),
        ("5. Relación de los hechos", [
            "**5.1.** El 15 de junio de 2009, el demandado Julio César Ordóñez Vélez me vendió, por documento privado y en la suma de USD 9.000, un lote de terreno urbano ubicado en el barrio Motupe, parroquia El Valle, cantón Loja, clave catastral [número], de 312 metros cuadrados, con los siguientes linderos: norte, calle [nombre]; sur, propiedad de Fanny Rojas; este, propiedad de Ángel Medina; oeste, pasaje peatonal. Ese mismo día me entregó el lote.",
            "**5.2.** Pese a mis pedidos, el demandado nunca otorgó la escritura pública, por lo que el inmueble sigue inscrito a su nombre en el Registro de la Propiedad del cantón Loja.",
            "**5.3.** Desde el 15 de junio de 2009 ocupo el lote como su dueño. Entre 2010 y 2012 construí una casa de dos plantas en la que vivo, instalé en la planta baja mi taller de carpintería y levanté el cerramiento frontal.",
            "**5.4.** Los servicios de energía eléctrica y agua potable están a mi nombre, y pago el impuesto predial del inmueble desde 2010.",
            "**5.5.** Mi posesión ha sido pública, tranquila y sin interrupción. Los vecinos del barrio me reconocen como el dueño de la casa.",
            "**5.6.** No tengo el inmueble como arrendatario, comodatario ni administrador de nadie, y no he reconocido dominio ajeno sobre él. Tampoco he sido demandado por el inmueble.",
            "**5.7.** Han transcurrido más de diecisiete años de posesión, plazo superior al de quince años del art. 2411 del Código Civil."]),
        ("6. Fundamentos de derecho", [
            "La prescripción es un modo de adquirir el dominio (Código Civil, arts. 603 y 2392) y permite ganar los bienes raíces que están en el comercio y se han poseído con las condiciones legales (art. 2398).",
            "La posesión es la tenencia de una cosa con ánimo de señor o dueño, y el poseedor es reputado dueño mientras otro no justifique serlo (art. 715).",
            "La prescripción extraordinaria cabe contra título inscrito, no requiere título, se basta con la posesión material y en ella la buena fe se presume de derecho (art. 2410, nums. 1 a 3). El plazo es de quince años y corre contra toda persona (art. 2411).",
            "La sentencia que declara la prescripción hace las veces de escritura pública y se inscribe para valer contra terceros (art. 2413).",
            "La Constitución reconoce la propiedad con función social (arts. 66, num. 26, y 321) y la tutela judicial efectiva (art. 75).",
            "La demanda cumple el art. 142 del COGEP y se tramita en procedimiento ordinario (art. 289)."]),
        ("7. Medios de prueba que anuncio", [
            "**Documentos que acompaño:** a) certificado de historia de dominio y gravámenes del Registro de la Propiedad del cantón Loja; b) certificado de avalúo catastral del GAD Municipal de Loja; c) documento privado de compraventa del 15 de junio de 2009; d) comprobantes del impuesto predial de 2010 a 2026; e) planillas de luz y agua a mi nombre; f) fotografías de la construcción y del taller; g) permiso de construcción [si existe].",
            "**Testigos:** Fanny Rojas, Ángel Medina y [Nombre del tercer testigo], vecinos colindantes, declararán sobre: la entrega del lote en 2009; la construcción de la casa y del taller; el tiempo y la forma pública y pacífica de mi posesión; y que el demandado no ha reclamado el bien.",
            "**Perito:** pido la designación de un perito acreditado por el Consejo de la Judicatura (COGEP, art. 221) para que realice el levantamiento topográfico del lote, verifique superficie y linderos y valore las construcciones.",
            "**Inspección judicial:** pido que se practique en el inmueble (COGEP, art. 228)."]),
        ("8. Acceso judicial a la prueba", ["No lo solicito."]),
        ("9. Pretensión", ["Solicito que en sentencia se declare que he adquirido, por prescripción extraordinaria adquisitiva de dominio, el inmueble descrito en el numeral 5.1, y que se ordene la inscripción de la sentencia en el Registro de la Propiedad del cantón Loja, para que haga las veces de escritura pública (Código Civil, art. 2413)."]),
        ("10. Cuantía", ["USD 38.600, según el avalúo catastral (COGEP, art. 144, num. 2)."]),
        ("11. Procedimiento", ["Ordinario (COGEP, art. 289)."]),
        ("12. Otras solicitudes", ["Que se inscriba esta demanda en el Registro de la Propiedad del cantón Loja."]),
        ("13. Notificaciones y autorización", ["Recibiré notificaciones en el casillero judicial [número] y en el correo [correo]. Autorizo a mi defensor para que presente cuantos escritos sean necesarios."]),
    ]
    for tit, ps in secciones:
        titulo(d, tit, 3)
        for p in ps:
            par(d, p)
    par(d, "Loja, [día] de diciembre de 2026.", "l", before=10, after=36)
    par(d, "Manuel Hernán Sarango Cuenca\nC. C. [número]", "l", after=24)
    par(d, "Abg. [Nombre del defensor]\nMatrícula [número]", "l")
    salto(d)
    refs = [r for r in REFS if not r.startswith("González")]
    referencias(d, refs, "Fuentes")
    numeracion_paginas(d)
    d.save(os.path.join(OUT, "APE - Demanda de prescripcion extraordinaria adquisitiva de dominio - Unidad2 - B.docx"))


ape_A(); ape_B()
print("APE ok")
