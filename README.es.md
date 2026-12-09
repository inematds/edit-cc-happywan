# Claude Code + HappyWan

[![Claude Code + HappyWan](guia/assets/banner-es.jpg)](https://inematds.github.io/edit-cc-happywan/guia/es/)

**[Português](README.md) · [English](README.en.md) · [Español](README.es.md)**

## Qué es

Un kit de edición de video con Claude Code y HappyWan. En un espacio de trabajo que funciona en el navegador, puedes aprobar cortes, ver gráficos superpuestos y comparar la edición con el original. El kit incluye instrucciones para pedirle a Claude Code un plan de edición y preparar escenas opcionales para HappyWan.

- [Abrir la guía](https://inematds.github.io/edit-cc-happywan/guia/es/)
- [Probar el espacio de trabajo](https://inematds.github.io/edit-cc-happywan/bancada/) (interfaz en portugués)
- [Manual de implementación](PLAYBOOK.es.md) y [prompts](PROMPTS.md)

## Ruta de aprendizaje

1. Compara el video original con la vista previa editada.
2. Observa cómo cada decisión cambia la duración y el ritmo. Conserva la acción principal.
3. Importa un plan para tu propio video. Comprueba cada cambio.
4. Decide dónde basta con un gráfico y dónde vale la pena crear o prolongar un plano en HappyWan.

## Instalación técnica

Clona este repositorio e inicia un servidor estático con Python 3 desde la raíz del repositorio.

```sh
git clone https://github.com/inematds/edit-cc-happywan.git
cd edit-cc-happywan
python3 -m http.server 8000 --bind 127.0.0.1
```

Abre `http://127.0.0.1:8000/bancada/`. El archivo de ejemplo dura 12 segundos. Los dos cortes aprobados lo dejan en 8 segundos y conservan el momento en que se enciende la luz. Para usar tu propio material, abre primero el video e importa el plan cuando aparezca la duración. Los archivos que selecciones en el espacio de trabajo se quedan en el navegador. El botón de descarga guarda el plan JSON para usarlo en tu editor local.

## El proceso de principio a fin

1. **🧠 Tú** abres `/bancada/`, activas la vista previa editada y comparas las versiones de 12 y 8 segundos del mismo material.
2. **🧠 Tú** adaptas el [prompt de cortes](PROMPTS.md) para Claude Code y le das una transcripción con marcas de tiempo o le describes lo que ocurre en el video.
3. **⚙️ El espacio de trabajo** valida `exemplos/plano.json` o el plan que importaste, aplica solo los cortes aprobados y muestra cada gráfico en el momento que le corresponde en el video original.
4. **🧠 Tú** confirmas los cortes y descargas el plan. Puedes llevar a tu editor las marcas de tiempo en segundos del video original.
5. **🧠 Tú**, si necesitas un plano nuevo, usas el [prompt de escena](PROMPTS.md) y compruebas la continuidad de la luz, el objeto, el movimiento y el audio antes de incorporarlo.

## Límites del ejemplo

El espacio de trabajo permite previsualizar cortes y gráficos superpuestos y exportar el plan JSON. El montaje final se hace en tu editor. La lámpara es una animación local creada para este kit. El uso de HappyWan es opcional y sus flujos de trabajo se describen en los prompts.

## Autoaprendizaje

Compara una edición con el original antes de automatizar la generación de nuevas escenas. Un mismo corte puede acortar el video y quitar la única imagen que demuestra lo que promete.

## Lecciones

Registra cada decisión junto al intervalo original para poder revisar el montaje y relacionar cada cambio con el material en bruto.
