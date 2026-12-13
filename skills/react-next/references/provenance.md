# Procedencia — módulo interno `react-next` (web)

> Módulo interno de `web` (`internal_skills`), no skill pública. Se enruta como
> `react-next/SKILL.md` desde el router `web`; no entra en `core` ni en `all`.

## Fuente

- Repositorio: <https://github.com/vercel-labs/agent-skills>
- Commit inspeccionado: `18e8440f8e9eebe072fe1617bf19af957e942a97`
- Fecha de inspección: 2026-12-12
- Licencia: **MIT declarada solo en el README** (`README.md`, sección
  `## License`, línea 216). El repositorio **no incluye archivo `LICENSE`**.
  Texto y aviso en `../licenses/vercel-agent-skills-MIT.txt`.

## Qué se copió

Verbatim, sin cambios de contenido:

- Las **70 reglas** de `skills/react-best-practices/rules/` (prefijos
  `advanced-`, `async-`, `bundle-`, `client-`, `js-`, `rendering-`,
  `rerender-`, `server-`).
- Las **8 reglas** de `skills/composition-patterns/rules/` (prefijos
  `architecture-`, `patterns-`, `react19-`, `state-`).

Se descartaron `_sections.md` y `_template.md` (andamiaje de build, no reglas) y
`REFERENCE.md` (112 KB que concatenan las mismas 70 reglas; duplicaba el
contexto sin aportar).

## Qué se escribió de nuevo

`SKILL.md`: router en español con prioridades por impacto, flujo de medición,
reglas de convivencia con el canon y advertencias de versión (Next 16 / React
19). No reproduce el texto upstream.

## Límites

- No se ejecutó código ni se instalaron dependencias.
- Las reglas son guías de ingeniería, no una garantía de mejora medible; Vercel
  mantiene su propio CI de validación (`react-best-practices-ci.yml`).
- Al redistribuir fuera de este harnés, conserva el aviso MIT. Si necesitas una
  cesión más explícita, pide a Vercel que añada `LICENSE` al repositorio.
