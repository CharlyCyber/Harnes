---
name: react-next
description: >
  Guía de rendimiento y composición para React 19 y Next.js 16 (App Router):
  70 reglas de Vercel priorizadas por impacto (waterfalls, bundle, re-renders,
  hidratación, server/client, JavaScript) y 8 patrones de composición de
  componentes. Úsala al escribir, revisar o refactorizar componentes, páginas,
  data fetching, estado o APIs de componentes React/Next.js.
---

# react-next — rendimiento y composición

> **Módulo interno de `web`.** No es una skill pública: se carga bajo demanda
> desde `web/SKILL.md` y no aparece en `core` ni en `all`.
> Reglas de ingeniería de Vercel, adaptadas como referencia bajo demanda.
> Miden impacto, no estética: la dirección visual la decide `web`.

## Cuándo se aplica

- Escribir o refactorizar componentes, páginas o layouts React/Next.js.
- Revisar rendimiento: waterfalls, bundle, re-renders, hidratación, caché.
- Diseñar APIs de componentes (compound components, context, variantes).
- Migrar patrones a React 19 (`ref` como prop, `use`, acciones).

No la uses para decisiones de diseño, copy, marca o animación: eso es `web`
(`charli-design`, `web-animation`, `references/review-animations.md`).

## Flujo de trabajo

1. **Detecta el stack real** en `package.json` (versión de React, Next, bundler,
   React Compiler). No apliques APIs de Next 16 o React 19 si el proyecto no las
   tiene.
2. **Mide antes de tocar** cuando sea posible: build, bundle analyzer, React
   DevTools Profiler o el síntoma concreto. Sin medición, el cambio es una
   hipótesis, no una mejora.
3. **Elige la categoría** de la tabla y lee solo las reglas relevantes de
   `rules/`. Cada regla trae ejemplo incorrecto y correcto.
4. **Aplica el diff mínimo** que preserve comportamiento, tipos y accesibilidad.
5. **Verifica**: `tsc`/build, lint, tests y, si hay navegador real, comprueba el
   resultado. Un cambio de rendimiento sin verificación queda pendiente.

## Categorías (70 reglas)

| Prioridad | Categoría | Prefijo | Reglas |
|---|---|---|---|
| Crítica | Waterfalls y data fetching | `async-`, `server-parallel-*` | 8 |
| Crítica | Bundle | `bundle-` | 6 |
| Alta | Server / RSC | `server-` | 10 |
| Alta | Re-renders | `rerender-` | 15 |
| Alta | Renderizado e hidratación | `rendering-` | 11 |
| Media | JavaScript y DOM | `js-` | 14 |
| Media | Cliente y eventos | `client-` | 4 |
| Baja | Patrones avanzados | `advanced-` | 4 |

Empieza por las críticas: eliminar un waterfall o una importación de barril
suele valer más que micro-optimizar un componente.

## Composición (8 reglas)

- `architecture-avoid-boolean-props` — variantes explícitas en vez de booleanos.
- `architecture-compound-components` — componentes compuestos y contexto.
- `patterns-children-over-render-props` — `children` antes que render props.
- `patterns-explicit-variants` — APIs legibles y tipadas.
- `react19-no-forwardref` — `ref` como prop en React 19.
- `state-context-interface` — contexto con interfaz estable.
- `state-decouple-implementation` — desacopla estado de implementación.
- `state-lift-state` — eleva el estado solo cuando corresponde.

## Reglas de convivencia

- **Sin memoización preventiva.** `memo`, `useMemo` y `useCallback` solo con un
  coste medido o una identidad que lo exija. Añadirlos "por si acaso" también
  tiene coste.
- **No cambies comportamiento ni diseño** para satisfacer una regla. Si el
  arreglo exige rediseñar, propón y espera aprobación.
- **Respeta el código del usuario.** Si detectas un cambio externo, no lo
  sobrescribas: asume intención o pregunta.
- **Next 16 / React 19**: `params`, `searchParams` y `cookies()` son asíncronos.
  No mezcles APIs de versiones anteriores.
- **Server vs Client**: no conviertas un componente en cliente para "arreglar"
  un problema de datos; primero revisa el límite RSC.

## Referencias

- `rules/` — las 78 reglas (70 de rendimiento + 8 de composición), verbatim.
- `references/provenance.md` — origen, commit, licencia y cambios.
- Upstream: `vercel-labs/agent-skills` (MIT declarada en README).
