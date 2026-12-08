# Video foro Civil II, unidad 2: notas de participación (A y B).
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from docx_util import *

OUT = sys.argv[1]

BASE = [
    ["Modo", "Norma", "Idea en una línea", "Ejemplo"],
    ["Ocupación", "CC, art. 622", "Se adquieren cosas que no son de nadie y cuya adquisición la ley no prohíbe", "Quien pesca en el mar se hace dueño del pez"],
    ["Accesión", "CC, art. 659", "El dueño de una cosa pasa a serlo de lo que ella produce o se le junta", "El dueño de la vaca lo es también de la cría"],
    ["Tradición", "CC, arts. 686 y 702", "Entrega que hace el dueño con intención de transferir y del otro lado intención de adquirir; en inmuebles, por inscripción", "Compraventa de una casa: dueño recién cuando se inscribe la escritura"],
    ["Sucesión por causa de muerte", "CC, art. 993", "Se sucede a una persona difunta a título universal o singular", "Los hijos heredan la casa del padre"],
    ["Prescripción", "CC, arts. 2392, 2410 y 2411", "Se gana una cosa ajena por poseerla el tiempo y con los requisitos legales", "Quien posee un lote quince años como dueño"],
]

def vf(v):
    d = nuevo_doc()
    if v == "A":
        par(d, "**Video foro · Los modos de adquirir el dominio · Notas de participación (A)**", "l", 14, after=2)
        par(d, "Derecho Civil II · Unidad 2 · Semana 11 (7 al 13 de diciembre). Formato de la sesión: 24 minutos de exposición de la docente, 12 minutos para que los estudiantes compartan sus reflexiones de forma oral o escrita y 12 minutos de cierre. Estas notas sirven para intervenir en esos 12 minutos.", "j", 10, color="555555")
        titulo(d, "1. Repaso rápido (para tener a mano)")
        tabla(d, BASE, [2.8, 2.8, 5.6, 4.8], size=9)
        par(d, "El art. 603 enumera los modos. Desde la reforma de 2021 añade además la sentencia ejecutoriada de extinción de dominio.", size=10)
        titulo(d, "2. Reflexiones listas para decir (elige una o dos)")
        for t, x in [
            ("Título y modo no son lo mismo.", "Un contrato de compraventa no me hace dueño todavía: es el título. El modo es la tradición, y en los inmuebles se cumple con la inscripción en el Registro de la Propiedad (art. 702). Por eso hay tantas personas en Loja que compraron un lote con un papel privado y siguen sin ser dueñas: tienen la posesión, pero no el dominio."),
            ("La prescripción cumple una función social.", "Puede parecer injusto que alguien gane una cosa ajena por el paso del tiempo, pero la ley premia a quien trabaja y cuida el bien, y castiga el abandono del dueño. Además no es automática: hay que probar quince años de posesión pacífica, pública y con ánimo de dueño (arts. 2410 y 2411), y la sentencia debe inscribirse (art. 2413)."),
            ("Ordinaria y extraordinaria se distinguen por la posesión.", "La ordinaria exige posesión regular: justo título, buena fe y tradición, y le bastan cinco años en inmuebles (arts. 2407 y 2408). La extraordinaria no pide título, presume la buena fe y procede incluso contra título inscrito, pero exige quince años (arts. 2410 y 2411)."),
        ]:
            par(d, f"**{t}** {x}")
        titulo(d, "3. Preguntas que pueden salir y cómo responder")
        viñetas(d, [
            "**¿Cuál es el modo más usado en la vida diaria?** La tradición, porque está detrás de toda compraventa.",
            "**¿Se puede prescribir un bien público?** No. Solo los bienes que están en el comercio (art. 2398).",
            "**¿Qué interrumpe la prescripción?** La pérdida de la posesión (interrupción natural, art. 2402) o la demanda del que se pretende dueño (interrupción civil, art. 2403).",
            "**¿Quien arrienda puede prescribir?** En principio no: el título de mera tenencia hace presumir mala fe, salvo las dos circunstancias del art. 2410, regla 4.",
        ])
    else:
        par(d, "**Notas para el video foro síncrono (B): modos de adquirir la propiedad**", "l", 14, after=2)
        par(d, "Civil II · Unidad 2. La sesión tiene tres momentos: exposición de la docente, reflexiones de los estudiantes (12 minutos, de palabra o por escrito en el chat) y cierre con retroalimentación.", "j", 10, color="555555")
        titulo(d, "1. Los cinco modos clásicos del art. 603")
        tabla(d, [["Modo", "Base legal", "Qué es", "Caso"]] + [r for r in BASE[1:]], [2.8, 2.8, 5.6, 4.8], size=9)
        titulo(d, "2. Tres ideas para intervenir")
        viñetas(d, [
            "**Comprar no es lo mismo que ser dueño.** En Ecuador seguimos el sistema de título y modo: el contrato es el título y la tradición es el modo. En un inmueble, la tradición se hace inscribiendo el título en el Registro de la Propiedad (art. 702). Quien compró con un documento privado solo es poseedor.",
            "**La prescripción no premia al aprovechado, premia al que trabaja el bien.** El art. 715 reputa dueño al poseedor mientras otro no justifique serlo. Si el dueño abandona su bien durante quince años y otra persona lo cuida y lo hace producir como propio, la ley da prioridad a esta última (arts. 2410 y 2411).",
            "**La diferencia entre las dos prescripciones está en la calidad de la posesión.** Con posesión regular basta la ordinaria (cinco años en inmuebles, art. 2408); sin título, solo queda la extraordinaria, de quince años, pero que vale contra título inscrito (art. 2410).",
        ])
        titulo(d, "3. Si la docente pregunta")
        tabla(d, [
            ["Pregunta", "Respuesta corta"],
            ["¿Qué modos son entre vivos y cuál por causa de muerte?", "Entre vivos: ocupación, accesión, tradición y prescripción. Por causa de muerte: la sucesión"],
            ["¿Qué modos son originarios?", "Ocupación, accesión y prescripción: el dominio no viene de un dueño anterior. Derivativos: tradición y sucesión"],
            ["¿Qué hace la sentencia de prescripción?", "Hace las veces de escritura pública y debe inscribirse para valer contra terceros (art. 2413)"],
            ["¿Cuándo no hay prescripción aunque pase el tiempo?", "Si la posesión fue violenta o clandestina, si hubo interrupción o si se poseía con título de mera tenencia (arts. 724, 2401 a 2403 y 2410.4)"],
        ], [6, 10], size=9)
    d.save(os.path.join(OUT, f"ACD - Video foro Modos de adquirir el dominio - notas - {v}.docx"))

vf("A"); vf("B")
print("VF ok")
