"""Arma rumbo_unidades.json con las actividades de las unidades 1, 2 y 3.

Se corre con el Python general (necesita pypdf), desde cualquier carpeta.
"""
import csv
import json
import re
from pathlib import Path

import pypdf

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
GUIAS = RAIZ / "entrada" / "guias"
ENTREGABLES = RAIZ / "salida" / "material_estudio"

MATERIAS = {
    "Civil II": ("DerechoCivilII", "Guia_Derecho_Civil_II.pdf"),
    "Penal": ("DerechoPenal", "Guia_Derecho_Penal.pdf"),
    "Procesal II": ("DerechoProcesalIINoPenal", "GUIA DERECHO PROCESAL NO PENAL II.pdf"),
    "Medicina Legal": ("MedicinaLegal", "Guia_Medicina_Legal.pdf"),
}


def lineas_de(materia):
    carpeta, archivo = MATERIAS[materia]
    paginas = pypdf.PdfReader(GUIAS / carpeta / archivo).pages
    texto = "\n".join(f"=== pag {i}\n{p.extract_text() or ''}" for i, p in enumerate(paginas, 1))
    return texto.split("\n")


LINEAS = {m: lineas_de(m) for m in MATERIAS}


def extracto(materia, desde, hasta):
    """Texto de la guía entre dos líneas, sin la rúbrica, y la página donde empieza."""
    L = LINEAS[materia]
    pagina = next((l.split()[-1] for l in reversed(L[:desde]) if l.startswith("=== pag")), "?")
    t = re.sub(r"\s+", " ", " ".join(l for l in L[desde - 1:hasta - 1] if not l.startswith("=== pag"))).strip()
    t = re.split(r"R[úu]brica de |Ver R[úu]brica", t)[0]
    inicio = re.search(r"Tema ?:|Objetivo ?:", t)
    if inicio:
        t = t[inicio.start():]
    return pagina, t


PASOS = {
    "foro": ["Leer la consigna y la bibliografía", "Redactar la intervención", "Publicar en el foro del EVA",
             "Responder a compañeros", "Guardar copia del texto"],
    "videoforo": ["Hacer las lecturas previas", "Preparar mi postura con base normativa",
                  "Confirmar día y hora de la sesión", "Conectarme o entregar la alternativa",
                  "Verificar que quedó registrado"],
    "grafico": ["Reunir las fuentes", "Escribir el contenido", "Diseñar la pieza", "Citar en APA 7",
                "Exportar a PDF y revisar", "Subir al EVA"],
    "video": ["Reunir las fuentes", "Escribir el guion", "Grabar", "Revisar audio y duración", "Subir al EVA"],
    "escrito": ["Leer el caso y las lecturas", "Hacer el esquema", "Redactar el borrador",
                "Revisar con la rúbrica", "Citar en APA 7", "Exportar a PDF", "Subir al EVA"],
    "test": ["Hacer las lecturas indicadas", "Repasar con apuntes", "Rendir el test en el EVA",
             "Confirmar que quedó enviado"],
}
ETIQUETA = {"ACD": "ACD", "AA": "Autónomo", "APE": "Práctico"}

tareas = {2: [], 3: []}


def actividad(unidad, materia, comp, tipo, titulo, inicio, fin, puntos, lineas, nota="", prioridad=None):
    pagina, texto = extracto(materia, *lineas)
    valor = "puntaje según el sílabo" if puntos == "según sílabo" else f"{puntos} puntos"
    cabeza = f"{comp} · {valor} · vence {fin}.\n"
    if nota:
        cabeza += f"\nOJO: {nota}\n"
    cabeza += f"\nGuía de {materia}, desde la pág. {pagina} del PDF (texto extraído, puede traer cortes):\n"
    tareas[unidad].append({
        "titulo": f"{materia} · {comp}: {titulo}", "etapa": materia, "inicio": inicio, "fin": fin,
        "prioridad": prioridad or ("alta" if unidad == 2 else "media"), "etiquetas": [materia, ETIQUETA[comp]],
        "descripcion": (cabeza + texto)[:4000], "subtareas": PASOS[tipo], "adjuntos": [],
    })
    return tareas[unidad][-1]


VENCIDA = ("venció el 29 de noviembre según la guía y no encontré constancia de entrega. "
           "Revisa en el EVA: si ya la subiste, márcala como hecha.")

# ---------- unidad 2 ----------
actividad(2, "Civil II", "ACD", "foro", "foro sobre modos de adquirir el dominio", "2026-11-09", "2026-12-06", "1",
          (1226, 1387), prioridad="critica")
actividad(2, "Civil II", "ACD", "videoforo", "video foro, modos de adquirir el dominio (conexión obligatoria)",
          "2026-12-07", "2026-12-13", "1", (1387, 1510))
actividad(2, "Civil II", "AA", "grafico", "mapa conceptual de las limitaciones al dominio", "2026-11-09",
          "2026-11-29", "según sílabo", (1510, 1607), VENCIDA, "critica")
actividad(2, "Civil II", "AA", "video", "video sobre las limitaciones al dominio", "2026-11-30", "2026-12-13",
          "según sílabo", (1607, 1682))
actividad(2, "Civil II", "APE", "escrito", "demanda sobre los modos de adquirir el dominio", "2026-11-09",
          "2026-12-13", "según sílabo", (1682, 1890))

t = actividad(2, "Penal", "ACD", "foro", "foro, participación: autoría y complicidad", "2026-11-09", "2026-12-06",
              "1", (1288, 1363), prioridad="critica")
t["descripcion"] = (
    "ACD · 1 punto · vence 2026-12-06.\n\n"
    "Orientaciones del Dr. Rodas (anuncio del 25-nov), que cambian la guía:\n"
    "- Una intervención propia de 350 a 450 palabras.\n"
    "- Réplicas a al menos TRES compañeros, de 150 a 200 palabras cada una.\n"
    "- NO se pide la corrección final que menciona la guía.\n"
    "- Al menos tres fuentes oficiales o académicas verificables.\n\n"
    "Pregunta: ¿Qué criterio jurídico y doctrinario permite diferenciar al coautor del cómplice en la comisión "
    "de una infracción penal, y cómo se aplica esta distinción en el ordenamiento jurídico penal ecuatoriano?\n\n"
    "Lectura: Zaffaroni, Alagia y Slokar, Derecho Penal. Parte General, 2.ª ed., cap. XXIV, págs. 767-808.\n"
    "https://drive.google.com/file/d/172xjP15gLrpyr8hELFZEvJ5J6OPmHxb1/view\n"
    "Norma: COIP arts. 41, 42 y 43.\n"
    "Anuncio: https://eva.unl.edu.ec/mod/forum/discuss.php?d=951357")
t["subtareas"] = ["Descargar y leer el cap. XXIV de Zaffaroni", "Leer COIP arts. 41-43",
                  "Redactar la intervención (350-450 palabras)", "Publicar en el foro",
                  "Réplica 1 (150-200 palabras)", "Réplica 2 (150-200 palabras)", "Réplica 3 (150-200 palabras)"]
actividad(2, "Penal", "ACD", "videoforo", "video foro de roles, culpabilidad (conexión obligatoria)", "2026-12-07",
          "2026-12-13", "1", (1363, 1453))
actividad(2, "Penal", "AA", "grafico", "infografía sobre la antijuridicidad con nota explicativa", "2026-11-09",
          "2026-12-13", "2", (1453, 1523))
t = actividad(2, "Penal", "APE", "escrito", "informe y matriz de imputación, robo en el local comercial",
              "2026-11-09", "2026-12-13", "2,5", (1523, 1600))
t["descripcion"] = (
    "APE · 2,5 puntos · vence 2026-12-13. Un solo PDF: informe de 1.200 a 1.500 palabras (sin portada, matriz ni "
    "referencias) y matriz de imputación de las seis personas. APA 7.\n\n"
    "El caso y las orientaciones completas del docente están en el archivo adjunto.\n"
    "Anuncio: https://eva.unl.edu.ec/mod/forum/discuss.php?d=951418")
t["adjuntos"] = [str(AQUI / "Penal_APE_Unidad2_caso_y_orientaciones.md")]
t["subtareas"] = ["Leer caso adjunto", "Leer Roxin págs. 788-811 y Zaffaroni cap. XXIV", "Hechos en orden",
                  "Tipicidad", "Antijuridicidad (conducta de Roberto)", "Culpabilidad", "Grados de participación",
                  "Penas aplicables", "Matriz de las seis personas", "Referencias APA 7", "PDF único y subir al EVA"]

actividad(2, "Procesal II", "ACD", "foro", "foro, procedimiento aplicable en casos no penales", "2026-11-09",
          "2026-12-06", "1", (1918, 2145), prioridad="critica")
actividad(2, "Procesal II", "ACD", "videoforo", "actividad síncrona, procedimiento ordinario y sumario",
          "2026-12-07", "2026-12-13", "1", (2145, 2263))
actividad(2, "Procesal II", "AA", "grafico", "storyboard comparativo, ordinario y sumario", "2026-11-15",
          "2026-11-29", "2", (2263, 2450),
          VENCIDA + " La tabla de la guía también habla de un autónomo del 30-nov al 13-dic: confirma el plazo.",
          "critica")
actividad(2, "Procesal II", "APE", "escrito", "portafolio, casos y demandas ordinaria y sumaria", "2026-11-09",
          "2026-12-13", "2,5", (2450, 2690),
          "la guía imprime aquí fechas de mayo y junio de 2026 (error); vale su cronograma: hasta el 13-dic.")

actividad(2, "Medicina Legal", "ACD", "foro", "foro, medicina legal y maltrato infantil", "2026-11-09",
          "2026-12-06", "1", (1225, 1385), prioridad="critica")
actividad(2, "Medicina Legal", "ACD", "videoforo", "video foro, maltrato infantil", "2026-12-07", "2026-12-13", "1",
          (1385, 1461))
actividad(2, "Medicina Legal", "AA", "test", "test de pediatría y obstetricia médico legal", "2026-11-09",
          "2026-12-13", "2", (1461, 1525))
actividad(2, "Medicina Legal", "APE", "escrito", "estudio de caso, pericias en delitos sexuales", "2026-11-09",
          "2026-12-13", "2,5", (1525, 1680),
          "descarga del EVA el caso y la ficha de análisis. Se sube la ficha en PDF.")

# ---------- unidad 3 ----------
actividad(3, "Civil II", "ACD", "foro", "foro, protección jurídica del dominio", "2027-01-04", "2027-01-31", "1",
          (2169, 2327))
actividad(3, "Civil II", "ACD", "videoforo", "video foro, protección del dominio", "2027-02-01", "2027-02-07", "1",
          (2327, 2450))
actividad(3, "Civil II", "AA", "grafico", "mapa conceptual de las acciones posesorias", "2027-01-04", "2027-01-24",
          "según sílabo", (2450, 2547))
actividad(3, "Civil II", "AA", "video", "video sobre las acciones posesorias", "2027-01-25", "2027-02-07",
          "según sílabo", (2547, 2616))
actividad(3, "Civil II", "APE", "escrito", "demanda de reivindicación", "2027-01-04", "2027-02-07", "según sílabo",
          (2616, 2830))

NOTA_PENAL = "los resúmenes de la guía de Penal traen restos de otra materia; confirma la consigna en el EVA."
actividad(3, "Penal", "ACD", "foro", "foro, cumplimiento del deber legal (art. 30.1 COIP)", "2027-01-04",
          "2027-01-31", "1", (2074, 2147), NOTA_PENAL)
actividad(3, "Penal", "ACD", "videoforo", "video foro, legítima defensa y estado de necesidad", "2027-02-01",
          "2027-02-07", "1", (2147, 2236), NOTA_PENAL)
actividad(3, "Penal", "AA", "grafico", "organizador, causas de exclusión de la antijuridicidad", "2027-01-04",
          "2027-02-07", "2", (2236, 2306), NOTA_PENAL)
actividad(3, "Penal", "APE", "escrito", "informe de determinación de la pena", "2027-01-04", "2027-02-07", "2,5",
          (2306, 2387), NOTA_PENAL)

actividad(3, "Procesal II", "ACD", "foro", "foro, voluntario, ejecutivo, monitorio y recursos", "2027-01-10",
          "2027-01-24", "1", (2991, 3207))
actividad(3, "Procesal II", "ACD", "videoforo", "video foro grupal, procedimientos e impugnación", "2027-01-25",
          "2027-01-31", "1", (3207, 3358),
          "el bloque de la actividad dice 25-31 ene y la tabla de la guía 1-7 feb. Dejé la primera fecha.")
actividad(3, "Procesal II", "AA", "escrito", "ficha jurídica de impugnación", "2027-01-04", "2027-01-17",
          "según sílabo", (3358, 3434))
actividad(3, "Procesal II", "AA", "grafico", "cuadro comparativo de recursos", "2027-01-18", "2027-01-31",
          "según sílabo", (3434, 3606), "la guía imprime 2026; corresponde a enero de 2027.")
actividad(3, "Procesal II", "APE", "escrito", "simulación de procedimientos e impugnación", "2027-01-04",
          "2027-01-31", "2,5", (3606, 3820))

actividad(3, "Medicina Legal", "ACD", "foro", "foro, trastorno mental como causa de inculpabilidad", "2027-01-04",
          "2027-01-31", "1", (1974, 2138), "la guía dice «31 de febrero»; tomé el 31 de enero.")
actividad(3, "Medicina Legal", "ACD", "videoforo", "video foro, trastorno mental e inculpabilidad", "2027-02-01",
          "2027-02-07", "1", (2138, 2225))
actividad(3, "Medicina Legal", "AA", "test", "test de psiquiatría forense penal", "2027-01-04", "2027-02-07", "2",
          (2225, 2280))
actividad(3, "Medicina Legal", "APE", "escrito", "estudio de caso, trastornos de la sexualidad", "2027-01-04",
          "2027-02-07", "2,5", (2280, 2435), "la guía dice 17 de febrero en este bloque; el cronograma dice 7.")

# ---------- clases, repaso y evaluaciones ----------
CLASES = {
    "Penal": [
        ("Semana 7", "https://youtube.com/live/WtOf9xw31HA"),
        ("Semanas 8 y 9 (mismo enlace en el anuncio)", "https://youtube.com/live/m6vFvmAOQSc"),
        ("Semana 10 (diapositivas: https://eva.unl.edu.ec/mod/forum/discuss.php?d=954622)",
         "https://youtube.com/live/WYDQ5KUXs1s"),
    ],
    "Medicina Legal": [
        ("Semana 8, grabación", "https://drive.google.com/file/d/1MrQOqq8mqPB5b35Du8uiKC1Fd_J7pu7u/view"),
        ("Semana 8, material", "https://drive.google.com/file/d/1V4-CGrgzHpkije2hJ_6D1loAbJTaoMWn/view"),
        ("Semana 9", "https://view.genially.com/665f2510c17468001449497d"),
        ("Semana 9, archivo", "https://drive.google.com/file/d/1XeoZzxyQTQHOxDRplmBA-JLB9XMJrwyg/view"),
        ("Semana 10", "https://drive.google.com/file/d/1Spih4SUYMVXHlxW4FMSlchRdto1GJtb_/view"),
        ("Semana 10, archivo", "https://drive.google.com/file/d/1Wr4m8VgEQjQcvhZl35_FLa3uh8vpOu1N/view"),
    ],
    "Procesal II": [
        ("Semana 7 (diapositivas: https://eva.unl.edu.ec/mod/forum/discuss.php?d=947169)",
         "https://youtube.com/live/RmjF7rD5BU4"),
        ("Semana 9 (diapositivas: https://eva.unl.edu.ec/mod/forum/discuss.php?d=952379)",
         "https://youtube.com/live/VJs6AQN4OQ0"),
    ],
    "Civil II": [("Semana 9, dominio o propiedad", "https://youtube.com/live/rU9jOqfp38c")],
}
EXAMEN = {"Civil II": "2026-12-14", "Penal": "2026-12-15", "Procesal II": "2026-12-15", "Medicina Legal": "2026-12-15"}

for materia, lista in CLASES.items():
    carpeta, archivo = MATERIAS[materia]
    guia = str(GUIAS / carpeta / archivo)
    detalle = "\n".join(f"- {n}: {u}" for n, u in lista)
    tareas[2].append({
        "titulo": f"{materia} · Clases de la unidad 2: ver, descargar y resumir", "etapa": materia,
        "inicio": "2026-12-04", "fin": "2026-12-11", "prioridad": "alta", "etiquetas": [materia, "Clases"],
        "descripcion": f"Enlaces de los anuncios del EVA:\n{detalle}\n\nGuardar transcripciones y diapositivas en "
                       f"entrada/guias/{carpeta}/ para generar resúmenes, tarjetas y simulacro. "
                       "La guía de la materia está adjunta.",
        "subtareas": [n.split(" (")[0] for n, _ in lista] + ["Tutoría de la semana 11", "Pedir resúmenes al asistente"],
        "adjuntos": [guia],
    })
    tareas[2].append({
        "titulo": f"{materia} · Repasar para la evaluación de la unidad 2", "etapa": materia,
        "inicio": "2026-12-09", "fin": "2026-12-13" if materia == "Civil II" else "2026-12-14", "prioridad": "alta",
        "etiquetas": [materia, "Evaluación"], "descripcion": "Necesita antes las clases de la unidad 2 resumidas.",
        "subtareas": ["Resúmenes por clase", "Hoja de repaso", "Tarjetas", "Simulacro"], "adjuntos": [],
    })

for unidad, fechas, puntos in ((2, EXAMEN, "3,5"), (3, {m: "2027-02-20" for m in MATERIAS}, "3,5")):
    for materia, dia in fechas.items():
        nota = ("Civil II: entre el 14 y el 16 de diciembre; confirma día y hora en el EVA." if
                (unidad, materia) == (2, "Civil II") else "Confirma día y hora en el EVA.")
        if unidad == 2 and materia != "Civil II":
            nota = "Presencial, 15 o 16 de diciembre; confirma día y hora."
        if unidad == 3:
            nota = "20 o 21 de febrero de 2027. Confirma día y hora."
        tareas[unidad].append({
            "titulo": f"{materia} · Evaluación de la unidad {unidad}", "etapa": materia, "inicio": dia, "fin": dia,
            "hito": True, "prioridad": "critica", "etiquetas": [materia, "Evaluación"],
            "descripcion": f"{puntos} puntos. {nota}", "subtareas": [], "adjuntos": [],
        })

tareas[2].append({
    "titulo": "Trámite · Aclarar mi situación en prácticas preprofesionales", "etapa": "Trámites",
    "inicio": "2026-12-04", "fin": "2026-12-07", "prioridad": "alta", "etiquetas": [],
    "descripcion": "Un correo del 9-nov del docente Mazón avisa del retiro del aula por no cargar la carta compromiso "
                   "y tu dirección está entre los destinatarios. El primer entregable vencía el 15-nov. "
                   "Confirmar en el EVA si sigues inscrito y si quedó entregado.",
    "subtareas": ["Revisar el aula de prácticas en el EVA", "Escribir al docente si hace falta"], "adjuntos": [],
})

# ---------- unidad 1 (hecha) ----------
PDF = {
    "Video foro casa de María": "DerechoCivilII/Entregables/ACD - Video foro Casa de Maria - UnidadI.pdf",
    "Demanda de amparo": "DerechoCivilII/Entregables/APE - Informe demanda de amparo posesorio - Unidad I.pdf",
    "Mapa conceptual": "DerechoCivilII/Entregables/AA - Mapa conceptual Clasificacion de los bienes - Unidad1.pdf",
    "Actividad práctica semana 6":
        "DerechoCivilII/Entregables/ACP - Semana 6 Clasificacion de bienes inmuebles - UnidadI.pdf",
    "Ensayo teoría": "DerechoPenal/Entregables/EnsayoAcademico-TeoriaDelDelito-UnidadI.pdf",
    "Infografía tipicidad": "DerechoPenal/Entregables/Infografia-Elementos de la tipicidad-UnidadI.pdf",
    "Video foro caso integrador": "DerechoPenal/Entregables/VideoForo-CasoPractico-UnidadI.pdf",
    "Estudio de caso lesionología":
        "MedicinaLegal/Entregables/EstudioDeCaso - Lesionología médico legal - UnidadI.pdf",
    "Video foro actos": "DerechoProcesalIINoPenal/Entregables/VideoForo - Los actos de proposición - UnidadI.pdf",
    "Infografía actos": "DerechoProcesalIINoPenal/Entregables/Infografia - Los actos de proposición - UnidadI.pdf",
    "Informe jurídico letra": "DerechoProcesalIINoPenal/Entregables/APE - Informe juridico letra de cambio - UnidadI.pdf",
}
uno = []
with open(RAIZ / "salida/planes_estudio/checklist_unidad1_microsoft_lists.csv", encoding="utf-8-sig") as f:
    for fila in csv.DictReader(f):
        if fila["Estado"] != "Hecho":
            continue
        etapa = fila["Materia"]
        adj = [str(ENTREGABLES / v) for k, v in PDF.items() if fila["Tarea"].startswith(k)]
        fecha = min(max(fila["Fecha"], "2026-09-28"), "2026-11-08")
        uno.append({
            "titulo": f"{etapa} · {fila['Tarea']}"[:200], "etapa": etapa, "inicio": fecha, "fin": fecha,
            "estado": "hecho", "prioridad": "media",
            "etiquetas": [etapa] if etapa in MATERIAS else [], "descripcion": fila["Notas"] or "",
            "subtareas": [], "adjuntos": adj,
        })

proyectos = [
    {"nombre": "Derecho IV · Unidad 1 (cerrada)", "estado": "terminado", "inicio": "2026-09-28", "fin": "2026-11-08",
     "descripcion": "Entregas y estudio de la unidad 1, con los PDF entregados adjuntos.", "tareas": uno, "riesgos": []},
    {"nombre": "Derecho IV · Unidad 2 (hasta el 16 dic)", "estado": "activo", "inicio": "2026-11-09",
     "fin": "2026-12-16",
     "descripcion": "Foros hasta el 6-dic, demás actividades hasta el 13-dic, evaluaciones 14-16 dic. "
                    "Receso desde el 17-dic. Carpeta de trabajo: " + str(RAIZ), "tareas": tareas[2],
     "riesgos": [
         ("Cuatro foros vencen el domingo 6 de diciembre", 4, 5, "Hacer uno por bloque entre viernes y domingo."),
         ("Autónomos con fecha 29-nov sin constancia de entrega (Civil II y Procesal II)", 3, 4,
          "Revisar el EVA y escribir al docente si cerró."),
         ("Casi todo lo demás vence el 13 de diciembre", 4, 5, "Empezar por los trabajos de 2,5 puntos."),
     ]},
    {"nombre": "Derecho IV · Unidad 3 (4 ene a 21 feb)", "estado": "planificado", "inicio": "2027-01-04",
     "fin": "2027-02-21",
     "descripcion": "Actividades según las guías. Semana del estudiante 10-12 feb. Evaluaciones 20-21 feb. "
                    "Recuperación 8-12 mar.", "tareas": tareas[3],
     "riesgos": [("Fechas con erratas en las guías", 4, 3, "Confirmar cada plazo en el EVA al empezar enero.")]},
]

for p in proyectos:
    for t in p["tareas"]:
        for a in t["adjuntos"]:
            assert Path(a).is_file(), a
(AQUI / "rumbo_unidades.json").write_text(json.dumps(proyectos, ensure_ascii=False, indent=1), encoding="utf-8")
for p in proyectos:
    print(p["nombre"], len(p["tareas"]), "tareas,", sum(len(t["adjuntos"]) for t in p["tareas"]), "adjuntos")
