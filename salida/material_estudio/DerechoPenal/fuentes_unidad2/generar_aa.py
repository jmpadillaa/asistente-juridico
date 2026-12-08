# AA Derecho Penal, unidad 2: organizador gráfico de la antijuridicidad + nota explicativa, versiones A y B.
# Uso: python -I generar_aa.py <carpeta_salida>  (antes: bash capturar.sh para los PNG)
import os, sys
from docx.shared import Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docx_util import *

AQUI = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
N = {"n": 0}


def P(d, t, **kw):
    N["n"] += len(t.replace("*", "").split())
    return par(d, t, **kw)


REFS = [
    "Albán Gómez, E. (2011). *Manual de derecho penal ecuatoriano: Tomo 1. Parte general*. Ediciones Legales.",
    "Asamblea Constituyente. (2008). *Constitución de la República del Ecuador*. Registro Oficial 449.",
    "Asamblea Nacional. (2014). *Código Orgánico Integral Penal*. Registro Oficial Suplemento 180 (texto consultado con reformas a febrero de 2021, Lexis Finder).",
    "Roxin, C. (1997). *Derecho penal: Parte general. Tomo I: Fundamentos. La estructura de la teoría del delito* (D.-M. Luzón Peña, M. Díaz y García Conlledo y J. de Vicente Remesal, Trads.). Civitas.",
    "Zaffaroni, E. R., Alagia, A., y Slokar, A. (2002). *Derecho penal: Parte general* (2.ª ed.). Ediar.",
]


def cierre(d):
    referencias(d, REFS)
    titulo(d, "Notas sobre las fuentes", 2)
    par(d, "La guía remite al capítulo 18 del *Manual de Derecho Penal. Parte General* (2006) de Zaffaroni, que no está disponible en la carpeta del curso. Usé el capítulo XVIII del *Tratado* de Zaffaroni, Alagia y Slokar (2002, pp. 589-606), que es la lectura que el docente indicó en la tutoría de la semana 10. Los artículos del COIP y de la Constitución se leyeron en los textos de Lexis Finder (2021); conviene confirmar su vigencia en JURLEX antes de entregar.", size=9.5)
    par(d, "Uso de herramientas digitales: para diseñar el organizador y redactar el borrador usé un asistente de inteligencia artificial (Claude, de Anthropic). Comprobé las normas y las páginas citadas contra los textos originales y revisé el contenido antes de entregarlo.", size=9.5)


def pieza(d, png, titulo_txt):
    seccion(d, True)
    par(d, f"**{titulo_txt}**", "l", 12, after=4)
    d.add_picture(os.path.join(AQUI, png), width=Cm(26.6))
    d.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    seccion(d, False)


# ------------------------------------------------------------------ A
def aa_A():
    d = nuevo_doc(); numeracion_paginas(d)
    portada(d, "Aprendizaje autónomo (AA 1): organizador gráfico con nota explicativa", "La antijuridicidad: concepto, contenido formal y material, y función limitadora del poder punitivo")
    pieza(d, "organizador_A.png", "Organizador gráfico: la antijuridicidad")
    N["n"] = 0
    titulo(d, "Nota explicativa")
    P(d, "El organizador parte de una sola idea, colocada en el centro: la antijuridicidad es el juicio que decide si una conducta que ya es típica está, además, prohibida por el orden jurídico o si algún permiso la autoriza. De esa idea salen cinco ramas, una por cada contenido que pide la guía. Las ordené de izquierda a derecha siguiendo el camino que recorre quien analiza un caso: primero qué dice la ley, luego qué se valora, después cómo se relaciona con la categoría anterior y, al final, qué pasa cuando la antijuridicidad se excluye.")
    P(d, "**Concepto legal.** La primera rama transcribe el núcleo del art. 29 del COIP: la conducta es antijurídica cuando amenaza o lesiona, sin justa causa, un bien jurídico protegido. Lo separé en tres comprobaciones porque cada una puede fallar por su lado. Si no hay conducta típica, el análisis no llega hasta aquí; si no hay afectación del bien jurídico, falta lesividad; si hay justa causa, la conducta está justificada. La conecto con el art. 18, que define la infracción como conducta típica, antijurídica y culpable, para que se vea el lugar que ocupa en la estructura del delito.")
    P(d, "**Formal y material.** La segunda rama pone las dos dimensiones una debajo de la otra, y no enfrentadas, por una razón: Zaffaroni, Alagia y Slokar (2002) sostienen que no existen dos conceptos de antijuridicidad, porque esta siempre es material, en cuanto supone una afectación efectiva del bien jurídico, y siempre es formal, porque su fundamento solo puede partir del texto legal (p. 600). De ahí sacan una consecuencia que me pareció importante destacar: no hay injusto supralegal ni causas de justificación supralegales. Los autores recuerdan que el concepto material, desligado de la ley, se usó en el pasado para castigar sin norma previa (pp. 598-599). Por eso el último cuadro de la rama insiste en que la dimensión material no permite castigar al margen de la ley.")
    P(d, "**Desvalor de acción y de resultado.** La tercera rama distingue cómo actuó el sujeto de lo que le ocurrió al bien jurídico. Roxin (1997) explica que hoy se exige en todo injusto la unión de ambos desvalores: si falta el resultado pero hay desvalor de acción, se trata de una tentativa; si hay resultado pero no desvalor de acción, no hay injusto (p. 319). Esto ayuda a entender por qué el COIP castiga distinto la lesión dolosa y la culposa aunque la herida sea la misma (art. 152, último inciso). Ubiqué esta rama en el centro porque une las dos dimensiones anteriores con la tipicidad: el dolo y la culpa forman parte del tipo, y el resultado expresa la lesividad que exige el art. 29.")
    P(d, "**Relación con la tipicidad.** La cuarta rama explica por qué una conducta típica no es todavía una conducta prohibida. Para Zaffaroni et al. (2002), la tipicidad es solo ratio cognoscendi, es decir, un indicio de la antijuridicidad, y la prohibición se confirma cuando no hay un precepto permisivo que ampare la conducta (p. 591). Albán Gómez (2011) lo explica de forma parecida: la tipicidad es un indicio, pero puede haber conductas típicas que no sean antijurídicas (p. 109). La rama termina en el concepto de injusto penal (conducta típica y antijurídica) porque es el puente hacia la culpabilidad.")
    P(d, "**Exclusión y efectos.** La última rama recoge las causas del art. 30 (legítima defensa, estado de necesidad, orden legítima y deber legal) y sus efectos. El principal está en la misma norma: no existe infracción penal. De ahí se siguen dos consecuencias que el gráfico señala: no se analiza la culpabilidad y no hay participación punible en un hecho justificado. Añadí dos matices. El primero es el exceso del art. 31, que no elimina la pena sino que la reduce. El segundo es que la justificación penal no siempre borra la obligación civil de reparar, punto que Zaffaroni et al. (2002) desarrollan al tratar la unidad del orden jurídico (p. 597).")
    P(d, "**Función limitadora.** El recuadro inferior atraviesa todas las ramas porque la antijuridicidad no es solo una etapa del análisis, sino un freno al poder punitivo. Se apoya en la mínima intervención (COIP, art. 3), en la legalidad (Constitución, art. 76.3), en la garantía de que nadie está obligado a dejar de hacer lo que la ley no prohíbe (art. 66.29.d) y en la proporcionalidad (art. 76.6). El ejemplo final, tomado del caso del APE, resume el recorrido: quien lesiona a su agresor al defenderse realiza una conducta típica, pero justificada, y por eso no comete delito.")
    n = N["n"]
    cierre(d)
    return d, n


# ------------------------------------------------------------------ B
def aa_B():
    d = nuevo_doc(); numeracion_paginas(d)
    portada(d, "Aprendizaje autónomo (AA 1): infografía con nota explicativa", "¿Cuándo una conducta típica es antijurídica? La antijuridicidad en el COIP y en la doctrina")
    pieza(d, "organizador_B.png", "Infografía: ¿cuándo una conducta típica es antijurídica?")
    N["n"] = 0
    titulo(d, "Nota explicativa")
    P(d, "Elegí presentar la antijuridicidad como un recorrido de tres pasos porque así se usa en la práctica: frente a un caso concreto, nadie empieza por la definición, sino por preguntas. La franja superior de la infografía contiene esas tres preguntas; la franja del medio muestra las dos salidas posibles; y los recuadros inferiores explican los conceptos que sostienen cada paso.")
    P(d, "**Primer paso: la tipicidad como punto de partida.** La infografía empieza en la tipicidad y no en la antijuridicidad porque el art. 29 del COIP habla de la «conducta penalmente relevante», es decir, de una conducta que ya pasó el filtro del tipo. Albán Gómez (2011) explica que la tipicidad es un indicio de antijuridicidad, pero que una conducta típica puede no ser antijurídica cuando concurre una causa de justificación (p. 109). Zaffaroni, Alagia y Slokar (2002) lo dicen con otra fórmula: la tipicidad es ratio cognoscendi de la antijuridicidad, y la prohibición solo queda confirmada cuando ningún precepto permisivo ampara la conducta (p. 591). La flecha entre el paso 1 y el paso 2 representa esa relación de indicio, no de conclusión.")
    P(d, "**Segundo paso: la lesividad.** Aquí aparece el contenido material. El art. 29 exige que la conducta amenace o lesione un bien jurídico protegido; la desaprobación moral no basta. En el recuadro de abajo explico que lo formal y lo material no son dos antijuridicidades: para Zaffaroni et al. (2002), la antijuridicidad siempre es material, porque implica una afectación efectiva del bien jurídico, y siempre es formal, porque su fundamento parte de la ley (p. 600). Puse ambas dimensiones dentro de un mismo recuadro para mostrar que son dos caras de una sola categoría. La consecuencia práctica es que no hay delitos fuera de la ley ni justificaciones inventadas por el juez.")
    P(d, "**El desvalor de acción y de resultado.** Este recuadro explica qué se mide en el paso 2. El desvalor de resultado es lo que sufre el bien jurídico; el desvalor de acción, la forma en que el sujeto actuó. Roxin (1997) señala que la realización del tipo presupone siempre ambos: sin resultado puede haber tentativa, pero sin desvalor de acción no hay injusto (p. 319). Usé el ejemplo de la lesión dolosa frente a la culposa porque el COIP las castiga de manera distinta aunque el daño sea igual (art. 152), y eso solo se explica por el desvalor de acción.")
    P(d, "**Tercer paso: la justa causa.** La expresión «sin justa causa» del art. 29 se concreta en el art. 30: legítima defensa, estado de necesidad, orden legítima y cumplimiento de un deber legal. Cada causa tiene requisitos propios (arts. 32 y 33), y la infografía advierte que deben concurrir todos; invocar una causa no basta.")
    P(d, "**Las dos salidas.** La franja del medio es la parte más importante del gráfico. Si no hay justa causa, la conducta típica y antijurídica forma el injusto penal y el análisis pasa a la culpabilidad (art. 34). Si hay justa causa, el art. 30 dice que no existe infracción penal: no se analiza la culpabilidad, no hay participación punible y, si el sujeto se excedió, la pena se reduce (art. 31). Agregué que puede quedar una responsabilidad civil, porque Zaffaroni et al. (2002) aclaran que una conducta lícita para el derecho penal puede generar obligaciones en otras ramas por fundamentos distintos (p. 597). Pinté las salidas de rojo y verde para que se lea a primera vista cuál lleva al delito.")
    P(d, "**Función limitadora.** El tercer recuadro inferior explica por qué todo esto importa más allá de la técnica: la antijuridicidad impide castigar el ejercicio legítimo de un derecho. Se conecta con la mínima intervención (COIP, art. 3), la legalidad (Constitución, art. 76.3), la libertad de hacer lo que la ley no prohíbe (art. 66.29.d) y la proporcionalidad (art. 76.6).")
    P(d, "**Ejemplo aplicado.** Cerré con el caso del APE de esta unidad para mostrar los tres pasos en un hecho real: Roberto lesiona a Daniel, la conducta es típica y lesiva, pero está amparada por la legítima defensa. El resultado es el que anuncia la pregunta del título: una conducta típica puede ser lícita.")
    n = N["n"]
    cierre(d)
    return d, n


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for v, fn, nombre in (("A", aa_A, "Organizador grafico"), ("B", aa_B, "Infografia")):
        d, n = fn()
        p = os.path.join(OUT, f"AA - {nombre} La antijuridicidad - Unidad2 - {v}.docx")
        d.save(p)
        print(v, "palabras de la nota:", n, "->", p)
