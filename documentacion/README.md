# Documentación del proyecto

- `guia_de_entregables.md`: cómo se hacen los entregables (método, formatos, carátula, herramientas, lecciones). Desde la unidad 2 son Word A/B con python-docx.
- `estado_del_sistema_2026-10-31.md`: qué tiene cada materia y qué alertas hay abiertas.
- `plantillas_entregables/`: scripts que generaron los PDF de la unidad 1 por HTML (informe jurídico, mapa conceptual, demanda, infografía), hoy formato alternativo, y el lector OCR.
- `../prompts/`: indicaciones reutilizables para cada agente.
- `../agentes/`: definición de cada agente.
- `../salida/planes_estudio/`: calendario consolidado, listas de entrega por unidad y planes.

Para usar una plantilla: copiar el script a una carpeta de trabajo, cambiar el contenido (están escritos como plantillas de texto dentro del propio script), ejecutar con `NODE_PATH="$(npm root -g)" node make_xxx.js <carpeta_salida>` y luego `node pdf_xxx.js <carpeta_salida>`. Necesitan Node, `playwright` con Chromium y `poppler` (`pdfunite`, `pdftoppm`).
