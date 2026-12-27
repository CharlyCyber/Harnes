# Revisión 2026-12-27 — yetone/alma

Estado: **cerrada sin adopción** (operador, 2026-12-27: no usa Alma/herdr;
el repo llegó por hype de GitHub y se pidió comparar con el harnés propio).
Sin cambios en el canon. Revisión estática (API de GitHub,
README, `AGENTS.md`/`CLAUDE.md`, docs de `website/docs-src`, skills bundled y
`shared/` vía sparse-checkout) el 2026-12-27; nada instalado ni ejecutado.

## Qué es

Alma no es una colección de skills: es un **harnés competidor en la capa de
runtime** — host + GUI. Muestra cada agente (Claude Code, Codex, pi, omp,
Antigravity, Grok Build…) como un chat, agrupa por «necesita input /
trabajando / terminado», notifica y deja responder desde escritorio o móvil
(relay E2E teléfono↔escritorio vía `relay-server/`); además trae agente
propio con proveedores, MCP, navegador, memoria (embeddings, sqlite-vec) y
tareas programadas. Es la misma categoría que T3 Code en la revisión del
vídeo: capa de operario, no canon de skills portable.

Datos de madurez (2026-12-27): creado en GitHub el 2026-12-24 — **3 días** —,
6.348★, 1.009 forks, 376 issues abiertos, 0 releases, tags hasta
`v0.4.3128` (churn extremo), 16.785 ficheros, ~400 MB, MIT. Monorepo: desktop
Go/MyGo, `electron/` (`alma-server` Node, puerto 23001+), `server-go/`,
iOS/Android nativos, `shared/` (contratos, incl. el spec de *thread ledger*),
`website/`.

## Solape con el harnés (lo que ya existe)

- **AGENTS.md fino → rulebook**: su `AGENTS.md` (38 líneas) apunta a un
  `CLAUDE.md` de 290 líneas. El harnés ya hace esto (`AGENTS.md` →
  `instructions/global.md`). Sin novedad.
- **Postmortem-first**: `CLAUDE.md` ordena buscar en `postmortem/` (>700
  ficheros de incidentes) antes de investigar/arreglar, cita incidentes en
  las reglas (PM-011, PM-364) y hay workflow CI de chequeo pre-release. El
  harnés tiene `knowledge/failures.md` (87 líneas, tabla única) + gate de
  `knowledge/gardening.md`. Es el mismo principio a otra escala: Alma
  resuelve 700 incidentes de *producto*; el harnés registra deriva de un
  canon de un operador. Escalar a fichero por incidente hoy no tiene fallo
  que lo justifique.
- **Crédito al reportero en el subject del commit** (`(Discord: …)`):
  equivalente parcial a la procedencia de `skills/REGISTRO.md`; para un
  operador único no aporta.
- **Thread ledger** (`shared/lib/threadStateLedger.ts`): invariante de
  reconciliación de mensajes para *sus* clientes de chat (desktop/iOS/
  Android). Código de runtime suyo, no transferible al canon.

## Lo no adoptable (aunque parezca contenido)

- **~52 skills bundled** (`electron/skills/bundled/`): están acopladas a su
  runtime — `scheduler` usa el CLI `alma cron` y `HEARTBEAT.md`, `plan-mode`
  hace `curl localhost:23001`, `browser` usa `alma iab`/`alma browser`/
  PinchTab, `self-reflection` escribe personalidad vía heartbeat, `browser`
  incluye scripts con rutas de su app—. Fuera de Alma serían skills muertas
  (mismo criterio que los packs de trading rechazados: dependen de sus
  propias tools). Además usan frontmatter extra (`allowed-tools`,
  `description-zh/ja`).
- **Memoria automática** (extracción + embeddings + recuperación): ya
  rechazada en esta clase en `skills/REGISTRO.md` (`claude-mem`: dependencias
  y cambio del modelo de privacidad/memoria).

## El único punto accionable: Alma como cliente del sync

Su doc (`website/docs-src/features/skills.md`) declara estos orígenes de
skills, por prioridad: personal `~/.config/alma/skills/` (la más alta) >
`~/.claude/skills/` > marketplace > proyecto `<workspace>/.alma/skills/`
(la más baja). Dos notas:

1. Sin tocar nada, Alma ya vería las skills del harnés enlazadas en
   `~/.claude/skills/` si el operador usa Claude Code (origen compartido
   según su doc). No aparece `~/.agents/skills` (universal) en la doc; no
   verificado en comportamiento.
2. Añadir `alma` a `sync/targets.json` (`~/.config/alma/skills/`) solo
   procedería si el operador **usa Alma**, verificando en su máquina que
   descubre las skills enlazadas y que no poda el directorio (precedente:
   HyperFrames CLI y `~/.config/opencode/skills` en `knowledge/failures.md`).
   Ojo además a la prioridad invertida: lo personal del harnés taparía
   skills de proyecto `.alma/skills/` con el mismo nombre.

## Comparativa práctica a práctica (Alma vs harnés propio)

La filosofía coincide más de lo que sugiere el hype: el principio núcleo de
su `CLAUDE.md` es «skill-first: nunca añadas tools built-in, las capacidades
son skills que llaman a un CLI» — el mismo instinto que «sin runtime nuevo»
del canon. Divergen en escala y en custodia:

| Dimensión | Alma | Harnés de CHARLI | Lectura |
|---|---|---|---|
| Qué es | Runtime + GUI + agente propio (orquesta panes de terceros) | Canon de skills/instrucciones + sync stdlib a 7 clientes | Capas distintas; no compiten en lo mismo |
| Skills | ~52 bundled acopladas a su CLI/API; prioridad personal > `~/.claude` > marketplace > proyecto (¡el proyecto último!) | `SKILL.md` portables multi-cliente, routers únicos, internos bajo demanda | El harnés gana en portabilidad; Alma en tenerlas «de serie» |
| Memoria | Automática (extracción + embeddings sqlite-vec) y telemetría (PostHog) | Ninguna automática: todo explícito y versionado (`decisions`/`failures`) | Alma gana en comodidad; el harnés en privacidad/auditabilidad |
| Fallos | 703 postmortems forenses por incidente (causa raíz con arqueología de commits, prevención, test de regresión por forma histórica), citados como `PM-011` en las reglas; CI «regression fence» nombrando el incidente | `failures.md` de 87 líneas (tabla) + gate de promoción (clasificar → un cambio → replay/regresión → aprobación separada) | Alma gana en detalle y buscabilidad; el harnés en formalizar la promoción a regla. **Único candidato robable**: plantilla postmortem solo para fallos graves + orden explícita «busca fallos del área antes de tocarla» |
| Tests | Cientos de tests (824 paths `electron/*.test.*`, 139 tests Android, cientos en iOS incl. *shot tests* de UI) | `audit` determinista sin HOME ni dependencias + suite de sync + CI en 3 SO | Alma gana en volumen/UI (es un producto GUI); el harnés en verificar el canon sin instalar nada |
| Release | «Escribe y publica ya, sin esperar confirmación»: 4.106 tags, `verify:release` independiente (feeds, bytes, montaje del dmg, notarización) | `refresh` fast-forward + `verify` separado; nada se publica sin autorización | Opuestos: velocidad de producto vs custodia de un canon privado. Coinciden en desconfiar del «CI verde» como única prueba |
| Seguridad | Relay E2E, pero lee transcripts de otros agentes, importa cookies de tu Chrome, lee el entorno de tu login shell | Cero runtime, escaneo de secretos, prohibido instalar en `refresh` | Superficies sin comparación |
| Multi-agente | `legion`/`lead`, agrupación needs-you/working/done, keep-awake, cuota por cuenta | Un subagente revisor read-only; orquesta el cliente | Alma es el host; el harnés solo equipa |
| Comunidad/i18n | 8 locales + glosario, muro de contribuidores regenerado, sponsors | Español, operador único, procedencia en `REGISTRO.md` | Audiencias distintas |

Dato de contexto de su postmortem PM-011 (el mejor del repo): admite que
«CI nunca corría los tests» y por eso las regresiones llegaban a `main`; su
`tests.yml` actual existe como valla nombrando ese incidente. El harnés ya
nació con esa valla (`audit` en cada `refresh`, CI en 3 SO).

## Conclusión

Nada que vendorizar ni destilar con valor neto hoy. Alma queda como
**herramienta externa vigilada** (capa host/GUI, como T3 Code/herdr). Único
disparador para reabrir: uso real de Alma por el operador → entonces se
verifica descubrimiento y se propone el cliente `alma` en `targets.json`
con su entrada en `knowledge/compatibility.md`.
