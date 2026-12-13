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

Convivencia con el canon: las decisiones Framer Motion vs GSAP vs plataforma
nativa siguen en `../../SKILL.md`; los valores de craft (duración, easing,
origen) en `../../../web/references/motion-standards.md`; el canon de marca de
CHARLI (Lenis + ScrollTrigger, un efecto único por sección) en
`../../../charli-design/references/motion.md`. Si una regla de estos archivos
choca con el upstream, manda el canon.
