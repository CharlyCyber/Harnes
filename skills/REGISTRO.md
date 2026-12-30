# Registro del Catálogo

Estado: **13 skills públicas**; `core` activa 5, `all`, 13. Dormida (en el canon, sin enlazar): `engineering` (desde 2026-12-08; ver «Retiradas y dormidas»). Los módulos internos se conservan en el canon sin enlazarse como skills públicas: 16 de vídeo, 6 de web (`charli-design`, `web-animation`, `3d-web-designer`, `scroll-film-studio`, `html-demo`, `react-next`) y 9 de trading (`trader-risk`, `trader-budget`, `trader-scanner`, `trader-entry`, `trader-exit`, `trader-timemachine`, `trader-alerts`, `trader-analyst`, `trader-news`). Las guías de scraping y Chrome DevTools están integradas en `web/references/`; el subset ofensivo web (`hacker`, con sus wordlists vendorizadas) se retiró el 2026-12-25 (ver «Retirada de la skill `hacker`»); lo defensivo sigue en `security-audit`. La procedencia del stack heredado quedó revisada el 2026-12-25 (ver «Revisión 2027» y «Stack base heredado»): tres upstreams públicos identificados sin pin cerrado y seis piezas sin upstream localizado, tratadas como autoría propia hasta evidencia contraria.

## Revisión 2027 — benchmark externo y ajustes (2026-12-25)

Revisión de cierre de año aprobada por el operador (informe + ajustes punto por
punto; fuentes exhaustivas: docs oficiales de Anthropic/OpenAI, estudios ETH Zurich,
Snyk y NVIDIA, foros y curadores). Resultado: el canon está alineado con la
práctica 2026 donde más importa — carga siempre-activa mínima (`global.md` de 20
líneas + `AGENTS.md` de 26, dentro de los límites de Anthropic/OpenAI),
enforcement determinista (hooks, CI con `history_scan`, 82 tests), memoria-trinquete
y sync multiplataforma (universal + 7 destinos de instrucciones + 7 clientes).
Leyes aplicadas sin excepción: **menos es más** y sincronizable con cualquier
agente sin instalar nada en runtime.

Ajustes ejecutados tras aprobación:
- **Gate de promoción** en `knowledge/gardening.md`: clasificar el fallo → un
  cambio → replay + regresión → aprobación del operador separada de la activación,
  reutilizando las evaluaciones existentes (sin infra nueva).
- **Greps de triage** de seguridad documentados en la parte determinista del
  gardening. El escáner externo (SkillSpector/mcp-scan) no pudo ejecutarse en el
  sandbox de revisión (exige Python ≥3.12 con descarga de intérprete no disponible,
  token de Snyk o acceso a `api.snyk.io`); en su lugar se corrieron los tres greps
  sobre `skills/` el 2026-12-25: egress en scripts = 6 hits benignos (texto de una
  regla de `nfaudit`, hint de `assets.mjs`, el `curl` documentado de descarga de
  clips de `scroll-film-studio` y falsos positivos de `createImageBitmap` en
  `reanimate/`); superficies de credenciales = solo lecturas legítimas de
  `process.env.*_API_KEY` en `media-use` y reglas en `security-audit`;
  Unicode invisible = 4 archivos benignos (BOM en dos referencias de `charli-design` y caracteres del propio corpus de payloads en `hacker/`; el grep `-P` inicial con `LC_ALL=C` no decodificaba UTF-8 y daba un falso 0, corregido el 2026-12-25 al sustituirlo por el escaneo Python portable de `knowledge/gardening.md`). Pendiente recomendado: correr el escáner una vez en la máquina del operador y
  registrar el informe. Verificado el 2026-12-30 desde el sandbox: `mcp-scan` es
  hoy `snyk-agent-scan` (`requires-python >=3.10`) y **requiere `SNYK_TOKEN`**
  (exit 100 sin token); SkillSpector exige `>=3.12,<3.16`. El sandbox tiene
  Python 3.11 y ningún token, así que no se pudo ejecutar aquí.
- **Poda**: retiradas `git-advanced-workflows` y `github-integration` (dormidas
  desde 2026-12-08 con borrado propuesto; la primera enseñaba comandos que el
  propio harness pone en `deny`). Quedan en el historial git. `engineering` sigue
  dormida a la espera de su A/B.
- **Procedencia del stack heredado**: `web-animation` y `video-use` ya tenían
  upstream declarado (ver tabla de herramientas); `caveman`
  (`JuliusBrussee/caveman`, Apache-2.0), `context7` (`upstash/context7`, MIT) y
  `no-mistakes` (`kunchenguid/no-mistakes`, MIT) tienen upstream público compatible
  identificado, **sin pin cerrado** — verificar diff contra el árbol antes de
  cualquier actualización. `3d-web-designer`, `analizar-videos`, `mobile-design`,
  `scroll-film-studio`, `ship` y `triage` no muestran upstream localizado en el
  árbol: se tratan como autoría propia hasta evidencia contraria.
- **Drift de pins anotado, sin refrescar**: `last30days` upstream en pipeline v5
  (el pin local v4.5.0 sigue siendo la guía curada sin engine, por diseño);
  HyperFrames upstream movido desde la verificación del 2026-11-22 (su refresh es
  PR propio cuando interese); Impeccable upstream crecido a motor completo
  (las piezas locales derivadas no cambian).

## recent.design/skills — índice evaluado sin adopción (2026-12-25)

`recent.design/skills` es un índice editorial (~25 skills enlazadas a skills.sh y a
sus repos; las cifras mostradas son estrellas del repo completo, no de cada skill).
No publica skills propias: su valor es de descubrimiento. Analizado estáticamente,
sin ejecutar nada. **No se adopta nada.**

Ya vendorizado con pin en el canon: `pbakaus/impeccable` (critique/polish →
`charli-design`; nota de drift: el upstream ha crecido a 5.343 archivos con motor
propio), `vercel-labs/agent-skills` (`web-design-guidelines` →
`web/references/interface-guidelines.md` verbatim; `vercel-react-best-practices` y
`vercel-composition-patterns` → `react-next`), `vercel-labs/agent-browser` (cuerpo
verbatim pineado en `web/references/agent-browser.md`, sin instalar) y
`emilkowalski/skills/review-animations` (adaptado en
`web/references/review-animations.md` @ `8191efe`). Con ciclo cerrado:
`shadcn` (retirado y absorbido por `charli-design`, ver «Retiradas y dormidas») y
`anthropics/frontend-design`/`canvas-design` (evaluadas con el repo.

Notas registradas, **no adoptadas**: tres micro-huecos texto-puro en repos pequeños,
destilables si algún día compensan — el picker visual de variantes de
`emilkowalski/prototype` (frente al pitch en texto actual), el glosario inverso de
`emilkowalski/animation-vocabulary` (descripción vaga → término exacto; dirección
contraria a `motion-standards`) y las tablas operativas OKLCH de
`jakubkrehel/oklch-skill` (conversión, APCA, gamut/P3; el canon enuncia las leyes en
`polish.md` pero sin tablas). `arvindrk/extract-design-system` (tokens desde una web
pública vía CLI con Playwright + dembrandt) queda como herramienta externa acotada,
nunca vendorizada: repo pequeño y parado (v0.1.11, sep-2026), instalación en runtime
y cautelas de derechos bajo la política de scraping. El resto es redundante con
`charli-design`/`web` (`emil-design-eng`, `make-interfaces-feel-better`,
`userinterface-wiki`, `ui-skills` vía CLI que descarga skills en runtime,
`grill-me`, `wshobson/*`, `vercel-react-native-skills` frente a `mobile-design`).
Sin cambios de comportamiento ni de perfiles.

## craftwork.design/skills — índice evaluado y fusión selectiva (2026-12-25)

`craftwork.design/skills` es un índice editorial (114 skills, 60 autores, 30
oficiales) que sirve los `SKILL.md` upstream vía `.well-known/agent-skills/`
(instalador `npx skills add` en cada ficha). Evaluación estática completa del
índice y de las fichas candidatas (sin ejecutar instaladores ni vendorizar
ningún cuerpo upstream; procedencia = autor + URL de ficha + licencia MIT/
Apache-2.0 mostrada en la propia ficha, consultado el 2026-12-25). Decisión del
operador: **fusión selectiva** en routers existentes (sin skills públicas nuevas
ni cambios de perfiles) + shadcn/Tailwind por stack ya presente en sus proyectos
+ nativo oficial bajo `mobile-design`. Anti-Slop Guards, Hallmark y la skill
propia de Craftwork quedan registrados como externos/no adoptados (abajo).

Ya cubierto por el canon (sin novedad): Impeccable y Taste Skill (base de
`charli-design`), frontend-design y su disciplina de dirección (destilada vía
las dos anteriores), Web Interface Guidelines de Vercel
(`web/references/interface-guidelines.md`), React Best Practices + Composition
Patterns (`react-next`), GSAP oficial (vendorizado en `web-animation`),
HyperFrames motion graphics (stack `hyperframes-*` local), Three.js scroll
worlds (`3d-web-designer/references/scroll-worlds/`), Review Animations de Emil
Kowalski (adaptado en `web/references/review-animations.md`), y los ya
rechazados en revisiones previas (`emilkowalski/prototype`,
`animation-vocabulary`, User Interface Wiki, Diagram Design).

Destilado (texto propio del canon, enrutado desde el router de cada dominio):

- **Suite `better-*` de Jakub Krehel** (MIT): tipografía por rol con valores de
  render → `charli-design/references/type-rules.md`; mecánica de layout
  (agrupación, logical properties, RTL, crecimiento por traducción) →
  `layout-mechanics.md`; ingeniería de color (rampas, semánticos, contraste
  medido del par renderizado) → `color-system.md`; microcopy de interfaz
  (inventario i18n, errores con salida, undo > confirmación) →
  `interface-copy.md`; pulido con valores exactos (radio concéntrico, press
  0.96, exits, iconos) → `polish-values.md`. Disciplina común destilada: un
  hallazgo necesita un fallo mostrable, severidad HIGH/MEDIUM/LOW por dominio,
  formato `archivo:línea` antes/después/porqué y `Not verified` para lo no
  ejecutado. `better-accessibility` → `web/references/accessibility-review.md`
  (protocolo WCAG 2.2 en dos recorridos: teclado y lector de pantalla;
  complementa la lista de reglas de Vercel, no la duplica).
- **Break UI** (Emil Kowalski, MIT) → `web/references/break-ui.md`: capacidad
  nueva (stress-test con el peor dato realista tras toggle solo-dev, límites
  desde el schema, reporte Broken/Ugly/Fragile). Distinto del preflight-test
  (cuestionario previo al build).
- **Apple Design + Animation Performance** (Emil Kowalski, MIT) →
  `web-animation/references/fluid-motion.md` (springs interruptibles, velocity
  handoff, momentum projection, rubber-banding, materiales, reduced-motion
  como equivalentes no vestibulares) y
  `web-animation/references/animation-performance.md` (presupuesto 16.7ms/8ms,
  tabla síntoma→causa, trampas de variables heredadas y blur).
- **Icon Set Generator** (Jezweb, MIT) → `charli-design/references/icon-sets.md`
  (style spec + reglas SVG + correcciones ópticas + preview; sin las listas de
  industria del upstream).
- **shadcn/ui oficial** (MIT) → `web/references/shadcn-rules.md`: solo reglas
  estáticas (styling/forms/composición/iconos/chat), condicionadas a proyecto
  que ya use shadcn. Queda fuera, a propósito, su comportamiento de CLI
  (`npx shadcn@latest info/add`, registries remotos): runtime-fetch e instalación
  automática fuera del canon; tampoco se migra ningún proyecto a shadcn desde
  esta referencia.
- **Tailwind Theme Builder** (Jezweb, MIT) → `web/references/tailwind-v4.md`:
  arquitectura de tema en 4 pasos y tabla de 18 gotchas. Fuera los pasos de
  instalación/borrado de configs del upstream.
- **Nativo oficial bajo `mobile-design`** (condicionado al stack real del
  proyecto, verificando SDK/target antes de aplicar consejo por versión):
  SwiftUI Pro (Paul Hudson, MIT) + Liquid Glass (rshankras, MIT) →
  `mobile-design/platform-swiftui.md`; Expo Native UI (Expo, oficial, MIT) +
  React Native Skills (Vercel, oficial, MIT) + Animate Expo (Emil Kowalski,
  MIT) → `platform-expo-rn.md`; Adaptive Compose (Android, oficial,
  Apache-2.0) + Compose Animations (Chris Banes, Apache-2.0) →
  `platform-compose.md`. Enrutadas como lectura condicional tras el fichero de
  plataforma en `mobile-design/SKILL.md`.

Registrados sin adopción:

- **Anti-Slop Guards** (Gesso, MIT): CLI determinista de 73 checks vía
  `npx @gessobuild/anti-slop`. Instrumento interesante (sensor, no opinión),
  pero es runtime-fetch de un paquete npm externo: queda como herramienta
  externa acotada a petición expresa, nunca vendorizada ni invocada por el
  canon; su disciplina de reporte (veredicto, conteos, capas separadas
  determinista/juicio) sí se destila en el formato de severidad de la suite
  `better-*`.
- **Hallmark** (Nutlope, MIT): sistema anti-slop grande (21 temas, arquetipos,
  memoria de proyecto, 12 chunks de ficha) que compite con `charli-design`
  como sistema completo. Su tamaño contradice «menos es más» y el canon ya
  destiló esa tradición vía taste+Impeccable. De sus disciplinas se conservan
  las ya presentes (copy honesta sin métricas inventadas en
  `charli-design/references/copy.md`, tokens bloqueados en `color-system.md`).
- **Skill propia de Craftwork** (`craftwork.design/skill`): dirección + assets
  reales vía MCP de Craftwork (descargas de pago con Pro). Runtime externo y
  solape con `charli-design`; no se adopta. Registrada como fuente de assets
  externos a petición, igual que otras librerías.
- **Create DESIGN.md / Extract DESIGN.md** (ibelick / Google Stitch): el canon
  ya genera un DESIGN.md con tokens reales vía la cadena Impeccable de
  `charli-design/references/polish.md` y el veredicto de PR #33 dejó
  `extract-design-system` como externo acotado; el pipeline de evidencia
  repo/URL de ibelick se registra como referencia si se quiere endurecer esa
  generación, sin fusionar ahora (su gate corre `npx @google/design.md spec`
  en runtime).
- **Animate / Improve Animations / Find Animation Opportunities** (Emil
  Kowalski): solapan con `web-animation` + `review-animations.md` (construir,
  auditar read-only y cazar oportunidades ya tienen casa); se destilan solo
  sus piezas no cubiertas (fluid-motion y performance, arriba). El gate de
  frecuencia/propósito de `Animate` ya vive en `review-animations.md`.
- **Resto del índice** (charts/diagramas, artefactos HTML, slides, 3D/shaders
  genéricos, Figma handoff, frameworks Vue/Angular/Svelte, Tailwind de un
  solo fichero): sin hueco demostrado frente a `charli-design` (charts),
  `html-demo`/`scroll-film-studio` (artefactos), `3d-web-designer` (3D) o
  `react-next` (React); registrar y no adoptar, salvo petición concreta por
  stack (p. ej. Vue/Angular en un proyecto que los use).

Sin cambios de perfiles públicos ni de `sync/targets.json`; validación:
`audit` + `run_ci` + escaneo de secretos antes del PR.


**Enmienda (2026-12-25) — wizard y MCP de Craftwork entran harness-native.**
El bullet de la skill propia de arriba queda matizado tras examen estático de
`@craftwork-design/wizard@0.1.0` (MIT; tarball npm inspeccionado sin ejecutar:
descarga `SKILL.md` vivo desde `craftwork.design/SKILL.md`, escribe la skill
`craftwork-assets` en los directorios de agentes detectados y registra el MCP
`https://craftwork.design/api/mcp`; sin scripts de lifecycle, 5 dependencias).
Decisión del operador: que todo agente sepa tras un `refresh` que el comando
existe y es puerta obligatoria **para usar recursos de Craftwork**, sin que el
refresh ejecute instaladores de terceros (invariante stdlib-only/sin installs
de `sync/harnes.py` y política MCP de `instructions/global.md`). Adoptado:
entrada `craftwork` en `config/mcp.json` (manual, pin del wizard `@0.1.0` para
el operador, nunca `@latest`), sección en `knowledge/mcps.md`, sensor
`craftwork_detected`/`craftwork_advice` en `refresh` y `doctor` (AVISO con el
comando pineado; detección solo por rutas/configs conocidas, con tests en
`sync/tests/test_harnes.py`), puerta solo-recursos en `global.md` y
`web/SKILL.md`, y manual de uso destilado en
`web/references/craftwork-assets.md` con política **solo free** (sin descargas
Pro en absoluto; a diferencia de la búsqueda gratuita libre, todo asset de pago
se sustituye o se deja vacío informando). Sigue sin adoptarse: auto-instalar en
refresh, `@latest`, el transporte `mcp-remote@latest` que trae el wizard por
defecto (si un cliente lo exige, pin exacto tras revisión) y la skill
`craftwork-assets` como sistema de diseño rival (si el operador la instala con
el wizard, manda el router `web` y el sistema del proyecto). Pendiente, fuera
del canon: que el operador corra el wizard en su máquina y se verifique el
handshake antes de marcar el MCP «operativo» en `knowledge/mcps.md`.

**Segunda enmienda (2026-12-25) — el agente instala tras pedir permiso.**
El operador aclaró el objetivo: su Harnés es un kit personal y portable (otra
PC mañana ⇒ mismo kit, fácil de instalar y usar); quiere que, al notar el
AVISO, el agente le pida permiso para instalar el wizard **él mismo** y usar
Craftwork de inmediato en sus diseños. Ajuste aprobado sobre la enmienda
anterior: se sustituye «solo el operador ejecuta» por «el agente pregunta una
vez; si aceptan, ejecuta el wizard pineado no interactivo
(`npx -y @craftwork-design/wizard@0.1.0 add --all -g` +
`npx -y @craftwork-design/wizard@0.1.0 mcp add -y`; flags `-y`/`--all`
verificados en el código distribuido de la 0.1.0), verifica la detección y
avisa de reinicios/sign-in OAuth pendientes (ese paso sigue siendo del
operador en su cliente/navegador; nunca tokens en el chat). Si rechazan, no
insistir hasta el próximo refresh. Intactos: pin exacto (nunca `@latest`), el
refresh sigue sin instalar nada (el sensor avisa; la ejecución es del agente
con permiso expreso, como el resto de instalaciones del canon), puerta
solo-recursos y solo free. Reflejado en `sync/harnes.py` (texto del AVISO +
test), `instructions/global.md`, `config/mcp.json`, `knowledge/mcps.md`,
`skills/web/SKILL.md` y `skills/web/references/craftwork-assets.md`.

## Retirada de la skill `hacker` (2026-12-25)

Retirada completa a petición del operador, que declara el hacking como hobby
sin uso profesional en el canon. Detonante: en un PC Windows nuevo, el
navegador bloqueó la descarga del zip del repo («virus detectado») y Defender
marcó ficheros al extraer. Inventario estático del árbol: 117 ficheros y cero
ejecutables; lo marcado era el corpus vendorizado de wordlists
(`references/payloads/`, 114 ficheros: subset de PayloadsAllTheThings
@ `22a2a5f0a3016efd5ecf83d77512d5db2d01ce0a`, adoptado el 2026-12-21 —SQLi,
XSS, traversal, LFI, command injection…— con firmas `HackTool` explícitas en
Defender y en los escáneres de descarga) y, en segundo plano, la heurística
`Wacatac` sobre los `.ps1` sin firmar del propio sync. Falso positivo sobre
contenido dual-use deliberado, sin malware; pero ruido recurrente en cada
máquina nueva, justo lo contrario de la portabilidad pedida el mismo día.

Se elimina `skills/hacker/` entera (router, `provenance.md`,
`external-index.md` y payloads) y sus menciones vivas en `README.md`,
`skills/README.md` y `knowledge/gardening.md`. El perfil `all` es derivado en
`sync/targets.json`, así que no hay lista que tocar: el canon pasa a **13
skills públicas / 45 en total**, `core` intacto con 5. La historia no se
reescribe: la «Revisión hacker/trading (2026-12-21)» queda como procedencia y
el contenido sigue en el historial git y en el upstream pineado, recuperable
si un lab lo necesitara. Lo defensivo continúa en `security-audit` (core,
read-only); el estudio de técnicas ofensivas queda como consulta externa
puntual (HackTricks, SecLists), que es como la propia skill ya lo trataba.
`trading` y los módulos `trader-*` no cambian.

## React Bits (registry vía MCP de shadcn) y su skill — adopción harness-native (2026-12-25)

Fuentes revisadas en estático (sin ejecutar instaladores): docs de MCP, skill
e instalación de reactbits.dev, el `SKILL.md` público completo, el repo
`DavidHDev/react-bits` (55k★, API de GitHub) y su `LICENSE.md`; versión de
shadcn en npm (`latest` 4.24.1 al revisar). Conclusiones: (1) no existe un MCP
propio de React Bits — es el MCP de shadcn más el registry
`@react-bits` declarado **por proyecto** en `components.json`; instalar copia
la fuente del componente al proyecto (variantes JS/TS × CSS/TW, deps por
ficha). (2) Licencia free: **MIT + Commons Clause** (uso comercial OK incluso
en productos de pago; prohibido vender/sublicenciar/redistribuir los
componentes sueltos o como librería/hosted; conservar el aviso de copyright al
copiar). React Bits Pro es licencia comercial aparte: fuera por política
solo-free. (3) El canon ya reimplementaba patrones suyos (Threads, Lanyard,
FlowingMenu, Squares en `charli-design/references/brand.md`); el delta genuino
es el acceso directo al código vía registry y dos destilados: selección por
tarea del visitante verificando el ítem free exacto e inspeccionando
`files[].content`/props/deps, y composición de fondos en capas con tabla
síntoma→ajuste.

Adoptado (decisión del operador: harness-native completo + permiso por
proyecto): servidor `shadcn` pineado `shadcn@4.24.1` en `config/mcp.json`
(nunca `@latest`, pese a que la doc upstream lo usa también en `mcp init`),
sección en `knowledge/mcps.md`, referencia destilada
`skills/web/references/react-bits.md` (puerta por proyecto: permiso antes de
añadir registry/MCP o copiar código/deps; solo free verificado en
`registry.json`; aviso de licencia conservado; sin proyecto React/shadcn no
aplica y no se migra ninguno), fila de routing en `skills/web/SKILL.md` y nota
en `skills/web/references/shadcn-rules.md`. Sin sensor de refresh: la
instalación es por proyecto (detección = `components.json`/ficheros del
proyecto), no por máquina. No adoptado: instalar la skill upstream
`react-bits` como skill pública (su art direction solapa con
`charli-design`/`web-animation`; se destila lo no cubierto), Pro, y cualquier
comando `@latest`. Pendiente: verificar handshake del MCP pineado e instalación
real en la máquina/proyecto del operador antes de marcarlo operativo.

## Cuatro vídeos de agentes/SEO 2027 — evaluación sin adopción (2026-12-25)

Evaluados por transcripción completa (sin ejecutar nada): «SEO in 2027» de Sam
Crawford (patrocinado por Weglot), «La nueva era de Claude Code» de Benjamín Cordero
—resumen del hilo de Boris Cherny—, el deep-dive de ECC de AI LABS y «Master AI
Agents in 2027» de Greg Isenberg (patrocinado por Google). **No se adopta nada**: no
traen repos ni skills nuevas salvo ECC, ya evaluado y rechazado en su conjunto en
esta sesión (harness competidor, instaladores y hooks globales); el deep-dive lo
confirma desde dentro —su demo consumió ~74M tokens y el propio canal lo limita a
cuando equivocarse cuesta mucho—, sin añadir motivos para cambiar ese veredicto.

Lo que proponen ya está cubierto por el canon, a veces por diseño anterior a estos
vídeos: revisión por agente con contexto fresco (`agents/charli-review.md`), «no
listo hasta probado, rompiéndolo» (verify/jank de `scroll-film-studio`, preflight de
`video`), memoria como trinquete (`knowledge/failures.md`, `decisions.md` y este
registro), reglas cortas y por principios (`AGENTS.md` raíz, 26 líneas; afín al
estudio de ETH Zurich citado por Isenberg sobre `AGENTS.md` autogenerados), seguridad
como código y no como prosa (hooks de secretos, launcher que bloquea subcomandos),
gusto por rechazo (`taste-core`, `tells`, críticos PASS/FAIL de
`video/references/style-design-loop.md`) y SEO/schema/CRO en
`web/references/growth/` con hreflang en `international-seo`. La ejecución en nube
con el ordenador cerrado y la orquestación por «jefe de proyecto» tampoco aportan:
este entorno ya es nube por sesión.

Notas menores registradas, **no adoptadas**: (1) evals sistemáticas con answer key
—30 runs pass/fail, holdout fuera de la carpeta del agente, juez de modelo distinto
y trampa de Goodhart— como candidata futura si se reactiva `engineering` vía A/B (ya
existen `knowledge/evaluations/engineering/` y `video-evaluation.md`, sin bucle
nocturno ni holdout); (2) dos patrones de ECC —hook que exige justificar un archivo
antes de crearlo y métrica de adherencia a la skill («skill-comply»)— destilables
como principios si algún día compensan; (3) el dato del estudio patrocinado por
Weglot (~2× citas de IA si el tema se cubre en dos idiomas, ~3× en ChatGPT) y el
diagnóstico visitas-vs-contactos, ya subsumidos por `growth/`. Sin cambios de
comportamiento ni de perfiles.

## walk-in-skill — fusión selectiva en `scroll-film-studio` (2026-12-21)

Evaluado `Motionsites-AI/walk-in-skill` @ `cdcd866c39ad67a355111676749e5c214ade4f90`
(MIT; 174★ el día de la revisión; análisis estático, sin ejecutar nada). Es una skill
para sitios «walk-in» de negocios físicos (la primera pantalla camina al visitante
dentro del lugar) con seis sitios de referencia terminados, cada uno en su repo
externo MIT. **No se vendoriza nada**: ni los prompts-spec (enfoque plantilla,
contrario al «desde cero por marca» de `scroll-film-studio`) ni el método upstream de
copiar el motor de la página terminada con `curl` (choca con la disciplina de pin y
revisión del canon; los seis repos de sitios no están auditados).

Ya cubierto por el canon y por tanto no duplicado: el hero cinematográfico scrubbed
por scroll sin `video.currentTime`, playhead con lerp, ventana `ImageBitmap`,
clips encadenados con joins verificados, sala 3D sin film, reduced motion/móvil/
consola limpia, entrevista y pitch de conceptos previos a construir, y la
transferencia honesta de CTA/placeholders (copy de `charli-design`, CRO de `web`).

Lo genuinamente nuevo que se funde (redacción propia): la variante de motor con
**decode WebCodecs en runtime** de un único MP4 (worker + mp4box + `VideoDecoder`,
ventana ~36 bitmaps, blend de dos frames, decode 720p en móvil, póster CSS como
fallback) con sus trade-offs frente a los JPEG pre-extraídos
(`scroll-film-studio/references/engine.md` §Alternative scrub source); el flujo de
**media rodada por el cliente** (specs de captura/export del walkthrough de móvil) y
el **stand-in honesto** para previews sin film (tag visible, paneles neutros, shot
list, `CREDITS.txt`) en `playbook.md` §5b–5c; y un **índice de los seis arquetipos**
por tipo de recorrido como referencias externas enlazadas (§10), evidencia para el
pitch de STEP 1, no atajo. Límites: repo publicado el mismo día (madurez baja),
dependencia de WebCodecs/CORS en la variante runtime, y hotlinks upstream para el
media stand-in. Sin cambios de perfiles: sigue siendo módulo interno de `web`.

## Skill «clone / Design Loop» — fusión en `video` (2026-12-21)

El operador aportó el texto de una skill «clone» (sin repo, licencia ni
scripts identificables; los enlaces a `board.py`/`critic.py` venían rotos en
el pegado). **No se vendoriza verbatim ni se incorporan scripts no auditables:**
se destila con redacción propia en `video/references/style-design-loop.md`,
siguiendo el precedente de `cinematic-skills` (método fusionado en `motion.md`
sin skill nueva).

Ya cubierto por el canon y por tanto no duplicado: el objetivo estilo-vs-copia
(fila del router «inspirado en una referencia»), el análisis de un vídeo con
límites de evidencia y derechos (`analizar-videos`), la réplica fiel verificada
(`reverse-any-video`, `reverse-animation.md`), el test previo A/B/C
(`preflight-test.md`) y la planificación de planos (`motion.md`).

Lo genuinamente nuevo que se funde: método de corpus (varios vídeos del mismo
estilo, incluidos fallos como contraste, con clasificación por *piles*), el
whiteboard en tres niveles look/move/why con test de quitarlo y tabla de swap,
el test del extraño sobre los primeros 3 s (también añadido como variante del
probe en `preflight-test.md` §C), el loop builder+3 críticos PASS/FAIL sobre
fotogramas terminados con independencia real (subagente fresco o pack manual;
un crítico no ejecutado es «no comprobado», y no se lanza un CLI de agente
externo sin comprobar comando, autenticación y coste) y el artefacto
`style-rules.md` (≤7 reglas falsables, con regresión: toda regla nueva debe
fallar en la versión que no gustó). Sin cambios de perfiles: sigue siendo
referencia interna del router público `video`.

## Revisión hacker/trading — 20 repos del operador (2026-12-21)

Análisis estático sin ejecutar nada, sobre el HEAD de cada repo a 2026-12-21.
**Adoptado el mismo día, curado** (ver el cierre): dos routers públicos nuevos
en `all` —`hacker` y `trading`—, sin tocar `core`. Enfoque pedido:
completo en ambos dominios (autorizado/CTF/lab/defensivo/reversing; y
análisis/backtest/herramientas/ejecución), pero eso no implica vendorizar
motores de ejecución ni payloads sin puerta de autorización.

### Hacker (11): ninguna es una skill adoptable tal cual

| Fuente | Qué es en realidad | Decisión propuesta |
|---|---|---|
| `swisskyrepo/PayloadsAllTheThings` @ `22a2a5f0a3016efd5ecf83d77512d5db2d01ce0a`, MIT | Cheatsheets de payloads web (XSS/SQLi/SSRF/SSTI/upload…) con listas Intruder; 454 archivos, activo | **Candidato serio** a subset vendorizado (solo `.md`, con atribución) como referencia interna de un futuro router `hacker`, tras gate de scope (autorizado/lab/CTF). Nunca dentro de `security-audit` (read-only) |
| `HackTricks-wiki/hacktricks` @ `918629222ffca6444029f8398b6104f038f92e2a`, CC BY-NC 4.0 | La mayor wiki pentest/CTF de la lista; 1,33 GB | No vendorizar (NC + tamaño). Referencia externa enlazada y consultada bajo demanda |
| `danielmiessler/SecLists` @ `3b393777c83b…`, MIT | Wordlists/datos para fuzzing; 3,77 GB | Herramienta externa (paquete Kali); no vendorizar. Solo nota de instalación en el router |
| `lissy93/personal-security-checklist` @ `cf8cc8979c93…`, CC BY 4.0 | Checklist de higiene personal/privacidad (300+ tips), con web propia | Fusión puntual destilada en `security-audit` si se quiere el ángulo personal; no skill nueva |
| `Hack-with-Github/Awesome-Hacking` @ `440486fd08b0…`, CC0 | Meta-índice de listas awesome (7 archivos) | Solo enlace en un índice de referencias; no vendorizar |
| `djadmin/awesome-bug-bounty` @ `d63f5f44b41c…`, CC0 | Índice de programas bug bounty y write-ups | Solo enlace (dónde hay scope legítimo); no vendorizar |
| `enaqx/awesome-pentest` @ `d70480bad202…`, sin `LICENSE` en repo | Lista de herramientas pentest | No vendorizar (licencia no fijada en archivo + solape); a lo sumo enlace |
| `trimstray/the-book-of-secret-knowledge` @ `7d37069a361d…`, MIT | Lista generalista; último push 2024-11-19 | Descartar: parado y solapa todo lo demás |
| `vitalysim/Awesome-Hacking-Resources` @ `daf4099f9917…`, GPL-3.0 | Lista CTF/exploit/reversing | Descartar: GPL en una lista de enlaces + solape |
| `The-Art-of-Hacking/h4cker` @ `72e3da0fa141…`, MIT | Material de cursos (156 MB); trae 1 `SKILL.md` incidental (`codeguard`, secure coding) | Descartar el repo; `codeguard` se solapa con `security-audit`/`engineering` |
| `wrong-nebula/sculta` @ `729f70ed2d481e4f271a4d2ef160ddcc878a7669`, GPL-3.0 | **No es hacking**: motor CAD/3D en Rust con MCP para agentes y un `SKILL.md` propio; instala vía `npx -y` sin pin | Mal clasificado. Fuera de hacker; como mucho, evaluar aparte como herramienta externa para `3d-web-designer` (GPL + npx sin versión no pasan el criterio actual) |

### Trading (9): 2 packs de skills reales; el resto son frameworks/libros

| Fuente | Qué es en realidad | Decisión propuesta |
|---|---|---|
| `Jakeschincariol/day-trader-skill` @ `3d0f4ef6986f4984b7c6bd46f7ff4f87744c3abd`, MIT | 11 skills `trader-*` con Python stdlib (Yahoo/Stooq/SEC públicos, sin API key, con tests); paper por defecto y triple gate antes de cualquier orden vía MCP de broker | **Mejor candidato**: subset como módulos internos de un router `trading` (risk/budget/scanner/entry/exit/timemachine/alerts/analyst); `trader-broker` solo como referencia de gates, ejecución real desactivada por defecto; `trader-pelosi` prescindible |
| `tradermonty/claude-trading-skills` @ `de0ccc385bba674a4d735e88d231db147a02cc05`, MIT | 87 skills canónicas (199 `SKILL.md` con duplicados en plugins/ejemplos/packs) de disciplina swing/US equities; no ejecuta órdenes; varias requieren FMP/Alpaca | No vendorizar el pack (mismo anti-patrón que ECC: duplicados × formato). Destilar selección corta como referencias: journal/data-quality/backtest-expert/position-sizer/discipline-gate |
| `HKUDS/Vibe-Trading` @ `098840e07d2c…`, MIT | App agente de trading completa (pip, MCP/API, paper y live IBKR); sus 87 skills dependen de sus propias tools | Se mantiene el diagnóstico de 2026-11-05 («no hay nada que sincronizar»): no adoptar; a lo sumo herramienta externa vigilada |
| `ccxt/ccxt` @ `05af4d586fe9…`, MIT | Librería de 100+ exchanges (9,16 GB) con 25 `SKILL.md` propios de uso (CLI/MCP oficiales y wallet Binance) | Librería externa vía paquete, nunca vendorizada. Las skills CLI/MCP solo como referencia si se conecta el MCP con versión fijada y sandbox; las de wallet/pagos, fuera del canon |
| `microsoft/qlib` @ `8a1650373148…`, MIT | Plataforma quant/ML de research (factores, backtest, datasets) | Herramienta externa de research; referenciar en `trading`, no vendorizar código |
| `freqtrade/freqtrade` @ `43d87a6a9d30…`, GPL-3.0 | Bot cripto completo (backtest→live, Telegram/webUI) | Herramienta externa aislada si se pide ejecución cripto (dry-run primero, keys fuera del canon); no skill ni vendor |
| `vnpy/vnpy` @ `799f1db7b46e…`, MIT | Framework quant/live orientado a mercados y brokers chinos (docs en chino) | Descartar para este perfil salvo exposición a mercados CN |
| `stefan-jansen/machine-learning-for-trading` @ `626115d92de2…`, MIT | Código del libro «Machine Learning for Trading» (1,3 GB con datos) | Bibliografía externa; no vendorizar |
| `mementum/backtrader` @ `b853d7c90b67…`, GPL-3.0 | Librería de backtesting; último push 2024-08-19 | Descartar: abandonada, GPL y superada |

Conclusión de la revisión: no hay ninguna skill pública nueva «tal cual».
Si se avanza, será con dos routers nuevos (`hacker`, `trading`) al estilo
`web`/`video` — router breve + módulos internos curados + referencias con
procedencia fijada — y dejando frameworks y motores de ejecución fuera del
canon como herramientas externas referenciadas.

## Perfil mínimo y guías web consolidadas (2026-12-14)

Sin pérdida de contenido especializado, plugins ni dependencias. Las guías antes
expuestas como skills públicas independientes se trasladan a `web/references/`:
`advanced-scraping` → `scraping.md` y `chrome-devtools-mcp` →
`chrome-devtools-mcp.md`; `web/SKILL.md` las enruta según el encargo. La guía de
scraping se ajusta para no recomendar evasión de autenticación, controles
anti-bot ni bloqueos. Su procedencia/licencia upstream no se pudo verificar; no
se reivindica autoría ni se actualiza desde una fuente externa. La guía de
Chrome DevTools conserva la referencia upstream Apache-2.0 ya registrada más
abajo.

`core` pasa de 10 a 5: `context7`, `mobile-design`, `security-audit`, `video` y
`web`. `find-skills`, `ship` y `triage` permanecen en el canon y en `all`, pero
se retiran del perfil predeterminado por ser flujos bajo demanda. `last30days`
permanece opcional como investigación reciente transversal; no se fuerza dentro
del router de diseño/desarrollo web. El catálogo público queda en 12; no se
eliminan capacidades.

## Revisión de seis repositorios candidatos (2026-12-14)

Sin skills ni motores externos nuevos; se integran mejoras puntuales en routers
existentes y se registran los descartes:

| Fuente | Resultado |
|---|---|
| `CloudAI-X/threejs-skills` | Duplicado exacto de las 13 referencias MIT ya vendorizadas en `3d-web-designer/references/threejs/` al commit `0e181866f095b5f06d005133876e926515390d95`; no se vuelve a copiar. |
| `AustinZ21/cinematic-skills` | Se fusiona el método de shot planning en `video/references/motion.md`; sin nueva skill, assets ni pipeline pesado. MIT; commit `0e5b3fe575740cd022d9ffdec7b7568684c885a5`. |
| `yt-dlp/yt-dlp` | Herramienta, no skill; ya es dependencia opcional/usada por `analizar-videos`. Sin código/binary/actualizador. Unlicense; commit `66f1f42f88c01399e4e80b415210c89b40ecd2a3`. |
| `bradautomates/claude-video` | Se mantiene el análisis Harnés actual; no se duplican watch/scripts ni se añaden motores. Se añaden límites de evidencia y privacidad a `analizar-videos`. MIT; commit `03ceb42f7fa2c4439aca01752118044baabffb8f`. |
| `JuneYaooo/rea-video` | No confundir con `morluto/rea`, ya integrado para ingeniería inversa de aplicaciones. Se adoptan solo principios de evidencia/incertidumbre en el análisis actual; CLI/plugin/VLM y pipeline de producción quedan fuera. Apache-2.0; commit `d209d14f9bbe7bdced321b2fa5ef58eb7652381c`. |
| `anthropics/skills` → `webapp-testing` | Reconocimiento de UI dinámica y test por estado integrado en el test web existente; helper/script y dependencias fuera por shell inseguro y solapamiento con QA instalado. Apache-2.0; commit `c82f95bc9d46711013adb11f692bcd915f559ce0`. |

Procedencia detallada en `video/references/provenance.md` y
`web/references/provenance.md`. En esa revisión, `core` seguía en 10 y `all`
en 14; el perfil actual se registra arriba.

## skills.sh — revisión de populares relevantes (2026-12-14)

El leaderboard consultado muestra instalaciones agregadas, no una medida de
calidad o encaje. Se cruzó una muestra de las posiciones altas con las capacidades
del catálogo; no se auditó cada skill del directorio.

| Skill / popularidad observada | Encaje con Harnés | Decisión |
|---|---|---|
| `find-skills` (4,8 M), `agent-browser` (2,1 M), `hyperframes` y `hyperframes-cli` (~2 M), `web-design-guidelines` (~988 K), `vercel-react-best-practices` (~993 K), `frontend-design` (1,3 M), `design-mobile-apps` (2 M) | Ya hay descubrimiento, CLI de navegador, HyperFrames, pautas de UI, prácticas React/Next, diseño anti-slop y guía de producto móvil. `design-mobile-apps` es en cambio una skill ligada a la API de Sleek, no una guía general de diseño móvil. | No duplicar; no adoptar la API específica de Sleek. |
| `mattpocock/skills`: `prototype` (1,2 M), `codebase-design` (~1,1 M) | Aportan prototipado desechable para responder una pregunta concreta y criterios de interfaz/seam y módulos profundos, poco explícitos en `engineering`. | Integrados selectivamente en `engineering/references/incremental.md`; `web` los enruta si la duda central es de estado/interacción. Sin skill ni dependencia nueva. Commit fuente MIT `f56ededbf47d58775d2f18985744a6b0b7b06cb9`. |
| `grill-me` (1,7 M), `grill-with-docs` (1,5 M), `handoff` (1,3 M) | El interrogatorio «relentless», la creación automática de ADR/glosario/tickets y el archivo de handoff tienen supuestos de interacción y estado que no encajan con las reglas proporcionales del Harnés y el handoff de Arena. | No incorporar literalmente; para requisitos ambiguos basta una pregunta bloqueante, leyendo primero el repo. |

No se adoptan por ranking solo: la frecuencia de instalación guía qué comparar,
pero la integración exige un hueco real, compatibilidad con las guardrails y
procedencia/licencia verificables.

## Revisión de cuatro fuentes del usuario (2026-12-14)

| Fuente fijada | Procedencia/licencia | Decisión en el Harnés |
|---|---|---|
| [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd/tree/658a9d0ff51e087300d864d8fa3569426337f997) @ `658a9d0ff51e087300d864d8fa3569426337f997` | MIT (`LICENSE`) | Se incorporan solo pautas opt-in de presentación de bajo esfuerzo cognitivo en `instructions/global.md`; no se asume diagnóstico, no se copia la explicación clínica y no se adoptan el plugin ni los hooks. |
| [nidhinjs/prompt-master](https://github.com/nidhinjs/prompt-master/tree/b9f82f6173b93bc6a2663c131262aa49150ca045) @ `b9f82f6173b93bc6a2663c131262aa49150ca045` | MIT (`LICENSE`) | No se integra su colección extensa de plantillas dependientes de herramientas/modelos; las salvaguardas de instrucciones no fiables, secretos y criterios observables ya existen, y no hay un módulo local de creación de prompts que sea un destino natural. |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/c649eb2177f4c0b00537f44ae49584013108ef8e) @ `c649eb2177f4c0b00537f44ae49584013108ef8e` | MIT (`LICENSE`; aviso ya incluido en `skills/web/licenses/marketingskills-MIT.txt`) | Se adapta solo la regla de no retirar ni suavizar una afirmación sin evidencia en `charli-design/references/copy.md` §5: nombrar la brecha, ofrecer alternativa sustentable e indicar qué prueba habilitaría la afirmación original. El resto solapa con el módulo de copy existente. |
| [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem/tree/1c8474f0f4e031e16797887616f64f0c32c9461a) @ `1c8474f0f4e031e16797887616f64f0c32c9461a` | Apache-2.0 (`LICENSE`) y `NOTICE` | No se integra el plugin/software: añade captura automática de actividad mediante hooks, worker, almacenamiento SQLite, observador de IA y opción de sync cloud; analítica anónima está activa por defecto. Requeriría dependencias y cambiaría el modelo de privacidad/memoria. |

Sin skills nuevas, plugins, hooks ni dependencias. Las licencias se verificaron en
los commits fijados; la evaluación es estática y no incluye instalación ni ejecución.

## 3d-web-designer — Three.js r186 y mundos por scroll (2026-12-13)

- `references/threejs/`: `cloudai-x/threejs-skills` @
  `0e181866f095b5f06d005133876e926515390d95` (MIT), trece skills verbatim con
  índice. 422 K instalaciones en skills.sh, 5.176 ★; apuntan a three r186 /
  R3F 9.8 / drei 10.7 con secciones WebGPU-TSL y «Common Mistakes». Hueco
  medido: `3d-web-designer/SKILL.md` (5,4 KB) no tenía API, shaders,
  postprocesado, luces, texturas ni rendimiento.
- `references/scroll-worlds/`: `MengTo/Skills` @
  `cca600cf28d1787f155074d1e623317a72bfe113` (MIT), solo
  `build-threejs-scroll-worlds` (texto y `scroll-conductor.js`; sin demo).
  Método de mundo 3D persistente conducido por scroll; 3,2 K instalaciones,
  encaje directo con el perfil (portafolio scroll-driven). El resto del repo
  (301 skills, 141 MB, presets de estilo, juegos, media) queda fuera por
  decisión del operador; detalle en `knowledge/decisions.md`.

`web` enruta a ambos desde las filas 3D y scroll-film. Sin skill pública ni
módulo interno nuevo; `core` 10 / `all` 14. Procedencia completa en
`web/references/provenance.md`.

## web-animation — referencia oficial GSAP (2026-12-13)

`greensock/gsap-skills` @ `aed9cfd3277740755f6bfc1155c7aa645403b760`
(2026-04-21, MIT): las ocho skills oficiales de GreenSock (`gsap-core`,
`gsap-timeline`, `gsap-scrolltrigger`, `gsap-plugins`, `gsap-utils`,
`gsap-react`, `gsap-performance`, `gsap-frameworks`) copiadas **verbatim** en
`web-animation/references/gsap/` con índice propio y licencia. `web-animation`
enruta a la referencia concreta; su resumen de GSAP (~30 líneas) se conserva.
Sin skill pública ni módulo interno nuevo, sin scripts ni red. Detonante: el
estudio de skills populares del 2026-12-13 (`knowledge/decisions.md`).

## web — Web Interface Guidelines, agent-browser y growth (2026-12-13)

- `references/interface-guidelines.md`: `vercel-labs/agent-skills` @
  `18e8440f8e9eebe072fe1617bf19af957e942a97`, skill `web-design-guidelines`
  v1.1.0, `references/command.md` con cuerpo verbatim tras una cabecera de
  procedencia y erratas (SHA-256 del cuerpo `d246b026…` verificado;
  MIT declarada en README upstream, `web/licenses/vercel-agent-skills-MIT.txt`).
  Sustituye la fila «Auditoría de accesibilidad/visual» del router: 104 reglas
  de corrección de interfaz con salida `archivo:línea`.
- `references/agent-browser.md`: cuerpo de `skill-data/core/SKILL.md` del
  paquete npm `agent-browser@0.45.0` (vercel-labs, Apache-2.0,
  `web/licenses/agent-browser-Apache-2.0.txt`). Herramienta opcional: el test
  de entorno la detecta; Harnés nunca la instala. `chrome-devtools-mcp`
  documenta el reparto (interacción y QA → CLI; red, rendimiento, consola →
  MCP).
- `references/growth/`: `coreyhaines31/marketingskills` @
  `64d38bd2457a813a7c8db1f2f7d0a0cd87bdecb1` (MIT,
  `web/licenses/marketingskills-MIT.txt`), módulos `seo-audit`, `schema`,
  `cro` y `analytics` verbatim (`SKILL.md` → `README.md`, `references/`
  intactas; sin `evals/`; único script `cro/scripts/screen-counts.mjs`, Node
  offline). Fila nueva del router para SEO, JSON-LD, CRO y analítica. Los otros
  69 módulos del pack quedan fuera.

Detalle y SHA en `web/references/provenance.md`. `core` y `all` sin cambios.

## security-audit — revisión diferencial, fp-check y cadena de suministro (2026-12-13)

`trailofbits/skills` @ `c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5` (2026-12-10),
licencia **CC BY-SA 4.0**: `differential-review`, `fp-check` y
`supply-chain-risk-auditor` en `security-audit/references/trailofbits/` (texto
verbatim; `SKILL.md` → `README.md`, `{baseDir}/` → rutas relativas y, solo en
ese README, `uv run` → `python3`; los docstrings de `collect.py` y `render.py`
conservan `uv run` upstream, pero los scripts corren con `python3` al ser solo
biblioteca estándar; sin `agents/openai.yaml`, logotipo, tests ni `uv.lock`). Esa carpeta
y sus derivados conservan CC BY-SA 4.0 con atribución; el motor `nfaudit` sigue
MIT. Integración: alcance «un diff/PR» → revisión diferencial; todo `suspected`
pasa por `fp-check` antes del informe; el auditor de cadena de suministro es
**opt-in con red** (OSV, deps.dev, npm, PyPI, GitHub, scorecard) y nunca corre
sin autorización. Scripts stdlib-only (Python ≥ 3.11), no ejecutados en la
integración (revisión estática). El `README.md` de la carpeta fija las reglas
del canon que prevalecen (sin `checkout` ni informes dentro del repo auditado,
sin subagentes del plugin) y las erratas upstream detectadas en la revisión.

## react-next — módulo interno de web (2026-12-12)

`vercel-labs/agent-skills` @ `18e8440f8e9eebe072fe1617bf19af957e942a97`:
se copian **verbatim** las 70 reglas de `react-best-practices` y las 8 de
`composition-patterns`. Se descartan `_sections.md`, `_template.md` y
`REFERENCE.md` (concatenaba las mismas 70 reglas en 112 KB). El `SKILL.md` es
adaptación propia en español: prioridades por impacto, flujo de medición,
convivencia con `web` y advertencias Next 16 / React 19. **Módulo interno**
(`internal_skills`), igual que `web-animation`: no se enlaza como skill pública
ni entra en `core`/`all`; `web` lo enruta como `react-next/SKILL.md`. **Licencia:
MIT declarada solo en el README (L216); el repo no incluye `LICENSE`**,
registrado en `react-next/licenses/vercel-agent-skills-MIT.txt`. Sin scripts,
dependencias ni telemetría; las menciones a «Analytics» son ejemplos de código.
Límites y procedencia en `react-next/references/provenance.md`.


## prisma — Prisma ORM 6 (2026-12-12; retirada 2026-12-13)

Adoptada desde `prisma/skills` @ `4d24bca610f6abe794a3f973c906d1fa0526a366`
(MIT con `LICENSE`): tres referencias verbatim de `prisma-client-api` más
`SKILL.md`, `version-differences.md` y `upgrade-6-to-7.md` propios para Prisma
6.x. **Eliminada del canon el 2026-12-13 por decisión del operador** tras la
revisión general: había entrado en `core` sin fallo registrado que la trajera
(trinquete) y nació acoplada a un proyecto concreto; lo específico de un
proyecto (versión de Prisma, scripts de `package.json`) pertenece al
`AGENTS.md` de ese proyecto, y la documentación versionada de Prisma la da
`context7` bajo demanda. El contenido queda en el historial de Git
(`e98985e`, `skills/prisma/`); ver «Retiradas y dormidas».

## Motion review en web (2026-12-12)

`emilkowalski/skills` → `review-animations` @
`8191efe18fc813cc77854c0b7dc10960d18130fa` (MIT con `LICENSE`):
`STANDARDS.md` se copia verbatim como `web/references/motion-standards.md` y el
`SKILL.md` se adapta a `web/references/review-animations.md` (sin frontmatter de
skill, enlace corregido y sin el módulo externo `choreograph`). No crea skill
pública ni cambia perfiles: es referencia de `web`, que sigue siendo la entrada
única. Diagnóstico read-only; `web-animation` sigue produciendo motion. Sin
scripts ni red. Detalle en `web/references/provenance.md`.


## reverse-any-video — módulo interno de video (2026-12-04)

Reconstrucción de un fichero de vídeo como proyecto HyperFrames editable con
verificación fotograma a fotograma. Vendido de **`heygen-com/hyperframes`** @
`748d1251be1655de174b655a0508ebba77a26461` (inspeccionado también `f1d0353`
el mismo día; Apache-2.0, `LICENSE-upstream` copiado del `LICENSE` del repo en
ese commit). Archivos: `SKILL.md` (adaptado) y `references/{start,match,people,animated}.md`
(con banner de procedencia). Sin cambios de perfiles: no es skill pública
(17/13 intactos) y el router `video` sigue siendo la entrada única.

Adaptaciones respecto a upstream: (1) telemetría `events`/usage notes
**opt-in explícito** (por defecto no se envía); (2) puertas en orden — CLI
vendorizado sin `measure`/`diff`/`reverse` → detener e informar, plan Pro con
upgrade solo humano y `billing` jamás ejecutado, sesión iniciada por el
humano; (3) cada envío a HeyGen/cloud requiere autorización por caso con
coste y privacidad informados; (4) sin auto-actualización del CLI
(`--cli-version latest` queda bloqueado por la política del módulo).

Límites: sin ejecución real del flujo completo. **Corrección (mismo día,
2026-12-04):** el binario no está vendorizado — el launcher standalone
resuelve npm `hyperframes@>=0.9.68`; verificado con tarball y `--help` en
vivo que `0.10.13` (publicado ese día) **sí incluye** `reverse start`,
`measure *` y `diff`, así que actualizar la familia no es prerrequisito de
los comandos (la documentación vendorizada `79e43a3` no los documenta; el
router autorizado es este módulo). Quedan sin verificar: Pro/HeyGen, sesión,
cloud render y costes. Popularidad no implica seguridad; el `npx skills add`
de upstream no se usa nunca.

## Unslop — integración selectiva en web (2026-12-01)

`web/references/polish-existing.md` adapta decisión de alcance, ficha de dirección
y revisión por capas de **Unslop**, por **Damir Sokolovsky (@heydamir)**,
`heydamir/unslop` @ `620163eedb3529d9cd23a3994ed8d287d06f760d` (CC BY 4.0,
licencia consultada el 2026-12-01). Crédito y cambios en la propia guía; licencia
en `web/licenses/unslop-CC-BY-4.0.txt`; hashes fuente/locales en
`web/references/unslop-provenance.json`. Procedencia detallada en
`web/references/provenance.md`. Modos diagnóstico, conservar, retoque y rediseño;
marca y alcance prevalecen sobre preferencias estéticas. No se incorpora otra
skill, plugin, script, imagen, servicio o motor de vídeo; sin cambios de perfiles.
Pruebas locales de distribución/integridad, no evidencia de mejora de agentes.

## Pixel art — selección interna de vídeo (2026-12-01)

Se amplía `video` sin otra skill pública ni cambios de perfiles. Selección MIT
verbatim de `patch-gg/pixelfx` @ `5294518ce7c72e48b6100a744596e0acf57f2826`:
core local, tres efectos (`fire/campfire`, `weather/snow`,
`transitions/pixel-dissolve`), helpers y PNG writer. Licencia/avisos consultados
el 2026-12-01 en `video/scripts/pixelfx/vendor/{LICENSE,NOTICE.md}`;
inventario y hashes SHA-256 en `video/scripts/pixelfx/upstream.json`.
Exportador propio limitado a esos efectos: secuencias PNG sin dependencias npm;
MP4/GIF opt-in con FFmpeg ya instalado. Guía `video/references/pixel-art.md` y
procedencia detallada en `video/references/provenance.md`. Sin galería, fuente
Patch Pixel, instaladores, publicación, LifeOS ni configuración del HOME.
Pruebas PNG deterministas y validación de parámetros/rutas; MP4/GIF pendientes
de comprobación real en entornos sin FFmpeg. No equivale a generar un film completo.

## Ingeniería — integración selectiva candidata (2026-12-01; dormida desde 2026-12-08)

**2026-12-08:** dormida (`_DORMIDA.md`), fuera de `core` y `all`, por el ritual de
actualización de modelo: entró sin fallo registrado, contra el ratchet del
2026-11-05, y la decisión predefinida de su protocolo conserva el canon sin ella
mientras no haya mejora medida. Se reactiva solo con el A/B
(`knowledge/engineering-evaluation.md`); el export construye la variante B
activándola. Texto original de la integración:

`engineering` fue una única skill pública en `core` y `all`, con referencias bajo
demanda para TDD, depuración, implementación incremental y revisión, adaptadas de
`addyosmani/agent-skills` @ `e997ac5b9a74eab332d5e9793bb38a38c8cfdd74` (MIT).
Verificación y criterios de evaluación adaptados de `affaan-m/ECC` (antes
Everything Claude Code) @ `4adeee6732a12d1540f49a4d50a38ce8c97f9a53` (MIT).
Avisos en `engineering/licenses/`; alcance y archivos fuente en
`engineering/references/provenance.md`. Sin plugins, dependencias, hooks,
commits automáticos, cambios de rama ni memoria de sesiones. Complementa los
routers y flujos existentes, sin sustituirlos. Tres casos sintéticos propios y
protocolo A/B en `knowledge/engineering-evaluation.md`; pruebas locales de graders
no demuestran mejora de agentes. A/B real pendiente; no se afirma promoción empírica.

## HTML Demo — integración selectiva

`html-demo` es módulo interno de `web`, también consultable por `video` para demos de interfaz. Procede de `MengTo/Skills` @ `05043c3b37d20a6943762fc219a7797c214b8bb0`, MIT; archivos incluidos, licencia y límites en `web/references/provenance.md`. Una demo HTML recreada no es una captura real ni una sesión en vivo. `video/references/website-demo.md` guía el recorrido real de una URL, la captura opcional y la adaptación a vídeo. No se instalan dependencias ni se añade otra skill pública.

## Adopciones propias

| Skill | Fuente / commit | Licencia | Comportamiento justificado |
|---|---|---|---|
| `charli-design` (módulo `design/` de `web`) | Fusión propia (2026-10-31): taste-skill (Leonxlnx @ `12af471f`) + Impeccable (pbakaus, derivado vendored) | MIT de taste (`LICENSE-upstream`); el upstream actual de Impeccable declara Apache-2.0, pero no se verificó la versión exacta vendorizada | Núcleo anti-slop: dirección de arte, bibliotecas de paletas/tipo, leyes de pulido (tipografía, OKLCH, motion físico) y verificación en navegador. |
| `find-skills` | vercel-labs/skills @ `57217cf86ba38148a57af9e90d14a4c049558330` (HEAD 2026-11-17; antes `92a9a34a`) | MIT (`skills/find-skills/LICENSE-upstream`) | Descubrir skills a demanda. Se conserva la adaptación Harnes que bloquea auto-confirmación e instalación global recomendadas por upstream. |

**Partición local de `charli-design` (2026-12-30):** `references/app-screens.md` queda como índice de siete partes (overview, run, shell/canvas, KPIs/charts, tables/forms, style/states y mobile/final rules). Se conservan las reglas, medidas, opciones y enlaces; las ediciones locales se limitan al índice, las cabeceras, el enrutado y las correcciones de referencias cruzadas. Procedencia y re-aplicación tras sync: `skills/charli-design/references/provenance.md`.

## Video unificado (2026-11-10)

`video` es la entrada única en ambos perfiles. Enruta edición, reels, análisis y
motion; consulta bajo demanda los 12 módulos HyperFrames, `video-use`,
`analizar-videos` y `brag` como referencias internas. Ninguno se expone por
separado mediante sync. La integración incorpora principios seleccionados de
Bang Motion y Huashu y un pequeño generador local de SVG inspirado por la idea
procedimental de Claude Drawing; no incluye los repos completos ni sus assets.
Commits, alcance y licencias: `video/references/provenance.md`. El router limita
instalaciones, actualización automática, servicios externos y marca de agua.
Se requiere verificar en cada proyecto las herramientas, derechos y resultados.

## Video unificado — ampliación (2026-11-15)

Se mantiene `video` como única skill de vídeo (14 en `core`; entrada única). Se
añaden cuatro referencias compactas bajo demanda: `beat-sync.md` (método de
cortar al ritmo adaptado de `video-shotcraft` @ `6700db2b`, Apache-2.0),
`sfx-sourcing.md` (especificación de cues y aprovisionamiento externo con
licencia CC0/BY; sin código vendorizado), `preflight-test.md` (test previo:
brief + entorno + render probe) y `lemo-opuscar.md` (puntero externo, sin
copiar docs CC BY-NC). `motion.md` gana una nota 3D/WebGL (adapter three del
canon; three.js MIT v0.187.0 no vendorizado; R3F descartado por alcance).
Ningún servicio, dependencia ni audio nuevo se instala; nada se registró como
skill pública. Procedencia y licencias: `video/references/provenance.md`.

## Video unificado — réplica de motion (2026-11-22)

Se amplía la única entrada `video` con `references/reverse-animation.md` y
herramientas locales vendorizadas desde `NiazMorshed2007/reanimate` @
`3f7a55a2986a84ca2173e86ee9127eefe31d046d` (MIT): captura DOM/canvas/WebGL,
extracción de fotogramas, ajuste de easing, comparación por fotograma y hojas
etiquetadas. Orientado a reconstrucción de animación de referencia con
especificación y evidencia; no sustituye los flujos existentes de creación,
edición o promo. El setup es optativo y protegido por confirmación de permiso;
no se instalaron dependencias al integrar. Ninguna nueva skill pública ni
cambio de perfiles. Procedencia, límites de revisión y aviso MIT:
`video/references/provenance.md` y `video/licenses/reanimate-MIT.txt`.

## Web unificada (2026-11-15)

`web` es la entrada única en `core` y `all` para diseño y desarrollo web.
**No mueve directorios**: `charli-design`, `web-animation`, `3d-web-designer`
y `scroll-film-studio` pasan a ser módulos internos del canon (como los de
vídeo) y se enlazan solo vía el router `web`. Añade `web/references/preflight-test.md`
(test previo web: tipo/estilo, stack, marca, a11y, performance, probe).
`web-animation` incorpora `references/platform/`: 16 guías verbatim de Modern
Web Guidance (Google Chrome, Apache-2.0, `GoogleChrome/modern-web-guidance` @
`64a6d708`, corpus `modern-web-guidance@1.0.1`) de motion nativo Baseline; el
resto del corpus no está incluido ni se consulta sin autorización. Provenance:
`web/references/provenance.md`. `chrome-devtools-mcp` (referencia de inventario/configuración contrastada con Apache-2.0 upstream @ `ab911a6dd71ed4960c1c679f831c7b5607bc5505`, 2026-11-21) y `context7` se mantienen
fuera de la fusión (MCP/transversal, no conocimiento de construcción).

## Stack HyperFrames — módulos internos (12)

Instaladas vía CLI de skills en su adopción histórica (`~/.agents/.skill-lock.json`, v3); upstream `heygen-com/hyperframes`, plugin `core-skills`. Versiones iniciales registradas entre 2026-09-29 y 2026-10-05. El 2026-11-22 se actualizaron por archivo las referencias comunes verificadas contra HEAD `79e43a33a87dc3b178c7969c6ceaae7efd33b8b4` (Apache-2.0; aviso en `skills/hyperframes/LICENSE-upstream`): docs de CLI/registry, referencias de media y port Remotion, launcher y pruebas. Se retuvieron los routers Harnes, módulos y referencias locales que upstream retiró o reestructuró. El launcher añade la política Harnes: no instalar skills, ejecutar npm fuera del proyecto y bloquear subcomandos de gestión de skills.

| Skill | Rol |
|---|---|
| `hyperframes` | Router upstream consultado para composiciones HyperFrames; `video` tiene prioridad |
| `hyperframes-core` | Contrato de composición HTML + timing |
| `hyperframes-cli` | init / check / preview / render / publish |
| `hyperframes-animation` | Motion atómico, blueprints, runtimes |
| `hyperframes-audio` | Mezcla, ducking, efectos, buses |
| `hyperframes-creative` | Dirección creativa, paletas, narración, beats |
| `hyperframes-keyframes` | Zooms, reframes, máscaras, morph |
| `hyperframes-registry` | Bloques y componentes del registro |
| `hyperframes-studio` | Flujo de trabajo en Studio |
| `media-use` | BGM, SFX, TTS, voz, LUTs, captions |
| `general-video` | Composiciones libres y montajes |
| `remotion-to-hyperframes` | Port de Remotion (solo ese caso) |

## Herramientas con upstream declarado (6)

| Skill | Fuente | Licencia |
|---|---|---|
| `web-animation` (`references/platform/`) | GoogleChrome/modern-web-guidance @ `64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65` (v1.0.1; antes `4dd968349e54ca45a05dd5c818fb035c9054b022`, v1.0.0) | Apache-2.0 (`web-animation/references/platform/LICENSE-modern-web-guidance.txt`); selección fija de 16 guías; dos guías sustituidas verbatim el 2026-11-22; solo motion/scroll/transitions |
| `brag` | latent-spaces/brag @ `06379432a9243c951dfcc051153be18d2d261044` (HEAD observado 2026-11-22; actualización selectiva desde base declarada `fd7de7e418334876b3ea4e9258231a66a2c2a38d`) | MIT para código (`LICENSE.upstream`); música Sascha Ende CC BY 4.0, atribución “Music: Sascha Ende, ende.app (CC BY 4.0)” según upstream README. Cambios funcionales seleccionados portados sin sobrescribir adaptación Harnés. |
| `last30days` | mvanhorn/last30days-skill @ `e63f8e8732f1b934449b363f211b3654531b8ef2` (v4.5.0, HEAD 2026-11-21) | MIT (`skills/last30days/LICENSE-upstream`) | Guía Harnes compacta y segura; el motor upstream no se vendoriza y no se afirma que sus capacidades estén disponibles. Hash del material histórico previo no verificado. |
| `reverse-engineer-anything` | morluto/rea @ `e726f89bcb5d07af5699301856454aff9416d482` (HEAD 2026-11-22) | MIT (`skills/reverse-engineer-anything/LICENSE-upstream`) | Skills y referencias sincronizados al upstream actual; usar solo herramientas anunciadas por la conexión. **Reestructuración local (2026-12-30):** el catálogo «Route the target first» (~35 K, ~57 objetivos) se movió verbatim a `references/target-routing.md` y el router deja una tabla de enrutado; el cuerpo baja de 48.499 a 17.230 caracteres en la reestructuración inicial para entrar en el cupo de compactación (~5.000 tokens). La partición posterior divide `native-and-artifacts.md` en 9 partes y `desktop-build.md` en 6, conservando reglas, opciones y enlaces; el cuerpo actual del router mide 18.429 caracteres (~4.607 tokens por chars/4). Edición local sobre el sync verbatim: **re-aplicar tras cada sync** (ver `provenance.md`). |
| `video-use` | `browser-use/video-use` @ `43cfc566833548093455c9d4a46bd69913b7e552` (HEAD 2026-10-08) | MIT (`skills/video-use/LICENSE-upstream`); scripts locales adicionales no verificados | Se portaron reglas de privacidad y seguridad del upstream. El árbol local y sus scripts no coinciden con el checkout actual; no se reemplazaron. |
| `security-audit` | Fusión 2026-11-05: checklist de 19 puntos propio + motor `nfaudit` de notfound404es/notfound-security-audit @ `c5d7c0e` | MIT (`LICENSE-upstream`) |

**`security-audit` — qué se fusionó:** se conserva el checklist propio de 19 puntos (P1–P19) y `scripts/audit.py` y `scripts/history_scan.py` (historial de git; el motor externo no lo cubre). Se incorporó el escáner `nfaudit` (stack, dependencias, patrones de inyección, configs, Docker, CI, runtimes), su base de reglas (`rules/`, 40 KB), los avisos locales (`data/`), las tres referencias (`references/`) y su licencia. Auditoría del código antes de adoptarlo: stdlib puro, sin `eval`/`exec`/`pickle`; red solo a `api.osv.dev` (opt-in `--osv`) y una petición GET a un dominio del usuario (opt-in `headers`). No se adoptó ninguna otra skill de los repos evaluados.

`craft-anything` (`storytold/craft-anything` @ `2e7dfa5e`): **documentada, no adoptada ni instalada**. Alternativa opt-in a REA para rebuild+check (webs/apps/juegos, ~320 tools CLI+MCP, MIT OR Apache-2.0, **early alpha**); puntero en `reverse-engineer-anything/SKILL.md`, inventario opcional en `config/mcp.json`, estado `no verificado` en `knowledge/mcps.md`. No se vendoriza; no se modifica ninguna config MCP. **Enmienda 2026-12-27**: revisado @ `fa670de…` (`v0.7.0`); se detectó que el puntero citado se había perdido al sincronizar la skill REA verbatim desde upstream (0 hits). Se restaura como apéndice local marcado en `SKILL.md` (+ nota en su `provenance.md` para re-añadirlo tras cada sync) y se añade `reverse-engineer-anything/references/clean-room-rebuild.md`, destilación propia (MIT OR Apache-2.0) del protocolo clean-room con separación de roles observador/constructor y del bucle rebuild→check con permisos por tipo de acción del constructor. El motor sigue sin instalarse, registrarse ni verificarse; `knowledge/mcps.md`/`config/mcp.json` quedan en `v0.7.0`, early alpha.

## Stack base heredado (11 skills + 2 guías web; cavecrew retirada; 1 dormida)

Procedencia revisada el 2026-12-25 (ver «Revisión 2027»): `web-animation` y `video-use` tienen upstream declarado en la tabla anterior; `caveman` y `context7` tienen upstream público compatible identificado sin pin cerrado (verificar el diff antes de tocarlas); `3d-web-designer`, `analizar-videos`, `mobile-design`, `scroll-film-studio`, `ship` y `triage` no muestran upstream localizado en el árbol y se tratan como autoría propia hasta evidencia contraria. **Antes de modificar una, registrar su fuente.** `3d-web-designer` y `scroll-film-studio` se conservan como módulos internos de `web` (ver "Web unificada").

**`no-mistakes` fijada el 2026-12-30:** base `kunchenguid/no-mistakes` @ `6b4a55b9dc9552589243f8129202b9ec220047f0` (2026-09-23, MIT, `LICENSE-upstream`), con `user-invocable: true` eliminado a propósito y reestructuración local a `references/ask-user-and-state.md` (cuerpo 27.759 → 17.784 chars). Ver `skills/no-mistakes/provenance.md`. Deriva de upstream registrada: HEAD `e3df839…` (2026-12-29) con contenido nuevo **no adoptado** (regla del oráculo independiente, `--intent` enriquecido, `user-invocable`).

`3d-web-designer`, `analizar-videos`, `caveman`, `context7`, `mobile-design`, `no-mistakes`, `scroll-film-studio`, `ship`, `triage`, `video-use`, `web-animation`.

Las guías `advanced-scraping` y `chrome-devtools-mcp` se preservan bajo
`web/references/`; ya no son skills independientes. Véase «Perfil mínimo y guías
web consolidadas».

## Retiradas y dormidas

| Fecha | Skill(s) | Razón |
|---|---|---|
| 2026-12-25 | `hacker` (eliminada) | Decisión del operador: el hacking es solo hobby y no necesita ruta en el canon; además, sus wordlists vendorizadas (subset de PayloadsAllTheThings @ `22a2a5f0a3016efd5ecf83d77512d5db2d01ce0a`, 114 ficheros) disparaban Windows Defender y el escáner del navegador en cada descarga del zip en un PC nuevo — falso positivo verificado por inventario (sin ejecutables ni código ofuscado), pero ruido contrario a la portabilidad. Lo defensivo permanece en `security-audit` (core). Contenido recuperable del historial git y del upstream pineado. |
| 2026-12-13 | `prisma` (eliminada) | Decisión del operador tras la revisión general del 12-13: entró en `core` el 12-12 sin fallo registrado, acoplada a un proyecto concreto; la referencia versionada de Prisma la cubre `context7` bajo demanda y lo específico de cada proyecto va en su `AGENTS.md`. Contenido en el historial (`e98985e`). |
| 2026-12-08 | `engineering` (dormida, no borrada) | Ritual de actualización de modelo: candidata sin fallo registrado ni A/B ejecutado; su contenido es práctica general que los modelos actuales traen de serie y lo específico del harnés ya está en `global.md` y `charli-review`. Reactivable solo vía A/B. |
| 2026-12-08 → 2026-12-25 | `git-advanced-workflows`, `github-integration` (dormidas y retiradas) | Tutorial de Git y chuleta de `gh` genéricos, sin upstream verificado ni preferencia propia; la primera remite a recursos inexistentes y enseña `reset --hard`, `git add .` y force-push que el harnés pone en `deny`. Dormidas el 2026-12-08 con borrado propuesto; eliminadas el 2026-12-25 tras la revisión 2027. Siguen en el historial git. |
| 2026-11-10 | `cavecrew` | Retirada a petición del usuario: solapa parcialmente con la compresión de `caveman`; no era idéntica, ya que se centraba en delegar a tres subagentes que faltaban. Estaba dormida. |
| 2026-11-05 | 47 skills de `.kilocode` (30 exclusivas) | Eliminación completa de Kilocode por decisión del operador. 12 de esas 30 eran junctions colgantes a `~/.agents/skills` (ya inexistentes). Backup: `Documents\Backups\kilocode-backup-20261105.zip` (5,5 MB, 704 entradas). |
| 2026-10-31 | `ui-ux-pro-max`, `web-design-pipeline`, `web-design-strategist`, `shadcn`, `material-3`, `ui-stack-recipes`, `headroom` | Dormidas sin uso; absorbidas por `charli-design` + docs. |
| 2026-10-31 | `design-taste-frontend`, `frontend-polish` | Fusión en `charli-design`. |

## Procedencia y cuarentena

Cada skill adoptada debe registrar: fuente y URL, commit/tag o versión exacta,
licencia (archivo y fecha de consulta), archivos o directorios vendorizados,
hash de la copia local si se modificó, dependencias y comandos que ejecuta. Lo
que no se haya verificado se marca **desconocido**; no se deduce del README ni de
la licencia del repo anfitrión.

Antes de usar material dudoso: aíslalo, no lo sincronices a perfiles ni lo
redistribuyas, revisa scripts y binarios, y pide autorización. Una licencia de
código no cubre automáticamente fuentes, música, imágenes, marcas ni datos de
terceros. Para retirar una skill, elimina su directorio del canon, actualiza
`targets.json`, este registro y las referencias, y ejecuta `sync` y `doctor`;
los enlaces inventariados se retiran, pero copias ajenas pueden permanecer.

## Notas de mantenimiento

- **Bug de vendoreo corregido (2026-11-05):** 18 skills del árbol de OpenCode tenían una copia anidada de sí mismas (`skill/skill/`), duplicando su peso. El canon se reconstruyó sin anidados y `doctor.ps1` falla si reaparecen.
- **`brag`:** la música de Sascha Ende se documenta como CC BY 4.0, con atribución obligatoria según `skills/brag/assets/music/README.md`; la licencia de la música es independiente de la MIT del código. Pesaba 31,6 MB por la copia anidada; quedó en 15,8 MB. Los MP3 de `assets/music` se conservan porque son parte real de la skill (BGM del vídeo de lanzamiento). Si el repo crece demasiado, el siguiente paso es Git LFS, no borrar la música.
- **Diferidas:** `security-audit` de Cloudflare ya está instalada; se reevalúa en el primer proyecto cliente. `browser-testing-with-devtools` y `frontend-ui-engineering` (addyosmani) siguen en la lista de candidatas.
