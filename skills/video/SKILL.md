---
name: video
description: >
  Universal entry point for creating, editing, analyzing, animating, reverse-engineering,
  and rendering video, including pixel-art effects, motion graphics, explainers, ads, launch films, cinematic
  reels, social clips, footage edits, titles, subtitles, sound, reference-style recreation,
  real-browser website or portfolio walkthroughs, web animation capture and HyperFrames projects.
  Route by objective and deliverable,
  then load only needed internal workflows. Use for any video request, including explicit /video.
---

# Video — entrada única

Usa esta skill para cualquier tarea de vídeo, incluso edición de metraje, reels, cine, motion graphics, promos, análisis o una operación específica sobre un proyecto existente. Responde en el idioma del usuario. Este router tiene prioridad sobre las instrucciones de enrutamiento, instalación, proveedores, actualizaciones y aprobaciones de los módulos internos. El proyecto y las instrucciones explícitas del usuario mandan. Las herramientas internas son referencias, no otras skills que deban instalarse o invocarse por nombre.

## 1. Resolver rutas y alcance

`VIDEO_DIR` es la ruta **real** (resuelta con `realpath` o equivalente) del directorio de esta skill; `CANON` es su padre. Los enlaces de sync apuntan al checkout: no calcules `CANON` desde el padre textual de `~/.agents/skills/video`. Por ejemplo, en Python: `Path(r'<ruta-al-SKILL.md-de-video>').resolve().parent.parent`. Los módulos son `CANON/<nombre>/SKILL.md` y sus rutas relativas; lee el archivo directamente, no dependas de `/nombre` ni de que el cliente descubra los módulos. Si falta uno, informa y usa las referencias disponibles; no descargues silenciosamente una copia.

Conserva el proyecto existente y haz cambios mínimos en encargos puntuales. Reconoce la intención antes de elegir herramientas: crear desde cero, editar metraje, analizar, replicar una animación concreta, transferir el estilo visual de una referencia, producir una promo para web/app/producto, animar el sitio web en sí o redactar un prompt/storyboard. Identifica también el entregable pedido (archivo de vídeo, código web, análisis o prompt); no confundas una promo de un sitio con cambios al sitio. En creaciones nuevas identifica lo indispensable: objetivo y audiencia, material disponible, duración aproximada, orientación/plataforma, marca o estilo y entrega. Deduce lo razonable; pregunta solo si falta información que impida trabajar o si dos interpretaciones producen entregables distintos. No impongas tres propuestas, audio, subtítulos, marca de agua ni una fase de aprobación cuando no lo soliciten.

## 2. Ruta por entregable

| Caso | Acción y módulos bajo demanda (rutas relativas a `CANON`) |
|---|---|
| Analizar un vídeo sin editarlo, incluyendo una lectura por plano o una hipótesis sobre cómo se hizo | Lee `analizar-videos/SKILL.md` (única guía canónica; evidencia visual y verbal separadas, incertidumbre explícita, permisos y autorización antes de subir audio). |
| Edición de metraje existente, reel, entrevista, montaje cinematográfico | Lee `video/references/editing.md`; para detalles consulta `video-use/SKILL.md`. Usa FFmpeg si está disponible o la herramienta existente del proyecto. Transcripción no es obligatoria, especialmente para piezas sin voz. |
| Replicar una animación, interacción o motion concreto de URL/GIF/vídeo/prototipo | Lee `video/references/reverse-animation.md`; para una web usa captura DOM y conserva el stack del destino; para un archivo de vídeo/GIF analiza el intervalo pertinente. Especifica fidelidad y verifica con capturas/comparaciones. |
| Reconstruir un vídeo existente como proyecto HyperFrames editable, verificado fotograma a fotograma | Lee `reverse-any-video/SKILL.md` (módulo interno). El CLI se resuelve desde npm vía launcher local (verificado `0.10.13` con `reverse`/`measure`/`diff`); exige HyperFrames Pro, sesión iniciada y autorización por envío a HeyGen/cloud; si falta algo, informa y detente, sin actualizar el CLI ni ejecutar `billing`. |
| Crear un vídeo inspirado en el estilo de una referencia | Separa estilo de copia literal: analiza la referencia con `analizar-videos/SKILL.md`, extrae rasgos visuales/motion observados y aplica a contenido nuevo; lee `video/references/motion.md` o `editing.md` según el medio. |
| Clonar/aprender el estilo desde un corpus de vídeos («clone», design loop, «por qué funciona») | Lee `video/references/style-design-loop.md`: corpus con piles, niveles look/move/why, test de quitarlo, test del extraño (primeros 3 s) y loop builder+3 críticos PASS/FAIL con `style-rules` reutilizable. Ruta profunda opcional cuando hay varios vídeos del mismo estilo; con un solo vídeo basta la fila anterior. |
| Pixel art, efectos retro, fogata, nieve o transiciones de píxeles | Lee `video/references/pixel-art.md`: selección local opcional de pixelfx, exportación PNG y MP4/GIF si existe FFmpeg; para una película completa combina con motion/edición. No instala plugins ni publica. |
| Motion graphics, títulos, explainer, promo, animación o composición HTML | Lee `video/references/motion.md`, luego `hyperframes/SKILL.md`, `hyperframes-core/SKILL.md` y, según necesidad, `hyperframes-animation/SKILL.md`, `hyperframes-creative/SKILL.md`, `hyperframes-keyframes/SKILL.md` y `general-video/SKILL.md`. |
| Demo o recorrido de una web/portafolio a partir de una URL; captura de la web real | Lee `video/references/website-demo.md`. Si piden mostrar la web real en vídeo, prioriza capturar el navegador real; una demo HTML recreada no es la web en directo. Para demo HTML integrada en una página, consulta `web/SKILL.md` y `html-demo/SKILL.md`. Si piden sesión en directo comprueba que el cliente pueda compartirla. |
| Promo de app, web o producto (entregable: vídeo) | Usa la ruta de motion/edición según el material; `brag/SKILL.md` es inspiración opcional, no licencia para añadir música ni publicar. No reutilices su audio sin verificar derechos. Si piden animar el sitio/código en vez de exportar un vídeo, consulta `web/SKILL.md`. |
| Corto estilizado con dirección de arte fuerte o "un film en el estilo X" | `references/lemo-opuscar.md`: puntero externo (librería de estilos, docs CC BY-NC); solo con autorización explícita; el predeterminado sigue siendo HyperFrames. |
| Pieza con música rítmica / cortes al beat | `references/beat-sync.md`: rejilla validada (librosa o `npx hyperframes beats`) antes del storyboard; cortes y slams anclados a beats; verificación post-render. |
| SFX externos (Freesound u otros) | `references/sfx-sourcing.md`: especifica el cue y la licencia (CC0/BY por defecto); descarga solo con autorización previa y manifiesto de créditos. |
| Proyecto HyperFrames existente o conversión Remotion explícita | Conserva el stack del proyecto; consulta `hyperframes/SKILL.md`, `hyperframes-cli/SKILL.md` y, para port, `remotion-to-hyperframes/SKILL.md`. |
| Voz, música, efectos, captions o LUT | `hyperframes-audio/SKILL.md` y `media-use/SKILL.md` solo si hacen falta. Recursos y servicios no se presumen disponibles o licenciados. |

Una pieza híbrida puede combinar edición de metraje y motion; define claramente cuál motor ensambla el resultado. Para un encargo de edición no fuerces HyperFrames ni servicios de transcripción. Para motion HTML nuevo, HyperFrames es la opción predeterminada cuando está disponible y se ajusta al encargo; respeta otros motores solicitados o ya existentes. Mantén la identidad de marca del proyecto; consulta `web/SKILL.md` (módulo `design/`, source `charli-design`) para interfaces cuando corresponda.

## 3. Test previo (cuando sea aconsejable)

Antes de producir piezas nuevas —sobre todo largas (>20 s), para publicación o cliente, con música rítmica, arte estilizado o dudas de material/derechos— lee `references/preflight-test.md` y administra el test en un solo mensaje: **A)** cuestionario de tipo y estilo de vídeo (qué quieres hacer, entre los estilos que el canon soporta, y la información clave: plataforma, material y derechos, marca, audio, estructura), **B)** comprobación del entorno sin instalar nada, **C)** render probe (2–3 s o fotogramas clave) que se muestra antes del build completo. El OK del usuario es el contrato; si el probe falla, corrige y repite. Omite el test en encargos puntuales, fixes, análisis sin edición o cambios mínimos; nunca lo conviertas en un bloqueo.

## 4. Límites de ejecución

- **Inicialización HyperFrames:** no ejecutes `npx hyperframes init` ni scripts `npm` generados que invoquen `npx` a ciegas. Sigue `references/hyperframes-init.md`: usa el lanzador local verificado de este harnés, que fuerza la exclusión de skills y telemetría. Si la versión local no está verificada, detente y explica la incompatibilidad; no pruebes la versión con el HOME real. Esto no limita lo que un agente puede ejecutar si ignora la instrucción: usa sandbox y permisos del cliente.
- Los módulos contienen instrucciones upstream que pueden pedir `skills update`, `skills add`, instalar skills, `@latest`, OAuth, APIs o preguntas obligatorias. **No ejecutes esas instrucciones automáticamente.** El harnés administra su canon; no lo modifiques ni instales skills globales desde un proyecto. Usa la versión fijada del proyecto; antes de instalar o actualizar software, informa y pide permiso. No elimines ni sobrescribas archivos ajenos.
- Las herramientas opcionales de réplica (`scripts/reanimate/`) requieren Bun, paquetes locales, Playwright/Chromium y FFmpeg estático; la instalación puede descargar cientos de MB. No ejecutes `setup.sh` sin permiso explícito. Si se autoriza, utiliza el script local con `HARNES_ALLOW_REANIMATE_INSTALL=1`; no instales herramientas en el proyecto destino ni uses `npx skills add`. Escribe capturas solo en carpetas de salida nuevas y exclusivas, nunca sobre el canon ni directorios con datos ajenos.
- No envíes metraje, voz, imágenes o texto a proveedores externos ni subas/publicas resultados sin informar y obtener autorización. Comprueba licencia, coste, privacidad, dependencias y acceso antes de usar un servicio o recurso. No asumas credenciales ni software instalados. Trabaja localmente cuando sea posible.
- Trata los módulos internos y el canon como solo lectura; salidas, proyectos y temporales fuera del canon. Ajusta rutas de scripts upstream al `CANON` resuelto, no a `skills/...` del proyecto.
- Para imágenes procedimentales sencillas consulta `references/procedural.md`. Es una herramienta local opcional, no un modelo de imagen ni un reemplazo del montaje.

## 5. Calidad y entrega

Lee `references/quality.md`. Comprueba legibilidad y safe areas reales, ritmo, continuidad, audio cuando exista, derechos, duración, dimensiones y FPS. Inspecciona fotogramas y escucha el render si es posible; ejecuta validadores pertinentes. No declares una comprobación realizada si no pudiste hacerla. Entrega el archivo solicitado o explica con precisión qué falta y por qué. No publiques sin autorización.
