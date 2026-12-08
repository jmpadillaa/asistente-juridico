# Genera organizador_A.html y organizador_B.html (antijuridicidad, Penal, unidad 2).
# Uso: python -I generar_organizadores.py <carpeta_salida>; luego se capturan con Edge headless (ver capturar.ps1).
import sys, os

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
PIE = "Jhonny Mauricio Padilla Alvear · Derecho Penal · Unidad II · Aprendizaje autónomo · UNL, IV ciclo, paralelo D"

BASE = """
* { box-sizing: border-box }
body { margin: 0; font-family: "Segoe UI", Arial, sans-serif; color: #1d1d1d; background: #fff }
.pg { width: 1600px; height: 1000px; position: relative; overflow: hidden; padding: 22px 26px }
h1 { margin: 0; font-size: 30px; letter-spacing: .3px }
.sub { font-size: 14px; color: #555; margin-top: 3px }
.pie { margin-top: 12px; font-size: 12px; color: #777 }
b { font-weight: 700 }
small { display: block; font-size: 12.5px; color: #444; margin-top: 4px }
"""

# ------------------------------------------------------------------ A: organizador jerárquico
CSS_A = BASE + """
.root { margin: 14px auto 0; width: 820px; border: 2.5px solid #7a1f1f; background: #fbeeee; border-radius: 12px; padding: 12px 18px; text-align: center; font-size: 16px; line-height: 1.35 }
.root .t { font-size: 24px; font-weight: 800; color: #7a1f1f; letter-spacing: 1px }
.tronco { width: 2px; height: 22px; background: #555; margin: 0 auto }
.barra { height: 2px; background: #555; margin: 0 118px }
.cols { display: grid; grid-template-columns: repeat(5, 1fr); gap: 14px; margin-top: 0 }
.col { position: relative; padding-top: 34px }
.col:before { content: ""; position: absolute; left: 50%; top: 0; width: 2px; height: 12px; background: #555 }
.enl { position: absolute; top: 12px; left: 0; right: 0; text-align: center; font-size: 12.5px; font-style: italic; color: #444 }
.hd { border-radius: 9px; color: #fff; font-weight: 700; font-size: 16px; padding: 8px 10px; text-align: center }
.bx { border: 1.6px solid; border-radius: 9px; padding: 8px 10px; font-size: 13.6px; line-height: 1.33; margin-top: 8px; background: #fff }
.lim { margin-top: 14px; border: 2px dashed #7a1f1f; border-radius: 10px; padding: 9px 14px; font-size: 14.2px; line-height: 1.35; background: #fffaf3 }
"""

COLS_A = [
    ("#1f4e79", "#e8f0f8", "1. Concepto legal", "se define en", [
        "<b>Art. 29 COIP:</b> la conducta penalmente relevante es antijurídica cuando <b>amenaza o lesiona</b>, <b>sin justa causa</b>, un <b>bien jurídico</b> protegido por el Código.",
        "Tres comprobaciones: conducta típica + afectación (lesión o peligro) + ausencia de justificación.",
        "Es la segunda categoría del delito: conducta típica, antijurídica y culpable (art. 18).",
    ]),
    ("#2e7d32", "#ecf6ec", "2. Formal y material", "tiene dos dimensiones", [
        "<b>Formal:</b> contradicción entre la conducta y el ordenamiento jurídico. Su fundamento es la ley.",
        "<b>Material:</b> lesividad, afectación efectiva de un bien jurídico (vida, propiedad, libertad).",
        "No son dos antijuridicidades: siempre es formal y siempre material, y no permite castigar al margen de la ley (Zaffaroni et al., 2002, p. 600).",
    ]),
    ("#8a5a00", "#fbf3e3", "3. Desvalor de acción y de resultado", "se valora por", [
        "<b>Desvalor de acción:</b> cómo actuó el sujeto: modalidad, riesgo desaprobado, dolo o culpa.",
        "<b>Desvalor de resultado:</b> qué le pasó al bien jurídico: lesión o puesta en peligro.",
        "El injusto une ambos: sin resultado hay tentativa; sin desvalor de acción no hay injusto (Roxin, 1997, p. 319).",
    ]),
    ("#5b2c83", "#f2ecf8", "4. Relación con la tipicidad", "se conecta con", [
        "La tipicidad es <b>indicio</b> (ratio cognoscendi) de la antijuridicidad, no prueba de ella.",
        "Típico + antijurídico = <b>injusto penal</b>. La culpabilidad es el reproche posterior.",
        "Atipicidad y justificación son licitudes distintas: la segunda exige un permiso legal (Zaffaroni et al., 2002, p. 591).",
    ]),
    ("#7a1f1f", "#fbeeee", "5. Exclusión y efectos", "se excluye por", [
        "<b>Causas (art. 30):</b> legítima defensa (art. 33), estado de necesidad (art. 32), orden legítima o deber legal (arts. 30 y 30.1).",
        "<b>Efectos:</b> no existe infracción penal; no se analiza la culpabilidad; no hay participación punible en el hecho justificado.",
        "Si se excede el permiso: pena reducida (art. 31). Puede quedar responsabilidad civil.",
    ]),
]


def organizador_A():
    h = [f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS_A}</style></head><body><div class="pg">']
    h.append('<h1>La antijuridicidad: organizador gráfico</h1>')
    h.append('<div class="sub">Concepto, contenido formal y material, y función limitadora del poder punitivo (COIP, arts. 18 y 29 a 33)</div>')
    h.append('<div class="root"><div class="t">ANTIJURIDICIDAD</div>Juicio que confirma si una conducta típica contradice el orden jurídico en su conjunto o si un permiso la autoriza.<small>Pregunta que responde: ¿puede una conducta típica estar permitida?</small></div>')
    h.append('<div class="tronco"></div><div class="barra"></div><div class="cols">')
    for col, bg, t, enl, items in COLS_A:
        h.append(f'<div class="col"><div class="enl">{enl}</div><div class="hd" style="background:{col}">{t}</div>')
        for i, it in enumerate(items):
            fondo = bg if i == 0 else "#fff"
            h.append(f'<div class="bx" style="border-color:{col};background:{fondo}">{it}</div>')
        h.append('</div>')
    h.append('</div>')
    h.append('<div class="lim"><b>Función limitadora:</b> el Estado solo puede castigar conductas que afecten bienes jurídicos sin justa causa. Se apoya en la mínima intervención (COIP, art. 3), la legalidad (Constitución, art. 76.3), la libertad de hacer lo que la ley no prohíbe (art. 66.29.d) y la proporcionalidad (art. 76.6). <b>Ejemplo:</b> quien lesiona a otro al repeler una agresión actual e ilegítima realiza una conducta típica (art. 152), pero justificada (art. 33): no hay delito.</div>')
    h.append(f'<div class="pie">{PIE}</div></div></body></html>')
    return "".join(h)


# ------------------------------------------------------------------ B: infografía de flujo
CSS_B = BASE + """
.flujo { display: flex; align-items: stretch; gap: 0; margin-top: 16px }
.paso { flex: 1; border-radius: 11px; padding: 10px 12px; font-size: 14px; line-height: 1.33; color: #1d1d1d; border: 2px solid }
.paso .n { font-size: 12px; font-weight: 700; letter-spacing: 1px; text-transform: uppercase }
.paso .q { font-size: 17px; font-weight: 700; margin: 2px 0 4px }
.fl { width: 40px; display: flex; align-items: center; justify-content: center; font-size: 30px; color: #666 }
.res { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-top: 14px }
.r { border-radius: 11px; padding: 10px 14px; font-size: 14px; line-height: 1.35 }
.grid { display: grid; grid-template-columns: 1.05fr 1fr 1fr; gap: 16px; margin-top: 14px }
.card { border: 1.6px solid #c9c9c9; border-radius: 11px; padding: 10px 13px; font-size: 13.6px; line-height: 1.35 }
.card h3 { margin: 0 0 5px; font-size: 16px }
.vs { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: 4px }
.vs div { border-radius: 8px; padding: 6px 8px; background: #f4f4f4 }
"""


def organizador_B():
    h = [f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS_B}</style></head><body><div class="pg">']
    h.append('<h1>¿Cuándo una conducta típica es antijurídica?</h1>')
    h.append('<div class="sub">Infografía sobre la antijuridicidad en el COIP y en la doctrina (Zaffaroni, Alagia y Slokar, 2002, cap. XVIII; Roxin, 1997; Albán Gómez, 2011)</div>')
    pasos = [
        ("#1f4e79", "#e8f0f8", "Paso 1 · Tipicidad", "¿La conducta encaja en un tipo?", "Si no encaja, es atípica y el análisis termina. Si encaja, hay un <b>indicio</b> de antijuridicidad, no una conclusión (Albán Gómez, 2011, p. 109)."),
        ("#2e7d32", "#ecf6ec", "Paso 2 · Lesividad", "¿Amenaza o lesiona un bien jurídico?", "Art. 29 COIP: debe haber lesión o peligro para un bien protegido por el Código. No basta la desaprobación moral."),
        ("#8a5a00", "#fbf3e3", "Paso 3 · Justa causa", "¿Hay un permiso del orden jurídico?", "Legítima defensa (art. 33), estado de necesidad (art. 32), orden legítima o deber legal (art. 30). Deben concurrir todos sus requisitos."),
    ]
    h.append('<div class="flujo">')
    for k, (c, bg, n, q, t) in enumerate(pasos):
        if k:
            h.append('<div class="fl">&#10140;</div>')
        h.append(f'<div class="paso" style="border-color:{c};background:{bg}"><div class="n" style="color:{c}">{n}</div><div class="q">{q}</div>{t}</div>')
    h.append('</div>')
    h.append('<div class="res">')
    h.append('<div class="r" style="background:#fbeeee;border:2px solid #7a1f1f"><b style="color:#7a1f1f">SIN JUSTA CAUSA → CONDUCTA ANTIJURÍDICA.</b> Típica + antijurídica = <b>injusto penal</b>. Se pasa a la culpabilidad (art. 34): ¿se le puede reprochar a esa persona?</div>')
    h.append('<div class="r" style="background:#eef5ee;border:2px solid #2e7d32"><b style="color:#2e7d32">CON JUSTA CAUSA → CONDUCTA JUSTIFICADA.</b> «No existe infracción penal» (art. 30). No se analiza la culpabilidad ni hay participación punible. Si hubo exceso, pena reducida (art. 31). Puede subsistir responsabilidad civil.</div>')
    h.append('</div>')
    h.append('<div class="grid">')
    h.append('<div class="card"><h3>Formal y material: una sola categoría</h3><div class="vs"><div><b>Formal</b><br>¿La conducta contradice el derecho? Fundamento: la ley.</div><div><b>Material</b><br>¿Qué bien jurídico se afectó? Contenido: la lesividad.</div></div><small>Para Zaffaroni et al. (2002) la antijuridicidad siempre es material, porque implica afectar un bien jurídico, y siempre formal, porque parte del texto legal; no hay injusto ni justificación supralegal (p. 600).</small></div>')
    h.append('<div class="card"><h3>Desvalor de acción y de resultado</h3><div class="vs"><div><b>Acción</b><br>Cómo se actuó: modalidad, dolo o culpa, riesgo desaprobado.</div><div><b>Resultado</b><br>Qué sufrió el bien jurídico: lesión o peligro.</div></div><small>Mismo resultado, distinto injusto: la lesión dolosa (art. 152) y la culposa (último inciso) se castigan distinto. El injusto exige ambos desvalores (Roxin, 1997, p. 319).</small></div>')
    h.append('<div class="card"><h3>Función limitadora</h3>El Estado no puede castigar el ejercicio legítimo de un derecho. La antijuridicidad filtra el poder punitivo junto con:<small>• Mínima intervención (COIP, art. 3)<br>• Legalidad (Constitución, art. 76.3)<br>• Nadie está obligado a dejar de hacer lo que la ley no prohíbe (art. 66.29.d)<br>• Proporcionalidad (art. 76.6)</small></div>')
    h.append('</div>')
    h.append('<div class="r" style="margin-top:14px;background:#f6f6f6;border:1.6px solid #bbb"><b>Ejemplo aplicado:</b> Roberto empuja al asaltante que lo amenaza y le causa cinco días de incapacidad. Paso 1: lesiones (art. 152, num. 1). Paso 2: afecta la integridad de Daniel. Paso 3: agresión actual e ilegítima, defensa racionalmente necesaria y sin provocación (art. 33). <b>Resultado: conducta típica pero justificada; no hay delito.</b></div>')
    h.append(f'<div class="pie">{PIE}</div></div></body></html>')
    return "".join(h)


os.makedirs(OUT, exist_ok=True)
for name, fn in (("organizador_A.html", organizador_A), ("organizador_B.html", organizador_B)):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(fn())
print("ok")
