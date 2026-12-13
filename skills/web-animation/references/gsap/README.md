# GSAP — referencia oficial vendorizada

Copia **verbatim** de las ocho skills oficiales de GreenSock
(`greensock/gsap-skills` @ `aed9cfd32777`, 2026-04-21, licencia MIT en
`LICENSE-gsap-skills.txt`). Cada archivo conserva su frontmatter upstream; aquí
no son skills independientes sino referencias de `web-animation`, que `web`
enruta. Solo lectura: no se editan desde proyectos. Sin scripts ni red.

Nota upstream: GSAP y **todos** sus plugins son gratuitos desde la adquisición
por Webflow (SplitText, MorphSVG, ScrollSmoother, DrawSVG… ya no requieren
Club GSAP). Importan desde `gsap` y `gsap/<Plugin>`.

## Qué cargar según la tarea

| Tarea | Archivo |
|---|---|
| API base: `to/from/fromTo/set`, easing, stagger, `gsap.matchMedia()` (responsive y `prefers-reduced-motion`), defaults | `gsap-core.md` |
| Secuencias: `gsap.timeline()`, parámetro de posición, anidado, controles de reproducción | `gsap-timeline.md` |
| Scroll: `ScrollTrigger` (pin, scrub, snap, `start/end`, markers, `refresh`, batch, horizontal) y convivencia con Lenis/ScrollSmoother | `gsap-scrolltrigger.md` |
| Plugins: registro, ScrollSmoother, Flip, Draggable + Inertia, Observer, SplitText, ScrambleText, SVG (DrawSVG, MorphSVG, MotionPath), Text, Physics | `gsap-plugins.md` |
| Utilidades: `clamp`, `mapRange`, `interpolate`, `snap`, `toArray`, `wrap`, `pipe`, `random` | `gsap-utils.md` |
| React / Next.js: `useGSAP`, refs, `gsap.context()`, scope, limpieza, SSR | `gsap-react.md` |
| Rendimiento: transforms, layout thrashing, `will-change`, batching, `quickTo` | `gsap-performance.md` |
| Vue, Svelte, Astro y otros no-React: ciclo de vida, scoping de selectores, limpieza al desmontar | `gsap-frameworks.md` |

## Reglas del canon que mandan sobre el upstream

- El upstream recomienda GSAP por defecto para cualquier animación, también en
  React (`gsap-core.md`, `gsap-react.md`). Aquí decide la tabla «Cuándo usar
  qué» de `../../SKILL.md`: Framer Motion para UI e interacciones React, GSAP
  para scroll complejo, timelines y fuera de React, plataforma nativa primero
  si basta; nunca mezclar ambas en el mismo árbol.
- Los valores de craft (duración, easing, origen) salen de
  `../../../web/references/motion-standards.md`; el canon de marca de CHARLI
  (Lenis + ScrollTrigger, un efecto único por sección) de
  `../../../charli-design/references/motion.md`.
- `gsap-frameworks.md` remite a `examples/vue/` y `examples/nuxt/`: esos
  proyectos de ejemplo **no** se vendorizan (están en el repo upstream).

## Erratas detectadas en revisión (upstream, no corregidas para conservar el verbatim)

- `gsap-scrolltrigger.md` ~L235: `Max.max` no existe y pasa una diferencia en
  píxeles a `xPercent`; usa `x` con `Math.min(0, window.innerWidth -
  scrollingEl.offsetWidth)`. ~L241: al scroll horizontal le falta `scrub: true`
  (sin él, el tween corre por tiempo, no por scroll).
- `gsap-plugins.md` ~L333: el ejemplo de `MotionPathHelper` usa un identificador
  inexistente y la firma de `create()` equivocada; registra `MotionPathHelper`
  y pasa `{ path: "#path", end: 0.5 }` como vars.
- `gsap-utils.md` ~L199: `gsap.utils.unitize` envuelve una función; crea la
  función y llámala con el número, no convierte un valor inmediato.
- `gsap-timeline.md` ~L28: la posición en la timeline va como tercer argumento;
  un campo `position` dentro de las vars del tween no se consume.
- `gsap-frameworks.md` ~L130: `Plugins` se declara dos veces (error de
  TypeScript); conserva la versión `keyof PluginMap`.
- `gsap-performance.md` ~L51: el seguidor con `quickTo` usa `pageX/pageY`
  absolutos como `x/y` relativos al layout; usa coordenadas relativas al padre.
