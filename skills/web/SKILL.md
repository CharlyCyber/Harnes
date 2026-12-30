---
name: web
description: >
  Universal entry point for designing, building, styling, animating and verifying
  web pages, sites and web apps: landing pages, marketing sites, storefronts,
  product UIs, dashboards, design systems, scoped UI polish without redesign,
  interactive product or portfolio demos,
  web animation, 3D/WebGL scenes and scroll-driven cinematic sites, plus UI/accessibility
  reviews, SEO, structured data, conversion (CRO) and analytics of a site. Route by deliverable and existing project, then
  load only needed internal workflows. Use for any web design or frontend build
  request, including explicit /web.
---

# Web — entrada única

Usa esta skill para cualquier tarea de diseño o desarrollo web, incluso rediseños, auditorías anti-slop, componentes, animación, 3D o scroll-films. Responde en el idioma del usuario. Este router tiene prioridad sobre las instrucciones de enrutamiento, instalación, proveedores, actualizaciones y aprobaciones de los módulos internos. El proyecto y las instrucciones explícitas del usuario mandan. Las herramientas internas son referencias, no otras skills que deban instalarse o invocarse por nombre.

## 1. Resolver rutas y alcance

`WEB_DIR` es la ruta **real** (resuelta con `realpath` o equivalente) del directorio de esta skill; `CANON` es su padre. Los enlaces de sync apuntan al checkout: no calcules `CANON` desde el padre textual de `~/.agents/skills/web`. Por ejemplo, en Python: `Path(r'<ruta-al-SKILL.md-de-web>').resolve().parent.parent`. Los módulos son `CANON/<nombre>/SKILL.md` y sus rutas relativas; lee el archivo directamente, no dependas de `/nombre` ni de que el cliente descubra los módulos. Si falta uno, informa y usa las referencias disponibles; no descargues silenciosamente una copia.

Conserva el stack, la identidad y las convenciones del proyecto: **no migres framework, gestor de paquetes, CSS o librerías de componentes sin permiso**. En creaciones nuevas identifica lo indispensable: objetivo y audiencia, material disponible, stack y restricciones, y entrega. Deduce lo razonable; pregunta solo si falta información que impide trabajar. No impongas cambios de stack, color, tipografía ni decisiones de marca cuando no lo soliciten.

## 2. Ruta por entregable

| Caso | Módulo (ruta relativa a `CANON`) y regla |
|---|---|
| Pulir una UI existente, «unslop», mejorar sin rediseñar o auditar su aspecto | `web/references/polish-existing.md`; complementa `charli-design` sin cargar su flujo de creación |
| Dirección de arte, identidad visual, paletas, tipografía, layout, rediseño o auditoría anti-slop | `charli-design/SKILL.md` + `references/` bajo demanda (taste-core, layout, type, polish, critique, motion); fuente del canon de marca CHARLI (`charli-design/references/brand.md`) |
| Demo de producto o portafolio integrada en una web (UI simulada, ventana animada, tour) | `html-demo/SKILL.md`; la simulación no es la página real ni una grabación. Si piden grabar la web real o exportar vídeo, `video/references/website-demo.md` |
| Animación web: Framer Motion, GSAP, scroll-driven, View Transitions, parallax, stagger, micro-interacciones | `web-animation/SKILL.md`; GSAP a fondo → `web-animation/references/gsap/`; plataforma nativa (Baseline) → `web-animation/references/platform/`. Nativa primero si el proyecto no pide librería y el soporte lo permite |
| Revisar o auditar motion existente: craft, easing, duración, origen, rendimiento, a11y | `references/review-animations.md` + `references/motion-standards.md`; fluidez por gesto → `web-animation/references/fluid-motion.md`; jank medido → `web-animation/references/animation-performance.md`. Diagnóstico read-only: no edita por iniciativa propia |
| Web 3D / WebGL / Three.js / React Three Fiber / Spline | `3d-web-designer/SKILL.md`; para código Three.js o R3F (no Spline) → API actual (three r186, R3F 9.8) `3d-web-designer/references/threejs/`; scroll en escena persistente → `3d-web-designer/references/scroll-worlds/`. R3F solo en proyectos React; en DOM vanilla, three vanilla |
| Sitio cinematográfico con una toma continua por scroll (scroll-film) | `scroll-film-studio/SKILL.md`; ignora su lista interna de «siblings» retirados. Si la toma es un mundo Three.js en vivo, combina con `3d-web-designer/references/scroll-worlds/` |
| Componente, página o UI en un proyecto existente | Conserva framework y librerías; `charli-design` para dirección y `web-animation` si hay motion; si lo incierto es comportamiento o estado, `engineering/references/incremental.md` § «Prototipar para aprender». Verifica en navegador real: `references/agent-browser.md` (CLI) o `references/chrome-devtools-mcp.md` (MCP) |
| Recursos reales de catálogo (componentes, plantillas, fuentes, iconos, ilustraciones) | `references/craftwork-assets.md`; puerta solo-recursos: sin MCP conectado no se usan, y solo free. El wizard pineado está en `knowledge/mcps.md`. Con design system propio, solo cubre huecos |
| Componente animado/interactivo de catálogo en un proyecto React | `references/react-bits.md`: registry `@react-bits` vía el MCP de shadcn pineado (`config/mcp.json`), solo free verificado; permiso del operador antes de añadir el registry o instalar dependencias. Sin React/shadcn, reimplementa con `web-animation` + `charli-design` |
| Rendimiento, re-renders, bundle, data fetching o arquitectura de componentes React/Next.js | `react-next/SKILL.md`; mide antes de optimizar; no cambies diseño ni comportamiento para satisfacer una regla |
| Modernizar patrones web legacy (escaneo amplio) | Modern Web Guidance (externa, Apache-2.0): `legacy-scan` vía `npx`, solo con autorización |
| Revisar UI/UX, accesibilidad o corrección de interfaz antes de publicar | `references/accessibility-review.md` + `references/interface-guidelines.md`; salida `archivo:línea`, sin editar. Para gusto y dirección, `charli-design` critique/polish; para motion nativo, `web-animation/references/platform/`. Contraste, foco, teclado y `prefers-reduced-motion` obligatorios |
| SEO (técnico, on-page, local, internacional), JSON-LD, CRO y analítica (GA4/GTM/PostHog) | `references/growth/README.md` y solo el módulo que toque (`seo-audit`, `schema`, `cro`, `analytics`); diagnóstico sobre el proyecto real: no instales SDKs ni cambies tracking, consentimiento o redirecciones sin autorización |
| Romper una pieza con datos peores realistas (nombres largos, listas vacías, 1.000 filas) | `references/break-ui.md`: mapea cada valor renderizado con su límite de schema, monta el fixture peor-caso tras un toggle solo-dev y reporta qué se rompió. Ataca el componente construido; no es el preflight |
| Proyecto existente con shadcn/ui y/o tema Tailwind v4 | `references/shadcn-rules.md` + `references/tailwind-v4.md`; solo si el stack ya está en el repo: sin `components.json` ni Tailwind v4 no aplican |
| Extraer datos de páginas web públicas | `references/scraping.md`; prioriza APIs o exportaciones oficiales; no evadas autenticación, paywalls, CAPTCHA, controles anti-bot ni bloqueos |

Material que **no** entra aquí: backend, APIs, base de datos, infra/CI/Docker, móvil nativo (`mobile-design`), vídeo (`video`), git y reverse engineering de binarios. Para esos casos, di que están fuera y sugiere la herramienta adecuada. La extracción de páginas web sí entra aquí y se limita por `references/scraping.md`.

En mejoras de pantallas existentes, el modo y los límites de `references/polish-existing.md` prevalecen sobre sugerencias estéticas o de reconstrucción de los módulos. Una auditoría no autoriza editar; un retoque no autoriza rediseñar. Si no hay defectos demostrables, conserva la pantalla. No impongas prohibiciones universales a recursos justificados por la marca.

## 3. Test previo (cuando sea aconsejable)

Antes de construir piezas web nuevas —una web pública, un rediseño, un componente no trivial o trabajo de cliente/publicación— lee `references/preflight-test.md` y administra el test en un solo mensaje: **A)** tipo de pieza y estilo (entre los que el canon soporta) más la información clave (stack, marca, a11y, performance, estructura, entrega), **B)** comprobación del entorno sin instalar nada, **C)** probe —hero/first-viewport o el componente clave en el estilo elegido— que se muestra antes del build completo. El OK del usuario es el contrato; si el probe falla, corrige y repite. Omite el test en fixes puntuales, cambios de copy/CSS menores o componentes triviales; nunca lo conviertas en un bloqueo.

## 4. Límites de ejecución

- **Canon de solo lectura**: los módulos internos y su contenido no se editan desde el proyecto ni se "actualizan" desde él. Salidas, proyectos y temporales fuera del canon. Trata `web-animation/references/platform/` como solo lectura (ver su `README.md` para actualizarla desde upstream).
- **Instalaciones y red**: no ejecutes `npx`, `npm install`, `pnpx` ni scripts que los invoquen a ciegas; antes de instalar, informa y pide permiso. Las guías nativas vendorizadas no requieren red; `legacy-scan` y el corpus completo de Modern Web Guidance sí (Apache-2.0, upstream `GoogleChrome/modern-web-guidance`).
- **Marca**: si es proyecto de CHARLI, aplica `charli-design` y su referencia de marca; si es de un cliente, manda su identidad — pide assets, no inventes logos, colores ni fuentes. La distinción se pregunta solo si importa y no se conoce.
- **Derechos**: fuentes, iconos, imágenes, fotografía y música con licencia; sin assets falsos ni afirmaciones inventadas en la web. No publiques ni hagas deploy sin autorización explícita.
- **Accesibilidad por defecto**: WCAG AA (contraste, foco visible, teclado, landmarks/labels, `prefers-reduced-motion`); si el proyecto define otra política de soporte (Electron/Tauri/WebView), respétala.
- **Rendimiento**: respeta un presupuesto razonable (LCP/INP/CLS buenos); optimiza imágenes y fuentes propias; evita dependencias nuevas para lo que la plataforma ya hace.

## 5. Calidad y entrega

Comprueba en navegador real cuando el entorno lo permita (consola sin errores, red, screenshots en breakpoints reales: móvil/tablet/desktop, interacción clave, foco y teclado): para interacción y QA usa la CLI `agent-browser` si está instalada (`references/agent-browser.md`; snapshots del árbol de accesibilidad con refs `@eN`, sesión propia por tarea, nunca la instales tú); para red, rendimiento, consola y memoria, usa Chrome DevTools MCP si está conectado (`references/chrome-devtools-mcp.md`). Para apps dinámicas, sigue «Verificar una app en ejecución» en `references/preflight-test.md`: reconoce la UI antes de interactuar, espera una señal de estado real y prueba el resultado esperado. Antes de entregar pasa `references/interface-guidelines.md` sobre los archivos tocados. Verifica responsive, dark mode si aplica, a11y básica y CWV si hay MCP de navegador; si no puedes comprobar algo, dilo con precisión y marca la pieza como no verificada. Entrega los archivos/rutas pedidos o una explicación concreta de lo que falta y por qué. No declares terminada una pieza con enlaces rotos, lorem ipsum ni contenido de relleno no aprobado.
