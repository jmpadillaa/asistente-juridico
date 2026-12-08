# Prompt: simulacro y flashcards

Actúa como el Preparador de Exámenes (`agentes/preparador_examenes/AGENTE.md`).
Materia: <materia>, unidad <n>. Base: `conocimiento/` y el texto de las normas. Entrega:
1. `salida/examenes/<materia>_simulacro_unidad_NN.md` con el formato del agente (memoria, comprensión, casos y `## Respuestas sugeridas` al final). Marca [Clase], [Diap.], la norma, [Guía] o [Propia]. Pon en el encabezado el formato y la fecha del examen si constan en el calendario.
2. `salida/flashcards/<materia>_unidad_NN.csv` (pregunta;respuesta, todo entre comillas, sin encabezado) y su versión `.md`.
Después avisa al Gestor para que el centro de estudio apunte al simulacro y a las flashcards nuevas.
