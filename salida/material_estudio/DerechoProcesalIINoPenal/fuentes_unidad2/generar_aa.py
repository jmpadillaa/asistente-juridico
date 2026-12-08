# AA Derecho Procesal II, unidad 2: storyboard jurídico comparativo + conclusión argumentada, versiones A y B.
# Uso: python -I generar_aa.py <carpeta_salida>  (antes: bash capturar_storyboard.sh para los PNG)
import os, sys
from docx.shared import Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docx_util import *

AQUI = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
N = {"n": 0}
ACT = "Aprendizaje autónomo (AA): storyboard jurídico comparativo"


def P(d, t, **kw):
    N["n"] += len(t.replace("*", "").split())
    return par(d, t, **kw)


REFS = [
    "Asamblea Nacional. (2015). *Código Orgánico General de Procesos*. Registro Oficial Suplemento 506 (texto consultado con reformas a febrero de 2021, Lexis Finder).",
    "Asamblea Constituyente. (2008). *Constitución de la República del Ecuador*. Registro Oficial 449.",
    "Ramírez Romero, C. (Ed.). (2015). *Principales cuestiones acerca del Código Orgánico General de Procesos en preguntas y respuestas*. Corte Nacional de Justicia.",
]


def cierre(d):
    referencias(d, REFS)
    titulo(d, "Notas sobre las fuentes", 2)
    par(d, "Los términos y las reglas de cada escena se tomaron del COGEP en el texto de Lexis Finder (2021); conviene confirmar su vigencia antes de entregar. Los casos que acompañan las escenas son hipotéticos y coinciden con los del portafolio jurídico de esta unidad. Para diseñar las láminas y redactar el borrador usé un asistente de inteligencia artificial (Claude, de Anthropic); comprobé los artículos citados contra el texto de la norma y revisé el contenido antes de entregarlo.", size=9.5)


def lamina(d, png, titulo_txt):
    seccion(d, True)
    par(d, f"**{titulo_txt}**", "l", 12, after=4)
    w, h = Image.open(os.path.join(AQUI, png)).size
    ancho = min(26.6, 14.6 * w / h)
    d.add_picture(os.path.join(AQUI, png), width=Cm(ancho))
    d.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER


# ------------------------------------------------------------------ A
def aa_A():
    d = nuevo_doc(); numeracion_paginas(d)
    portada(d, ACT, "Del escrito de demanda a la sentencia: el procedimiento ordinario y el procedimiento sumario en viñetas")
    titulo(d, "Cómo leer el storyboard")
    par(d, "El storyboard cuenta dos procesos en viñetas, desde la presentación de la demanda hasta la sentencia. El procedimiento ordinario (azul) ocupa nueve escenas y el sumario (verde), ocho. Cada viñeta tiene tres partes: un dibujo de la actuación, una franja amarilla con lo que ocurre en un caso de ejemplo y, debajo, los seis elementos que pide la guía (actuación, sujeto, finalidad, término, decisión del juzgador y norma). La última lámina es la escena final con la conclusión comparativa de las tres audiencias.")
    par(d, "Los casos de ejemplo son los del portafolio jurídico: Rosa, que demanda la resolución del contrato de construcción de su casa (ordinario), y Jorge, que pide una servidumbre de tránsito para su terreno sin salida (sumario).")
    lamina(d, "sbA_1.png", "Lámina 1. Procedimiento ordinario, escenas 1 a 5")
    lamina(d, "sbA_2.png", "Lámina 2. Procedimiento ordinario, escenas 6 a 9")
    lamina(d, "sbA_3.png", "Lámina 3. Procedimiento sumario, escenas 1 a 4")
    lamina(d, "sbA_4.png", "Lámina 4. Procedimiento sumario, escenas 5 a 8")
    lamina(d, "sbA_5.png", "Lámina 5. Escena final: las tres audiencias")
    seccion(d, False)
    N["n"] = 0
    titulo(d, "Conclusión argumentada")
    P(d, "Al poner los dos procedimientos uno junto al otro, las primeras escenas casi no se distinguen: en ambos hay demanda con los requisitos del art. 142, calificación en cinco días (art. 146) y citación. La diferencia aparece en la contestación y se vuelve evidente en las audiencias.")
    P(d, "**La audiencia preliminar** es la que más trabajo hace sin practicar prueba. En ella el juez resuelve las excepciones previas, sanea el proceso, fija el objeto de la controversia, promueve la conciliación de manera obligatoria y decide qué pruebas admite (art. 294). Ramírez Romero (2015) la considera la etapa más importante del nuevo proceso no penal, porque allí se depura el litigio y se define qué se va a probar (p. 25). En el caso de Rosa, esa audiencia sirve para que el informe pericial de la inspección preparatoria llegue al juicio ya admitido y discutido.")
    P(d, "**La audiencia de juicio** tiene una sola tarea: practicar la prueba admitida y escuchar los alegatos, para que el juez dicte sentencia oral al final (art. 297). Se realiza en máximo 30 días después de la preliminar. Su ventaja es que llega con el debate ya ordenado; su costo es el tiempo, porque el ordinario necesita dos convocatorias.")
    P(d, "**La audiencia única** del sumario concentra en un solo acto lo que el ordinario reparte en dos. En la primera fase hay saneamiento, fijación de los puntos en debate y conciliación; en la segunda, debate probatorio, alegatos y práctica de pruebas (art. 333.4). Ramírez Romero (2015) lo resume al explicar que el ordinario tiene dos audiencias y el sumario una sola dividida en dos fases (p. 79). Esa concentración tiene reglas que la acompañan: la contestación se reduce a 15 días, no se puede reformar la demanda y solo se admite reconvención conexa (art. 333.1 a 333.3).")
    P(d, "La comparación me deja una idea práctica. La ley no elige el procedimiento por la importancia del asunto, sino por su naturaleza: el art. 289 envía al ordinario todo lo que no tiene trámite especial, y el art. 332 enumera lo que debe resolverse rápido, como las servidumbres y las acciones posesorias. Para el abogado, eso significa que en el sumario la demanda debe estar completa desde el principio, porque no habrá una segunda audiencia para corregir el rumbo.")
    n = N["n"]
    cierre(d)
    return d, n


# ------------------------------------------------------------------ B
def aa_B():
    d = nuevo_doc(); numeracion_paginas(d)
    portada(d, ACT, "Dos procesos en paralelo: storyboard comparativo del procedimiento ordinario y del procedimiento sumario")
    titulo(d, "Presentación")
    par(d, "Elegí la forma de una cinta de película con dos carriles: arriba corre el procedimiento ordinario y abajo el sumario, alineados por momentos procesales. Así se ve, en cada toma, qué pasa al mismo tiempo en uno y otro, y dónde el sumario se adelanta. Cada cuadro trae un dibujo, una línea del caso de ejemplo y los seis elementos que pide la guía: actuación, sujeto, finalidad, término, decisión del juzgador y norma.")
    par(d, "Los casos son los del portafolio jurídico de esta unidad: Patricia reclama a sus vecinos de arriba los daños por filtraciones (ordinario) y Manuel pide detener el cerramiento que su vecino levanta en el terreno que él posee (sumario). La cuarta toma contiene la conclusión comparativa de las tres audiencias.")
    lamina(d, "sbB_1.png", "Primera toma. La demanda llega al juzgado")
    lamina(d, "sbB_2.png", "Segunda toma. Contestación y convocatoria")
    lamina(d, "sbB_3.png", "Tercera toma. Audiencias y sentencia")
    lamina(d, "sbB_4.png", "Cuarta toma. Conclusión: las tres audiencias")
    seccion(d, False)
    N["n"] = 0
    titulo(d, "Conclusión argumentada")
    P(d, "Las dos cintas avanzan juntas en la primera toma y se separan en la segunda. Mientras Héctor y Gloria tienen 30 días para contestar y pueden reconvenir por cualquier pretensión (art. 291), Darío tiene 15 días y solo podría reconvenir por algo conexo (art. 333.2 y 333.3). Desde ese momento el sumario va un paso adelante.")
    P(d, "La tercera toma muestra la diferencia principal. En el ordinario hay dos audiencias con funciones distintas. La **preliminar** prepara el juicio: excepciones previas, saneamiento, objeto de la controversia, conciliación y admisión de prueba (art. 294). Ramírez Romero (2015) la describe como la etapa procesal más importante del nuevo sistema, porque concentra el saneamiento y la depuración de la prueba (p. 25). La de **juicio** se dedica solo a practicar esa prueba y a los alegatos, y termina con la sentencia oral (art. 297). En el caso de Patricia la separación tiene sentido: la pericia sobre el origen de la filtración y la inspección de los dos departamentos se admiten primero y se practican después, con tiempo para preparar a los testigos.")
    P(d, "La **audiencia única** del sumario hace en un día lo que el ordinario hace en dos. La primera fase sanea, fija los puntos en debate y busca conciliación; la segunda practica la prueba y recibe los alegatos (art. 333.4). Ramírez Romero (2015) lo explica al señalar que el sumario tiene una sola audiencia dividida en dos fases (p. 79). Para Manuel esto es decisivo: la obra de su vecino avanza cada semana, y la audiencia debe realizarse dentro de los 30 días siguientes a la contestación.")
    P(d, "Las tres audiencias comparten algo: en todas rigen la oralidad y la inmediación, y el juez resuelve en el mismo acto lo que se le plantea. Lo que cambia es cuánto tiempo y cuántas oportunidades tienen las partes. El ordinario da margen para reformar la demanda y reconvenir; el sumario no permite reformar (art. 333.1) y exige que la prueba esté lista desde el primer escrito. Por eso, antes de redactar la demanda, el abogado tiene que saber por cuál de las dos cintas va a correr su caso.")
    n = N["n"]
    cierre(d)
    return d, n


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for v, fn in (("A", aa_A), ("B", aa_B)):
        d, n = fn()
        p = os.path.join(OUT, f"AA - Storyboard juridico comparativo ordinario y sumario - Unidad2 - {v}.docx")
        d.save(p)
        print(v, "palabras de la conclusión:", n, "->", os.path.basename(p))
