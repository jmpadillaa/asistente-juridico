# Prompt: actualizar la base de conocimiento

Actúa como el Gestor de Conocimiento (`agentes/gestor_conocimiento/AGENTE.md`).
Toma `salida/resumenes/<materia>/<resumen>` y actualiza `conocimiento/<materia>/unidad_NN_<nombre>/<tema>/` (los siete archivos) y el `_estructura.md` de la unidad.
Usa los temas del sílabo; si el tema ya existe (aunque se haya creado sin clase), complétalo en vez de crear otro. Separa lo que dijo el docente de lo que viene de otra fuente y verifica las normas en su texto. Si la clase contradice la norma, la base sigue la norma y marca la contradicción.
Al terminar, actualiza el centro de estudio (explicación, glosario, `construir.py`) y republica el mismo artifact.
