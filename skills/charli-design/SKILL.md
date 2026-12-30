---
name: charli-design
description: >
  Núcleo de diseño del harnés CHARLI: dirección de arte anti-slop para páginas web,
  landings, portfolios y producto. Fusión (2026-10-31) de taste-skill [dirección de arte,
  bibliotecas de direcciones/paletas/tipo, verificación real en navegador] e
  Impeccable/frontend-polish [leyes tipográficas, colorimetría OKLCH, motion físico,
  aceleración CSS]. Usar para diseñar, auditar o refactorizar cualquier interfaz
  pública o de producto; también cuando alguien diga que una página se ve genérica,
  templada o "AI-made".
---

# charli-design — dirección de arte del harnés

Skill única de diseño del canon. Nació de la fusión de dos fuentes (procedencia y licencias en `skills/REGISTRO.md`):

| Aporta | Fuente | Dónde vive |
|---|---|---|
| Flujo completo de dirección de arte (investigación → dirección → secciones → verificación) | taste-skill @ `12af471f` (MIT) | `references/taste-core.md` |
| Bibliotecas: direcciones, paletas, tipografía, motions | taste-skill | `library/*.json` |
| Leyes de pulido: escala tipográfica, OKLCH, spacing, motion físico, rendimiento CSS, anti-slop | Impeccable (Paul Bakaus), derivado vendored | `references/polish.md` |
| Inspector de navegador real + escenas | taste-skill | `scripts/`, `assets/` |

## Contrato

1. **La identidad va antes que la superficie.** Primero dirección (qué mundo visual se podría defender), después paleta y tipo, después layout. Nunca al revés.
2. **Nada genérico = no entregado** (regla 10 del canon). Criterios de aceptación obligatorios: `references/brand.md` (7 criterios gradables) + el test final de esta skill.
3. **Verificación en navegador real.** El loop anti-slop solo cuenta con evidencia visual: construir → capturar → comparar → iterar usa `scripts/inspect.mjs` con el MCP `chrome-devtools`.
4. **Un registro por pantalla.** Landing/portfolio = el diseño ES la experiencia (asimetría, display audaz, motion). App/dashboard = el diseño SIRVE (velocidad de escaneo, jerarquía de datos, cero fricción). Mezclarlos es slop.

## Routing

| Necesidad | Lee |
|---|---|
| Empezar un diseño desde cero o re-dirigir uno | `references/taste-core.md` (flujo completo) |
| Pantallas de app/dashboard/admin/settings | `references/app-screens.md` (índice): leer overview + run primero y después solo la parte correspondiente |
| Elegir paleta / tipografía / dirección visual | `library/palettes.json`, `library/type.json`, `library/directions.json`, `library/motions.json` |
| Auditoría de pulido o refactor de UI existente | Primero `../web/references/polish-existing.md` (modo y alcance); después `references/polish.md` solo para los hallazgos pertinentes |
| Medir y corregir el render tipográfico (escala por rol, measure, wrapping, tabular-nums, carga de fuentes) | `references/type-rules.md` (destilado better-typography); la elección de familias sigue en `references/type.md` |
| Mecánica de layout y respuesta (agrupación, logical properties, RTL, breakpoints por contenido, pseudo-localización) | `references/layout-mechanics.md` (destilado better-layout); la composición editorial sigue en `references/layout.md` |
| Ingeniería de color (rampas, roles/tokens, contraste medido por par renderizado) | `references/color-system.md` (destilado better-colors) |
| Microcopy de producto (labels, errores, vacíos, i18n/plurales, tono por contexto) | `references/interface-copy.md` (destilado better-writing); el argumento comercial sigue en `references/copy.md` |
| Pulido con valores exactos (radio concéntrico, press 0.96, exits, iconos) | `references/polish-values.md` (destilado better-ui) |
| Set de iconos SVG propio y coherente (style spec, reglas SVG, óptica) | `references/icon-sets.md` (destilado icon-set-generator) |
| Traer recursos reales de catálogo en vez de placeholders (componentes, fuentes, iconos, plantillas) | `../web/references/craftwork-assets.md` (MCP de Craftwork; requiere conexión y cuenta free) |
| Verificar una página ya construida | `scripts/` (inspector) + criterios de esta skill |
| CSS base / escenas de referencia | `assets/` |

Para pantallas existentes, el modo de `../web/references/polish-existing.md` manda sobre las sugerencias de creación y el test estético siguiente: no fuerces una nueva dirección, imágenes o cambios de marca para «pasar» la revisión. Una UI correcta puede conservarse sin ediciones; la petición y los contratos funcionales delimitan los cambios.

## El test final (inherente a toda entrega)

Un experto mira la interfaz: **si puede predecir la plantilla o decir "esto lo generó una IA", el diseño ha fallado.** Prohibiciones duras (ley completa y remedios en `references/polish.md`): grids de 3 columnas idénticas, hero-métrica sin contexto, gradientes morado/azul de chatbot, glassmorphism por defecto, emojis como iconografía profesional, bounce/elastic en motion de UI seria.

> Si esta skill y otra de diseño del stack chocan, la ganadora es la del proyecto (el cliente manda); esta skill es el suelo CHARLI, no el techo del diseñador.
