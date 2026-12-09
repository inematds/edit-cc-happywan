# Guía de implementación

## Qué vas a montar

Un banco de trabajo que carga un video y un plan de edición. Simula la versión editada, calcula la duración tras aplicar los cortes aprobados, superpone textos y exporta las decisiones de edición.

```text
Video + transcripción con marcas de tiempo
  → Claude Code propone intervalos + motivos
  → una persona los revisa en el reproductor
  → plan aprobado + escenas opcionales
  → montaje y verificación en el editor
```

## De una carpeta vacía a un ejemplo funcional

1. Crea `bancada/`, `exemplos/` y `ferramentas/`. Copia los archivos de las carpetas correspondientes del kit.
2. Para recrear la escena de ejemplo, instala Pillow en tu entorno de Python y confirma que `ffmpeg` esté en el PATH. Ejecuta `python3 ferramentas/demo.py`.
3. Inicia `python3 -m http.server 8000 --bind 127.0.0.1`. Abre `http://127.0.0.1:8000/bancada/`.
4. Empieza con el ejemplo. Compara el original de 12 s con la edición de 8 s. Reactiva el corte de 7–9 s para ver cómo desaparece la acción principal. Desactívalo antes de exportar.
5. Para otro video, indica su duración medida y pide a Claude Code que proponga los cortes con [PROMPTS.md](PROMPTS.md). Usa `exemplos/plano.json` como plantilla y consulta la descripción del formato que aparece a continuación.

## Archivos y formato

- `bancada/index.html` y `bancada/bancada.css`: controles y vista previa.
- `bancada/app.mjs`: carga del video y del plan, revisión, reproducción y exportación.
- `bancada/plano.mjs`: validación y montaje de los segmentos que se conservan.
- `bancada/exemplo.mjs` y `exemplos/plano.json`: ejemplo editable.
- `ferramentas/demo.py`: fuente reproducible del MP4 incluido.

El plan contiene `duracao`, `cortes` y `graficos`. Cada corte tiene `id`, `de`, `ate`, `motivo` y `aprovado`. Cada gráfico tiene `de`, `ate` y `texto`. Los intervalos se expresan en segundos del video original, incluyen el inicio y excluyen el final. Los cortes aprobados no pueden superponerse. Tampoco pueden superponerse los gráficos de una misma pista. Si un gráfico queda por completo dentro de un corte aprobado, se omite de la vista previa.

## Comprobaciones antes de la entrega

- Alterna entre el original y la edición. La luz debe encenderse en ambas versiones.
- Descarga el plan, vuelve a importarlo y confirma que se conservan las decisiones de edición.
- Prueba un corte fuera del intervalo del video y un par de cortes aprobados que se superpongan. La importación debe rechazar el plan en ambos casos.
- Si un plan requiere movimiento que no grabaste, haz primero una prueba corta con las instrucciones de escena. Revisa el primer y el último fotograma antes de ampliar la duración.
