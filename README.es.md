# Claude Code + HappyWan

[![Claude Code + HappyWan](guia/assets/banner-es.jpg)](https://inematds.github.io/edit-cc-happywan/guia/es/)

**[Português](README.md) · [English](README.en.md) · [Español](README.es.md)**

## Qué es

**Quieres acortar tu video sin perder el momento que demuestra lo que muestras.** Este kit gratuito trae tres cosas:

- **la mesa de edición**: abre el video en el navegador, activa y desactiva cada corte y muestra el original y la edición en la misma pantalla, con la duración;
- **el pedido para Claude Code**: la IA propone cortes con inicio, fin y motivo, todos esperando tu aprobación;
- **las instrucciones de escena para HappyWan** (opcional): para crear la toma que faltó, como otro ángulo, otro fondo o la continuación de una escena.

La mesa de edición muestra la vista previa y guarda tus decisiones. El montaje final sigue en tu editor de video.

- [Abrir la guía](https://inematds.github.io/edit-cc-happywan/guia/es/)
- [Probar la mesa de edición](https://inematds.github.io/edit-cc-happywan/bancada/) (interfaz en portugués)
- [Manual de implementación](PLAYBOOK.es.md) y [prompts](PROMPTS.md)

## Ruta de aprendizaje

1. Compara el video original con la vista previa editada.
2. Observa cómo cada decisión cambia la duración y el ritmo. Conserva la acción principal.
3. Importa un plan para tu propio video. Comprueba cada cambio.
4. Decide dónde basta con un gráfico y dónde vale la pena crear o prolongar un plano en HappyWan.

## Cuánto cuesta

La guía, el kit y la mesa de edición son gratuitos. Para que la IA sugiera los cortes, usas tu suscripción a Claude, y la solicitud consume el límite de tu plan. HappyWan es opcional, un servicio aparte que puede cobrar: revisa el precio en el sitio oficial.

- **🧠 IA:** Claude Code lee la transcripción con tiempos y sugiere los cortes, con su motivo. También puede escribir las instrucciones de escena. Esto consume el límite de tu plan.
- **⚙️ Programa, sin IA:** La mesa de edición funciona en el navegador: abre el video, revisa el plan, muestra la vista previa con los cortes y descarga el plan. No consume IA.
- **🔌 Servicio externo:** La mesa de edición no llama a ninguna API de IA. HappyWan solo entra si quieres crear una escena nueva. Es un servicio aparte y puede cobrar por uso.

## Qué incluye el kit

Este kit te ayuda a acortar tu video sin perder el momento que demuestra lo que estás mostrando: la IA sugiere los cortes, tú comparas las versiones y decides qué quitar. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Mesa de edición](bancada/index.html)**: muestra en el navegador el video original o la vista previa editada, te deja activar y desactivar cada corte y calcula la nueva duración.
- **[Validación del plan](bancada/plano.mjs)**: rechaza el plan si un corte queda fuera de los límites del video, si le falta el motivo o si dos cortes aprobados se superponen, y te avisa en pantalla.
- **[Solicitud de cortes para Claude Code (en portugués)](PROMPTS.md)**: le pide a la IA que proponga cortes con inicio, fin y motivo a partir de la transcripción con marcas de tiempo. Todos quedan pendientes de tu aprobación.
- **[Instrucciones de escena para HappyWan (en portugués)](PROMPTS.md)**: describen la toma que faltó, como otro ángulo, un cambio de fondo, la continuación de una escena o una toma larga sin cortes. Son opcionales.

**Qué más incluye el kit**

- **[Video de ejemplo](exemplos/luminaria.mp4)**: incluye una animación de 12 segundos de una lámpara para que pruebes los cortes antes de usar tu propio video.
- **[Plan de cortes de ejemplo](exemplos/plano.json)**: sirve de modelo para la IA e incluye dos cortes aprobados, uno rechazado y tres textos breves que aparecen en pantalla.
- **[Guía de implementación](PLAYBOOK.es.md)**: te enseña a montar la mesa de edición desde una carpeta vacía, explica el formato del plan y enumera lo que debes revisar al final.
- **[Generador del video de ejemplo](ferramentas/demo.py)**: recrea la animación de la lámpara en tu computadora. Requiere Python, Pillow para las imágenes y ffmpeg para el video.

## Instalación técnica

Clona este repositorio e inicia un servidor estático con Python 3 desde la raíz del repositorio.

```sh
git clone https://github.com/inematds/edit-cc-happywan.git
cd edit-cc-happywan
python3 -m http.server 8000 --bind 127.0.0.1
```

Abre `http://127.0.0.1:8000/bancada/`. El archivo de ejemplo dura 12 segundos. Los dos cortes aprobados lo dejan en 8 segundos y conservan el momento en que se enciende la luz. Para usar tu propio material, abre primero el video e importa el plan cuando aparezca la duración. Los archivos que selecciones en la mesa de edición se quedan en el navegador. El botón de descarga guarda el plan JSON para usarlo en tu editor local.

## El proceso de principio a fin

1. **🧠 Tú** abres `/bancada/`, activas la vista previa editada y comparas las versiones de 12 y 8 segundos del mismo material.
2. **🧠 Tú** adaptas el [prompt de cortes](PROMPTS.md) para Claude Code y le das una transcripción con marcas de tiempo o le describes lo que ocurre en el video.
3. **⚙️ La mesa de edición** valida `exemplos/plano.json` o el plan que importaste, aplica solo los cortes aprobados y muestra cada gráfico en el momento que le corresponde en el video original.
4. **🧠 Tú** confirmas los cortes y descargas el plan. Puedes llevar a tu editor las marcas de tiempo en segundos del video original.
5. **🧠 Tú**, si necesitas un plano nuevo, usas el [prompt de escena](PROMPTS.md) y compruebas la continuidad de la luz, el objeto, el movimiento y el audio antes de incorporarlo.

## Límites del ejemplo

La mesa de edición permite previsualizar cortes y gráficos superpuestos y exportar el plan JSON. El montaje final se hace en tu editor. La lámpara es una animación local creada para este kit. El uso de HappyWan es opcional y sus flujos de trabajo se describen en los prompts.

## Autoaprendizaje

Compara una edición con el original antes de automatizar la generación de nuevas escenas. Un mismo corte puede acortar el video y quitar la única imagen que demuestra lo que promete.

## Lecciones

Registra cada decisión junto al intervalo original para poder revisar el montaje y relacionar cada cambio con el material en bruto.
