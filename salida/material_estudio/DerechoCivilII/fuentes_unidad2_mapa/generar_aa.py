# AA Civil II, unidad 2: mapa conceptual + guion del video, versiones A y B.
import os, sys
from docx.shared import Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
sys.path.insert(0, os.path.dirname(__file__))
from docx_util import *

AQUI = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]

REFS = [
    "Alessandri Rodríguez, A., Somarriva Undurraga, M. y Vodanovic H., A. (1974). *Curso de derecho civil: Los bienes y los derechos reales* (3.ª ed.). Editorial Nascimento.",
    "Asamblea Nacional Constituyente. (2008). *Constitución de la República del Ecuador*. Registro Oficial 449 (texto actualizado a enero de 2021).",
    "Congreso Nacional del Ecuador. (2005). *Código Civil*. Registro Oficial Suplemento 46 (texto actualizado a enero de 2024).",
    "González Pesantes, E. (2012). De las limitaciones al dominio. En *Derecho patrimonial* (pp. 67-73).",
]

# ------------------------------------------------------------------ A
def aa_A():
    d = nuevo_doc()
    portada(d, "Aprendizaje autónomo (AA): mapa y video conceptual", "Las limitaciones al dominio: propiedad fiduciaria, usufructo, uso y habitación, y patrimonio familiar")
    seccion(d, True)
    par(d, "**Mapa conceptual: las limitaciones al dominio**", "l", 12, after=4)
    d.add_picture(os.path.join(AQUI, "mapa_A.png"), width=Cm(26.6))
    d.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    seccion(d, False)

    titulo(d, "1. Introducción")
    par(d, "El art. 599 del Código Civil define el dominio como el derecho real en una cosa corporal para gozar y disponer de ella conforme a las leyes y respetando el derecho ajeno, sea individual o social. La misma definición ya anuncia que no es un derecho absoluto. El art. 747 enumera los casos en que puede quedar limitado: cuando la cosa ha de pasar a otra persona en virtud de una condición, cuando pesa sobre ella un usufructo, uso o habitación, cuando se constituye patrimonio familiar y cuando hay servidumbres.")
    par(d, "Este trabajo resume las cuatro primeras figuras, que son las que señala la guía para la tarea. El objetivo es entender, en cada una, qué facultad del dueño queda restringida, quiénes intervienen, cómo nace la limitación y cómo se vería en un caso real. Las servidumbres aparecen en el mapa solo como referencia.")

    titulo(d, "2. Fuentes seleccionadas (fase 1)")
    par(d, "Para construir el mapa busqué y seleccioné las siguientes fuentes:")
    tabla(d, [
        ["Fuente", "Qué aporta", "Dónde se usa"],
        ["Código Civil, arts. 599, 747 a 858", "Las definiciones legales y las reglas de constitución, efectos y extinción de cada figura", "Todo el mapa; cada cuadro cita su artículo"],
        ["González Pesantes (2012), cap. IV, pp. 67-73", "Texto base de la tarea: explica cada limitación, sus elementos personales y ejemplos", "Conceptos, elementos personales, ejemplo del fideicomiso"],
        ["Alessandri, Somarriva y Vodanovic (1974)", "Doctrina clásica sobre los derechos limitativos del dominio (n.º 819) y sobre el uso como derecho gemelo del usufructo (n.º 985-986)", "Idea común del mapa; relación entre usufructo y uso"],
        ["Constitución, arts. 66.26 y 321", "La función social y ambiental de la propiedad", "Punto de partida del mapa"],
        ["Tutoría de la semana 9", "El ejemplo del padre que se reserva el usufructo de su casa", "Ejemplo del usufructo"],
    ], [4.6, 6.4, 5])

    titulo(d, "3. Fundamentación del mapa")
    titulo(d, "3.1 La propiedad fiduciaria", 2)
    par(d, "Es la propiedad sujeta al gravamen de pasar a otra persona por el hecho de verificarse una condición; su constitución se llama fideicomiso y la entrega final, restitución (CC, art. 748). González Pesantes (2012) la describe como un derecho de propiedad resoluble y distingue tres personas: el constituyente, que hace la doble liberalidad; el fiduciario, que adquiere una propiedad que deberá entregar; y el fideicomisario, que recibe la propiedad plena cuando se cumple la condición (pp. 67-68). Solo puede constituirse por acto entre vivos en instrumento público o por testamento, y si comprende un inmueble debe inscribirse (art. 750). La condición no puede quedar pendiente para siempre: si tarda más de quince años en cumplirse se tiene por fallida, salvo que dependa de la muerte del fiduciario (art. 754).")
    titulo(d, "3.2 El usufructo", 2)
    par(d, "Es el derecho real de gozar de una cosa con cargo de conservar su forma y sustancia y de restituirla a su dueño (CC, art. 778). Supone dos derechos que conviven: el del nudo propietario y el del usufructuario; por eso tiene una duración limitada, al cabo de la cual se consolida con la propiedad (art. 779). Puede nacer de la ley, del testamento, de un acto entre vivos o de la prescripción (art. 780), y sobre inmuebles por acto entre vivos exige instrumento público inscrito (art. 781). El usufructo no se transmite por herencia, mientras que la nuda propiedad sí puede venderse o heredarse (art. 787).")
    par(d, "En la tutoría de la semana 9 se puso el ejemplo del padre que deja la casa a su hijo pero se reserva el usufructo de por vida. Conforme a los arts. 599 y 779, el dueño en ese caso es el hijo, como nudo propietario; el padre conserva el goce, es decir, vivir en la casa y recibir los arriendos, hasta su muerte.")
    titulo(d, "3.3 El uso y la habitación", 2)
    par(d, "El derecho de uso permite gozar de una parte limitada de las utilidades y productos de una cosa; si recae en una casa y consiste en morar en ella, se llama habitación (CC, art. 825). Alessandri et al. (1974) lo llaman un derecho gemelo y diminutivo del usufructo, real, temporal e intransmisible (n.º 985-986). Se constituye y se pierde igual que el usufructo (art. 826), su extensión la fija el título (art. 828) y se limita a las necesidades personales del titular, sin incluir su negocio (art. 830). González Pesantes (2012) subraya su carácter personalísimo: no se transfiere ni se embarga (p. 71). El art. 834 añade un caso legal: el cónyuge sobreviviente tiene habitación vitalicia y gratuita sobre el único inmueble que fue hogar conyugal, dentro del tope del patrimonio familiar.")
    titulo(d, "3.4 El patrimonio familiar", 2)
    par(d, "Permite a los cónyuges, o a una persona viuda, divorciada o soltera, apartar bienes raíces propios del régimen ordinario y de la acción de los acreedores, en beneficio de su familia (CC, arts. 835 a 837). No significa enajenación sino solo limitación del dominio (art. 838). Los bienes son inalienables y no se embargan ni se gravan, salvo las excepciones del art. 839; tampoco admiten división, comodato, sociedad, renta vitalicia ni anticresis (art. 840). Su cuantía no puede pasar de USD 48.000 más USD 4.000 por hijo (art. 843) y beneficia a los cónyuges, a los hijos menores, a los mayores incapaces y a los descendientes hasta el segundo grado (art. 849). Se constituye por escritura pública inscrita (arts. 835 y 844) y se extingue por las causas del art. 851. González Pesantes (2012) lo llama también bien de familia y lo presenta como una limitación que protege el patrimonio de las familias (pp. 68-69).")

    titulo(d, "4. Cuadro comparativo")
    tabla(d, [
        ["", "Propiedad fiduciaria", "Usufructo", "Uso y habitación", "Patrimonio familiar"],
        ["Qué limita", "La permanencia del dominio: puede pasar a otro", "El goce: lo tiene el usufructuario", "Una parte del goce, solo para necesidades personales", "La disposición: el bien no se vende ni se embarga"],
        ["Quién conserva el dominio", "El fiduciario, mientras pende la condición", "El nudo propietario", "El dueño de la cosa", "El instituyente"],
        ["Cómo nace", "Instrumento público o testamento; inscripción (art. 750)", "Ley, testamento, acto entre vivos, prescripción (art. 780)", "Igual que el usufructo (art. 826)", "Escritura pública inscrita (arts. 835 y 844)"],
        ["Cuándo termina", "Cumplida o fallida la condición (art. 754)", "Al vencer su duración; se consolida (art. 779)", "Igual que el usufructo (art. 826)", "Causas del art. 851"],
        ["¿Se transmite?", "Pasa al fideicomisario cuando se cumple la condición", "No por herencia (art. 787)", "No: es personalísimo", "Garantiza también a descendientes futuros (art. 849)"],
    ], [2.6, 3.4, 3.4, 3.3, 3.3], size=8.5)

    titulo(d, "5. Aporte personal")
    par(d, "Al armar el mapa me quedó claro que en ninguna de las cuatro figuras el dueño deja de serlo. Lo que cambia es cuánto de su derecho puede ejercer y por cuánto tiempo. Esa idea ayuda a no confundir al usufructuario con el dueño, que es un error fácil cuando alguien vive en una casa y cobra sus arriendos: vivir y cobrar son actos de goce, pero vender sigue siendo facultad del nudo propietario.")
    par(d, "También me parece que estas figuras muestran la función social de la propiedad que reconoce la Constitución (arts. 66.26 y 321). El patrimonio familiar protege la vivienda frente a las deudas, la habitación del cónyuge sobreviviente evita que quede en la calle y el usufructo permite que una persona mayor entregue sus bienes en vida sin perder su casa. Son límites al dueño, pero pensados para proteger a alguien.")
    referencias(d, REFS)
    numeracion_paginas(d)
    d.save(os.path.join(OUT, "AA - Mapa y video conceptual Limitaciones al dominio - Unidad2 - A.docx"))

# ------------------------------------------------------------------ B
def aa_B():
    d = nuevo_doc()
    portada(d, "Aprendizaje autónomo (AA): mapa conceptual y video", "Cuatro limitaciones al dominio en el Código Civil ecuatoriano")
    seccion(d, True)
    par(d, "**Mapa conceptual**", "l", 12, after=4)
    d.add_picture(os.path.join(AQUI, "mapa_B.png"), width=Cm(26.6))
    d.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    seccion(d, False)

    titulo(d, "1. Presentación")
    par(d, "La propiedad da a su titular el poder de usar, gozar y disponer de una cosa, pero siempre conforme a la ley y respetando el derecho ajeno (Código Civil, art. 599). Hay situaciones en que ese poder se reparte con otra persona o queda sujeto a una condición. El art. 747 las llama limitaciones del dominio y menciona cuatro grupos: la propiedad fiduciaria, el usufructo con el uso y la habitación, el patrimonio familiar y las servidumbres.")
    par(d, "El mapa organiza las cuatro figuras que pide la guía en filas, y cada fila responde las mismas preguntas: en qué consiste, quiénes intervienen, cómo nace y un ejemplo. Así se pueden comparar de un vistazo.")

    titulo(d, "2. Cómo seleccioné la información")
    par(d, "Partí del texto base, el capítulo IV de *Derecho patrimonial* de González Pesantes (2012, pp. 67-73), y lo contrasté con el articulado del Código Civil, porque el mapa debía citar la norma exacta en cada cuadro. Para entender la relación entre el usufructo y el uso revisé el *Curso de derecho civil* de Alessandri, Somarriva y Vodanovic (1974), y para la idea de función social, la Constitución. Los ejemplos son propios, salvo el del usufructo, que adapté de la tutoría de la semana 9.")

    titulo(d, "3. Las cuatro figuras")
    titulo(d, "Propiedad fiduciaria", 2)
    par(d, "La cosa está gravada con el deber de pasar a otra persona cuando se cumpla una condición (CC, art. 748). Mientras la condición está pendiente, el fiduciario es dueño, pero su propiedad es resoluble; cuando se cumple, la cosa pasa al fideicomisario, y a ese traspaso se le llama restitución. González Pesantes (2012) recuerda que la figura viene de las sustituciones del derecho romano y que la palabra deriva de *fiducia*, confianza (p. 67). Su ejemplo es claro: Roberto deja su casa del barrio La Pradera, en Loja, a Jorge, para que pase a su hijo Darwin si se gradúa de abogado (p. 68). El fideicomiso se otorga por instrumento público o testamento, debe inscribirse si hay inmueble (art. 750) y la condición se tiene por fallida si tarda más de quince años, salvo que dependa de la muerte del fiduciario (art. 754).")
    titulo(d, "Usufructo", 2)
    par(d, "Consiste en gozar de una cosa ajena con la obligación de conservar su forma y sustancia y devolverla (CC, art. 778). Aquí el dominio se parte en dos: el nudo propietario conserva la titularidad y puede venderla o dejarla en herencia (art. 787), y el usufructuario usa la cosa y se queda con sus frutos. Como esos dos derechos no pueden convivir para siempre, el usufructo dura un tiempo limitado y después se consolida con la propiedad (art. 779). Nace por ley, testamento, acto entre vivos o prescripción (art. 780); sobre un inmueble, por acto entre vivos, necesita escritura pública inscrita (art. 781).")
    titulo(d, "Uso y habitación", 2)
    par(d, "Son una versión reducida del usufructo. El uso da una parte limitada de las utilidades de la cosa, y si se trata de vivir en una casa se llama habitación (CC, art. 825). Alessandri et al. (1974) los describen como derechos gemelos del usufructo, reales, temporales e intransmisibles (n.º 985-986). El usuario o habitador solo puede aprovechar la cosa para sus necesidades personales y no para su negocio (art. 830); por eso el habitador no puede convertir la casa en tienda. Se constituyen y se pierden como el usufructo (art. 826). La ley también da al cónyuge sobreviviente un derecho de habitación vitalicio y gratuito sobre el hogar común, con las condiciones del art. 834.")
    titulo(d, "Patrimonio familiar", 2)
    par(d, "Con él, los cónyuges o una persona viuda, divorciada o soltera protegen un inmueble propio para su familia: el bien sale del régimen ordinario y queda fuera del alcance de los acreedores (CC, arts. 835 a 837). La ley aclara que no es una enajenación, solo una limitación (art. 838). El bien no puede venderse, embargarse ni gravarse, salvo las excepciones del art. 839, y tiene un tope de USD 48.000 más USD 4.000 por cada hijo (art. 843). Benefician los cónyuges, los hijos menores, los mayores incapaces y los descendientes hasta el segundo grado (art. 849). González Pesantes (2012) agrega que se le conoce también como bien de familia (p. 68).")

    titulo(d, "4. Usufructo, uso y habitación: en qué se diferencian")
    tabla(d, [
        ["Aspecto", "Usufructo", "Uso", "Habitación"],
        ["Contenido", "Todo el goce de la cosa (art. 778)", "Una parte limitada de las utilidades (art. 825)", "Morar en una casa (art. 825)"],
        ["Límite", "Conservar forma y sustancia", "Necesidades personales (art. 830)", "Necesidades personales; no tienda ni almacén (art. 830)"],
        ["Garantías", "Las del título del usufructo", "No presta caución (art. 827)", "No presta caución, pero hace inventario (art. 827)"],
        ["Transmisión", "No se hereda (art. 787)", "Intransmisible", "Intransmisible"],
    ], [3, 4.3, 4.3, 4.4])

    titulo(d, "5. Reflexión")
    par(d, "Lo que tienen en común estas figuras es que el titular sigue siendo dueño, pero no puede hacer todo lo que haría un propietario pleno. En el fideicomiso su derecho depende de una condición; en el usufructo, el uso y la habitación, otra persona goza de la cosa; en el patrimonio familiar, la ley le impide disponer de ella. Me llamó la atención que casi todas tienen una finalidad de protección: asegurar la vivienda de la familia, del cónyuge que queda viudo o de la persona mayor que entrega sus bienes en vida. Eso concuerda con la función social y ambiental de la propiedad (Constitución, arts. 66.26 y 321).")
    referencias(d, REFS, "Bibliografía consultada")
    numeracion_paginas(d)
    d.save(os.path.join(OUT, "AA - Mapa y video conceptual Limitaciones al dominio - Unidad2 - B.docx"))

# ------------------------------------------------------------------ guiones
GUION = {
 "A": [
  ("Inicio (20 s)", "Mostrar la portada o el título del mapa.", "Hola, soy Jhonny Padilla, del cuarto ciclo de Derecho, paralelo D. En este video explico el mapa conceptual sobre las limitaciones al dominio, que es el tema de la unidad 2 de Derecho Civil II."),
  ("El dominio y su límite (30 s)", "Señalar la raíz del mapa y el cuadro “Punto de partida”.", "El artículo 599 del Código Civil define el dominio como el derecho de gozar y disponer de una cosa, pero conforme a la ley y respetando el derecho ajeno. Por eso no es absoluto. El artículo 747 dice que puede ser limitado, y la Constitución, en los artículos 66 numeral 26 y 321, le reconoce una función social y ambiental."),
  ("Propiedad fiduciaria (35 s)", "Señalar la primera columna.", "La primera limitación es la propiedad fiduciaria: la cosa debe pasar a otra persona si se cumple una condición, según el artículo 748. Intervienen el constituyente, el fiduciario, que es dueño mientras la condición está pendiente, y el fideicomisario, que la recibe al cumplirse. Por ejemplo, una madre deja su casa a su hijo para que pase a su nieta si se titula de médica."),
  ("Usufructo (40 s)", "Señalar la segunda columna.", "La segunda es el usufructo, el derecho de gozar de una cosa conservando su forma y sustancia, del artículo 778. Aquí conviven el nudo propietario, que sigue siendo el dueño, y el usufructuario, que usa la cosa y se queda con sus frutos. Es el caso del padre que transfiere su casa a su hijo, pero se reserva el usufructo de por vida: sigue viviendo ahí y cobrando arriendos, aunque el dueño ya es el hijo."),
  ("Uso y habitación (30 s)", "Señalar la tercera columna.", "La tercera es el uso y la habitación, del artículo 825. Es un goce más pequeño, solo para las necesidades personales del titular. Si se trata de vivir en una casa se llama habitación. Por ejemplo, una abuela que puede vivir en un cuarto, pero no arrendarlo ni poner una tienda."),
  ("Patrimonio familiar (35 s)", "Señalar la cuarta columna.", "La cuarta es el patrimonio familiar, del artículo 835. Una familia protege su casa: el bien queda fuera del alcance de los acreedores y no se puede vender ni embargar, con un tope de cuarenta y ocho mil dólares más cuatro mil por hijo."),
  ("Cierre (20 s)", "Señalar la franja inferior del mapa.", "En las cuatro figuras la persona sigue siendo dueña, pero no ejerce todas sus facultades. Y casi siempre la limitación existe para proteger a alguien. Gracias por su atención."),
 ],
 "B": [
  ("Saludo (15 s)", "Pantalla con el título del mapa.", "Buenas noches. Mi nombre es Jhonny Mauricio Padilla, estudiante de cuarto ciclo, paralelo D. Les presento mi mapa conceptual sobre cuatro limitaciones al dominio."),
  ("Para qué sirve el tema (30 s)", "Señalar la columna oscura de la izquierda.", "Ser dueño no significa poder hacer cualquier cosa con un bien. El Código Civil, en el artículo 599, dice que el dominio se ejerce conforme a la ley y respetando el derecho ajeno, y el artículo 747 enumera los casos en que se limita. Mi mapa los ordena en cuatro filas y en cada una respondo lo mismo: qué es, quiénes intervienen, cómo nace y un ejemplo."),
  ("Fila 1: fideicomiso (35 s)", "Recorrer la fila morada.", "En la propiedad fiduciaria, el bien tiene que pasar a otra persona cuando ocurra una condición, artículo 748. El fiduciario es dueño mientras tanto, y el fideicomisario lo recibe cuando la condición se cumple. Por ejemplo, un abuelo deja un terreno a su hija, que deberá entregarlo a su nieto cuando cumpla veinticinco años."),
  ("Fila 2: usufructo (40 s)", "Recorrer la fila azul verdosa.", "En el usufructo, artículo 778, una persona goza de un bien ajeno y debe devolverlo conservando su forma. El nudo propietario conserva el dominio y puede venderlo; el usufructuario se queda con el uso y los frutos. Pensemos en un padre que dona su departamento a su hija, pero se reserva el usufructo: vive ahí y cobra los arriendos mientras viva."),
  ("Fila 3: uso y habitación (30 s)", "Recorrer la fila naranja.", "El uso y la habitación, artículo 825, son un goce limitado a lo que la persona necesita. La habitación es el derecho de vivir en una casa. Por ejemplo, una tía que habita el segundo piso de la casa familiar, pero no puede arrendarlo ni abrir un negocio."),
  ("Fila 4: patrimonio familiar (35 s)", "Recorrer la fila verde.", "El patrimonio familiar, artículos 835 y siguientes, protege un inmueble para la familia: no se puede vender ni embargar. Es el caso de una madre soltera de Catamayo que protege su única casa para que no se la quiten por deudas."),
  ("Conclusión (20 s)", "Señalar el recuadro inferior.", "Lo que une a estas cuatro figuras es que el dueño conserva su derecho, pero una parte de sus facultades queda en manos de otra persona o depende de una condición. Muchas gracias."),
 ],
}

def guion(v):
    d = nuevo_doc()
    par(d, f"**Guion del video conceptual · versión {v}**", "l", 14, after=2)
    par(d, "Derecho Civil II · Unidad 2 · Limitaciones al dominio. Duración aproximada: 3 minutos y medio. Para grabar con el mapa en pantalla (por ejemplo, con la grabación de pantalla de Zoom o de PowerPoint). Es una guía: conviene decirlo con tus palabras, no leerlo.", "j", 10, after=8, color="555555")
    filas = [["Parte", "Qué mostrar", "Qué decir"]] + [[a, b, c] for a, b, c in GUION[v]]
    tabla(d, filas, [2.8, 3.6, 9.6], size=9.5)
    par(d, "**Antes de subir:** el video y el mapa van en una sola entrega en el EVA, hasta el domingo 13 de diciembre (lo indicó la docente en la tutoría de la semana 9). Revisa que el audio se escuche y que el mapa sea legible en pantalla completa.", "j", 10)
    d.save(os.path.join(OUT, f"AA - Guion del video - Limitaciones al dominio - {v}.docx"))

aa_A(); aa_B(); guion("A"); guion("B")
print("AA ok")
