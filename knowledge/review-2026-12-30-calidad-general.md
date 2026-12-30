# Revisión 2026-12-30 — calidad general del harnés frente a la práctica 2026

Estado: **cerrada con arreglos ejecutados y seguimiento aplicado**
(operador, 2026-12-30: «ok» a la propuesta de PR con H1+H3+H5 más este informe;
después «si recomiendas ejecutar lo pendiente hazlo»). Análisis **estático**:
repositorio entero medido en el checkout + contraste con spec oficial,
documentación de Claude Code, estudios y foros. **No se ejecutó ningún A/B con
modelos** y ninguna cifra de agente proviene de una sesión real; lo que sigue es
estructura, medición de texto y literatura.

Seguimiento ejecutado el 2026-12-30: `no-mistakes` quedó **fijada** a
`kunchenguid/no-mistakes` @ `6b4a55b9dc95…` (2026-09-23, MIT) y reestructurada
(27.759 → 17.784 chars). Lo que **no** se pudo ejecutar: el A/B de `engineering`
(requiere cliente autenticado y modelo; el propio protocolo lo prohíbe desde esta
sesión) y el escáner externo de skills (requiere `SNYK_TOKEN`; se intentó, abajo).

**Seguimiento de partición local (2026-12-30):** `app-screens.md` quedó como índice de **7 partes**, `native-and-artifacts.md` de **9** y `desktop-build.md` de **6**, con routers, assets, scripts y referencias cruzadas actualizados. Las cifras de H1 y de la tabla de medición siguientes corresponden a la reestructuración inicial; el cuerpo actual de REA mide **18.429 chars (~4.607 tokens por chars/4)**, dentro del cupo según esa estimación. Se conservaron las reglas, opciones y enlaces; las ediciones locales y su re-aplicación tras sync están en los `provenance.md` correspondientes. No se ejecutó A/B.

## TL;DR

El harnés está **por encima de lo que foros y estudios miden como práctica media**:
índice always-on de **594 tokens** (`core`) y **1.393** (`all`), progressive
disclosure real, enforcement separado de `advisory`, ADRs, trinquete de fallos, CI
en tres sistemas y un protocolo A/B versionado. **No es "algo anda mal" de fondo.**
La deuda es concreta y acotada:

1. **Arreglado:** `reverse-engineer-anything` era un cuerpo de **12.124 tokens**
   (691 líneas) que superaba 2,4× el cupo de compactación de Claude Code
   (~5.000 tokens por skill) y dejaba fuera `Work summary-first`, `Finish the task`
   y la propia sección local. El catálogo de objetivos (~35 K chars, ~57 entradas)
   era material de referencia, no procedimiento. Pasa a
   `references/target-routing.md`; el router carga **~4.307 tokens**.
2. **Arreglado:** `mobile-design` pre-aprobaba `Bash` con `allowed-tools`,
   campo experimental que la spec y GitHub desaconsejan para shell.
3. **Arreglado:** `trader-risk` tenía una descripción de 1.039 caracteres
   (> 1.024 de la spec) y dos documentos declaraban 79 tests cuando hay 82.
4. **Arreglado en el seguimiento:** `no-mistakes` (6.939 tokens) se fijó a
   `kunchenguid/no-mistakes` @ `6b4a55b9dc95…` (2026-09-23, MIT) tras verificar el
   diff contra upstream y se reestructuró a **17.784 chars (~4.446 tokens)**; su
   deriva con HEAD (`e3df839…`, 2026-12-29) queda registrada y no adoptada.
5. **Pendiente (no ejecutado aquí):** el A/B de `engineering` (requiere cliente
   autenticado y modelo) y el escáner externo de skills. Intentado el
   2026-12-30: `mcp-scan` es hoy `snyk-agent-scan` (`>=3.10`) pero **exige
   `SNYK_TOKEN`** (exit 100 sin token); SkillSpector exige `>=3.12`.
6. **Pendiente (la deuda real):** ningún A/B se ha ejecutado jamás. `engineering`
   sigue dormida desde el 2026-12-08 y `video-evaluation.md` no tiene resultados.
   La poda del 2026-12-30 está razonada y medida en tokens, pero **no medida en
   agentes**.

## Método

- Interno: `README.md`, `AGENTS.md`, `instructions/global.md`, `knowledge/{decisions,
  failures,gardening,permissions,compatibility,engineering-evaluation,
  video-evaluation}.md`, `skills/{REGISTRO,README}.md`, `SECURITY.md`,
  `sync/targets.json`, el `audit()` de `sync/harnes.py`; medición de los 45 cuerpos
  de `SKILL.md`, del índice de ambos perfiles y de conformidad con la spec
  (nombre=carpeta, ≤64, descripción ≤1.024); `audit`, `doctor --skip-sync` y las 82
  pruebas.
- Externo: spec y guías de Agent Skills, documentación de Claude Code sobre
  compactación, AGENTbench (ETH Zurich), Snyk, SkillReducer, OWASP MCP y hilos de
  Hacker News / Dev.to. Fuentes al final.

## Medición

| Componente | Medido | ~tokens | Comentario |
|---|---|---|---|
| Índice `core` (5 skills: nombre+descripción) | 2.376 chars | **594** | 119 tok/skill |
| Índice `all` (13 públicas) | 5.573 chars | **1.393** | 107 tok/skill |
| `instructions/global.md` | 5.418 chars | 1.354 | 20 líneas, dentro del límite de Anthropic/OpenAI |
| `AGENTS.md` | 1.863 chars | 465 | 26 líneas |
| Cuerpo `web` | 6.550 chars | 1.637 | router; reglas clave primero |
| Cuerpo `video` | 5.630 chars | 1.407 | router |
| Cuerpo `reverse-engineer-anything` | **17.230 chars** | **4.307** | antes 48.499 / 12.124 |
| Cuerpo `no-mistakes` | **17.784 chars** | **4.446** | antes 27.759 / 6.939; fijada y reestructurada |
| Cuerpo `security-audit` | 14.050 chars | 3.512 | dentro del cupo |
| Cuerpo `mobile-design` | 9.412 chars | 2.353 | dentro del cupo |

Conformidad con la spec Agent Skills: nombre=carpeta, ≤64 y solo
`[a-z0-9-]` en las 45 skills; descripción ≤1.024 en todas tras el arreglo de
`trader-risk`. Sin `when_to_use` (opcional; las descripciones ya dicen qué hace y
cuándo usarla).

## Hallazgos y arreglos

### H1 — `reverse-engineer-anything` superaba el cupo de compactación (arreglado)

Claude Code, tras una compactación, re-ancha **los primeros ~5.000 tokens** de cada
skill invocada, con un presupuesto combinado de 25.000 tokens por recencia; la spec
recomienda <5.000 tokens y <500 líneas. El cuerpo original (48.499 chars / 691
líneas) dejaba fuera, en la práctica, todo desde `Work summary-first` (char 39.314)
hasta el final, incluida la sección local de Harnés.

- **Arreglo:** el catálogo «Route the target first» (~34.940 chars, ~57 objetivos con
  opciones de `detail`, `format`, `hash`, paginación, límites y proveedores) se movió
  **verbatim** a `references/target-routing.md` (35.280 chars) y el router se queda
  con una tabla de 28 filas + puntero. Cuerpo resultante: **17.230 chars (~4.307
  tokens)**. No se perdió ningún objetivo ni herramienta.
- **Riesgo asumido:** la skill es un sync verbatim de `morluto/rea` @ `e726f89…`
  (v63, MIT). La reestructuración es una edición local y **debe re-aplicarse tras
  cada sync upstream**; queda anotado en `SKILL.md` («Local restructure») y en su
  `provenance.md`, igual que la adición previa de craft-anything.
- **`no-mistakes` fijada y reestructurada (seguimiento 2026-12-30).** El REGISTRO
  la marcaba como upstream **sin pin cerrado** y mandaba «verificar el diff antes
  de tocarla». Verificado: la copia canónica es
  `kunchenguid/no-mistakes` @ `6b4a55b9dc95…` (2026-09-23, MIT,
  `LICENSE-upstream`) **menos la línea `user-invocable: true`**, eliminada a
  propósito. Se fijó esa base en `skills/no-mistakes/provenance.md` y se movieron
  a `references/ask-user-and-state.md` las tres secciones finales más los bloques
  de custodia/`branch_sync` y del monitor de CI. Cuerpo: **27.759 → 17.784 chars
  (~4.446 tokens)**. Ninguna regla se perdió.
- **Deriva de upstream registrada y no adoptada:** HEAD `e3df839…` (2026-12-29,
  39.523 bytes frente a 28.153 de la base) aporta regla del oráculo independiente,
  `--intent` enriquecido y `user-invocable`. Es un cambio de contenido que merece
  su propia revisión, no un efecto colateral de esta reestructuración.

### H2 — Ningún A/B ejecutado (pendiente; la deuda real)

`engineering-evaluation.md` tiene el kit completo (export A/B con `manifest.json` y
`tree_sha256`, `record-template.md`, `summarize.py`) y su estado es «candidata
dormida, sin A/B con modelos ejecutado». `video-evaluation.md` define cuatro tareas
y rúbrica y termina: «No hay resultados de esta evaluación en el repositorio». La
poda del 2026-12-30 (PR #44/45) se justificó con ahorro de ~1.000 tokens por tarea
y 0 rutas perdidas, **sin A/B**.

La literatura no da la razón a nadie por principio: AGENTbench (ETH Zurich) halló
que los context files pueden **reducir** el éxito y encarecer un 20-23 %, y que los
generados por LLM son peores que ningún archivo; SkillReducer midió que comprimir
skills mejora la calidad funcional un 2,8 %; Marmelab halló que los contextos
generados por máquina hacen **peor** que no tener contexto. La poda del harnés es
defendible (mismas reglas, menos texto), pero sigue siendo una hipótesis. No se
ejecutó ningún A/B en esta revisión: requiere cliente autenticado, FFmpeg y activos
autorizados (`knowledge/video-evaluation.md`).

### H3 — `allowed-tools` pre-aprobaba `Bash` (arreglado)

`skills/mobile-design/SKILL.md` declaraba `allowed-tools: Read, Glob, Grep, Bash`.
La spec marca el campo como **experimental** con valores que difieren por producto,
y GitHub advierte de que pre-aprobar shell puede permitir que una skill o una
inyección ejecuten comandos sin preguntar. Se eliminó la línea; la skill no
necesita pre-aprobaciones y el harness ya documenta que «el Markdown aconseja; los
permisos, hooks y CI enforcementan» (`knowledge/permissions.md`). `mobile-design` no
tiene upstream localizado (autoría propia), así que no hay divergencia de vendor.

### H4 — Escáner externo pendiente y `main` sin verificar (pendiente, operador)

`REGISTRO.md` dejaba pendiente correr SkillSpector/mcp-scan. Verificado el
2026-12-30: el paquete `mcp-scan` en PyPI es hoy una redirección a
**`snyk-agent-scan`** (`requires-python >=3.10`) y **requiere `SNYK_TOKEN`**
(exit 100 sin token); **SkillSpector** (`skillspector`) exige `>=3.12,<3.16`.
Este sandbox tiene Python 3.11 y ningún token, así que **no se pudo ejecutar**;
la nota del canon quedó corregida. Snyk halló un 13,4 % de skills públicas con
problemas críticos y 1.467 payloads maliciosos; el harness instala skills de
terceros por diseño (`find-skills`). `SECURITY.md` admite que la protección de
`main` devolvió 403 y no está verificada. Todo ello es trabajo de la máquina del
operador, no del canon.

### H5 — Conformidad y deriva menor (arreglado)

- `trader-risk`: descripción de 1.039 → **1.017** caracteres (spec: ≤1.024).
- `decisions.md` y `REGISTRO.md` declaraban 79 tests; el canon tiene **82**.

## Lo que se decidió no tocar

- **Las descripciones del catálogo:** el índice `core` está en 594 tokens, lejos de
  cualquier umbral; recortarlas pondría en riesgo el disparo por descripción.
- **Las referencias gigantes** (`app-screens.md` 85 K, `native-and-artifacts.md`
  68 K, `desktop-build.md` 52 K): no se cargan si nadie las apunta y su coste es el
  de una lectura puntual. Exigiría el mismo tratamiento que H1, caso por caso, y un
  A/B que lo respalde.
- **`knowledge/compatibility.md`:** sus conteos viejos («core son 10», «13/17») están
  marcados como históricos; reescribirla es trabajo de fondo sin impacto en tokens.
- **El contenido nuevo de `no-mistakes` en HEAD:** se registró la deriva, pero adoptarlo es una revisión de contenido aparte (H1).

## Fuentes externas consultadas

- Spec y guías de Agent Skills: <https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview>,
  <https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills>,
  <https://9io.ai/blog/agent-skills-guide>, <https://abhijeetbuilts.tech/blog/agent-skills-for-business-operations-2026>.
- Donación a la Agentic AI Foundation y cifras de adopción:
  <https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation>,
  <https://wpnews.pro/news/agent-skills-joins-the-agentic-ai-foundation-what-the-open-standard-changes-and>.
- Compactación en Claude Code (5.000 tokens por skill, 25.000 combinados):
  <https://dev.to/huang_stephen/rules-in-your-agent-skill-are-only-suggestions-3kfk>,
  <https://wpnews.pro/news/what-claude-code-keeps-of-your-skills-after-compaction>,
  <https://www.memorylake.ai/en/blogs/claude-skills-token-usage>.
- Presupuesto de contexto y «context rot»:
  <https://visdom-maturity-matrix.virtuslab.com/guides/development/context-budgeting-token-economy>,
  <https://cruxdigits.nl/blog/context-engineering-ai-agents-2026/>.
- AGENTbench (ETH Zurich): <https://arxiv.org/abs/2602.11988>.
- Superficie de ataque y oferta de skills: <https://agentconn.com/blog/skill-hoarding-tax-agent-skills-context-bloat-2026/>,
  <https://dev.to/nareshh74/your-coding-agents-sandbox-won-t-save-you-locking-down-agent-skills-mcp-servers-and-local-gguf-2io8>.
- Seguridad MCP: <https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html>,
  <https://techcommunity.microsoft.com/blog/microsoft-security-blog/the-state-of-mcp-security-in-2026/4531327>.
