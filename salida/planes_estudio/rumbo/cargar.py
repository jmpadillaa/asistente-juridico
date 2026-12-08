"""Carga rumbo_unidades.json en Rumbo. Solo agrega: un proyecto que ya existe se deja como está.

Se corre con el Python de Rumbo:
  <gestor-proyectos>\\backend\\.venv\\Scripts\\python.exe cargar.py <gestor-proyectos>\\backend
"""
import json
import os
import secrets
import sys
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
BACKEND = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(BACKEND))
os.chdir(BACKEND)

from sqlalchemy import select  # noqa: E402

from app import esquemas as e  # noqa: E402
from app import models as m  # noqa: E402
from app.db import Sesiones  # noqa: E402
from app.extras import LIMITE, carpeta  # noqa: E402
from app.permisos import anotar  # noqa: E402

COLORES = {"Civil II": "#2563eb", "Penal": "#dc2626", "Procesal II": "#7c3aed", "Medicina Legal": "#059669",
           "ACD": "#d97706", "Autónomo": "#0891b2", "Práctico": "#be185d", "Clases": "#64748b",
           "Evaluación": "#111827"}

proyectos = json.loads((AQUI / "rumbo_unidades.json").read_text(encoding="utf-8"))
with Sesiones() as db:
    yo = db.scalars(select(m.Usuario).where(m.Usuario.rol == "admin", m.Usuario.activo).order_by(m.Usuario.id)).first()
    for d in proyectos:
        if db.scalar(select(m.Proyecto.id).where(m.Proyecto.nombre == d["nombre"])):
            print("Ya existe, no se toca:", d["nombre"])
            continue
        datos = e.ProyectoDatos(**{c: d[c] for c in ("nombre", "descripcion", "estado", "inicio", "fin")})
        p = m.Proyecto(**datos.model_dump(exclude={"plantilla", "equipo_id"}), dueno_id=yo.id)
        db.add(p)
        db.flush()
        etiquetas = {}
        for nombre in dict.fromkeys(n for t in d["tareas"] for n in t["etiquetas"]):
            etiquetas[nombre] = m.Etiqueta(proyecto_id=p.id, nombre=nombre, color=COLORES.get(nombre, "#64748b"))
            db.add(etiquetas[nombre])
        db.flush()
        for t in d["tareas"]:
            hecho = t.get("estado") == "hecho"
            v = e.TareaDatos(
                titulo=t["titulo"], descripcion=t["descripcion"][:4000], etapa=t["etapa"],
                estado="hecho" if hecho else "pendiente", prioridad=t["prioridad"], responsable_id=yo.id,
                inicio=date.fromisoformat(t["inicio"]), fin=date.fromisoformat(t["fin"]),
                avance=100 if hecho else 0, hito=t.get("hito", False))
            tarea = m.Tarea(**v.model_dump(exclude={"previas", "etiquetas", "colaboradores"}))
            tarea.etiquetas = [etiquetas[n] for n in t["etiquetas"]]
            tarea.subtareas = [m.Subtarea(titulo=s[:200], hecha=hecho) for s in t["subtareas"]]
            p.tareas.append(tarea)
            db.flush()
            for ruta in map(Path, t["adjuntos"]):
                contenido = ruta.read_bytes()
                if len(contenido) > LIMITE:
                    print("Muy grande, no se adjunta:", ruta.name)
                    continue
                interno = secrets.token_hex(24)
                (carpeta() / interno).write_bytes(contenido)
                db.add(m.Adjunto(tarea_id=tarea.id, usuario_id=yo.id, nombre=ruta.name[-200:], archivo=interno,
                                 peso=len(contenido)))
        for titulo, probabilidad, impacto, plan in d["riesgos"]:
            db.add(m.Riesgo(proyecto_id=p.id, titulo=titulo, probabilidad=probabilidad, impacto=impacto, plan=plan))
        anotar(db, p.id, yo, "creó el proyecto")
        db.commit()
        print("Creado:", d["nombre"], len(d["tareas"]), "tareas")
