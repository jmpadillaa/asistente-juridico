# Genera mapa_A.html y mapa_B.html (limitaciones al dominio, Civil II, unidad 2).
# Uso: python -I generar_mapas.py <carpeta_salida>
import sys, os, html

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
AUTOR = "Jhonny Mauricio Padilla Alvear · Derecho Civil II · Unidad 2 · Aprendizaje autónomo · UNL, IV ciclo, paralelo D"

CSS_BASE = """
* { box-sizing: border-box }
body { margin: 0; font-family: "Segoe UI", Arial, sans-serif; color: #1c1c1c; background: #fff }
.pg { width: 1600px; height: 1000px; position: relative; overflow: hidden }
svg { position: absolute; left: 0; top: 0 }
.n { position: absolute; border-radius: 9px; border: 1.6px solid; padding: 7px 10px; font-size: 14.5px; line-height: 1.3 }
.n b { font-weight: 700 }
.lb { position: absolute; transform: translate(-50%, -50%); background: #fff; font-size: 13px; font-style: italic; color: #333; padding: 0 5px; white-space: nowrap }
h1 { position: absolute; left: 24px; top: 14px; margin: 0; font-size: 26px }
.sub { position: absolute; left: 24px; top: 50px; font-size: 13.5px; color: #444 }
"""

def esc(s):
    # permite <b> en el texto
    return s

def box(x, y, w, h, cls, txt, extra=""):
    return f'<div class="n {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}">{esc(txt)}</div>'

def line(pts, arrow=True):
    p = " ".join(f"{x},{y}" for x, y in pts)
    m = ' marker-end="url(#ar)"' if arrow else ""
    return f'<polyline points="{p}" fill="none" stroke="#4a4a4a" stroke-width="1.6"{m}/>'

def label(x, y, t):
    return f'<div class="lb" style="left:{x}px;top:{y}px">{t}</div>'

SVG_HEAD = '<svg width="1600" height="1000" viewBox="0 0 1600 1000"><defs><marker id="ar" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 z" fill="#4a4a4a"/></marker></defs>'

# ---------------------------------------------------------------- VERSIÓN A
# Árbol vertical: raíz arriba, cuatro columnas.
A_COLS = [
    dict(t="<b>Propiedad fiduciaria</b><br>CC, arts. 748 a 777",
         c="Propiedad sujeta al gravamen de pasar a otra persona si se cumple una condición. Su constitución se llama fideicomiso (art. 748).",
         k="Intervienen el constituyente, el <b>fiduciario</b> (dueño mientras pende la condición) y el <b>fideicomisario</b>, que recibe la cosa: eso es la restitución (art. 748).",
         s="Por acto entre vivos en instrumento público o por testamento; si es inmueble, se inscribe (art. 750). Solo sobre una herencia, una cuota o cuerpos ciertos (art. 749).",
         e="Una madre deja su casa a su hijo, con el encargo de que pase a su nieta si ella se titula de médica. Mientras tanto, el hijo es dueño fiduciario."),
    dict(t="<b>Usufructo</b><br>CC, arts. 778 a 824",
         c="Derecho real de gozar de una cosa con cargo de conservar su forma y sustancia y de restituirla a su dueño (art. 778).",
         k="Coexisten el <b>nudo propietario</b>, que sigue siendo dueño, y el <b>usufructuario</b>, que usa y percibe los frutos. Dura un tiempo limitado y luego se consolida con la propiedad (art. 779). No se transmite por herencia (art. 787).",
         s="Por la ley, por testamento, por acto entre vivos o por prescripción (art. 780). Sobre inmuebles, por acto entre vivos, exige instrumento público inscrito (art. 781).",
         e="Un padre transfiere su casa a su hijo y se reserva el usufructo de por vida: sigue viviendo ahí y cobra los arriendos. El hijo es nudo propietario (ejemplo de la tutoría de la semana 9)."),
    dict(t="<b>Uso y habitación</b><br>CC, arts. 825 a 834",
         c="Facultad de gozar de una parte limitada de las utilidades y productos de una cosa. Si se trata de morar en una casa, se llama habitación (art. 825).",
         k="Se limita a las necesidades personales del titular, no a su negocio (art. 830). El habitador forma inventario (art. 827). El cónyuge sobreviviente puede tener habitación vitalicia y gratuita sobre el hogar (art. 834).",
         s="Se constituye y se pierde de la misma manera que el usufructo (art. 826). Su extensión la fija el título que lo crea (art. 828).",
         e="Al vender la casa familiar, los hijos dejan a su abuela el derecho de habitar un cuarto. Ella puede vivir ahí, pero no arrendarlo ni poner una tienda."),
    dict(t="<b>Patrimonio familiar</b><br>CC, arts. 835 a 858",
         c="Inmuebles que se apartan del régimen ordinario y de la acción de los acreedores en beneficio de la familia (art. 835). No es enajenación, solo limitación del dominio (art. 838).",
         k="Es inalienable, inembargable y no admite gravamen, salvo excepciones legales (art. 839). Tope: USD 48.000 más USD 4.000 por hijo (art. 843). Beneficia a cónyuges, hijos y descendientes hasta el segundo grado (art. 849).",
         s="Lo constituyen los cónyuges, o una persona viuda, divorciada o soltera, sobre bienes propios (arts. 835 a 837), por escritura pública que se inscribe en el registro (arts. 835 y 844).",
         e="Una pareja de Loja constituye patrimonio familiar sobre su casa. Si después contrae deudas personales, los acreedores no pueden embargar esa vivienda."),
]

def mapa_A():
    css = CSS_BASE + """
.root { background: #1f3a5a; color: #fff; border-color: #1f3a5a; text-align: center; font-size: 19px; display:flex; flex-direction:column; justify-content:center }
.root small { font-size: 13.5px; color: #d6e0ec; font-weight: 400 }
.note { background: #f6f3ea; border-color: #c9bf9e; font-size: 13.5px }
.hd { background: #cfe0f1; border-color: #1f4e79; text-align: center; font-size: 16px; padding-top: 6px; line-height: 1.45 }
.cc { background: #eef4fb; border-color: #1f4e79 }
.kk { background: #f7fafd; border-color: #6f93b8 }
.ss { background: #eef7f1; border-color: #2e6b4a }
.ee { background: #fbf6e6; border-color: #c4a94a }
.end { background: #26323f; color: #fff; border-color: #26323f; text-align:center; font-size: 15px; display:flex; align-items:center; justify-content:center }
"""
    h = []
    s = [SVG_HEAD]
    h.append('<h1>Las limitaciones al dominio en el Código Civil ecuatoriano</h1>')
    h.append(f'<div class="sub">{AUTOR}</div>')
    # raíz y notas
    h.append(box(560, 82, 480, 92, "root", "<b>LIMITACIONES AL DOMINIO</b><small>Restricciones que la ley impone al derecho de usar, gozar y disponer (CC, art. 747)</small>"))
    h.append(box(24, 82, 500, 92, "note", "<b>Punto de partida.</b> El dominio es el derecho real en una cosa corporal para gozar y disponer de ella conforme a la ley y respetando el derecho ajeno, sea individual o social (CC, art. 599). La Constitución lo reconoce con función social y ambiental (arts. 66.26 y 321)."))
    h.append(box(1076, 82, 500, 92, "note", "<b>También limitan el dominio</b> las servidumbres: gravamen impuesto sobre un predio en utilidad de otro predio de distinto dueño (arts. 747.4 y 859). No forman parte del contenido de esta tarea."))
    s.append(line([(524, 128), (560, 128)], False)); s.append(line([(1040, 128), (1076, 128)], False))
    xs = [24, 418, 812, 1206]; W = 370
    cx = [x + W // 2 for x in xs]
    # conectores raíz -> cabeceras
    s.append(line([(800, 174), (800, 200)], False))
    s.append(line([(cx[0], 200), (cx[3], 200)], False))
    for c in cx:
        s.append(line([(c, 200), (c, 222)]))
    h.append(label(800, 200, "puede estar limitado por"))
    rows = [(222, 58, "hd", "t"), (318, 104, "cc", "c"), (460, 138, "kk", "k"), (636, 104, "ss", "s"), (778, 112, "ee", "e")]
    links = ["que es", "se caracteriza por", "se constituye", "por ejemplo"]
    for i, col in enumerate(A_COLS):
        x = xs[i]
        for j, (y, hh, cls, key) in enumerate(rows):
            h.append(box(x, y, W, hh, cls, col[key]))
            if j < len(rows) - 1:
                y2 = rows[j + 1][0]
                s.append(line([(cx[i], y + hh), (cx[i], y2)]))
                h.append(label(cx[i], (y + hh + y2) // 2, links[j]))
    h.append(box(24, 912, 1552, 62, "end", "En las cuatro figuras la persona sigue siendo dueña, pero no ejerce sus facultades en plenitud: el goce, la disposición o ambos quedan en manos de otro o sujetos a una condición."))
    s.append(line([(800, 890), (800, 912)]))
    s.append(line([(cx[0], 890), (cx[3], 890)], False))
    # unir ejemplos con la barra inferior
    for i in range(4):
        s.append(line([(cx[i], 778 + 112), (cx[i], 890)], False))
    h.append(label(800, 901, "en todas"))
    s.append("</svg>")
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{css}</style></head><body><div class="pg">{"".join(s)}{"".join(h)}</div></body></html>'

# ---------------------------------------------------------------- VERSIÓN B
# Filas horizontales: raíz a la izquierda, una fila por limitación.
B_ROWS = [
    dict(t="<b>Propiedad fiduciaria</b><br><span>arts. 748-777</span>", col="#7a4b9c", bg="#f2ebf8",
         q="El bien está gravado con el deber de pasar a un tercero cuando se verifique una condición (art. 748).",
         w="Fiduciario: es dueño mientras la condición está pendiente. Fideicomisario: recibe el bien cuando se cumple. Al traspaso se le llama restitución.",
         n="Instrumento público entre vivos o testamento; inscripción si hay inmueble (art. 750). Recae en herencia, cuota o cuerpos ciertos (art. 749).",
         e="Un abuelo deja un terreno a su hija, que deberá entregarlo a su nieto si este cumple 25 años."),
    dict(t="<b>Usufructo</b><br><span>arts. 778-824</span>", col="#1f6f78", bg="#e6f3f4",
         q="Derecho real de gozar de un bien ajeno, conservando su forma y sustancia, para luego restituirlo (art. 778).",
         w="Nudo propietario: conserva el dominio y puede venderlo (art. 787). Usufructuario: usa y se queda con los frutos. Al terminar, ambos derechos se juntan otra vez (art. 779).",
         n="Por ley, testamento, acto entre vivos o prescripción (art. 780). Si es inmueble entre vivos: escritura pública inscrita (art. 781).",
         e="Un padre dona su departamento a su hija y se reserva el usufructo vitalicio: vive en él y cobra los arriendos de por vida."),
    dict(t="<b>Uso y habitación</b><br><span>arts. 825-834</span>", col="#b5651d", bg="#fbefe3",
         q="Goce de una parte limitada de lo que produce un bien. Si es morar en una casa, se llama habitación (art. 825).",
         w="Usuario o habitador: solo para sus necesidades personales, no para su negocio (art. 830). El habitador hace inventario (art. 827). Cónyuge sobreviviente: habitación vitalicia sobre el hogar (art. 834).",
         n="Nace y se extingue como el usufructo (art. 826); su alcance lo fija el título (art. 828).",
         e="Una tía recibe el derecho de habitar el segundo piso de la casa familiar, sin poder arrendarlo ni abrir una tienda."),
    dict(t="<b>Patrimonio familiar</b><br><span>arts. 835-858</span>", col="#2e6b3a", bg="#e8f4ea",
         q="Inmuebles apartados del régimen común y de los acreedores para proteger a la familia; limita el dominio, no lo enajena (arts. 835 y 838).",
         w="Instituyente: cónyuges, o persona viuda, divorciada o soltera (arts. 835-837). Beneficiarios: cónyuges, hijos menores, incapaces y descendientes hasta segundo grado (art. 849).",
         n="Escritura pública inscrita (arts. 835 y 844). Bienes inalienables e inembargables (art. 839); tope USD 48.000 + 4.000 por hijo (art. 843).",
         e="Una madre soltera de Catamayo protege su única casa con patrimonio familiar para que no se la embarguen."),
]

def mapa_B():
    css = CSS_BASE + """
.root { background: #3b3b3b; color: #fff; border-color: #3b3b3b; display:flex; flex-direction:column; justify-content:center; text-align:center; font-size: 20px }
.root small { font-size: 13.5px; color: #e2e2e2; font-weight: 400; margin-top: 8px }
.hd { color: #fff; display:flex; flex-direction:column; justify-content:center; text-align:center; font-size: 17px }
.hd span { font-size: 13px; font-weight: 400 }
.cell { background: #fff }
.colh { position:absolute; font-size: 14px; font-weight: 700; color: #333; text-align:center; letter-spacing:.3px }
.foot { position:absolute; left: 260px; top: 930px; width: 1316px; height: 52px; border: 1.6px dashed #777; border-radius: 9px; font-size: 14.5px; display:flex; align-items:center; padding: 0 14px; background:#fafafa }
"""
    h = []; s = [SVG_HEAD]
    h.append('<h1>Limitaciones al dominio: cuatro figuras del Código Civil</h1>')
    h.append(f'<div class="sub">{AUTOR}</div>')
    h.append(box(24, 100, 200, 810, "root", "<b>EL DOMINIO PUEDE SER LIMITADO</b><small>CC, art. 747</small><small>El dominio permite gozar y disponer de una cosa conforme a la ley y respetando el derecho ajeno (art. 599).</small><small>La Constitución lo reconoce con función social y ambiental (arts. 66.26 y 321).</small><small>Las servidumbres (art. 747.4) también lo limitan, pero no son materia de esta tarea.</small>"))
    X = [260, 480, 800, 1120, 1360]; Wd = [190, 290, 290, 210, 216]
    heads = ["", "¿En qué consiste?", "¿Quiénes intervienen?", "¿Cómo nace?", "Ejemplo"]
    for i in range(1, 5):
        h.append(f'<div class="colh" style="left:{X[i]}px;top:96px;width:{Wd[i]}px">{heads[i]}</div>')
    y0 = 122; H = 186; gap = 16
    for r, row in enumerate(B_ROWS):
        y = y0 + r * (H + gap)
        mid = y + H // 2
        s.append(line([(224, mid), (X[0], mid)]))
        h.append(box(X[0], y, Wd[0], H, "hd", row["t"], f"background:{row['col']};border-color:{row['col']}"))
        for i, key in enumerate(["q", "w", "n", "e"], start=1):
            h.append(box(X[i], y, Wd[i], H, "cell", row[key], f"border-color:{row['col']};background:{row['bg'] if i in (1,4) else '#fff'}"))
            s.append(line([(X[i - 1] + Wd[i - 1], mid), (X[i], mid)]))
    h.append('<div class="foot">Lo común: el titular conserva el dominio, pero una parte de sus facultades (usar, gozar o disponer) queda en manos de otra persona o depende de una condición.</div>')
    s.append("</svg>")
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{css}</style></head><body><div class="pg">{"".join(s)}{"".join(h)}</div></body></html>'

os.makedirs(OUT, exist_ok=True)
for name, fn in (("mapa_A.html", mapa_A), ("mapa_B.html", mapa_B)):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(fn())
print("ok")
