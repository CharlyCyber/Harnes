# Registro de Decisiones

## 2026-12-30 — Marca única y cuestionario obligatorio

- **Encargo:** eliminar el alias del operador, dejar **Charli AI** como única marca y exigir un cuestionario siempre antes de cualquier trabajo.
- **Cambio:** `knowledge/identity.md` ya no incluye alias ni la marca personal `CHARLI`; `instructions/global.md` exige un cuestionario numerado antes de cualquier tarea o cambio, incluso para fixes, tareas claras o una petición de «sin preguntas».
- **Precedencia:** esta decisión sustituye la excepción de la entrada del 2026-12-13 que permitía omitir el interrogatorio con «sin preguntas». La entrada histórica se conserva; las URLs de `CharlyCyber` se mantienen como identificadores de repositorio, no como alias de identidad. `[Certain]`

## 2026-12-30 — Partición local de `app-screens`, native/artifacts y `desktop-build`

- **Encargo:** completar la partición de las tres referencias gigantes, corregir las referencias cruzadas y dejar las ediciones locales trazables. `[Certain]`
- **Acción:** `charli-design/references/app-screens.md` queda como índice de **7 partes**; `reverse-engineer-anything/references/native-and-artifacts.md`, de **9**; y `desktop-build.md`, de **6**. Se actualizan routers, assets, scripts, prompts y enlaces a la parte correspondiente. `[Certain]`
- **Conservación:** se conservan las reglas, medidas, opciones, límites, proveedores y enlaces del origen; los cambios de cuerpo se limitan a cabeceras/índices y correcciones de referencia. No se perdió ningún objetivo ni herramienta de REA. `[Certain]`
- **Medición:** el cuerpo actual de `reverse-engineer-anything/SKILL.md` es **18.429 chars (~4.607 tokens por chars/4)**, dentro del cupo de ~5.000 tokens según esa estimación. Las cifras de H1 (17.230 chars) son la medición de la reestructuración inicial, no el tamaño actual. `[Certain]`
- **Procedencia y límites:** son ediciones locales sobre las fuentes vendorizadas; deben re-aplicarse tras cada sync upstream y están registradas en los `provenance.md` correspondientes. No se ejecutó A/B con modelos. `[Certain]`

## 2026-12-30 — Seguimiento: `no-mistakes` fijada a su base upstream y reestructurada

- **Encargo:** «si recomiendas ejecutar lo pendiente hazlo». Se ejecuta lo que es
  posible en este sandbox; se deja constancia de lo que no. `[Certain]`
- **Verificación previa (la regla del REGISTRO):** la copia canónica de
  `no-mistakes` es `kunchenguid/no-mistakes` @ **`6b4a55b9dc9552589243f8129202b9ec220047f0`**
  (2026-09-23, `SKILL.md` de 28.153 bytes) **menos la línea `user-invocable:
  true`**, eliminada a propósito. Antes estaba «sin pin cerrado». `[Certain]`
- **Reestructuración:** el cuerpo (27.759 chars, ~6.939 tokens) superaba el cupo de
  compactación (~5.000 tokens). Se movieron a
  `skills/no-mistakes/references/ask-user-and-state.md` las secciones «Escalate
  `ask-user` findings», «Inspecting state», «Reading the output» y los bloques de
  custodia/`branch_sync` y del monitor de CI. `SKILL.md` conserva un resumen y un
  puntero. Cuerpo: **17.784 chars (~4.446 tokens)**. Ninguna regla perdida. `[Certain]`
- **Procedencia:** nuevo `skills/no-mistakes/provenance.md` y `LICENSE-upstream`
  (MIT). `REGISTRO.md` pasa de «sin pin» a la base fijada. `[Certain]`
- **Deriva registrada y no adoptada:** HEAD `e3df839d43b04122fcdddf32748158ec818e5e3c`
  (2026-12-29, 39.523 bytes) aporta regla del oráculo independiente, `--intent`
  enriquecido y `user-invocable`. Cambio de contenido que merece su propia
  revisión, no un efecto colateral de la reestructuración. `[Certain]`
- **No ejecutado:** el A/B de `engineering` (requiere cliente autenticado y modelo;
  el protocolo lo prohíbe desde esta sesión) y el escáner externo de skills
  (requiere Python ≥3.12; el sandbox tiene 3.11). `[Certain]`

## 2026-12-30 — Revisión de calidad general: el catálogo de REA sale del router y `allowed-tools` deja de pre-aprobar `Bash`

- **Encargo:** analizar el harnés entero y validarlo contra foros, noticias y
  spec. Informe en `knowledge/review-2026-12-30-calidad-general.md`. Análisis
  estático; **ningún A/B ejecutado**. `[Certain]`
- **H1 — `reverse-engineer-anything` reestructurada.** El cuerpo era 48.499 chars
  (12.124 tokens, 691 líneas): superaba 2,4× el cupo de compactación de Claude
  Code (~5.000 tokens por skill) y la spec (<5.000 tokens, <500 líneas). El
  catálogo «Route the target first» (~34.940 chars, ~57 objetivos con opciones
  de `detail`/`format`/`hash`, paginación, límites y proveedores) era material
  de referencia, no procedimiento. Se movió verbatim a
  `references/target-routing.md`; el router se queda con una tabla de 28 filas y
  un puntero. Cuerpo: **17.230 chars (~4.307 tokens)**. Ningún objetivo ni
  herramienta perdida. `[Certain]`
- **Riesgo asumido:** la skill es un sync verbatim de `morluto/rea` @ `e726f89…`
  (v63, MIT); la reestructuración es local y **debe re-aplicarse tras cada sync
  upstream**, anotado en `SKILL.md` («Local restructure») y en `provenance.md`.
  Es la misma pauta que ya seguía la adición de craft-anything. `[Certain]`
- **`no-mistakes` no se tocó:** 6.939 tokens, pero el REGISTRO lo marca como
  upstream sin pin y manda «verificar el diff antes de tocarla». Recomendación:
  fijar commit, verificar diff y aplicar el mismo patrón. `[Certain]`
- **H3 — `mobile-design` sin `allowed-tools`.** Pre-aprobaba `Read, Glob, Grep,
  Bash`; el campo es experimental, difiere por producto y GitHub desaconseja
  pre-aprobar shell. Se elimina la línea. `[Certain]`
- **H5 — conformidad y deriva.** `trader-risk` pasa de 1.039 a 1.017 caracteres
  de descripción (spec: ≤1.024); `decisions.md` y `REGISTRO.md` corrigen el
  conteo de 79 a 82 tests. `[Certain]`
- **No tocado:** descripciones del catálogo (índice `core` en 594 tokens),
  referencias gigantes, `compatibility.md`, estructura de `no-mistakes`. `[Certain]`

## 2026-12-30 — Corrección del adelgazado: vuelven al router cuatro reglas comportamentales y el puntero de scroll 3D

- **Hallazgo:** la poda de `web`/`video` (PR #44) retiró reglas que no estaban
  duplicadas en ningún módulo: «no impongas cambios de stack, color, tipografía
  ni decisiones de marca» y «no impongas prohibiciones universales a recursos
  justificados por la marca» (`web`), y «no confundas una promo de un sitio con
  cambios al sitio» y «no impongas tres propuestas, audio, subtítulos, marca de
  agua ni una fase de aprobación» (`video`). Además `scroll-worlds/` quedó solo
  en la fila scroll-film y el calificador read-only de la revisión de interfaz
  se diluyó. `[Certain]`
- **Acción:** se restauran las cuatro reglas, el puntero a
  `3d-web-designer/references/scroll-worlds/` en la fila 3D y el calificador
  «salida `archivo:línea`, read-only; edita solo si lo piden». Coste real:
  +309 caracteres en `web` y +169 en `video` (~77 y ~42 tokens por invocación),
  frente a los ~1.000 tokens por tarea ahorrados. `[Certain]`
- **Verificado:** 0 rutas perdidas (17 filas en `web`, 15 en `video`); las
  referencias `web` §4 y §4-5 de las referencias de 3D siguen resolviendo y
  `skills/REGISTRO.md` queda exacto. `audit`, `doctor --skip-sync` y 82 pruebas
  en verde. `[Certain]`

## 2026-12-30 — `web` y `video` adelgazan: el router se carga por tarea y las reglas viven en el módulo

- **Percepción del operador:** `web` y `video` son demasiado grandes y el agente
  los procesa en cada tarea. Medido: el cuerpo del router (lo que se carga al
  invocar la skill) era `web` 10.442 y `video` 9.497 caracteres (~2,6 K y ~2,4 K
  tokens por invocación); el catálogo siempre activo (nombre + descripción) son
  595 y 518 caracteres. `[Certain]`
- **Dónde estaba el peso:** la tabla por entregable (`web` 5.484, `video` 4.031)
  y las secciones de límites y calidad, con reglas que ya vivían en el módulo
  de destino o en sus referencias. `[Certain]`
- **Acción:** routers reescritos a `web` 6.241 y `video` 5.461 caracteres
  (−41 % y −43 %; ~1,56 K y ~1,36 K tokens por invocación). Se conservan las 17
  filas de `web` y las 15 de `video`; §3 queda como puntero a
  `references/preflight-test.md`; las reglas que ya estaban en el módulo se
  retiraron del router (verificado una a una) y los límites transversales se
  comprimieron. `[Certain]`
- **Fuera de alcance:** las descripciones (vía de enrutado por descripción de
  los clientes) y las referencias gigantes; para estas seguiría haciendo falta
  el A/B con sesiones reales de `knowledge/video-evaluation.md`. `[Likely]`

## 2026-12-30 — Dos correcciones: Spline no carga la API de Three.js/R3F y el aviso de 8 000 lo emite `doctor`

- **Spline no usa las referencias de Three.js/R3F.** La poda de las tablas de
  enrutamiento (`f3ad0eb`, 2026-12-28) eliminó de la fila 3D de `web/SKILL.md`
  el «(no Spline)» que `33082a1` había añadido: la fila lista Spline y enviaba
  a la referencia de API de three.js/R3F. Se restaura el alcance: la referencia
  es para código Three.js o R3F; una escena Spline se usa con su propia API
  (`@splinetool/react-spline`/runtime). `[Certain]`
- **El aviso de 8 000 caracteres por perfil lo emite `doctor`, no `audit`.**
  La entrada del 2026-12-28 lo atribuye al `audit`; el umbral está en `doctor`
  (`sync/harnes.py`: `AVISO: perfil … caracteres…`), que además valida con
  `skills-ref`. `audit` es validación estructural y no emite ese aviso.
  `[Certain]`

## 2026-12-28 — Peso de `video` y `web`: medición y poda de las tablas de enrutamiento

- **Percepción del operador:** las skills de vídeo y web consumen muchos tokens.
  Medido el canon (`python sync/harnes.py audit`, verde): **el catálogo
  siempre-activo no es el problema** — `core` carga 2 356 caracteres de nombres y
  descripciones (~590 tok), `video`+`web` son 1 117 de ellos, y el `audit` solo
  avisa a partir de 8 000 por perfil; `instructions/global.md` añade 5 514
  (~1,4 K tok) siempre activos. `[Certain]`
- **Dónde está el peso:** el cuerpo del router (antes: `web` 12 790 y `video`
  10 426 caracteres) y, sobre todo, la superficie bajo demanda — `web/references`
  281 K, `video/references` 72 K y módulos enrutados de hasta 855 K
  (`hyperframes-animation`), 397 K (`3d-web-designer`) y 371 K (`charli-design`).
  Barrido por pares de ficheros sin duplicación de líneas entre módulos (≥8
  líneas comunes y >25 % de cobertura: 0 pares): la profundidad es contenido
  real, no redundancia. `[Certain]`
- **Acción (rama `arena/f4173123-harnes`, pendiente de aprobación del operador):**
  poda de las tablas de enrutamiento de `web/SKILL.md` y `video/SKILL.md`.
  Conserva **todas las rutas** (verificación automática: 0 perdidas) y todas las
  reglas operativas (nativa primero, R3F solo en React, auditoría de motion
  read-only, puertas de permiso de Craftwork y shadcn, etc.); elimina la prosa
  que describía el contenido de la referencia destino y las atribuciones que ya
  viven en la referencia y en `provenance.md`. Resultado: `web` 10 403 y `video`
  9 497 caracteres de cuerpo (−3 316; ~0,8 K tok por invocación completa de
  ambos routers). `audit` verde y 82 pruebas, OK (2 omitidas por entorno).
- **Fuera de alcance:** las descripciones (dentro del límite del `audit` y son la
  vía de enrutado por descripción de los clientes) y las referencias gigantes;
  para estas haría falta el A/B con sesiones reales de
  `knowledge/video-evaluation.md`, que requiere cliente autenticado, FFmpeg y
  activos autorizados. `[Likely]`

## 2026-12-14 — revisión de seis repos; fusiones sin skills nuevas

- **Three.js:** `CloudAI-X/threejs-skills` coincide con la referencia MIT ya
  fijada y vendorizada en `3d-web-designer`; no hay nada que añadir.
- **Dirección cinematográfica:** `AustinZ21/cinematic-skills` aporta método
  útil y distinto para convertir adjetivos en instrucciones de plano. Se
  compacta dentro de `video/references/motion.md` (propósito, un movimiento
  principal, trayectoria, inicio/final, espacio, ritmo y revisión); no se
  incorpora el paquete `still-to-film`, sus modelos/dependencias ni assets.
- **Análisis:** `claude-video` y `yt-dlp` ocupan el mismo espacio que el
  `analizar-videos` existente; Harnés ya trae duplicada byte-a-byte su propia
  implementación de análisis bajo `video-use`. Se deja una única guía canónica
  y se convierte `video-use/references/analyze.md` en puntero. El análisis gana
  advertencias explícitas: captions y frames son evidencia distinta, muestreo
  limitado, permiso de descarga, y autorización previa antes de enviar audio a
  APIs. No se añaden Gemini, WhisperX, scripts de instalación/cookies ni
  afirmaciones de detección de escenas; no hay test de mejora que justifique
  reemplazar el motor presente.
- **`JuneYaooo/rea-video` no es el `morluto/rea` ya adoptado.** Su breakdown
  audiovisual es rico pero requiere su propio CLI, VLM y pipeline. Solo se
  fusiona el principio de documentar observación frente a inferencia e
  incertidumbre en el análisis actual; no se añade una herramienta de
  clasificación ni de réplica.
- **QA web:** `anthropics/skills/webapp-testing` aporta una secuencia compacta
  de reconnaissance-then-action y espera por estado real. Se fusiona en
  `web/references/preflight-test.md`; no se copian scripts de servidor (uno usa
  `shell=True`) ni se añade Playwright/otra skill: el router ya reparte QA entre
  `agent-browser` y `chrome-devtools-mcp`.
- **Efecto de catálogo:** sin skills públicas, módulos internos, dependencias,
  configuración o instalaciones nuevas; `core` 10 / `all` 14. Commits,
  licencias, límites y archivos modificados en `skills/REGISTRO.md` y los
  respectivos `provenance.md`.

## 2026-12-13 — Three.js actual y mundos por scroll entran en `3d-web-designer`; `MengTo/Skills` entero, no

- **Detonante:** el operador pidió `npx skills add cloudai-x/threejs-skills
  --skill threejs-fundamentals` y `MengTo/Skills`. Se evaluó como de
  costumbre antes de instalar nada (el comando habría escrito en
  `~/.claude/skills` saltándose el canon).
- **cloudai-x/threejs-skills (las 13, no solo `fundamentals`):** hueco medido
  (`3d-web-designer` no tenía API ni versiones; el modelo mezcla releases
  r160-r186) y evidencia (422 K instalaciones, 5.176 ★, versiones exactas de
  npm al vendorizar). `fundamentals` sola es el setup de escena; shaders,
  postprocesado, rendimiento y R3F son lo que un hero 3D necesita. Entra como
  referencia verbatim del módulo, igual que GSAP en `web-animation`.
- **MengTo/Skills entero, descartado:** 301 skills y 141 MB; ~230 descripciones
  más por sesión en todos los agentes; decenas de presets de estilo
  (`blue-cloudy-clean-modern`…) contrarios al canon de marca; instalaciones
  repartidas (7 K la más alta, la mayoría 2,5-3,5 K). `html-demo` ya se extrajo
  de él en su día.
- **Selección de MengTo:** entra solo `build-threejs-scroll-worlds` (encaje
  exacto: portafolio 3D recorrido por scroll; aporta arquitectura que
  `3d-web-designer` y `scroll-film-studio` solo esbozan). Se descartan
  `cinematic-gsap-lenis-motion-system` y afines (duplican
  `charli-design/references/motion.md` y agravarían la duplicidad de valores
  de motion pendiente), `no-ai-design-slop`/`audit-ai-design-slop`/
  `build-awwwards-quality-sites` (cubiertos por `charli-design`,
  `polish-existing.md` e `interface-guidelines.md`), `gsap`/`tailwindcss`/
  `threejs` (3 KB; superados por GSAP oficial y cloudai-x),
  `optimize-web-animations` (cubierto) y las de vídeo (`browser-video-recording`,
  `url-to-motion-design`, `html-reel`): dominio de `video`, evaluables aparte
  si el operador lo pide.
- **Forma:** referencias de un módulo interno existente; 0 skills públicas, 0
  módulos nuevos, `core` 10 / `all` 14; se cargan bajo demanda.

## 2026-12-13 — Fusiones del estudio de skills populares (entran por decisión del operador)

- **Detonante:** investigación de las skills más instaladas (skills.sh y
  Linkly, 2026-12-13) cruzada con el perfil del operador y el inventario. El
  operador decidió añadir los niveles A y B del informe, fusionados en lo
  existente, y que el interrogatorio previo sea automático.
- **Trinquete:** estas piezas **no** responden a un fallo registrado en
  `failures.md`; entran por decisión del operador tras un hueco medido
  (`web-animation` dedicaba ~30 líneas a GSAP; el canon no tenía reglas de
  corrección de UI, SEO/CRO/analítica, revisión diferencial ni verificación de
  falsos positivos). Se registra así para no confundirlo con el trinquete por
  fallo. **Revisión a 30 días (2027-01-12)** de la regla de interrogatorio: si
  estorba en el uso real o genera rondas inútiles, se retira de `global.md`
  antes que afinarla.
- **Forma:** 0 skills públicas nuevas, 0 módulos internos nuevos, `core` 10 /
  `all` 14 sin cambios; los corpus cuelgan del router de `web` o de
  `security-audit` y se cargan bajo demanda, así que el presupuesto de
  descripciones que ve el agente no crece. La única pieza siempre cargada es
  la viñeta de interrogatorio de `global.md` (766 caracteres medidos, en todas
  las sesiones de todos los agentes): es lo que se revisa el 2027-01-12.
- **Interrogatorio automático:** se descartó dispararlo en el refresh o al
  abrir sesión (ruido en fixes y tareas claras). La regla se activa por
  decisiones abiertas, cada pregunta lleva respuesta recomendada y «sin
  preguntas» la salta; `grill-me` como skill con invocación manual no se
  vendoriza (el método cabe en una viñeta). Fuente del método: Matt Pocock,
  `mattpocock/skills` @ `8497ce434abe59d36dc159ef47d46b4f84912c4f`,
  `productivity/grilling` (MIT); texto propio.
- **agent-browser:** herramienta opcional, instalación siempre manual
  (descarga Chromium); detectada en el test de entorno de `web`. Si en el uso
  real sustituye a `chrome-devtools-mcp` para interacción, revisar el reparto.
- **Trail of Bits:** aceptada la licencia CC BY-SA 4.0 confinada a
  `security-audit/references/trailofbits/`; los scripts de cadena de suministro
  solo con autorización porque consultan servicios externos con los nombres y
  versiones de las dependencias.
- **Descartado (nivel C):** superpowers, `tdd`/`code-review` de Pocock,
  Remotion, `design-mobile-apps`, `deploy-to-vercel`, docx/pptx/xlsx/pdf y el
  ecosistema ClawHub: ya cubierto, contrario al encogimiento del 2026-12-08 o
  ajeno al perfil.

## 2026-12-13 — `prisma` sale del canon

- **Detonante:** tras la revisión general y la explicación de para qué sirve
  cada pieza añadida el 12-12, el operador ordenó eliminar `prisma`.
- **Por qué encaja con el trinquete:** la skill entró en `core` sin un fallo
  registrado en `failures.md` que la trajera; la justificación aceptada el
  mismo día (deriva de versión 6↔7/8) era plausible pero no observada, y la
  pieza nació acoplada a un proyecto concreto. Estar en `core` es contexto en
  todas las sesiones de todos los agentes; sin fallo que lo pague, sobra.
- **Qué la sustituye:** nada en el canon. La referencia versionada de Prisma
  (6, 7 u 8) la entrega `context7` bajo demanda; la versión exacta y los
  scripts peligrosos de cada proyecto (`migrate reset`, `--force-reset`)
  pertenecen al `AGENTS.md` de ese proyecto, no al harnés.
- **Alcance:** `skills/prisma/` eliminada, fuera de `core` en
  `sync/targets.json` (`all` se deriva), conteos en `README.md` y
  `skills/REGISTRO.md` (14 públicas, `core` 10), fila en «Retiradas y
  dormidas». `react-next` y `review-animations`/`motion-standards` no cambian.
  Contenido recuperable en `e98985e`.

## 2026-12-13 — Revisión de la adopción del 12-12: Prisma 6 se vuelve neutral de proyecto

- **Detonante:** el operador añadió el 2026-12-12 (`8ea62ac`, push directo a
  `main`) la skill `prisma` en `core`, `react-next` como módulo interno de
  `web` y las referencias de motion review de Emil Kowalski, y pidió una
  revisión general del harnés.
- **Verificado:** `audit`, `doctor --skip-sync`, 82 tests y la CI en tres
  sistemas en verde; 98 archivos con LF y sin BOM; presupuesto de `core` en
  4.364 caracteres (aviso a 8.000). Las 78 reglas de `react-next` son idénticas
  byte a byte a `vercel-labs/agent-skills @ 18e8440` (ninguna sin copiar); las
  tres referencias de `prisma` lo son a `prisma/skills @ 4d24bca` tras la
  cabecera de procedencia, y `motion-standards.md` a
  `emilkowalski/skills @ 8191efe`. Licencias: `prisma` y `emil` traen
  `LICENSE`; `vercel-labs/agent-skills` no, pero declara MIT en el README, en
  el frontmatter `license:` de cada `SKILL.md` y en sus `package.json`.
- **Decisión 1 — `prisma` sigue en `core`, pero sin proyecto dentro.** La
  primera versión decía «el portafolio usa…», fijaba `^6.11.1` y ordenaba no
  aplicar v7/v8 salvo migración: para cualquier otro proyecto adoptante (en
  Prisma 7, por ejemplo) era la instrucción contraria. Ahora la skill lee la
  versión en `package.json`/lockfile, aplica la guía solo en 6.x y en 7/8 sirve
  únicamente para no mezclar APIs. La justificación de trinquete aceptada es la
  deriva de versión (los modelos y las skills upstream empujan a v7/v8 sobre
  proyectos v6), no un fallo registrado: si en dos ciclos de jardinería no se
  usa, se propone dormirla. Lo específico de un proyecto (versión exacta,
  scripts de `package.json`) pertenece al `AGENTS.md` de ese proyecto, no al
  canon.
- **Decisión 2 — Corrección factual.** `version-differences.md` atribuía a
  «v7+» la API encadenada (`createAll`, `deleteAndCount`, `updateAll`) y
  citaba `createAndCount`/`updateAndCount`. En el upstream esos nombres solo
  aparecen en `prisma-postgres-upgrade` y `prisma-mongodb-upgrade`
  (`references/client-api-mapping.md`), que describen el cliente de **Prisma
  8**; las referencias 7.9.1 copiadas usan los nombres clásicos, y
  `createAndCount`/`updateAndCount` no existen. Releases de `prisma/prisma`
  consultados: `omit` preview en 5.13.0 (global 5.16.0) y GA en 6.2.0;
  `createManyAndReturn` 5.14.0 y `updateManyAndReturn` 6.2.0, ambos en
  PostgreSQL, CockroachDB y SQLite.
- **Decisión 3 — Sin `npx` a ciegas en la propia skill.** `npx prisma
  --version` descargaría y ejecutaría el paquete si no está instalado, lo que
  `web/SKILL.md` prohíbe; se sustituye por `package.json`/lockfile o
  `npx --no-install prisma --version`.
- **Proceso:** la adopción entró sin PR ni entrada aquí; `gardening.md` pide
  ambas. Esta entrada la registra a posteriori; la corrección sí entra por PR.
- **Pendiente para el próximo ciclo:** `web/references/motion-standards.md` y
  `charli-design/references/motion.md` repiten las mismas cifras (ease-out en
  entradas, nunca ease-in, pulsación 100-160 ms, popovers 150-250 ms, diálogos
  hasta 500 ms). No se contradicen y el router separa producir (`web-animation`,
  `charli-design`) de auditar (`review-animations.md`), pero son dos fuentes del
  mismo dato: decidir cuál manda.
- **Sin reparos:** `react-next` (módulo interno, carga bajo demanda, detecta el
  stack en `package.json` antes de aplicar reglas).

## 2026-12-08 — Primer ritual de actualización de modelo: el harnés encoge

- **Detonante:** el operador preguntó qué sentido tiene el esfuerzo del harnés
  frente a «I deleted 90% of my harness (and it got better)» (Philipp Schmid,
  Google DeepMind, AI Engineer, 2026-12-07): con modelos post-entrenados en
  trabajo agéntico, las herramientas y reglas que reenseñan lo que el modelo
  ya sabe cuestan tokens y turnos sin mejorar resultados; cada modelo nuevo
  obliga a retestear la capa que lo rodea. Diagnóstico: ese argumento apunta a
  la parte del canon que reenseña práctica general, no a la distribución
  (sync, verify, CI, secretos: cero tokens) ni al conocimiento que solo el
  operador tiene (identidad, marca, MCP, HyperFrames, permisos). Se ejecutó por
  primera vez el §3 de `knowledge/gardening.md`.
- **Medición previa:** `core` cargaba por sesión 4 806 caracteres de nombres y
  descripciones (13 skills) más 2 470 de reglas; `global.md` tenía 12 reglas.
- **Decisión 1 — `engineering` dormida, no borrada.** Evidencia interna: el
  2026-11-05 el canon rechazó instalar `addyosmani/agent-skills` y ECC («el
  ratchet exige un fallo real, no una skill buena»); el 2026-12-01 entró en
  `core` una adaptación de esas mismas fuentes sin fallo en `failures.md`. La
  decisión predefinida de su protocolo conserva el canon sin la skill mientras
  no haya mejora medida, y el A/B nunca se ejecutó. Auditoría de contenido:
  TDD, depuración por causa raíz, incrementos y revisión multidimensional son
  práctica general que los modelos actuales traen de serie; lo específico del
  harnés (sin commit/push sin permiso, checkpoints sin commit, evidencia al
  cerrar, revisor con contexto fresco) ya está en `global.md` y
  `agents/charli-review.md`. Reactivación solo vía A/B.
- **Decisión 2 — `git-advanced-workflows` y `github-integration` dormidas con
  borrado propuesto.** Tutorial de Git y chuleta de `gh` sin upstream
  verificado ni preferencia propia; la primera remite a `resources/`,
  `references/`, `assets/` y `scripts/` inexistentes y enseña `reset --hard`,
  `git add .`, force-push y cambios de rama que las reglas del harnés prohíben
  o ponen en `deny`. Se borran en el próximo ciclo de gardening si nadie las
  reactiva con un fallo real.
- **Decisión 3 — `global.md` de 12 a 10 reglas.** Filtro «¿la quitaría y el
  agente acertaría igual?» con `failures.md` como evidencia: se conservan las
  que codifican preferencias o límites propios (idioma y evidencia, cliente
  frente a CHARLI, credenciales y destrucción —ambas con fallos reales y
  enforcement—, dos errores → regla, `refresh`, commit/push, routing de
  `video`/`web`). Las reglas de verificación y de revisión (2026-12-04) se
  fusionan en una sola de evidencia, más corta, porque solapaban entre sí y
  con `charli-review`; la de routing de `engineering` sale con la skill.
- **Decisión 4 — el kit A/B cambia de diseño para aislar la variable.** Antes,
  A era el commit `67309726…` (2026-12-01) y B el árbol actual: entre ambos
  cambiaban también reglas globales, `web`, `video` y los subagentes. Ahora A
  es el canon actual y B la misma copia con `engineering` encendida por el
  export (sin `_DORMIDA.md`, en `core`, con su regla de routing y los conteos
  del REGISTRO). Ninguna variante contiene skills dormidas (A tampoco el
  directorio de `engineering`: `_DORMIDA.md` solo evita el enlace, no la
  lectura por rutas hermanas). Solo se exportan ficheros rastreados por Git,
  tras pasar el escaneo de secretos, de modo que `.env` o `*.local.json`
  nunca llegan a una variante. El test de CI comprueba que, fuera de los
  `manifest.json` generados, A y B difieren únicamente en
  `skills/engineering/`, `targets.json`, `global.md` y `REGISTRO.md`, y que
  `audit` acepta ambas. `summarize.py` no cambia; `record-template.md` pide
  `tree_sha256` en las dos variantes.
- **No se hizo:** ejecutar el A/B con modelos (el protocolo prohíbe usar esta
  sesión, que conoce la integración y los graders, y no hay lanzador de
  modelos); borrar skills (la autorización explícita de borrado sigue siendo
  del operador, como con `cavecrew`); tocar `security-audit`, `triage`,
  `ship`, `mobile-design`, `advanced-scraping`, `chrome-devtools-mcp`,
  `context7` y `find-skills` (codifican herramientas, checklists o datos que el
  modelo no puede inferir; candidatas al mismo filtro en el próximo ciclo con
  uso real como evidencia).
- **Resultado:** `core` 10 skills (4 029 caracteres de catálogo, −16 %; reglas 2 103, −15 %),
  `all` 14, `global.md` 10 reglas; `audit`, `doctor --skip-sync`, tests y
  escaneo de secretos en verde. Reversible: cada dormida se reactiva borrando
  su `_DORMIDA.md` y devolviéndola al perfil; `engineering` requiere además
  restaurar su regla de routing en `global.md`, actualizar los conteos y la
  lista de dormidas del REGISTRO, y —por decisión de este registro— un A/B
  favorable que lo justifique.

## 2026-12-07 — Un comando para equipar cualquier agente: `refresh` sin dependencias y ubicación canónica

- **Problema del operador:** el harnés debe ser potente pero «sencillo y
  portable»: dar el enlace a Claude Code, Codex o cualquier agente y que adopte
  skills, reglas, subagentes y MCP sin pasos ni dudas (el personaje sigue siendo
  el mismo; solo equipa capacidades). La prueba real con Codex falló; evidencia
  en `failures.md` (2026-12-07).
- **Decisión 1 — `refresh` es la única entrada y solo usa la biblioteca
  estándar.** Sustituye `doctor` por `audit` dentro de `refresh`, elimina la
  validación previa al fetch (impedía auto-repararse) y acepta `--profile`.
  `doctor`/`skills-ref` quedan para desarrollo del canon y CI. El mismo comando
  instala la primera vez y actualiza después; medido en sandbox: 0,5 s en un
  clon limpio sin pip.
- **Decisión 2 — ubicación canónica `~/.harnes/repo`, no obligatoria pero
  registrada.** `state.json` guarda `repo`; `sync`/`verify`/`refresh` lo
  imprimen. Un checkout de trabajo sigue pudiendo enlazarse con `sync` (los
  enlaces inventariados se reapuntan sin conflicto). Se rechaza un checkout
  dentro del directorio temporal del sistema: enlaces que morirían con la sesión.
- **Decisión 3 — la orden del usuario es la autorización.** README (bloque «Si
  eres el agente que lee esto»), `AGENTS.md` y la regla de `global.md` lo dicen
  de forma explícita; la capa `ask` del cliente sigue siendo el enforcement
  humano. Sin esto los agentes añadían una confirmación en chat sobre una
  petición ya hecha.
- **Decisión 4 — MCP portable sin instalación automática.** `config/mcp.json`
  pasa a ser renderizable (`command`, `args`, `env`, `optional`) y
  `harnes.py mcp --client claude|codex|gemini|opencode` imprime los comandos de
  registro en la sintaxis de cada cliente. No se escribe ninguna configuración:
  el agente muestra, el usuario aprueba. Sintaxis de `codex mcp add` y
  `gemini mcp add` verificada en el código fuente de ambos repos ese día; la de
  `claude mcp add` según documentación oficial, no ejecutada aquí.
- **Descartado:** `curl | bash` / `irm | iex` (política vigente), re-ejecución
  automática de `refresh` con el código recién descargado (complejidad y
  comportamiento distinto en Windows; si `harnes.py` cambia de forma
  incompatible, basta repetir el comando) y aplicar MCP o permisos
  automáticamente (formatos y secretos por cliente; fuera del principio de no
  tocar configuración ajena).
- **Migración de instalaciones anteriores:** el `refresh` antiguo exigía
  `skills-ref` antes de hacer fetch, así que no puede descargar esta corrección
  por sí mismo. Una vez: `python sync/harnes.py update` (o `git pull --ff-only`
  en el checkout) y después `refresh` como siempre.

## 2026-12-04 — Corrección: los comandos `reverse`/`measure`/`diff` ya resolvían

- **Evidencia que falsifica la premisa de la «fase 2»:** el binario de la
  familia no está vendorizado; el launcher standalone corre
  `hyperframes@>=0.9.68` contra npm. Tarball `hyperframes@0.10.13`
  (2026-12-04T06:16Z): presentes los chunks de `commands/reverse`,
  `measure cuts/frames/face/events` y `diff`. Sonda en vivo con el launcher
  local del harnés: `--version` → `0.10.13`; `reverse --help`,
  `measure --help` y `diff --help` operativos. La documentación vendorizada
  (`79e43a3`) no los documenta, pero el runtime sí los tiene: actualizar la
  familia **no es prerrequisito** para ejecutar el flujo.
- **Cambios:** puerta 1 y Estado de `reverse-any-video/SKILL.md` reescritas
  sobre la sonda (no sobre la ausencia en docs); `REGISTRO.md` y la fila de
  `video` corregidos con la misma evidencia; la «fase 2» queda reencuadrada
  como delta docs↔runtime opcional (solo si se quiere documentar la familia).
  Pendiente únicamente lo humano: Pro, HeyGen, sesión, cloud render y costes.
- **Método:** corrección explícita y fechada, no reescritura silenciosa de la
  entrada anterior. No se invocó `reverse start` contra servicios (requiere
  cuenta y autorización) y no se instaló nada: solo lectura de tarball y
  ayudas del CLI ya resuelto.

## 2026-12-04 — `reverse-any-video` como módulo interno de video

- **Solicitud del operador:** tener la capacidad de reconstruir un vídeo como
  proyecto editable «sin duplicados ni conflictos con menos es más». Evidencia
  de la inspección: upstream `heygen-com/hyperframes` @ `748d125` (Apache-2.0),
  skill de 5 ficheros/32 KB; verificado que la familia vendorizada en
  `79e43a3` no conoce `measure`, `diff` ni `reverse start`.
- **Forma elegida: módulo interno, no skill pública** (patrón `html-demo` /
  familia hyperframes): `core` 13 y `all` 17 intactos, entrada única `video`
  intacta, cero duplicados (frente a `reverse-animation`, que replica *motion*
  de referencias, no ficheros completos). Rechazado el `npx skills add`
  (prohibido por el propio router) y la instalación cruda con su telemetría
  por defecto.
- **Cuatro adaptaciones:** telemetría `events` opt-in explícito; puertas en
  orden (CLI sin comandos → detener e informar, upgrade/billing solo humano,
  sesión por el humano); autorización por caso para HeyGen/cloud (metraje,
  rostros, voces); sin auto-actualización del CLI (`--cli-version latest`
  bloqueado). Las referencias upstream se conservan con banner de
  procedencia; la licencia va en `LICENSE-upstream`.
- **Límite declarado (fase 2 pendiente):** no se ejecuta de verdad hasta
  actualizar la familia hyperframes por archivo vía PR revisado (como
  2026-11-22) y tener Pro/HeyGen verificados por el operador. Hasta entonces
  el módulo es conocimiento listo que se detiene limpiamente en la primera
  puerta; ninguna promesa de resultado sin verificación.

## 2026-12-04 — Alineación con prácticas de harnés de sector (tres fases)

- **Investigación previa:** comparación con la práctica publicada por OpenAI
  (AGENTS.md como mapa ~100 líneas, enforcement mecánico, doc-gardening
  periódico) y Anthropic/equipo Claude Code (instrucciones <200 líneas,
  advisory vs hooks, revisor con contexto fresco, 3-5 sesiones en worktrees,
  retirar capas cuando el modelo mejora). El canon ya superaba varios puntos:
  entrada de 13 líneas, ADRs, postmortems, ratchet de adopción y progressive
  disclosure. Fuentes citadas en la investigación del operador.
- **Instrucciones globales: una reformulada y dos nuevas** — cierre con
  comando y salida (una comprobación no ejecutada es pendiente), revisión
  sobre el diff real con evidencia, y regla de dos errores → propuesta de
  enforcement (hook, CI, `advisory`) o retirada. Razón: las tres carecían de
  capa de cumplimiento; falsables y baratas de cumplir.
- **Sync de agentes:** clave `agents` en `targets.json` (decisión del
  operador: extender el motor, no plantilla manual). Frontmatter obligatorio,
  marcadores `charli-harness` como posesión del fichero completo, destino
  ajeno conservado y `--adopt` con respaldo, salto si falta `requires`, drift
  en `verify`. Sin poda de agentes retirados de la configuración: coherente
  con las instrucciones, solo se gestiona lo declarado. Revisor
  `charli-review` sin Write/Edit; otros clientes se añadan cuando carguen
  subagentes markdown.
- **Permisos:** `config/claude-settings.example.json` (no instalado) y
  `knowledge/permissions.md` con la capa de cada regla de `global.md`. Sin
  ejemplo Codex: su sintaxis de permisos es beta y no se versiona algo sin
  verificar. Decisión del operador: ambos documentos, mapeo completo.
- **`harnes.py audit`:** validación estructural determinista del canon, stdlib
  y sin HOME (decisión del operador: script + rutina, no solo una de las
  dos). Distinto de `doctor`: este no necesita skills-ref ni valida
  secretos; cubre enlaces markdown, clasificación, conteos del REGISTRO y
  fuentes. La parte semántica vive en `knowledge/gardening.md`, junto al
  ritual de retirar supuestos tras actualizaciones mayores de modelo.
- **Kit A/B de `engineering` (decisión del operador: kit para ejecutar por
  el operador):** `export_variants.py` (A = commit fijado `67309726…`, traido
  de origin si falta; B = árbol actual sin `knowledge/evaluations/` para que
  el candidato no lea graders; manifests con `git_sha`/`tree_sha256`),
  `record-template.md` y `summarize.py`. La ejecución con modelos reales
  queda pendiente del operador; esta sesión no cuenta como intento (lo
  prohíbe el propio protocolo).
- **`parallel-worktrees` como módulo interno de `engineering` (decisión del
  operador):** sin cambio de perfiles (core 13 / all 17), advisory y con
  atribución al equipo de Claude Code en `provenance.md`; no se crea skill
  pública para no inflar el catálogo.

## 2026-11-10 — Retirada de `cavecrew` y controles de init

- **Retirada de `cavecrew`:** solapaba parcialmente con `caveman` (salida comprimida) y delegaba en tres subagentes inexistentes; estaba dormida. No eran idénticas: `cavecrew` apuntaba a investigación/edición/revisión y `caveman` al modo de respuesta principal. Se conserva `caveman`; la retirada fue autorizada por el operador. Evidencia: comparación de sus `SKILL.md` y ausencia de los subagentes.
- **`hyperframes init` deja de recomendarse sin control:** los módulos upstream pueden ejecutar `npx hyperframes init`, que instala o actualiza skills. Se añadió un lanzador local limitado a `hyperframes@0.9.33`, con `HYPERFRAMES_SKIP_SKILLS=1`, sin actualización ni telemetría, sin `npx` y rechazando versiones distintas. Prueba real: exit 0, proyecto generado, skills ajenas intactas. Límite: no es sandbox, no valida integridad de dependencias y no cubre otras versiones.
- **Descubrimiento de Codex comprobado sin autenticación:** `codex app-server` con HOME aislado listó las 14 skills de `core`, `video` una vez y ningún módulo interno (además de 5 skills del propio cliente). No se invocó el modelo. Claude Code quedó **bloqueado** por falta de sesión; no se usaron credenciales.
- **Procedencia y seguridad más honestas:** se documentan commits de HEAD de upstream, pero no se atribuye licencia a copias vendorizadas sin hash; la música de `brag` queda bloqueada. Se añadió `history_scan.py`, que revisa todos los blobs alcanzables sin imprimir valores y cuenta binarios omitidos. La protección de `main` no es verificable con la API actual (403).
## 2026-11-10 — Sync conservador multiplataforma

- Python estándar sustituye al motor específico de Windows; junctions/enlaces por skill apuntan al checkout, con inventario de propiedad. `--adopt` respalda colisiones y es explícito.
- Perfil `core` reduce el catálogo global a 13; `all` conserva las 33 skills activas. `cavecrew` queda dormida hasta incorporar y probar sus tres subagentes ausentes (retirada el 2026-11-10; véase la entrada superior). No se han eliminado capacidades por similitud no verificada.
- Instrucciones por bloques y marca junto a `web` (módulo `design/`). MCP y permisos son opt-in; un enlace de repo no garantiza soporte de agentes remotos ni acceso a repos privados.
- La validación de formato usa `skills-ref`; el CI propuesto prueba tres sistemas y ambos wrappers de PowerShell. La ejecución local de esta revisión solo cubrió Linux; las credenciales, licencias pendientes y seguridad de cada cliente requieren intervención del operador.


Formato: fecha — decisión — razón — evidencia/fuente.

## 2026-11-05 (endurecimiento: CI, tests y rutas prohibidas)

- **CI en cada push/PR.** `.github/workflows/doctor.yml` (runner Windows) corre los smoke tests, instala el harnés en un HOME limpio, pasa `-Verify`, `doctor.ps1` y compila los scripts Python de las skills. Razón: el sistema dependía de que el operador ejecutara el doctor a mano; un canon roto o una ruta prohibida que reaparece no se detectaban solos.
- **Smoke tests con HOME y canon desechables.** `sync/tests/run-tests.ps1` (29 comprobaciones) usa `HARNES_HOME` y `HARNES_CANON` con un canon fixture de 2 skills: rápido, determinista y sin tocar el perfil real. Razón: los dos bugs del motor encontrados al escribirlos (drift falso en máquinas sin `.qwen`/`.factory`, y `.Count` desenvuelto en PS 5.1) eran invisibles en esta máquina.
- **Rutas prohibidas declarativas.** `targets.json` gana `forbidden`; `doctor.ps1` falla si existen y `-SkipSync` permite auditar en entornos sin clientes. Razón: `~/.config/opencode/skills` es una segunda fuente de verdad que el CLI de HyperFrames repuebla; convertirla en junction permitiría podar el canon a través del enlace.
- **`sync.ps1` sale con exit 0 explícito en modo instalación.** Antes el código de salida era el último de `robocopy` (1 = copiado), así que un pipeline no podía distinguir éxito de fallo.

## 2026-11-05 (evaluación de 6 repos externos)

- **Solo se adopta `notfound-security-audit`, fusionado en `security-audit`.** Era el único que aportaba una capacidad inexistente: escáner real con reglas, dependencias y estados de confianza. Se conserva el checklist propio de 19 puntos y `audit.py`; se añade el motor `nfaudit` con su licencia MIT y atribución.
- **`addyosmani/agent-skills` (25) y `mattpocock/skills` (40): no se instalan.** Solapan entre sí en la mitad de sus skills (TDD, review, spec, triage) y con el canon (`ship`, `git-advanced-workflows`, `security-audit`, `triage`). Quedan documentados como candidatos, no instalados: el ratchet exige un fallo real, no una skill buena.
- **`affaan-m/ECC`: rechazado.** 4 701 archivos, 60 MB y 1 068 `SKILL.md` con la misma skill repetida por cliente (`.agents` 47, `.kiro` 43, `pi/core` 134) y por idioma (ja-JP 228, zh-CN 183). Sincronizarlo multiplicaría el catálogo por 30 y metería decenas de miles de tokens de descripciones en cada sesión.
- **`HKUDS/Vibe-Trading` y `Anil-matcha/Open-Generative-AI`: no son repos de skills.** El primero es una app de trading con 90 skills de dominio financiero; el segundo no contiene ni un `SKILL.md`. No hay nada que sincronizar.

## 2026-11-05 (cierre)

- **Canon completo y reproducible:** 34 skills activas (23,5 MB) viven en `skills/`. El sync ya no depende de lo que hubiera en disco: reconstruye desde el canon.
- **Sync v0.4 con junctions:** una sola copia física en `~/.agents/skills`; claude, gemini, continue, qwen, factory, crush, devin y goose reciben junction de directorio; codex recibe junction por entrada (preserva `.system`). OpenCode lee el almacén universal de forma nativa, así que se eliminó `~/.config/opencode/skills` (backup en `skills.bak-20261105-125445`). Beneficio medido: 16 skills duplicadas en hasta 8 sitios → 1 copia.
- **`sync/ledger.json` retirado:** el modelo de "puentes por ledger" se sustituye por `targets.json` (datos declarativos). Menos estado, misma neutralidad.
- **Kilocode eliminado por completo:** `@kilocode/cli` (npm global), extensión `kilocode.kilo-code-7.3.1`, `~/.kilocode` y `~/.config/kilo`. Backup de las skills y settings en `Documents\Backups\kilocode-backup-20261105.zip`.
- **Instrucciones unificadas:** `AGENTS.md` se replica a `~/.agents/AGENTS.md`, `GEMINI.md`, `CLAUDE.md`, `~/.codex/AGENTS.md`, `QWEN.md` y `~/.factory/AGENTS.md`. El `GEMINI.md` legacy (prompt del sistema anterior, UTF-8 corrupto) quedó reemplazado y respaldado.
- **Secretos:** todas las configs MCP del perfil usan `${VAR}`; logs redactados. Queda pendiente que el operador rote las keys y las fije con `setx`.

## 2026-11-05

- **Reparación del stack MCP (7 intentos → 3 operativos):** se conserva `chrome-devtools`, `context7` y `apify`; `firecrawl` sigue en `enabled: false` por egress bloqueado. El problema no era la red ni las keys sino el arranque en frío de `npx`: los paquetes se instalan globalmente y la config mantiene `npx -y paquete@version` (portable, sin rutas absolutas). Evidencia y mediciones en `failures.md` y `mcps.md`.
- **Config legacy `~\.opencode\opencode.json` neutralizada:** era la que resucitaba `markitdown`/`playwright`/`motion` y la que guardaba tres API keys en texto plano. Queda solo `$schema`; única fuente de verdad en `~\.config\opencode\opencode.json`.
- **Familia HyperFrames: no se fusiona.** 9 skills, 1 237 líneas y ~132 KB de cuerpo: fusionarlas obligaría a cargar todo el stack en cada tarea de vídeo (~35k tokens) y rompería el router (`hyperframes` → workflow). El coste real del catálogo son las descripciones (~1 línea por skill), no los cuerpos, que se cargan solo al invocar. Decisión: se mantiene la arquitectura router + dominio.

## 2026-10-31

- **Tres órdenes del operador ejecutadas en una tanda:** (1) las 7 skills dormidas **eliminadas del canon por completo** (`ui-ux-pro-max`, `web-design-pipeline`, `web-design-strategist`, `shadcn`, `material-3`, `ui-stack-recipes`, `headroom`) — sin rastros; (2) **A/B de diseño cerrado por fusión:** `design-taste-frontend` + `frontend-polish` → **`charli-design`** (hoy módulo `design/` de `web`; biblioteca de taste como cuerpo técnico + leyes de Impeccable como doctrina; veredicto: ninguna skill existente cubría mejor la dirección de arte, así que la fusión en 1 es lo correcto); (3) **sync v0.3 neutro:** estándar universal (`~\.agents\AGENTS.md` + `~\.agents\skills\`) + puentes gobernados por `ledger.json` — cero nombres de agentes; cualquier agente del mundo sincroniza con el enlace del repo (`README` → `install.ps1` → `sync`; y si su cliente no lee el estándar universal, él mismo copia y se registra en el ledger). Protocolo Codebuff documentado en `sync/README.md` (re-PUT manual con revision; riesgo anotado: los dirs locales de skills alimentan el importer de Freebuff al arrancar).

## 2026-10-30 (tarde)

- **7 skills vendoreadas al canon como dormidas** (`ui-ux-pro-max`, `web-design-pipeline`, `web-design-strategist`, `shadcn`, `material-3`, `ui-stack-recipes`, `headroom`): salen de las ubicaciones de agentes (`~\.config\opencode\skills`, `~\.agents\skills`) y viven solo en `skills/` del repo con marcador `_DORMIDA.md`, que `sync.ps1` respeta (no instala). Razón del operador: reducir el contexto cargado en los agentes; nada destruido (bytes intactos en canon). Reactivar = borrar marcador + sync.

- **Bootstrap de una línea (`install.ps1` + documentación en README).** Compartir el repo ya es "pegar y sincronizado": `irm https://raw.githubusercontent.com/CharlyCyber/Harnes/main/install.ps1 | iex` → clona (o actualiza con `pull --ff-only`) el canon a `Documents\Proyectos\Harnés` y ejecuta `sync\sync.ps1`. Respeto de reglas: 8 (portabilidad, destino derivado de GetFolderPath, no rutas fijas) y 9 (custodia: si el destino existe y no es este repo, aborta; si el pull diverge, aborta sin reset automático). El `irm | iex` requiere Git en PATH + credencial GitHub válida (repo privado).

- **Purga server-side de Freebuff/codebuff completada — la cuenta queda con solo el harnés.** Reemplazo total vía `PUT /https://www.codebuff.com/api/v1/cloud/skills` con revision 2 → **revision 3: solo `find-skills` y `design-taste-frontend`** (32 skills viejas eliminadas server-side). Caché local alineado: dir materializado vencido borrado (ruta MAX_PATH, vía `\\?\` con Node), `current.json` reescrito con la revision 3 verificada por GET, `imported.json` reseteado a `[]`. Backup pre-purga conservado en `~/.config/freebuff-desktop/account-skills.bak-20261030`. Postmortem completo en `failures.md` (fallo key: el server es la fuente de verdad; los cachés locales resucitan si solo se borra del lado local). Nota de límites del server: `instructions ≤ 50KB`, `files[].contents ≤ 100KB`, `files ≤ 100/skill`, total ≤ 2.5MB → se excluyó del transporte `library/{sites,heroes,photos,sections}.json` (payload de 2.6MB → 1.08MB); el canon local conserva la skill completa.
- **Regla 5 (YAGNI) retirada a petición del operador.** El canon queda en 10 reglas renumeradas; referencias cruzadas actualizadas (`failures.md`, `sync.ps1`, `decisions.md`). Nota ratchet: era la única regla de estilo sin fallo directo que la responde — su retirada es coherente con la trazabilidad. Las reglas 8 (portabilidad) y 9 (custodia de proyectos) se mantienen: son la mitigación de los dos fallos graves del postmortem del AU.

- **Config de Firecrawl y keys:** el operador aprovisionó keys (`FIRECRAWL_API_KEY`, `APIFY_TOKEN`) como env vars de usuario vía setx; config de MCPs usa placeholders `${VAR}` (regla 3). Apify validado por API (FREE, cuenta `regal_crane`) y activo. Firecrawl tiene key válida pero su red es inalcanzable por egress desde el ISP del operador (`failures.md` 2026-10-30) → MCP `enabled: false` hasta haya VPN/ruta alternativa. Descartadas las alternativas oficiales de Firecrawl (OAuth hosted, CLI, skills pack): OAuth exige navegador y el CLI/skills inflarían el catálogo contra la política anti-inflación.

- **Marca reconstruida desde el portafolio:** `knowledge/brand.md` compilado íntegramente de `CharlyCyber/Charli-AI-Portfolio` (tokens Cosmos del CSS, 4 familias tipográficas self-hosted, motion físico del hero, copy real, 7 criterios de aceptación gradables). De ahí nace la **regla 10** del canon (validación antiruina: "genérico = no entregado"). La carpeta `Proyectos\Charli AI Brand OS` queda descartada como fuente (solo logos/PDF).
- **Fuga de token:** fuga real en el remote del portafolio (token OAuth en URL, saneado) → registrada en `failures.md` + primer hook del harnés: `hooks/check-secrets.ps1` (8 patrones, verificado: 0 fugas en 50 archivos). Regla 3 queda trazada a evidencia.
- **Auditoría MCPs (7 → 4):** eliminados `playwright` (duplicado de chrome-devtools), `markitdown` (nicho sin uso), `motion/motion-studio` (registry remoto dinámico, nunca cargó). Activos: `chrome-devtools`, `context7`, `firecrawl`, `apify` — canónicos en `knowledge/mcps.md`. Pendiente del operador: keys `FIRECRAWL_API_KEY` y `APIFY_TOKEN` (no existen en ninguna scope; sin ellas esos dos MCPs quedan degradables). Backup pre-auditoría en `opencode.json.bak`.

## 2026-10-30

- **Remote canónico creado:** `github.com/CharlyCyber/Harnes` (privado). Canon versionado en GitHub; sync/local sigue siendo la fuente de verdad de trabajo. Privado por contener identidad, decisiones y planes del operador.
  - Nota: se usó la credencial almacenada de Git Credential Manager (PAT clásico); el token del keyring de `gh` CLI sigue inválido (pendiente `gh auth login`).
- **Primeras adopciones al catálogo canónico:** `find-skills` (Vercel) y `design-taste-frontend` (taste-skill). Instaladas en `skills/`, sincronizadas a OpenCode. Procedencia, commit y prueba design en `skills/REGISTRO.md`.
  - Razón: find-skills resuelve un comportamiento real (descubrir skills bajo demanda sin inflar catálogo) con 1 archivo; taste-skill es el núcleo de la propuesta de valor CHARLI (dirección de arte anti-slop).
- **Stack base activo declarado:** las ~30 skills heredadas (hyperframes family, brag, last30days, rea, media-use, etc.) quedan documentadas y vigentes; el catálogo canónico lleva solo adiciones nuevas (minimalismo sin destruir herramientas reales).
- **Diferidas con vista:** security-audit de Cloudflare (para el primer proyecto cliente asegurado) y selectivas de addyosmani/mattpocock. Descartadas con razón las demás (ver REGISTRO).
- **debate abierto:** design-taste-frontend vs frontend-polish (Impeccable) se resuelve con test doble ciego en el próximo trabajo real de diseño; el perdedor sale del stack.

## 2026-10-29

- **Nace el harnés "Harnés"** tras eliminar por completo el Agente Universal (repo, carpeta, copias y configs).
  - Razón: reestructurar de cero imitando las mejores prácticas documentadas.
- **Harnás portable multi-agente** (no monolítico en un solo IDE): el repo canónico se sincroniza a OpenCode, Claude Code, Antigravity, Freebuff, etc.
  - Evidencia: el operador usa 10+ agentes; el fallo del AU no fue el concepto de sync sino su implementación (rutas absolutas rígidas → todo se rompió al mover la carpeta).
- **Mono-agente interactivo al inicio.** Sin orquestación compleja.
  - Fuente: Anthropic "Building Effective Agents" — solución más simple posible, complejidad solo cuando se necesite. Si algún día hay builds autónomos multi-hora, se añade modo planner→generator→evaluator como añadido.
- **Memoria disk-first en markdown** (este directorio). Sin servicios externos de memoria.
- **Cero skills al inicio.** Catálogo nace vacío; skills se añaden bajo demanda con estándar agentskills.io (SKILL.md + scripts/ + references/; <500 líneas, disclosure progresiva).
- **Git-gate cómo única capa de hooks inicial** (éxito silencioso, fallos verbosos), el resto de hooks nace de fallos reales (ratchet).
- **Estructura mínima:** AGENTS.md + knowledge/ + skills/ + hooks/ + sync/. Nada más hasta que la evidencia lo justifique.

## 2026-10-30

- **Purga completa del Freebuff:** carpeta del proyecto AU borrada, 3 referencias limpiadas de `state.json` (recentProjects, espacio de trabajo, collapsedProjects), `adopt-harness` retirada del bundle de skills y mención neutralizada en `chrome-devtools-mcp`. Freebuff queda sin rastros a nivel de configuración; solo persisten bases de datos de historiales de conversación (decisión: no tocar, son chats del usuario, no configs).

## Fuentes de diseño consultadas (2026-10-29)

- Anatomy of an Agent Harness — Vivek Trivedy (LangChain)
- Agent Harness Engineering — Addy Osmani (Anthropic)
- Harness design for long-running application development — Anthropic Engineering
- Building Effective Agents — Anthropic
- Agent Skills specification — agentskills.io
