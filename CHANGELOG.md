# Cambios

## Sin publicar

- **Identidad y cuestionario (2026-12-30).** Se eliminó el alias del operador y se dejó **Charli AI** como única marca. Se hizo obligatorio un cuestionario numerado antes de cualquier tarea o cambio, incluso para fixes, tareas claras, «sin preguntas» o refresh/sync; la autorización de instalación no exime de responderlo.
- **Partición local de referencias gigantes (2026-12-30).** `charli-design/references/app-screens.md` pasa a índice de 7 partes; `reverse-engineer-anything/references/native-and-artifacts.md`, a 9, y `desktop-build.md`, a 6. Se conservan reglas, opciones y enlaces, y se corrigen routers, assets, scripts y referencias cruzadas. El cuerpo actual de REA mide 18.429 chars (~4.607 tokens por chars/4, estimación dependiente del cliente), dentro del cupo de compactación; las cifras anteriores de H1 quedan como medición inicial. Las ediciones locales y su re-aplicación tras sync quedan en los `provenance.md` de ambas skills. No se ejecutó A/B.
- **Seguimiento de la revisión (2026-12-30).** `no-mistakes` se fija a su base
  upstream verificada (`kunchenguid/no-mistakes` @ `6b4a55b9dc95…`, 2026-09-23,
  MIT; la copia canónica omite `user-invocable: true` a propósito) y se
  reestructura: las tres secciones finales y los bloques de custodia/`branch_sync`
  y del monitor de CI pasan a `references/ask-user-and-state.md`, con resumen y
  puntero en `SKILL.md`. Cuerpo: 27.759 → 17.784 chars (~6.939 → ~4.446 tokens),
  dentro del cupo de compactación. Nuevo `provenance.md` y `LICENSE-upstream`.
  Deriva de upstream registrada y no adoptada (HEAD `e3df839…` con contenido
  nuevo que requiere su propia revisión).
- **Revisión de calidad general (2026-12-30).** Análisis estático del canon
  contra la spec de Agent Skills, la documentación de Claude Code y la
  literatura (AGENTbench, Snyk, SkillReducer, OWASP). `reverse-engineer-anything`
  pasa de 48.499 a 17.230 caracteres de cuerpo (12.124 → ~4.307 tokens): el
  catálogo de objetivos (~35 K, ~57 entradas) se mueve verbatim a
  `references/target-routing.md` y el router conserva una tabla de enrutado,
  porque Claude Code solo re-ancha los primeros ~5.000 tokens tras una
  compactación. `mobile-design` pierde `allowed-tools` (pre-aprobaba `Bash`),
  `trader-risk` queda en 1.017 caracteres de descripción (spec: ≤1.024) y dos
  documentos corrigen el conteo de 79 a 82 tests. Informe:
  `knowledge/review-2026-12-30-calidad-general.md`. Sin A/B ejecutado.
- **Corrección del adelgazado de `web`/`video` (2026-12-30).** La poda retiró del
  router cuatro reglas comportamentales que no estaban duplicadas en ningún
  módulo (no imponer stack/color/tipografía/marca; no imponer prohibiciones
  universales a recursos de marca; no confundir promo con cambios al sitio; no
  imponer tres propuestas/audio/subtítulos/marca de agua/aprobación), dejó
  `scroll-worlds/` solo en la fila scroll-film y diluyó el calificador read-only
  de la revisión de interfaz. Se restauran las cuatro reglas, el puntero a
  `3d-web-designer/references/scroll-worlds/` en la fila 3D y el calificador
  «`archivo:línea`, read-only». 0 rutas perdidas; `audit`, `doctor --skip-sync`
  y 82 pruebas en verde.
- **`web` y `video` adelgazan (2026-12-30): el router se carga por tarea y las
  reglas viven en el módulo.** Los cuerpos de `skills/web/SKILL.md` y
  `skills/video/SKILL.md` pasan de 10.442/9.497 a 6.241/5.461 caracteres
  (−41 %/−43 %; ~1,56 K/~1,36 K tokens por invocación). Se conservan todas las
  filas de enrutado (17 y 15); el test previo queda como puntero a
  `references/preflight-test.md` y las reglas que ya vivían en el módulo de
  destino se retiran del router (verificado una a una). `audit`, `doctor
  --skip-sync` y 82 pruebas en verde.
- **REA gana modo clean-room y bucle rebuild→check (2026-12-27), sin instalar
  el motor craft-anything.** Nueva referencia local destilada en
  `reverse-engineer-anything/references/clean-room-rebuild.md` (protocolo de
  roles observador/constructor, baseline→build→check por rondas, permisos
  del constructor por tipo de acción) desde `storytold/craft-anything`
  @ `fa670de…` (`v0.7.0`, MIT OR Apache-2.0); puntero local restaurado en el
  `SKILL.md` de REA (se había perdido al sincronizar desde upstream) con
  nota en su `provenance.md` para re-añadirlo tras cada sync. El inventario
  MCP pasa a `v0.7.0` y sigue «early alpha, no verificado»: nada instalado
  ni registrado. Procedencia: `skills/REGISTRO.md`.
- **Menos skills públicas; web consolidada (2026-12-14).** `core` baja de 10
  a 5 (`context7`, `mobile-design`, `security-audit`, `video`, `web`) y `all` de
  14 a 12. `advanced-scraping` y `chrome-devtools-mcp` se trasladan como guías
  internas a `web/references/` y el router las carga por tarea; `scraping.md`
  deja de recomendar evasión de bloqueos. `find-skills`, `ship` y `triage`
  quedan disponibles en `all`, fuera del perfil mínimo. No se borran
  capacidades ni se añaden dependencias. Detalle/procedencia en
  `skills/REGISTRO.md` y `skills/web/references/provenance.md`.
- **Fusión selectiva de seis repositorios evaluados (2026-12-14), sin nuevas
  skills ni dependencias.** `video/references/motion.md` incorpora planificación
  concreta de planos desde `cinematic-skills`; `analizar-videos` distingue
  evidencia/inferencia, muestreo, permisos y autorización de subida de audio;
  `video-use/references/analyze.md` remite al flujo canónico en vez de duplicar
  instrucciones. `web/references/preflight-test.md` gana QA de apps dinámicas
  por estado observable, sin copiar el helper inseguro ni instalar Playwright.
  `threejs-skills` ya estaba integrado; `yt-dlp` es herramienta existente;
  `claude-video` y `rea-video` no se incorporan como motores. Procedencia y
  descartes: `skills/REGISTRO.md`, `knowledge/decisions.md`.
- **`3d-web-designer` gana la API actual de Three.js y el método de mundos
  por scroll (2026-12-13), sin skills públicas nuevas.** `references/threejs/`:
  las trece skills de cloudai-x (MIT, verbatim; three r186, R3F 9.8, drei
  10.7, WebGPU/TSL, «Common Mistakes» con las migraciones desde r160).
  `references/scroll-worlds/`: `build-threejs-scroll-worlds` de Meng To (MIT;
  biblia del mundo, ledger de escenas, conductor scroll→estado portable, QA),
  sin el demo. `web` enruta a ambos desde las filas 3D y scroll-film. El resto
  de `MengTo/Skills` se descarta (`knowledge/decisions.md`).
- **Fusiones del estudio de skills populares (2026-12-13), sin skills públicas
  nuevas.** Regla global de interrogatorio previo por decisiones abiertas en
  `instructions/global.md` (método de `grill-me`, sin skill ni invocación
  manual; `web/references/preflight-test.md` la aplica al dominio web).
  `web-animation` incorpora la referencia oficial de GSAP (`references/gsap/`,
  8 archivos verbatim de GreenSock, MIT). `web` incorpora
  `references/interface-guidelines.md` (104 reglas de Vercel, salida
  `archivo:línea`; nueva fila del router para revisar UI/accesibilidad),
  `references/agent-browser.md` (CLI opcional que el agente detecta en su test
  de entorno previo, nunca instalada por Harnés; reparto documentado en
  `chrome-devtools-mcp`) y
  `references/growth/` (SEO, JSON-LD, CRO y analítica de marketingskills, MIT;
  nueva fila del router). Los corpus vendorizados se conservan verbatim, salvo
  las adaptaciones mecánicas documentadas de Trail of Bits (`SKILL.md` →
  `README.md`, `{baseDir}/` resuelto, `uv run` → `python3` en su README) y las
  cabeceras de procedencia de `interface-guidelines.md` y `agent-browser.md`;
  cada índice lista las erratas upstream detectadas en la revisión del PR y
  las reglas del canon que prevalecen. `security-audit` incorpora revisión diferencial,
  `fp-check` y auditor de cadena de suministro de Trail of Bits (CC BY-SA 4.0
  en su carpeta; el auditor es opt-in con red). Procedencia en
  `skills/REGISTRO.md`, `web/references/provenance.md` y los `README.md` de
  cada corpus; decisión y revisión a 30 días en `knowledge/decisions.md`.
- **`prisma` eliminada del canon.** Decisión del operador tras la revisión
  general: había entrado en `core` el 2026-12-12 sin fallo registrado que la
  justificara y acoplada a un proyecto concreto. `core` vuelve a 10 skills y
  `all` a 14; `react-next` y las referencias de motion se mantienen. La
  documentación versionada de Prisma la da `context7` bajo demanda; lo
  específico de un proyecto va en su `AGENTS.md`. Contenido recuperable en el
  historial (`e98985e`, `skills/prisma/`).

- **Revisión general tras la adopción del 12-12: `prisma` neutral de proyecto
  y una corrección factual.** La skill `prisma` (en `core`) citaba un proyecto
  concreto («el portafolio», `^6.11.1`, `next.config.ts`) y ordenaba no aplicar
  v7/v8; en un proyecto que ya esté en Prisma 7 eso es la instrucción contraria.
  Ahora pide leer la versión en `package.json`, aplica la guía solo en 6.x y en
  7/8 sirve para no mezclar APIs. Corrección: la API encadenada
  (`createAll`, `deleteAndCount`, `updateAll`) es del cliente de **Prisma 8**,
  no de v7, según el propio upstream; `createAndCount`/`updateAndCount` no
  existen y se retiran. Fechas de `omit` (preview 5.13, GA 6.2) y soporte de
  `updateManyAndReturn` (también SQLite) verificadas en los releases de
  `prisma/prisma`. Las comprobaciones de versión dejan de usar `npx prisma
  --version` (`npx --no-install` o `package.json`). Se verificó además que las
  78 reglas de `react-next`, las tres referencias de `prisma` y
  `motion-standards.md` son copias byte a byte de sus commits upstream. Entrada
  en `knowledge/decisions.md`.

- **Dos adopciones auditadas: Prisma 6 y revisión de motion; React/Next como módulo interno.**
  `react-next` se integra como **módulo interno de `web`** (`internal_skills`),
  igual que `web-animation`: copia verbatim 70 reglas de rendimiento y 8 de
  composición de `vercel-labs/agent-skills` @ `18e8440`; se omite `REFERENCE.md`
  por duplicar 112 KB. `prisma` (nueva, `core` y `all`) fija Prisma ORM 6
  (`^6.11.1`): copia `filters`, `relations` y `transactions` de `prisma/skills`
  @ `4d24bca` y añade guía v6 propia; el resto del pack se descarta por apuntar
  a v7/v8. `web` gana `references/review-animations.md` y
  `motion-standards.md` desde `emilkowalski/skills` @ `8191efe` (MIT). `core`
  pasa de 10 a 11 skills y `all` de 14 a 15; el catálogo público solo suma
  `prisma`. Las tres piezas declaran licencia y procedencia; `react-next` queda
  marcada porque su upstream solo declara MIT en el README, sin archivo
  `LICENSE`. Validación estructural con `python sync/harnes.py audit` y
  `doctor --skip-sync`.


- **El harnés encoge: primer ritual de actualización de modelo ejecutado.**
  Tras contrastar el canon con «I deleted 90% of my harness» (P. Schmid,
  DeepMind, 2026-12-07) se aplicó el filtro «¿acertaría igual sin esto?» a
  reglas y skills de `core`. `engineering` queda dormida (`_DORMIDA.md`): entró
  el 2026-12-01 sin fallo registrado, contra el ratchet del 2026-11-05, y su
  protocolo conserva el canon sin ella mientras no haya mejora medida.
  `git-advanced-workflows` y `github-integration` quedan dormidas con borrado
  propuesto (tutoriales genéricos de Git y `gh`; la primera remite a recursos
  inexistentes y enseña `reset --hard`/force-push que el harnés pone en `deny`).
  `core` pasa de 13 a 10 skills y `all` de 17 a 14; `instructions/global.md`
  de 12 reglas a 10 (verificación y revisión fusionadas en una regla de
  evidencia; routing de `engineering` retirado). Presupuesto por sesión:
  nombres y descripciones de `core` de 4 806 a 4 029 caracteres (−16 %) y reglas de 2 470 a 2 103. El kit A/B
  cambia de diseño para seguir siendo ejecutable y quedar aislado: A es el
  canon actual sin skills dormidas y B la misma copia con `engineering`
  presente y activada por el export (manifest con `transform`,
  `dormant_removed`, `tree_sha256`, `git_sha`). El export copia solo ficheros
  rastreados por Git tras pasar el escaneo de secretos (nunca `.env` ni
  `*.local.json`); un test comprueba ese conjunto, que fuera de los manifests
  A y B difieren solo en la skill y sus tres rutas de activación, y que
  `audit` acepta ambas. No se ejecutó el A/B
  con modelos: el protocolo prohíbe usar la sesión que conoce las respuestas.
  Decisión y descartes en `knowledge/decisions.md` (2026-12-08).

- **Equipar en dos líneas, un solo comando para instalar y actualizar.**
  `refresh` ya no depende de `skills-ref`/pip: valida con `audit` y el escaneo
  de secretos (biblioteca estándar) después del fast-forward, no antes —una corrección publicada en
  `main` siempre puede descargarse—, acepta `--profile core|all` y su mensaje
  de parada separa el motivo de la política («No se usó --adopt»). Ubicación
  canónica `~/.harnes/repo` (recomendada, no obligatoria); `state.json` guarda
  la ruta del checkout enlazado (`repo`) y `sync`/`verify`/`refresh` la
  imprimen. `sync` y `refresh` rechazan un checkout dentro del directorio
  temporal del sistema (`HARNES_ALLOW_TEMP_CHECKOUT=1` solo para pruebas).
  README reescrito con el bloque «dos líneas» y reglas para el agente al
  inicio; `AGENTS.md` y la regla de `instructions/global.md` dicen que la
  petición del usuario es la autorización y dónde está el canon. Nuevo
  `harnes.py mcp --client claude|codex|gemini|opencode`: imprime los comandos
  de registro desde `config/mcp.json` (ahora con `command`/`args`/`env`/
  `optional`), sin escribir configuración alguna. Origen: fallo real con Codex
  (`knowledge/failures.md`, 2026-12-07); decisión y descartes en
  `knowledge/decisions.md`. Instalaciones anteriores: una vez
  `python sync/harnes.py update` (o `git pull --ff-only`) y después `refresh`.
  Tests nuevos: fixture git con `skills_ref` oculto, guarda de temporales por
  CLI, `repo` en el inventario y render MCP por cliente.

- `reverse-any-video` como **módulo interno de `video`** (sin skill pública;
  perfiles intactos 17/13): reconstrucción de un fichero de vídeo como
  proyecto HyperFrames editable con verificación fotograma a fotograma.
  Vendido de `heygen-com/hyperframes` @ `748d1251be1655de174b655a0508ebba77a26461`
  (Apache-2.0, `LICENSE-upstream`); `SKILL.md` adaptado y `references/` con
  banner de procedencia. Adaptaciones: telemetría opt-in, puertas en orden
  (CLI vendorizado sin `reverse` → detener; Pro/billing solo humano; sesión
  por el humano), envíos HeyGen/cloud por autorización de caso y sin
  auto-actualización del CLI. Fila nueva en el router `video`, entrada en
  `REGISTRO.md` (16 módulos de vídeo). Límite honesto corregido el mismo
  día con evidencia: el binario no está vendorizado — el launcher standalone
  resuelve npm `hyperframes@0.10.13`, verificado con tarball y `--help` en
  vivo con `reverse start`, `measure *` y `diff`, así que la actualización de
  la familia no es prerrequisito (su documentación `79e43a3` no los
  documenta; delta docs↔runtime anotado en `decisions.md`). Sin ejecución
  real del flujo hasta Pro/HeyGen por el operador.

- Subagente revisor `charli-review` sincronizable: clave `agents` en
  `targets.json` y soporte en `harnes.py` — frontmatter obligatorio,
  marcadores `charli-harness` como posesión, destino ajeno conservado y
  respaldado solo con `--adopt`, salto si falta `requires`, drift en `verify`;
  sin poda de agentes retirados (solo se gestiona lo declarado). Instala en
  `~/.claude/agents/` cuando `~/.claude` existe. Plantilla de permisos Claude
  Code en `config/claude-settings.example.json` (allow/ask/deny; no se
  instala) y mapeo regla→capa en `knowledge/permissions.md`; sin ejemplo Codex
  sin verificar su sintaxis. Instrucciones globales: cierre con comando y
  salida, revisión sobre el diff real y regla de dos errores → enforcement
  concreto o retirada.

- Subcomando `harnes.py audit`: validación estructural de solo lectura, stdlib
  y sin HOME — fuentes/destinos y marcadores de `targets.json`, clasificación
  completa de skills (activa, interna, dormida, sin `SKILL.md`), exposición de
  internas en perfiles, conteos de `skills/REGISTRO.md`, material del
  protocolo de evaluación y enlaces relativos de markdown (rotos o fuera del
  canon). Rutina de deriva en `knowledge/gardening.md`: parte determinista
  (audit/doctor/tests), parte semántica con evidencia y ritual de revisión
  tras actualizaciones mayores de modelo. Tests propios en
  `sync/tests/test_audit.py` y `AgentSyncTests`.

- Kit del A/B de `engineering` listo para ejecutar con modelos reales:
  `export_variants.py` exporta A (git archive del commit fijado, traído de
  origin si falta) y B (árbol de trabajo sin `knowledge/evaluations/`, para
  que el candidato no lea sus graders) a un directorio desechable fuera del
  checkout, con manifest e identificadores (`git_sha` / `tree_sha256`);
  `record-template.md` y `summarize.py` agregan registros CSV y sugieren la
  decisión predefinida. La ejecución y el registro de intentos quedan en el
  operador; esta sesión no cuenta como intento.

- `engineering` gana `references/parallel-worktrees.md`: sesiones en paralelo
  con git worktrees aislados (práctica del equipo de Claude Code, atribuida,
  advisory sin A/B propio), fila en la tabla de la skill y entrada en
  `provenance.md`; sin cambios de perfiles ni nuevas skills públicas.

- Retoque acotado de UI dentro de `web`, adaptado selectivamente de Unslop
  (Damir Sokolovsky, CC BY 4.0): diagnóstico/conservar/retoque/rediseño, ficha breve
  de dirección y revisión por capas. Marca y alcance prevalecen; sin prohibiciones
  estéticas universales, nueva skill, instaladores o motor de vídeo. Atribución,
  licencia, commit y hashes registrados; verificación de entrega/integridad en
  HOME aislado. Interpretación y mejora de agentes reales no medidas.

- Pixel art como complemento opcional interno de `video`: core y tres efectos
  MIT de pixelfx fijados a commit, con avisos e inventario SHA-256. Exportador
  local acotado (PNG; MP4/GIF si existe FFmpeg), sin red, npm, instalación de
  plugins o publicación. Rechaza salidas existentes o dentro del canon; incluye
  pruebas de píxeles, determinismo, límites y rutas. No incorpora LifeOS, no crea
  otra skill pública ni cambia perfiles. Codificación real pendiente sin FFmpeg.

- `engineering` como única incorporación pública (`core`: 13; `all`: 17): TDD,
  depuración, implementación incremental y revisión adaptados selectivamente de
  Addy Osmani; verificación y evaluación inspiradas en ECC, con commits y avisos
  MIT registrados. Sin instalaciones, hooks, memoria automática ni commits
  automáticos. Protocolo A/B de tres casos propios (bugfix, multifichero, review),
  comprobadores de comportamiento y controles de los graders en CI. Integración
  candidata: comparación con modelos reales y promoción empírica pendientes.

- `html-demo` integrado selectivamente como módulo interno MIT de `web`: plantillas React/vanilla para demos simuladas y ruta de `video` para recorridos reales de portafolios, distinguiendo simulación, captura, sesión en vivo y exportación. No se instalan dependencias ni se crea una skill pública.
- Comando `refresh` para agentes: valida el canon, hace fast-forward solo desde
  `main` con checkout limpio y sincroniza únicamente enlaces/instrucciones
  gestionados por Harnés. No cambia de rama ni usa `--adopt`; ante conflictos,
  se detiene y conserva las rutas afectadas. Las instrucciones globales enseñan
  a los agentes a ejecutar este flujo cuando el usuario pide "actualiza Harnés".
- Config MCP de OpenCode migrada a sintaxis V2 y documentada: servidores en
  `mcp.servers`, credenciales con `{env:VAR}` y `disabled` en lugar de
  `enabled`. `apify` vuelve al catálogo (el formato V1 dejaba el token literal)
  y `firecrawl` sale del inventario por egress bloqueado.
  `config/opencode.example.json` refleja la forma válida y `knowledge/mcps.md`
  explica la diferencia.
- Craft Anything documentado como alternativa opt-in (rebuild+check, early
  alpha): puntero en `reverse-engineer-anything/SKILL.md`, inventario opcional
  en `config/mcp.json` y nota con estado `no verificado` en
  `knowledge/mcps.md` (sección "Candidatos y opcionales"). No adoptado ni
  instalado por el canon; REA sigue siendo el motor de evidencia.
- `web` como entrada única de diseño/desarrollo web: consolida `charli-design`,
  `web-animation`, `3d-web-designer` y `scroll-film-studio` como módulos
  internos bajo demanda (sin mover directorios); test previo web (tipo/estilo,
  stack, marca, a11y, performance, probe) y guías nativas Baseline vendorizadas
  de Modern Web Guidance de Google Chrome (Apache-2.0,
  `web-animation/references/platform/`). `core` pasa a 12 skills; `all`, 16.
- `cavecrew` retirada: solapaba parcialmente con `caveman` y carecía de sus tres
  subagentes; `caveman` se conserva y la diferencia queda documentada.
- Init de HyperFrames limitado a un lanzador local verificado para `0.9.33`, sin
  `npx`, actualización de skills ni telemetría; versión distinta se rechaza.
- Sonda de descubrimiento de Codex sin credenciales y matriz de compatibilidad
  con evidencia y límites; Claude Code queda pendiente de sesión.
- Escáner de todo el historial alcanzable sin imprimir secretos y lista de
  seguridad/rotación; procedencia con commits y música de `brag` bloqueada.

- `video` como entrada única de vídeo en core y all: módulos internos bajo demanda,
  referencias de motion y edición, y generador opcional de trazos SVG locales.
  Migración conservadora de enlaces antiguos; fuentes y licencias documentadas.

- Sincronización multiplataforma con enlaces por skill, perfiles y protección del
  contenido ajeno; migración optativa con respaldos e inventario de propiedad.
- Instrucciones globales separadas de la guía de este repo y fusionadas por bloque.
- Validación real del formato de skills, comprobación de secretos del índice y
  remotes, hook opcional y pruebas aisladas en CI multiplataforma.
- Marca dentro de la skill de diseño; `cavecrew` quedó dormida hasta su retirada (véase arriba).
- MCP y permisos opcionales documentados, sin sustituir configuraciones existentes.

## 0.4 y anteriores

Véanse `knowledge/decisions.md` y el historial de Git.
