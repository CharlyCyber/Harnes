# Tailwind v4 + shadcn/ui — arquitectura de tema y gotchas

Destilado de **Tailwind Theme Builder** (Jezweb, MIT,
<https://craftwork.design/skills/tailwind-theme-builder>), consultado el 2026-12-25.
Texto propio del canon. Solo la arquitectura CSS y el diagnóstico: **sin pasos de
instalación** (el upstream instala dependencias y borra configs; este canon no
migra stacks sin permiso). Aplica cuando el proyecto ya usa Tailwind v4.

## La arquitectura en cuatro pasos (orden obligatorio)

El tema funciona por cadena: variable CSS → mapeo `@theme inline` → clase
utilitaria. Saltarse o reordenar un paso rompe el tema en silencio.

1. **Define variables en la raíz**, fuera de cualquier `@layer`:
   `:root { --background: …; --foreground: …; --primary: …; --primary-foreground: … }`
   y `.dark { … }` al mismo nivel. En metodología shadcn las variables de color
   se envuelven en `hsl()` aquí, en la definición.
2. **Mapea a utilidades** con un único bloque `@theme inline`:
   `--color-background: var(--background);` etc. Cada color de fondo lleva su
   foreground pareado (`--primary` + `--primary-foreground`); los colores de
   chart van como variables propias mapeadas igual (`--chart-1` consumido con
   `var(--chart-1)`), no como hex repartidos.
3. **Base mínima:** `@layer base { body { background-color: var(--background);
   color: var(--foreground); } }` — sin envolver en `hsl()` aquí (doble wrap =
   variables ignoradas).
4. **Dark mode por clase:** el ThemeProvider alterna `.dark` en `<html>`; las
   variables cambian solas y las utilidades consumen el valor nuevo sin
   re-render. Con tokens semánticos no hacen falta variantes `dark:` de color.

Reglas de convivencia del stack: plugin de Vite (`@tailwindcss/vite`) en vez de
PostCSS en proyectos v4 nuevos; `components.json` con
`"tailwind": { "config": "", "css": "src/index.css", "cssVariables": true }`
(v4 no usa `tailwind.config.ts`: si existe una ruta de config vieja, los
componentes shadcn se rompen); un solo bloque `@layer base` tras el init.

## Los 18 gotchas (diagnóstico rápido)

| # | Síntoma | Causa | Arreglo |
|---|---|---|---|
| 1 | Variables ignoradas, tema roto | `:root` dentro de `@layer base` | Variables al nivel raíz |
| 2 | Dark mode no conmuta | `.dark { @theme {} }` anidado | Variables + un `@theme inline` |
| 3 | Colores en blanco/negro | Doble `hsl()` (`hsl(var(--x))`) | `var(--x)` sin envolver en base |
| 4 | `bg-primary` no se genera | Tokens en `tailwind.config.ts` | `@theme inline` |
| 5 | Falta `bg-background` | Sin bloque `@theme inline` | Mapear todas las variables |
| 6 | Componentes shadcn rotos | `components.json` con ruta de config | `"config": ""` |
| 7 | Tailwind no procesa | Plugin PostCSS en v4 | `@tailwindcss/vite` |
| 8 | Fallan imports `@/` | Sin path aliases | Alias en tsconfig + el bundler |
| 9 | `dark:` redundantes | Color por variante en vez de token | Variables semánticas; la clase manda |
| 10 | Colores hardcodeados | `bg-blue-600 dark:bg-blue-400` | Tokens semánticos pareados fg/bg |
| 11 | Bugs de merge de clases | Concatenación de strings | `cn()` |
| 12 | Crash en Select de Radix | `value=""` en opción | `value="placeholder"` |
| 13 | Versión errónea | `tailwindcss@^3` instalado | v4 con su plugin de Vite |
| 14 | Peer deps ausentes | Solo `tailwindcss` | Añadir las del stack del proyecto |
| 15 | Roto solo en dark | Probado solo en light | Probar light, dark, system y el toggle |
| 16 | No pasa contraste | «Se ve bien» sin medir | 4.5:1 texto, 3:1 texto grande/UI (medir: `color-system.md`) |
| 17 | Falla el import de animación | `tailwindcss-animate` (deprecado) | `tw-animate-css` o CSS nativo |
| 18 | Prioridad CSS rota | `@layer base` duplicado tras init | Un único bloque base fusionado |

Errores de escritura frecuentes de la arquitectura: meter `:root`/`.dark` en
`@layer base`; anidar `@theme` dentro de `.dark` (v4 no lo soporta); usar
`@apply` con clases de `@layer base` en vez de `@utility`.

## Verificación mínima de un tema

Variables en raíz → bloque `@theme inline` completo → un solo `@layer base` →
`components.json` coherente → contraste medido en light **y** dark →
transiciones del toggle sin estallido de color (supresión de transiciones al
cambiar de tema: `polish-values.md`). Lo no probado en navegador real se declara
no verificado.
