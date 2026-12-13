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
| Revisar un diff, PR o rango de commits buscando lo que **cambia** la superficie de ataque: radio de impacto por llamadores, `git blame` para contexto, patrones por clase de bug, pase adversarial | `differential-review/README.md` (+ `methodology.md`, `patterns.md`, `adversarial.md`, `reporting.md`) | Solo `gh pr view` para el contexto del PR, opt-in; sin autorización, trabaja con el `git` local |
| Verificar cada hallazgo sospechoso antes de reportarlo: veredicto TRUE/FALSE POSITIVE con evidencia, plantillas y patrones típicos de falso positivo | `fp-check/README.md` (+ `references/`) | No |
| Auditar dependencias: avisos por versión exacta en el árbol completo del lockfile (npm, PyPI, Go), upstreams abandonados o archivados, scorecard, descargas, instalación con scripts | `supply-chain-risk-auditor/README.md` + `scripts/` | **Sí** (OSV, deps.dev, registry/api de npm, PyPI, proxy.golang.org, api.github.com, api.scorecard.dev) |

## Reglas del canon que mandan sobre el upstream

- Los scripts de cadena de suministro **no se ejecutan sin autorización**: son
  consultas de red a servicios externos y envían nombres y versiones de las
  dependencias del proyecto. Explica qué se va a consultar, espera el OK y
  corre después `collect.py` y `render.py` desde una carpeta de salida fuera del
  canon. Sin red, el paso se declara «no cubierto», no se simula. `nfaudit
  --osv` sigue siendo la vía ligera: solo avisos OSV de los paquetes
  detectados, sin señales de abandono, scorecard ni scripts de instalación.
- **Read-only también aquí.** `differential-review/methodology.md` propone
  hacer `checkout` de la base y `reporting.md` guardar el informe dentro del
  repo auditado: no lo hagas. Lee la base con `git show <base>:<ruta>` o
  `git diff <base>...<head>`, o monta un `git worktree` temporal; los informes
  van al directorio temporal del sistema salvo ruta explícita del usuario
  (paso 1 de `SKILL.md`).
- **Sin subagentes del plugin.** Los textos delegan en agentes del plugin de
  Claude (`differential-review:adversarial-modeler`, `data-flow-analyzer`,
  `exploitability-verifier`, `poc-builder`) que aquí no existen: ejecuta esas
  fases en línea con `adversarial.md` y las referencias de `fp-check`.
- `differential-review/patterns.md` cita bases de patrones
  (`domain-specific-audits/`, herramientas propias de Trail of Bits) que viven
  en el repo upstream y **no** se vendorizan: úsalo como lista de clases de bug,
  no como rutas locales.
- Los veredictos de `fp-check` son evidencia para el triage del paso 4, no
  sustituyen el criterio del canon («un patrón no es una vulnerabilidad») ni
  descartan por sí solos un hallazgo que el usuario quiera investigar.
- `fp-check` complementa el paso 4 de `SKILL.md`: la columna `confirmed /
  suspected / preventive` no cambia; lo que cambia es que ningún `suspected`
  pasa al informe sin veredicto y evidencia (comando, línea o prueba).
- `differential-review` entra cuando el alcance es un cambio (PR, rama, rango
  de commits), no un repositorio entero: para eso sigue el workflow de 5 pasos.
- Los hallazgos se escriben en el formato del paso 5 (`report-template.md`);
  las plantillas de reporte upstream sirven de evidencia, no sustituyen la
  plantilla del canon.

## Erratas detectadas en revisión (upstream, no corregidas para conservar el verbatim)

- `fp-check/references/gate-reviews.md` ~L11: la puerta 5 exige una prueba
  algebraica de límites a cualquier bug y da por falso positivo cualquier
  puerta fallida; aplícala solo a clases con límites numéricos y usa evidencia
  propia de cada clase para el resto.
- `fp-check/references/bug-class-verification.md` ~L21: Go no es seguro en
  memoria bajo data races sobre valores multipalabra (slices, strings,
  interfaces); no lo trates como «casi siempre falso positivo». ~L123: `pickle`
  ejecuta código al cargar sin cadena de gadgets; la exigencia de gadgets vale
  para formatos que los necesitan.
- `fp-check/references/false-positive-patterns.md` ~L87: la bandera roja sobre
  rutas de error/limpieza es demasiado amplia (descartaría double free o UAF en
  rutas de fallo); limítala a limpiezas protegidas por un control primario.
- `differential-review/methodology.md` ~L135: `grep -v "test"` excluye por
  subcadena (`attestation.sol`, `latest.rs`); filtra por directorios y sufijos
  de test. `differential-review/reporting.md` ~L300: el ejemplo anidado
  Antes/Después rompe los fences de Markdown.
- `supply-chain-risk-auditor/scripts/`: `sources.py` ~L238 (`_decode` deja
  escapar `JSONDecodeError` en un 200 no-JSON), ~L400 (una release de PyPI
  fijada pero ausente en `releases` pasa como existente y una respuesta OSV
  vacía se vuelve veredicto limpio), ~L500 (`normalize_repo` conserva `#ref` y
  `?query`); `collect.py` ~L398 (`uv.lock` con varias versiones del mismo
  paquete se queda con una arbitraria), ~L566 (`replace` de Go a módulo local o
  fork se audita como el paquete original); `render.py` ~L131 (escapa `|` pero
  no la barra invertida previa), ~L318 (si falla el barrido OSV transitivo
  omite las entradas no verificables del informe). Lee el informe como
  **cobertura parcial declarada**, nunca como «limpio».
