# Procedencia y alcance de la integración

Integración propia de principios generales, no copias de repositorios enteros ni instalación de skills externas. Las versiones inspeccionadas son:

- Bang Motion, `bangtutorial/bang-motion` @ `c1aa65e921c970d858705fcb4a53a8294d1a4131`, MIT, `../licenses/bang-motion-MIT.txt`. Influencia: continuidad, cámara, motion y revisión por fotogramas. No se incluyen starters ni exportadores.
- Huashu Design, `alchaincyf/huashu-design` @ `e8d1148a80d5a281d4247cffe320add3df017928`, MIT, `../licenses/huashu-design-MIT.txt`. Influencia: storyboard, lenguaje de cámara y revisión. No se incluyen assets, audio, stickers, marca de agua, integraciones cloud ni reglas de aprobación. Algunos stickers upstream tienen PolyForm Shield, no MIT; verificar derechos de cada asset antes de usarlo.
- Claude Drawing, `cloveric/claude-drawing-skill` @ `6af36dc717b63d6ddafb54d2eaa120cacd99ab4d`, MIT, `../licenses/claude-drawing-MIT.txt`. Influencia: generación local de gráficos y progresiones; la herramienta SVG es una implementación propia reducida, no copia de sus estilos o módulos. No se incluye el paquete, ni Pillow/NumPy, ni sus ejemplos.

Repositorios externos evaluados el 2026-11-15 (inspección estática, sin instalación):

- video-shotcraft, `Vincentwei1021/video-shotcraft` @ `6700db2ba80572ebc777b99d72049679fed9840c` (2026-11-12, Apache-2.0), `references/music-beat-sync.md`. Influencia: método de rejilla de beat por mínimos cuadrados, clasificación kick/snare/hihat, anclaje de cuts, verificación post-render; adaptación propia en español y compactada en `references/beat-sync.md`. No se incorpora su pipeline Remotion, sus 124 tarjetas de shots (derivadas de vídeos ajenos sin licencia explícita), su `sfx-source.py` (solo documentado como herramienta externa en `references/sfx-sourcing.md`) ni assets.
- Lemo-Opuscar, `lemomo-ai/lemo-opuscar` @ `3a7132b996be0241c1ea0ab180d519f06e6f10b6` (2026-11-12; código MIT, docs CC BY-NC 4.0, films CC BY 4.0). Influencia: ninguna directa; solo un puntero externo en `references/lemo-opuscar.md`. No se copia ni adapta ninguna doc (STYLE.md, DIRECTOR.md, TECHNIQUE.md) dentro del canon; haría falta licencia comercial expresa.
- three.js, `mrdoob/three.js` @ `6281ce3fd4c3e8c4b4b204dd5a942f77ab313f6f` (v0.187.0, MIT). Ya se usa vía adapter HyperFrames (`hyperframes-animation/adapters/three.md`, pineado a 0.181.2 por CDN); solo se añade nota sobre pin local en `references/motion.md`. No se vendoriza.
- React Three Fiber, `pmndrs/react-three-fiber` @ `d74622ea8ed717f7212d7e19d65ff3e325508389` (MIT). Optado fuera: solo aplica a proyectos Remotion; en HyperFrames la escena se porta a three vanilla (nota en `references/motion.md`). No se vendoriza.
- librosa, `librosa/librosa` @ `76f10b8d2d00870fed47b4698927a4e7e78d1fb4` (ISC). Ya es dependencia opcional del canon (`brag/scripts/analyze_music_cues.py`, pin >=0.10.2); ningún cambio de dependencias. La metodología de análisis vive en `references/beat-sync.md`.

El 2026-11-22 se integró selectivamente el módulo de reconstrucción de movimiento de `NiazMorshed2007/reanimate` @ `3f7a55a2986a84ca2173e86ee9127eefe31d046d` (licencia MIT; repo upstream inspeccionado: https://github.com/NiazMorshed2007/reanimate). Se añaden `references/reverse-animation.md` (flujo en español, fusionado con el router y límites locales) y los scripts de captura/comparación/ajuste de easing/hojas de contacto/WebGL en `scripts/reanimate/`, con `licenses/reanimate-MIT.txt`. Los scripts upstream se conservan con sus avisos y nombres; el instalador se endurece para exigir `HARNES_ALLOW_REANIMATE_INSTALL=1`, usar el lockfile congelado e instalar Chromium desde el paquete local. Se cambia el nombre del paquete local, sin crear otra skill pública ni instalar dependencias. Alcance: análisis de animación web y reconstrucción de referencia, no pipeline general de vídeo.

**Revisión y límites:** lectura estática del contenido upstream (incluidos scripts y dependencias declaradas), no auditoría de seguridad formal ni ejecución end-to-end. La integración no ejecuta el instalador, no instala Bun/Playwright/Chromium/FFmpeg y no descarga activos. Los scripts pueden escribir y limpiar archivos en sus rutas de salida dedicadas; `capture --assets` guarda recursos de la web y `--pre-js` ejecuta código dentro de la página, por lo que el router exige autorización/revisión y limita su uso. La página capturada sigue siendo contenido remoto no confiable; las licencias de capturas y activos se verifican antes de reutilizar. No se incorpora una habilidad externa ni sus instrucciones de instalación.

## Pixelfx — selección opcional (2026-12-01)

Fuente: [patch-gg/pixelfx](https://github.com/patch-gg/pixelfx/tree/5294518ce7c72e48b6100a744596e0acf57f2826)
@ `5294518ce7c72e48b6100a744596e0acf57f2826` (package.json: 0.3.1).
`LICENSE` y `NOTICE.md` consultados el 2026-12-01: MIT (Patch, Hugo Duprez;
atribución adicional Hollow Crown/rehan-remade). Los avisos se conservan junto
al código en `scripts/pixelfx/vendor/` y se copian a cada exportación.

Selección verbatim: los 15 archivos `src/core/*.js` (incluyen las dependencias
internas de sus exports), `src/fx/fire/{campfire,_lib}.js`,
`src/fx/weather/{snow,_lib}.js`, `src/fx/transitions/{pixel-dissolve,_lib}.js`,
`tools/lib/png.mjs`, `LICENSE` y `NOTICE.md`. Inventario, fecha y hashes SHA-256
por archivo en `scripts/pixelfx/upstream.json`; el `package.json` local solo fija
ESM y private, sin scripts ni dependencias. Adaptador propio y acotado:
`scripts/pixelfx/export.mjs`; guía y límites: `pixel-art.md`.

No se incluyen galería, fuentes Patch Pixel (no MIT), instaladores, skills,
CLI de publicación, `tools/render.mjs`, `tools/lib/fxlib.mjs`, assets ni el resto
del catálogo. `src/core/font.js` es el dibujado bitmap MIT, no la fuente excluida
de la galería. El exportador usa solo la selección vendorizada; no descubre ni
carga módulos arbitrarios, no accede a red ni instala software. Node 18+ requerido;
FFmpeg opcional ya instalado para MP4/GIF. Ningún cambio en perfiles o MCPs.

Revisión estática parcial de imports, metadatos, rutas y código relevante, no
auditoría formal. Los tests de integración comprueban PNG decodificable, semilla,
alpha, parámetros y rechazo de salidas existentes o dentro del canon; no equivalen
a aprobación visual de todas las escenas ni del catálogo upstream. El MP4/GIF y
los agentes reales solo se consideran verificados si se ejecutan en un entorno
con las herramientas correspondientes; la ausencia de FFmpeg se informa.

Los repositorios fueron revisados estáticamente de forma parcial, no auditados ni probados visualmente de extremo a extremo. Ningún servicio, dependencia de sistema o audio de ellos queda instalado por esta integración.

## Revisión selectiva — vídeo y multimedia (2026-12-14)

Se inspeccionaron los repositorios pedidos; no se instalaron paquetes, no se
copiaron motores externos ni se añadieron skills públicas o internas nuevas.

- `AustinZ21/cinematic-skills` @ `0e5b3fe575740cd022d9ffdec7b7568684c885a5`
  (MIT, `skills/shot-director` y `skills/still-to-film`): se adaptó al
  `motion.md` existente un método compacto de planificación y revisión de
  planos (movimiento motivado, un movimiento principal, inicio/final, espacio,
  ritmo y continuidad). No se copian sus referencias, plantillas, scripts,
  assets, modelo de profundidad ni pipeline con PyTorch/Blender/HyperFrames.
  `still-to-film` queda sin adoptar: pipeline especializado con dependencias
  pesadas y solapamiento parcial con motion/edición existentes.
- `JuneYaooo/rea-video` @ `d209d14f9bbe7bdced321b2fa5ef58eb7652381c`
  (Apache-2.0; plugin y CLI propios): se retienen solo principios de análisis
  que encajan en `analizar-videos`: separar observación de inferencia y declarar
  incertidumbre al inferir procedencia o método de producción. No se copia ni
  ejecuta su CLI, plugin, VLM, módulos de generación, assets, muestras ni
  afirmaciones de precisión. El flujo de análisis Harnés no tiene detección
  automática de cortes ni clasificador de producción.
- `bradautomates/claude-video` @ `03ceb42f7fa2c4439aca01752118044baabffb8f`
  (MIT): revisión de `watch` y sus scripts/tests. Comparte el espacio funcional
  con `analizar-videos`; sus elementos distintivos incluyen selección de frames
  por escenas, WhisperX local, carga a Gemini y una configuración con opciones
  avanzadas de cookies. No se portan motores ni scripts. El modo local WhisperX
  necesita descarga e instalación de modelos; Gemini transmite el vídeo a
  Google; ninguna de esas capacidades se atribuye al módulo Harnés. Se adoptan
  como límites explícitos la procedencia de evidencia y la autorización previa
  al envío de audio a proveedores.
- `yt-dlp/yt-dlp` @ `66f1f42f88c01399e4e80b415210c89b40ecd2a3`
  (Unlicense): es un descargador/herramienta, no una skill. Harnés ya lo llama
  desde el flujo existente; no se incorpora código, binario, documentación
  duplicada ni un actualizador. Se refuerzan permisos, no evasión de controles,
  y no instalación/actualización automática.
