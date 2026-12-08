# Podcasts de repaso (Repaso en ruta)

Episodios de unos 10 minutos, uno por tema de la unidad, a dos voces (Andrea pregunta y Luis explica), con «ojo de examen» y preguntas rápidas con pausa para pensar la respuesta. Están pensados para escuchar en el auto.

- Audios: `<materia>/NN_<tema>.mp3` (no entran a git; se sincronizan por OneDrive para oírlos en el celular).
- Guiones: `guiones/NN_<materia>_<tema>.txt`. Cada línea empieza con `A:` o `L:`; `[PAUSA]` deja 4 segundos de silencio.
- Generar: `python generar_audio.py` crea los que falten; `python generar_audio.py 03 07` rehace esos episodios. Requiere `pip install edge-tts` e internet (voces neuronales es-EC de Microsoft).
- Fuentes: base de conocimiento de la unidad (`conocimiento/`) y texto de las normas en `entrada/bibliografia/Normas/`. Las diferencias entre la clase y la norma se dicen en el audio, y gana la norma.

## Unidad 2 (diciembre de 2026), en orden de examen

| N.º | Materia | Tema |
|---|---|---|
| 01 | Medicina Legal | Aborto: concepto, COIP 147-150, aporte médico legal, docimasias y edad fetal |
| 02 | Medicina Legal | Pericia forense en delitos sexuales |
| 03 | Medicina Legal | Maltrato infantil y abuso sexual infantil |
| 04 | Civil II | Propiedad o dominio |
| 05 | Civil II | Posesión y sus tipos |
| 06 | Civil II | Modos de adquirir el dominio y prescripción |
| 07 | Civil II | Limitaciones al dominio |
| 08 | Penal | Infracción penal y estructura escalonada |
| 09 | Penal | Participación: autores y cómplices |
| 10 | Penal | Antijuridicidad y causas de justificación |
| 11 | Penal | Culpabilidad |
| 12 | Procesal II | Ordinario y sumario: cuándo y diferencias |
| 13 | Procesal II | Etapas y audiencias |
