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

Usa esta skill para cualquier tarea de vídeo, incluso edición de metraje, reels, cine, motion graphics, promos, análisis o una operación sobre un proyecto existente. Responde en el idioma del usuario. Este router manda sobre las instrucciones de enrutado, instalación, proveedores y aprobaciones de los módulos internos; el proyecto y lo que pida el usuario mandan más. Los módulos son referencias: no los instales ni los invoques como skills.

## 1. Rutas

`VIDEO_DIR` es la ruta real (resuelta con `realpath` o equivalente) de esta skill y `CANON` su padre; los enlaces de sync apuntan al checkout, así que no derives `CANON` del padre textual de `~/.agents/skills/video` (en Python: `Path(r'<ruta de este SKILL.md>').resolve().parent.parent`). Los módulos son `CANON/<nombre>/SKILL.md` y sus rutas relativas; lee el archivo directamente y no dependas de `/nombre`. Si falta uno, informa y sigue con las referencias disponibles; nunca te descargues una copia.

Conserva el proyecto existente y haz cambios mínimos en encargos puntuales. Reconoce la intención antes de elegir herramienta (crear, editar metraje, analizar, replicar una animación, transferir un estilo, promo, animar la web o redactar un prompt) y el entregable (vídeo, código web, análisis o prompt). En creaciones nuevas identifica objetivo, audiencia, material, duración, orientación, marca y entrega; deduce lo razonable y pregunta solo lo que impida trabajar o que cambie el entregable. No confundas una promo de un sitio con cambios al sitio. No impongas tres propuestas, audio, subtítulos, marca de agua ni una fase de aprobación cuando no lo soliciten.

## 2. Ruta por entregable

| Caso | Módulo (ruta relativa a `CANON`) |
|---|---|
| Analizar un vídeo sin editarlo (lectura por plano, hipótesis) | `analizar-videos/SKILL.md` |
| Edición de metraje, reel, entrevista o montaje | `video/references/editing.md` + `video-use/SKILL.md` |
| Replicar una animación, interacción o motion de URL/GIF/vídeo | `video/references/reverse-animation.md` |
| Reconstruir un vídeo como proyecto HyperFrames editable | `reverse-any-video/SKILL.md` |
| Crear un vídeo inspirado en el estilo de una referencia | `analizar-videos/SKILL.md` + `video/references/motion.md` o `editing.md` |
| Clonar o aprender un estilo desde un corpus de vídeos | `video/references/style-design-loop.md` |
| Pixel art, efectos retro, fogata, nieve o transiciones | `video/references/pixel-art.md` |
| Motion graphics, títulos, explainer, promo o composición HTML | `video/references/motion.md` + `hyperframes/SKILL.md`; según necesidad `hyperframes-core/SKILL.md`, `hyperframes-animation/SKILL.md`, `hyperframes-creative/SKILL.md`, `hyperframes-keyframes/SKILL.md`, `general-video/SKILL.md` |
| Demo o recorrido de una web o portafolio a partir de una URL (captura de la web real) | `video/references/website-demo.md`; para demo HTML integrada en una página, `web/SKILL.md` + `html-demo/SKILL.md` |
| Promo de app, web o producto (entregable: vídeo) | Ruta de motion o edición según el material; `brag/SKILL.md` es inspiración opcional |
| Corto estilizado con dirección de arte fuerte («un film en el estilo X») | `references/lemo-opuscar.md` (puntero externo, solo con autorización explícita) |
| Pieza con música rítmica o cortes al beat | `references/beat-sync.md` |
| SFX externos (Freesound u otros) | `references/sfx-sourcing.md` |
| Proyecto HyperFrames existente o conversión Remotion | Conserva el stack; `hyperframes/SKILL.md` + `hyperframes-cli/SKILL.md` + `remotion-to-hyperframes/SKILL.md` |
| Voz, música, efectos, captions o LUT | `hyperframes-audio/SKILL.md` + `media-use/SKILL.md` (solo si hacen falta) |

Una pieza híbrida puede combinar edición y motion; define qué motor ensambla el resultado. Para un encargo de edición no fuerces HyperFrames ni transcripción; para motion HTML nuevo, HyperFrames es el predeterminado cuando está disponible y se ajusta al encargo. Mantén la identidad de marca del proyecto; para interfaces, consulta `web/SKILL.md`.

## 3. Test previo

Para piezas nuevas (sobre todo >20 s, publicación, cliente, música rítmica, arte estilizado o dudas de material/derechos) lee `references/preflight-test.md` y aplica su formato en un solo mensaje; omítelo en encargos puntuales, fixes, análisis sin edición o cambios mínimos. Nunca lo conviertas en un bloqueo.

## 4. Límites

- **HyperFrames**: no ejecutes `npx hyperframes init` ni scripts `npm` que invoquen `npx` a ciegas; usa el lanzador local de `references/hyperframes-init.md`. No ejecutes `skills update`/`skills add` ni instalaciones de los módulos: el harnés administra su canon.
- **Herramientas de réplica** (`scripts/reanimate/`): requieren Bun, Playwright/Chromium y FFmpeg; no ejecutes `setup.sh` sin permiso explícito y escribe capturas solo en salidas nuevas.
- **Red y proveedores**: no envíes metraje, voz, imágenes o texto a proveedores ni subas/publicas sin informar y obtener autorización; comprueba licencia, coste, privacidad y acceso. Trabaja localmente cuando sea posible.
- **Canon solo lectura**: salidas, proyectos y temporales fuera del canon; ajusta las rutas de scripts al `CANON` resuelto.
- **Recursos**: para imágenes procedimentales sencillas, `references/procedural.md` (herramienta local opcional).

## 5. Entrega

Lee `references/quality.md`: comprueba legibilidad, safe areas, ritmo, continuidad, audio, derechos, duración, dimensiones y FPS; inspecciona fotogramas y escucha el render si es posible. No declares una comprobación que no hiciste. Entrega el archivo pedido o explica qué falta y por qué; no publiques sin autorización.
