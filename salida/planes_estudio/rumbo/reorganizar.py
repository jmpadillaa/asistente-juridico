"""Convierte las unidades 2 y 3 de Rumbo en una secuencia: reunir, descargar, estudiar y producir.

No borra tareas, adjuntos ni marcas. Se niega a correr dos veces.
  <gestor-proyectos>\\backend\\.venv\\Scripts\\python.exe reorganizar.py <gestor-proyectos>\\backend
"""
import os
import sys
from datetime import date
from pathlib import Path

BACKEND = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(BACKEND))
os.chdir(BACKEND)

from sqlalchemy import select  # noqa: E402

from app import calculos  # noqa: E402
from app import models as m  # noqa: E402
from app.db import Sesiones  # noqa: E402
from app.permisos import anotar  # noqa: E402

MATERIAS = ("Penal", "Procesal II", "Civil II", "Medicina Legal")
CARPETA = {"Civil II": "DerechoCivilII", "Penal": "DerechoPenal", "Procesal II": "DerechoProcesalIINoPenal",
           "Medicina Legal": "MedicinaLegal"}
MATERIAL = ["Video o grabación de la clase", "Subtítulos o transcripción", "Diapositivas", "Lecturas obligatorias"]
AVISOS = ["Anuncios y correos del docente", "Consigna publicada en el EVA", "Rúbrica", "Fecha y hora de cierre"]
ESTUDIO = ["Resumen del material", "Qué pide exactamente la actividad", "Normas verificadas en su texto"]


def dia(texto):
    return date.fromisoformat(texto)


with Sesiones() as db:
    yo = db.scalars(select(m.Usuario).where(m.Usuario.rol == "admin", m.Usuario.activo).order_by(m.Usuario.id)).first()

    def proyecto(prefijo):
        return db.scalars(select(m.Proyecto).where(m.Proyecto.nombre.startswith(prefijo))).one()

    dos, tres = proyecto("Derecho IV · Unidad 2"), proyecto("Derecho IV · Unidad 3")
    if any(" · Paso " in t.titulo for p in (dos, tres) for t in p.tareas):
        sys.exit("Ya estaba reorganizado: no se toca nada.")

    def buscar(p, materia, *trozos):
        halladas = [t for t in p.tareas if t.etapa == materia and all(x in t.titulo for x in trozos)]
        assert len(halladas) == 1, (materia, trozos, [t.titulo for t in halladas])
        return halladas[0]

    def paso(p, materia, titulo, inicio, fin, pasos, detalle, previas=(), prioridad="alta"):
        t = m.Tarea(titulo=f"{materia} · Paso {titulo}", etapa=materia, descripcion=detalle, estado="pendiente",
                    prioridad=prioridad, responsable_id=yo.id, inicio=dia(inicio), fin=dia(fin), avance=0)
        t.etiquetas = [x for x in db.scalars(select(m.Etiqueta).where(m.Etiqueta.proyecto_id == p.id))
                       if x.nombre == materia]
        t.subtareas = [m.Subtarea(titulo=s) for s in pasos]
        t.previas = list(previas)
        p.tareas.append(t)
        db.flush()
        return t

    def mover(t, inicio, fin, previas=(), nota=""):
        plazo = t.fin
        t.inicio, t.fin = dia(inicio), dia(fin)
        t.previas = list(previas)
        cabeza = f"PLAZO DEL EVA: {plazo:%d/%m/%Y}. Planificado para terminar el {t.fin:%d/%m/%Y}.\n"
        t.descripcion = (cabeza + (f"{nota}\n" if nota else "") + "\n" + t.descripcion)[:4000]

    def revisar_antes_de_subir(t):
        t.subtareas.append(m.Subtarea(titulo="Mi visto bueno: contraste con rúbrica y norma"))
        t.subtareas.append(m.Subtarea(titulo="Comprobar en el EVA que quedó entregado"))

    # ---------- unidad 2 ----------
    #          descarga foro, estudio foro, foro (inicio), descarga resto, estudio resto
    FOROS = {"Penal": ("2026-12-04", "2026-12-05", "2026-12-05"),
             "Procesal II": ("2026-12-04", "2026-12-05", "2026-12-05"),
             "Civil II": ("2026-12-05", "2026-12-05", "2026-12-06"),
             "Medicina Legal": ("2026-12-05", "2026-12-05", "2026-12-06")}
    ESTUDIO2 = {"Penal": "2026-12-08", "Procesal II": "2026-12-09", "Civil II": "2026-12-09",
                "Medicina Legal": "2026-12-07"}
    estudio_foro, estudio_resto = {}, {}

    for materia in MATERIAS:
        baja, estudia, produce = FOROS[materia]
        carpeta = f"entrada/guias/{CARPETA[materia]}/"
        foro = buscar(dos, materia, "ACD: foro")
        a = paso(dos, materia, "1 (foro): reunir correos, consigna y rúbrica", "2026-12-04", "2026-12-04", AVISOS,
                 "El asistente busca en el correo; tú revisas el EVA.", prioridad="critica")
        b = paso(dos, materia, "2 (foro): descargar el material del tema", baja, baja, MATERIAL,
                 f"Solo las clases que tratan el tema del foro. Guardar en {carpeta}", [a], "critica")
        c = paso(dos, materia, "3 (foro): estudiar y entender qué pide", estudia, estudia, ESTUDIO,
                 "El asistente prepara el resumen; tú lo lees. Sin el material no se empieza el borrador.", [b],
                 "critica")
        estudio_foro[materia] = c
        publica = " Publica el sábado 5; el domingo quedan las réplicas." if produce == "2026-12-05" else ""
        mover(foro, produce, "2026-12-06", [c], "Cerrar el domingo a las 18h00." + publica)
        revisar_antes_de_subir(foro)

        r = paso(dos, materia, "1 (entregas): reunir avisos, casos y rúbricas", "2026-12-07", "2026-12-07", AVISOS,
                 "Para las entregas que cierran el 13 de diciembre.")
        clases = buscar(dos, materia, "Clases de la unidad 2")
        clases.titulo = f"{materia} · Paso 2 (entregas): descargar las clases que faltan"
        clases.inicio = clases.fin = dia("2026-12-07")
        clases.previas = [r]
        ya = {s.titulo for s in clases.subtareas}
        clases.subtareas.extend(m.Subtarea(titulo=s) for s in MATERIAL[1:] if s not in ya)
        estudio_resto[materia] = paso(dos, materia, "3 (entregas): estudiar y entender qué piden", "2026-12-07",
                                      ESTUDIO2[materia], ESTUDIO, f"Material en {carpeta}", [clases])

    #       materia, trozo del título, inicio, fin, de qué estudio depende
    PLAN = [
        ("Medicina Legal", "ACD: video foro", "2026-12-07", "2026-12-07", estudio_foro),
        ("Medicina Legal", "APE:", "2026-12-07", "2026-12-07", estudio_resto),
        ("Penal", "APE:", "2026-12-08", "2026-12-08", estudio_resto),
        ("Penal", "AA:", "2026-12-09", "2026-12-09", estudio_resto),
        ("Penal", "ACD: video foro", "2026-12-09", "2026-12-09", estudio_resto),
        ("Civil II", "ACD: video foro", "2026-12-10", "2026-12-10", estudio_foro),
        ("Civil II", "APE:", "2026-12-10", "2026-12-11", estudio_resto),
        ("Procesal II", "APE:", "2026-12-10", "2026-12-11", estudio_resto),
        ("Procesal II", "ACD: actividad síncrona", "2026-12-11", "2026-12-11", estudio_resto),
        ("Civil II", "AA: video", "2026-12-12", "2026-12-12", estudio_resto),
        ("Medicina Legal", "AA:", "2026-12-12", "2026-12-12", estudio_resto),
    ]
    entregas = [buscar(dos, mat, "ACD: foro") for mat in MATERIAS]
    for materia, trozo, inicio, fin, origen in PLAN:
        t = buscar(dos, materia, trozo)
        nota = "Confirma en el EVA el día y la hora de la sesión en vivo." if trozo.startswith("ACD") else ""
        mover(t, inicio, fin, [origen[materia]], nota)
        revisar_antes_de_subir(t)
        entregas.append(t)

    final = paso(dos, "Cierre", "final: revisar en el EVA y subir lo pendiente", "2026-12-13", "2026-12-13",
                 [f"{x}: todo entregado" for x in MATERIAS], "Último día. No dejar nada para el receso.", entregas,
                 "critica")

    for materia in MATERIAS:
        repaso = buscar(dos, materia, "Repasar para la evaluación")
        repaso.inicio = dia("2026-12-13")
        repaso.fin = dia("2026-12-13" if materia == "Civil II" else "2026-12-14")
        repaso.previas = [estudio_resto[materia]]
        buscar(dos, materia, "Evaluación de la unidad 2").previas = [repaso]

    for materia, trozo in (("Civil II", "AA: mapa conceptual"), ("Procesal II", "AA: storyboard")):
        buscar(dos, materia, trozo).subtareas.append(
            m.Subtarea(titulo="HOY: comprobar en el EVA si ya lo subí o si todavía lo recibe"))

    # ---------- unidad 3 ----------
    for materia in MATERIAS:
        carpeta = f"entrada/guias/{CARPETA[materia]}/"
        a = paso(tres, materia, "1: reunir correos, consignas y rúbricas", "2027-01-04", "2027-01-05", AVISOS,
                 "Semana 13.", prioridad="media")
        b = paso(tres, materia, "2: descargar clases, subtítulos y diapositivas", "2027-01-05", "2027-01-08",
                 MATERIAL, f"Repetir cada semana. Guardar en {carpeta}", [a], "media")
        c = paso(tres, materia, "3: estudiar y entender qué pide cada actividad", "2027-01-08", "2027-01-10",
                 ESTUDIO, "Días orientativos: se detallan en enero.", [b], "media")
        for t in [x for x in tres.tareas if x.etapa == materia and x not in (a, b, c)]:
            if "Evaluación" in t.titulo:
                continue
            t.previas = [c]
            t.inicio = max(t.inicio, min(dia("2027-01-11"), t.fin))
            revisar_antes_de_subir(t)

    db.flush()
    for p in (dos, tres):
        for t in p.tareas:
            assert t.inicio <= t.fin, t.titulo
            assert not calculos.hay_ciclo(t, list(t.previas)), t.titulo
            for x in t.previas:
                assert x.fin <= t.fin, (x.titulo, t.titulo)
        anotar(db, p.id, yo, "reorganizó el proyecto en pasos con dependencias")
    db.commit()
    for p in (dos, tres):
        db.refresh(p)
        print(p.nombre, len(p.tareas), "tareas,", sum(len(t.previas) for t in p.tareas), "dependencias")
    for t in sorted(dos.tareas, key=lambda x: (x.fin, x.etapa)):
        if t.fin <= dia("2026-12-06"):
            print(t.fin, t.estado, t.titulo)
