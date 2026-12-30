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

Usa esta skill para cualquier tarea de diseño o desarrollo web, aunque sea un rediseño, una auditoría, un componente, animación, 3D o un scroll-film. Responde en el idioma del usuario. Este router manda sobre las instrucciones de enrutado, instalación, proveedores y aprobaciones de los módulos internos; el proyecto y lo que pida el usuario mandan más. Los módulos son referencias: no los instales ni los invoques como skills.

## 1. Rutas

`WEB_DIR` es la ruta real (resuelta con `realpath` o equivalente) de esta skill y `CANON` su padre; los enlaces de sync apuntan al checkout, así que no derives `CANON` del padre textual de `~/.agents/skills/web` (en Python: `Path(r'<ruta de este SKILL.md>').resolve().parent.parent`). Los módulos son `CANON/<nombre>/SKILL.md` y sus rutas relativas; lee el archivo directamente y no dependas de `/nombre`. Si falta uno, informa y sigue con las referencias disponibles; nunca te descargues una copia.

Conserva el stack, la identidad y las convenciones del proyecto: no migres framework, gestor de paquetes, CSS ni librerías sin permiso. En creaciones nuevas identifica objetivo, audiencia, material, stack y entrega; deduce lo razonable y pregunta solo lo que impida trabajar. No impongas cambios de stack, color, tipografía ni decisiones de marca cuando no lo soliciten.

## 2. Ruta por entregable

| Caso | Módulo (ruta relativa a `CANON`) |
|---|---|
| Pulir una UI existente, «unslop», mejorar sin rediseñar | `web/references/polish-existing.md` (complementa `charli-design`) |
| Dirección de arte, identidad, paletas, tipografía, layout, rediseño o auditoría anti-slop | `charli-design/SKILL.md` + `references/`; canon de marca en `charli-design/references/brand.md` |
| Demo de producto o portafolio integrada en una web (UI simulada, ventana animada, tour) | `html-demo/SKILL.md` |
| Animación web: Framer Motion, GSAP, scroll-driven, View Transitions, parallax, stagger | `web-animation/SKILL.md`; GSAP a fondo → `web-animation/references/gsap/`; nativa → `web-animation/references/platform/` |
| Revisar o auditar motion existente (craft, easing, duración, rendimiento, a11y) | `references/review-animations.md` + `references/motion-standards.md`; fluidez → `web-animation/references/fluid-motion.md`; jank → `web-animation/references/animation-performance.md` |
| Web 3D / WebGL / Three.js / React Three Fiber / Spline | `3d-web-designer/SKILL.md`; API de Three.js/R3F (no Spline) → `3d-web-designer/references/threejs/`; escena 3D conducida por scroll → `3d-web-designer/references/scroll-worlds/` |
| Sitio cinematográfico con una toma continua por scroll (scroll-film) | `scroll-film-studio/SKILL.md` (ignora su lista de «siblings» retirados); si la toma es un mundo Three.js en vivo, añade `3d-web-designer/references/scroll-worlds/` |
| Componente, página o UI en un proyecto existente | Conserva framework y librerías; `charli-design` para dirección, `web-animation` si hay motion, `engineering/references/incremental.md` si es comportamiento; verifica en navegador (`references/agent-browser.md` o `references/chrome-devtools-mcp.md`) |
| Recursos de catálogo (componentes, plantillas, fuentes, iconos, ilustraciones) | `references/craftwork-assets.md` |
| Componente animado de catálogo en un proyecto React | `references/react-bits.md` |
| Rendimiento, re-renders, bundle, data fetching o arquitectura React/Next | `react-next/SKILL.md` |
| Modernizar patrones web legacy (escaneo amplio) | Modern Web Guidance (externa, Apache-2.0): `legacy-scan` vía `npx`, solo con autorización |
| Revisar UI/UX, accesibilidad o corrección de interfaz antes de publicar | `references/accessibility-review.md` + `references/interface-guidelines.md` (salida `archivo:línea`, read-only; edita solo si lo piden) |
| SEO, JSON-LD, CRO y analítica (GA4/GTM/PostHog) | `references/growth/README.md` + solo el módulo que toque (`seo-audit`, `schema`, `cro`, `analytics`) |
| Romper una pieza con datos peores realistas | `references/break-ui.md` |
| Proyecto existente con shadcn/ui y/o Tailwind v4 | `references/shadcn-rules.md` + `references/tailwind-v4.md` (solo si el stack ya está) |
| Extraer datos de páginas web públicas | `references/scraping.md` |

Material que **no** entra aquí: backend, APIs, base de datos, infra/CI/Docker, móvil nativo (`mobile-design`), vídeo (`video`), git y reverse engineering de binarios. Para esos casos, di que están fuera y sugiere la herramienta adecuada. La extracción de páginas web sí entra aquí y se limita por `references/scraping.md`.

En un proyecto existente, el modo y los límites de `references/polish-existing.md` prevalecen sobre sugerencias estéticas: una auditoría no autoriza editar y un retoque no autoriza rediseñar. Sin defectos demostrables, conserva la pantalla. No impongas prohibiciones universales a recursos justificados por la marca.

## 3. Test previo

Para piezas nuevas (web pública, rediseño, componente no trivial, trabajo de cliente/publicación) lee `references/preflight-test.md` y aplica su formato en un solo mensaje; omítelo en fixes puntuales, cambios de copy/CSS menores o componentes triviales. Nunca lo conviertas en un bloqueo.

## 4. Límites

- **Canon solo lectura**: no edites módulos ni referencias desde el proyecto; salidas y temporales fuera del canon. `web-animation/references/platform/` es solo lectura.
- **Instalaciones y red**: nada de `npx`, `npm install` ni scripts que los invoquen a ciegas; informa y pide permiso antes de instalar.
- **Marca**: en proyecto CHARLI aplica `charli-design`; en cliente manda su identidad y pide assets (no inventes logos, colores ni fuentes).
- **Derechos y publicación**: fuentes, iconos, imágenes y música con licencia; no publiques ni hagas deploy sin autorización explícita.
- **Accesibilidad y rendimiento**: WCAG AA por defecto (contraste, foco, teclado, landmarks, `prefers-reduced-motion`) y presupuesto razonable (LCP/INP/CLS); optimiza imágenes y fuentes propias.

## 5. Entrega

Verifica en navegador real cuando el entorno lo permita (consola, red, screenshots en móvil/tablet/escritorio, foco y teclado): interacción y QA con la CLI `agent-browser` si está instalada (`references/agent-browser.md`); red, rendimiento y consola con Chrome DevTools MCP (`references/chrome-devtools-mcp.md`). Antes de entregar pasa `references/interface-guidelines.md` sobre los archivos tocados. Si no pudiste comprobar algo, dilo con precisión y márcalo como no verificado. No declares terminada una pieza con enlaces rotos ni contenido de relleno no aprobado.
