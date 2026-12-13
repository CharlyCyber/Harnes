# Trail of Bits — revisión diferencial, verificación de hallazgos y cadena de suministro

Tres skills de `trailofbits/skills` @ `c8b882174a4a` (2026-12-10), licencia
**CC BY-SA 4.0** (`LICENSE-CC-BY-SA-4.0.txt`). Esta carpeta y cualquier
derivado suyo quedan bajo esa misma licencia, con atribución a Trail of Bits;
el resto de `security-audit` (motor `nfaudit`, MIT) no cambia de licencia.

Adaptaciones, todas mecánicas: cada `SKILL.md` upstream pasa a `README.md` de
su carpeta (son referencias de `security-audit`, no skills independientes); el
placeholder `{baseDir}/` se sustituye por rutas relativas a cada carpeta; en el
auditor de cadena de suministro `uv run scripts/…` pasa a `python3 scripts/…`
(los scripts son solo biblioteca estándar, Python ≥ 3.11). Se omiten
`agents/openai.yaml` y el logotipo (andamiaje de plugin), los tests
(`scripts/test_*.py`), `pyproject.toml` y `uv.lock`. Texto y código no se
reescriben.

## Qué cargar según la tarea

| Tarea | Carpeta | Red |
|---|---|---|
| Revisar un diff, PR o rango de commits buscando lo que **cambia** la superficie de ataque: radio de impacto por llamadores, `git blame` para contexto, patrones por clase de bug, pase adversarial | `differential-review/README.md` (+ `methodology.md`, `patterns.md`, `adversarial.md`, `reporting.md`) | No |
| Verificar cada hallazgo sospechoso antes de reportarlo: veredicto TRUE/FALSE POSITIVE con evidencia, plantillas y patrones típicos de falso positivo | `fp-check/README.md` (+ `references/`) | No |
| Auditar dependencias: avisos por versión exacta en el árbol completo del lockfile (npm, PyPI, Go), upstreams abandonados o archivados, scorecard, descargas, instalación con scripts | `supply-chain-risk-auditor/README.md` + `scripts/` | **Sí** (OSV, deps.dev, registry/api de npm, PyPI, proxy.golang.org, api.github.com, api.scorecard.dev) |

## Reglas del canon que mandan sobre el upstream

- Los scripts de cadena de suministro **no se ejecutan sin autorización**: son
  consultas de red a servicios externos y envían nombres y versiones de las
  dependencias del proyecto. Explica qué se va a consultar, espera el OK y
  corre después `collect.py` y `render.py` desde una carpeta de salida fuera del
  canon. Sin red, el paso se declara «no cubierto», no se simula. `nfaudit
  --osv` sigue siendo la vía ligera (solo dependencias directas).
- `fp-check` complementa el paso 4 de `SKILL.md`: la columna `confirmed /
  suspected / preventive` no cambia; lo que cambia es que ningún `suspected`
  pasa al informe sin veredicto y evidencia (comando, línea o prueba).
- `differential-review` entra cuando el alcance es un cambio (PR, rama, rango
  de commits), no un repositorio entero: para eso sigue el workflow de 5 pasos.
- Los hallazgos se escriben en el formato del paso 5 (`report-template.md`);
  las plantillas de reporte upstream sirven de evidencia, no sustituyen la
  plantilla del canon.
