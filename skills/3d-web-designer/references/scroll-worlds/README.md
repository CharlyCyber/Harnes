# Mundos Three.js por scroll — método vendorizado

`build-threejs-scroll-worlds` de `MengTo/Skills` @
`cca600cf28d1787f155074d1e623317a72bfe113` (2026-12-12, MIT,
`LICENSE-mengto-skills.txt`): una escena Three.js **persistente** cuyo scroll
nativo es el conductor determinista de cámara, luz, atmósfera, materiales,
objetos, copy e interacción a lo largo de capítulos. Es el complemento de
`../threejs/` (la API) para el caso «portafolio o sitio inmersivo que se recorre
por scroll».

Contenido, verbatim salvo lo indicado:

| Archivo | Qué es |
|---|---|
| `build-threejs-scroll-worlds.md` | El `SKILL.md` upstream: enrutado, biblia del mundo, ledger de escenas, arquitectura espacial única, scroll → estado reversible, cámara como cinematografía, interacción sin pelear con el scroll, DOM semántico, carga progresiva, presupuesto medible, accesibilidad, verificación y entrega. Única adaptación: el enlace al demo Kage (`demo/index.html`, 3,7 MB de HTML y assets, no vendorizado) pasa a texto. |
| `references/world-bible.md` | Intake y ledgers de dirección de arte, escenas, materiales, texturas e interacción. |
| `references/realtime-architecture.md` | Grafo de escena, conductor, cámara, carga, interacción y ciclo de vida. |
| `references/quality-and-qa.md` | Optimización y verificación final del viaje completo. |
| `references/scroll-conductor.js` | Conductor de scroll nativo portable (ES module, sin dependencias) para **copiar al proyecto**; no se ejecuta en el canon. |
| `references/kage-anatomy.md` | Anatomía del demo Kage (santuario de Kioto): ejemplo resuelto, no plantilla obligatoria. |

Se omiten `demo/` y `agents/openai.yaml` (andamiaje de plugin).

## Reglas del canon que mandan sobre el upstream

- Las skills hermanas que el texto enruta no existen aquí: `threejs` →
  `../threejs/`; `scroll-world-storytelling` (elegir entre 3D en vivo, vídeo
  prerenderizado o DOM) → la entrevista y los carriles de
  `../../../scroll-film-studio/SKILL.md`; `cinematic-scroll-storytelling` (DOM +
  GSAP/Lenis) → `../../../web-animation/SKILL.md` y
  `../../../charli-design/references/motion.md`; `scroll-scrubbed-visual-sequence`
  (vídeo o secuencia de imágenes scrubada por scroll) → `../../../web-animation/SKILL.md`
  (ScrollTrigger `scrub` sobre `currentTime` o fotogramas; guía nativa en
  `references/platform/ui-behaviors/scrollytelling.md`). No las busques ni las
  descargues.
- Dirección de arte: en proyectos CHARLI manda `charli-design` (marca, tipo,
  motion); en proyectos de cliente, su identidad. Kage es ejemplo de nivel, no
  de estilo.
- Stack: React Three Fiber solo en proyectos React; en DOM vanilla, three
  vanilla con el conductor portable. Nada de `npx` ni instalaciones sin
  autorización (`web` §4).
- Presupuesto y accesibilidad: `prefers-reduced-motion`, móvil real, fallback
  sin WebGL y verificación en navegador según `web` §4-5; los umbrales del
  upstream se declaran en el brief y se miden, no se suponen.
- El proyecto externo que cita el upstream (`oso95/scroll-world`) es solo
  referencia de lectura; no se clona en automático.
