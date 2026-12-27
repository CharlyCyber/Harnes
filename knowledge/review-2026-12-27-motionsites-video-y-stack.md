# Revisión 2026-12-27 — MotionSites, vídeo de YouTube y stacks de las fotos

Estado: **cerrada sin adopción** (operador, 2026-12-27: «si no aportan mucho,
no»). No se integra nada en el canon; este informe queda como evidencia de la
revisión. Reabrir solo con un disparador real (p. ej. un encargo que necesite
Rapier, Remotion o dominio Godot), evaluando esa pieza sola.
Revisión estática (lectura de código/docs y metadatos de GitHub vía
API el 2026-12-27); ningún upstream se instaló ni se ejecutó, y no hay A/B con
agentes reales. Formato comparable al de las revisiones de `skills/REGISTRO.md`:
si se aprueba, el cierre se registra allí con la procedencia fijada.

Canon contrastado: `python sync/harnes.py audit` → «596 documentos, 45 skills,
2 perfiles; sin errores». 13 skills públicas (`core` = 5), routers únicos
`web` y `video`, módulos internos cargados bajo demanda.

## Veredicto en una tabla

| Fuente | Aporta algo nuevo al harnés | Veredicto propuesto |
|---|---|---|
| MotionSites `claude-skill` (3 skills, 32 prompts) | **Sí, parcial**: biblioteca de prompts cerrados (10 cinematic + 7 walk-in), 58 recetas `techniques/`, `scrub.js` ejecutable y rúbrica de revisión con captura temprana. El método (start from a finished design + film scrubbed + swap) ya está en `scroll-film-studio` | Destilar/vendorizar lo MIT bajo routers existentes; **no** vendorizar `examples/` ni `media/` (licencia restringida) ni la credit line |
| Vídeo «12 Free Tools…» (Payton Bilodeau, 2026-12-18) | **Poco nuevo, mucho ya integrado**: HyperFrames, remotion-to-hyperframes, REA/Video, yt-dlp ya están. Huecos reales y pequeños: Remotion como segundo motor, Blender MCP, checklist OBS (mono + test 5 s), packaging de miniatura con test ciego, publicación programada | Micro-destilaciones baratas sí; segundo motor, apps de escritorio y posting solo como herramientas externas vigiladas, con disparador real |
| Foto 1 (stack web: three.js, Rapier, postprocessing, Transformers.js, meshoptimizer, Vite, Playwright) | three.js y meshoptimizer **ya están a fondo**; Playwright ya se usa como dependencia opt-in. Nuevo de verdad: física con Rapier, decisión pmndrs vs addons, ML en cliente con Transformers.js | Filas de decisión en `3d-web-designer`/`web` primero; módulos solo tras primer uso real |
| Foto 2 (Jolt, Terrain3D, Effekseer, godot_voxel, recastnavigation, material-maker, ozz-animation, meshoptimizer, FastNoise2, The-Forge) | Es un stack **C++/Godot de videojuegos nativos**, no web. Solo meshoptimizer aplica tal cual (ya cubierto). Rapier.js es el contrapeso web de Jolt | No adoptar como stack; registrar la nota Jolt=nativo/Rapier=web. Abrir dominio Godot solo si el operador lo pide |

La verdad incómoda primero: la mayor parte de lo vistoso ya está dentro, y dos
de las fuentes traen letra pequeña que impide copiarlas tal cual (licencias
parciales en MotionSites y Remotion sin licencia en su repo de skills;
Tesseract con términos comerciales y arbitraje). Adoptar «todo» haría crecer
el canon contra la ley vigente del harnés —menos es más, sin runtime nuevo—.

## 1. MotionSites-AI/claude-skill

- `Motionsites-AI/claude-skill` @ `4640d533afb890373df94e8e8f7f39c62174ecd7`
  (push 2026-12-26), plugin `motionsites-web-builder` v3.1.0, 3 skills:
  `cinematic-scroll-websites`, `walk-in`, `motionsites-web-builder`.
- **Licencia partida** (`LICENSE`): todo MIT **excepto** las carpetas
  `examples/` y `media/` del Web Builder, que son © MotionSites: se pueden
  usar para construir webs (también de clientes) pero **no redistribuir como
  colección de prompts/media**. Eso descarta vendorizar los 15 ejemplos del
  builder y las contact sheets; los prompts de cinematic (10) y walk-in (7)
  sí son MIT.
- Conflicto menor con el canon: su SKILL exige una credit line con enlace a
  motionsites.ai en la primera entrega. Precedente del harnés (p. ej.
  `agent-browser`): no se adoptan los stubs de marketing upstream; la
  atribución vive en `REGISTRO.md`/`provenance.md`, no en cada entrega.

### Qué ya cubre el harnés (solape alto) [Certain]

| MotionSites | Ya en el harnés |
|---|---|
| Método walk-in: film scrubbed por scroll, un solo valor de tiempo, posters, nunca `currentTime`, no re-encodear, joins exactos | `scroll-film-studio/SKILL.md` + `references/engine.md` (incluida ya la variante WebCodecs destilada de `Motionsites-AI/walk-in-skill` @ `cdcd866c`, MIT, «read statically») y `references/playbook.md` §10 ya indexa 6 de los 7 arquetipos walk-in |
| Scroll cinematográfico / scrollytelling en general | `scroll-film-studio` (Lane A GSAP/Lenis, Lane B film), `3d-web-designer/references/scroll-worlds/` (MengTo, mundo three.js persistente), `web-animation/` (GSAP oficial + plataforma nativa Baseline) |
| Empezar desde un diseño real y adaptarlo a la marca | `charli-design` (dirección de arte, anti-slop), `web/references/polish-existing.md`, `html-demo/` (motores de demo) |
| Captura y «mira el resultado» | `html-demo/scripts/shoot.mjs` (Playwright opt-in), `web/references/agent-browser.md`, `preflight-test.md` (probe + verificación) |

### Qué es genuinamente nuevo

1. **Biblioteca de prompts cerrados y ejecutables** (17 prompts, ~4.700
   líneas): cada uno es la spec completa de una web acabada —assets con
   medidas (p. ej. clips 1920×1080/25fps/106 frames), tokens, sistema de
   escala `--u`, copy por escena, checklist de aceptación—. El harnés enseña
   el *método* (entrevista → conceptos → cadena de clips); MotionSites aporta
   *ejemplos resueltos* listos para clonar y adaptar. Es la diferencia entre
   enseñar a cocinar y guardar recetas probadas. Incluye el séptimo walk-in
   (`climbing-gym`) que el playbook actual no tenía.
2. **`scrub.js` como código**: decodificador runtime completo (worker +
   mp4box + WebCodecs, ventana de ~40 bitmaps, stills de respaldo, `focus`/
   `focusY` móvil). El harnés destiló el concepto sin copiar código y su
   default sigue siendo frames JPEG pre-extraídos (decisión ya razonada en
   `engine.md`). El archivo sería «copiar al proyecto» bajo demanda, con dos
   pegas a tratar: carga mp4box desde unpkg fijado `0.5.2` (cadena de
   suministro: pinear/registrar, como se hace con otros CDN) y que solo
   cubre el carril runtime, no el default.
3. **58 recetas `techniques/` con índice por coste** (light/medium/heavy,
   «una firma + 2–4 apoyos, máximo un heavy»): implementaciones vanilla
   single-file con parámetros premium y variante React. Solapa con
   GSAP/Framer de `web-animation` y con `charli-design/references/motion.md`,
   pero empaqueta botones/superficies/tipo concretos (liquid glass, magnetic,
   split-text…) en recetas copiables. Encaja en el patrón ya usado para GSAP
   y three.js: vendorizar verbatim con licencia, cargar bajo demanda desde
   un índice.
4. **Rúbrica de revisión 1–10** (media ≥8, ninguna <7) + chequeo de
   *early frame* a 0,35 s contra el flash blanco. El `shoot.py` upstream
   exige `pip install playwright` (contra la regla del canon de no instalar
   sin permiso), pero sus comprobaciones QA —elementos que desbordan, fuentes
   cargadas, H1 real, vídeos rotos— son destilables a `html-demo`/`web`
   sin adoptar el script.
5. **Media shelf** (76 vídeos de fondo en `media/MEDIA.md` + sheets):
   práctica (elegir por ojo, URL exacta por mood, nunca inventar URLs), pero
   vive en la carpeta de licencia restringida y son hotlinks a CloudFront.
   Propuesta: no vendorizarla; como mucho, referencia externa bajo demanda
   con verificación de derechos como cualquier stock (`media-use`).

Descartes explícitos de este repo: MCP de MotionSites (upsell a servicio
externo; el canon no instala MCP sin aprobación, ver `knowledge/mcps.md`),
la adaptación a builders Lovable/Bolt/v0 (`builders.md`, 19 líneas: menor,
solo si se pide un prompt para otro builder), y la credit line.

## 2. Vídeo de YouTube: «12 Free Tools That Make AI INSANE at Video Editing»

Payton Bilodeau, 2026-12-18, 23 min. Es una lista de herramientas/escritorio
con strikes de autoría propia al final (Vibe Edit/Package/Feedback son suyos;
`paytonbilodeau/vibe-edit` ★21). Contraste con el canon:

| # del vídeo | Estado en el harnés | Veredicto |
|---|---|---|
| 1 HyperFrames | **Integrado**: 12 módulos internos + router `video`, launcher propio | Nada |
| 2 Remotion (+ Remocn, Desktop Kit) | Solo `remotion-to-hyperframes` (port puntual). Remotion como motor de plantillas reutilizables **no** está; su repo `remotion-dev/skills` **no tiene fichero de licencia** (no vendorizable tal cual) y Remotion se licencia free solo para individuos/≤3 empleados | Decisión del operador: nota externa vigilada (con Remocn MIT y Desktop Kit MIT ★35) o carril nuevo solo si un encargo real reutiliza plantillas |
| 3 Tesseract by Mirage | No está. Motor 3D GPU con 5 skills, pero términos comerciales (gratis <1M$ facturación, arbitraje obligatorio §12), no open source | Herramienta externa como mucho; no canon |
| 4 ArtCraft / Craft Anything | No está (17 apps tipo Adobe, CLI). Apache-2.0, ★44k, temprano según el propio vídeo | Externo vigilado; Craft Anything solapa con REA ya evaluado |
| 5 Scarlet | No como app. El corte de filler/silencios ya existe en `video-use` (Scribe word-level + EDL + self-eval en cada corte) | Externo vigilado para talking-head con timeline GUI/export a DaVinci-Final Cut |
| 6 Instagram Edits Desktop | No. MCP propio, solo Apple Silicon, app abierta y cuenta IG | Externo; fricción plataforma |
| Tip: «learning pass» | **Ya existe más estricto**: `video/references/style-design-loop.md` §6 (`style-rules.md` ≤7 reglas; feedback = cambiar una regla, que debe fallar en la versión mala) + gate de `knowledge/gardening.md` | Nada; es el mismo principio con enforcement |
| 7 FFmpeg / faster-whisper / WhisperX / JS canvas / Blender(+MCP) | FFmpeg sí (`video-use`, `editing.md`). Whisper: API cloud por segmentos en `analizar-videos`, Scribe en `video-use`; **word-level local (WhisperX/faster-whisper) no**. Blender: solo menciones como pipeline; **Blender MCP no** | Micro-destilación posible: opción local word-level para edición (privacidad/cortes exactos) y nota Blender MCP como externo |
| 8 yt-dlp + Agent Reach | yt-dlp sí (evaluado el 2026-12-14). Agent Reach (★125k, MIT): CLI «ojos» X/Reddit/YouTube/GitHub/Bilibili/XHS sin API fees; solapa con `last30days` + scraping + yt-dlp, pero sus canales sociales no están | Vigilar; no instalar (README con patrocinadores de proxies/scraping: revisar antes de cualquier uso) |
| 9 REA Video + REA | **Evaluado e integrado en principios** el 2026-12-14; `reverse-any-video` reconstruye a HyperFrames fotograma a fotograma | Nada |
| 10 OBS Studio | Captura/grabación **no cubierta**: `editing.md` revisa audio al editar, pero no hay checklist de grabación (voz en mono, test de 5 s, escenas/hotkeys) | **Destilación barata**: 4 líneas en `video/references/editing.md` o `website-demo.md` |
| 11 T3 Code | Es un host/orquestador multi-agente, no una skill. El harnés resuelve el multi-cliente sincronizando el canon; no orquesta suscripciones | Fuera del canon (herramienta del operador si acaso) |
| 12 Posting (navegador + Composio + cua-driver) | **Inexistente en el canon**: sin posting, sin Composio, sin computer-use propio. El autor admite que X cobra por post vía API y que no sabe si publicar por API afecta al alcance | Dominio nuevo: solo nota externa con aprobación humana final; no skill sin encargo |
| Honorables: Vibe Package | Packaging de miniatura (4 propuestas lado a lado en feed/móvil, blind pick, squint test) **no existe** (`brag` cubre póster/take, no test de packaging) | **Destilación barata**: test ciego en `video/references/preflight-test.md` [Likely] |
| Vibe Feedback | UI de anotación sobre frame; el concepto ya está en `hyperframes-studio` («felt note» → cambiar lo medible) + `reanimate/compare.ts` (diff por frame) | Externo como mucho |
| Ardia (navegador GPL-3.0), V2 (versionado de vídeo), Openverse, Modal | Ardia: navegador completo con MCP (rename de Helium) — el harnés retiró el MCP de Playwright por duplicar chrome-devtools. V2/Openverse/Modal: nichos | Vigilar Openverse ya está en `media-use`; el resto, fuera o nota de una línea |

## 3. Foto 1 — stack web

| Repo | Frente al harnés |
|---|---|
| three.js (`mrdoob/three.js` ★122.875 en la foto, 119.628) | **Duplicado total**: 13 referencias vendorizadas (API r186) en `3d-web-designer/references/threejs/` |
| Rapier (`dimforge/rapier.js`, migrado al monorepo `rapier/typescript`) | **Hueco real**: `threejs-interaction.md` cubre raycast/drag, sin motor de física. Rapier = rigid bodies WASM, timestep fijo, colliders. Nuevo módulo de referencia solo con primer uso (configurador con piezas que caen, escena jugable) |
| postprocessing (`pmndrs/postprocessing`, Zlib ★3.195) | Solape alto: `threejs-postprocessing.md` ya cubre EffectComposer + passes + pipeline WebGPU/TSL. pmndrs es la alternativa ergonómica (Effect, MSAA WebGL2). Falta solo la fila de decisión «cuándo pmndrs vs addons» |
| Transformers.js (`huggingface/transformers.js`, Apache ★16.534) | **Hueco real**: ML en cliente (clasificar, segmentar, ASR/TTS, embeddings) sin servidor. Nada en `web`/`3d-web-designer`. Módulo nuevo solo si se construyen webapps con IA en cliente; ojo a peso de modelos y caché |
| meshoptimizer (`zeux/meshoptimizer`, MIT ★9.710) | **Ya cubierto a fondo**: `threejs-asset-pipeline.md` + `threejs-loaders.md` (meshopt, decoder, gltf-transform, KTX2) |
| Vite (`vitejs/vite`, MIT ★85.075) | Sin hueco: el canon conserva el stack del proyecto (si usa Vite, se usa Vite) y `html-demo` evita build a propósito. Nada |
| Playwright (`microsoft/playwright`, Apache ★103.550) | Presente como dependencia opt-in ya gobernada (`reanimate/capture.ts`, `html-demo/shoot.mjs`, `preflight-test.md`: no instalar). El MCP de Playwright se retiró a propósito (duplicado de chrome-devtools). Hueco menor: autoría de tests E2E `*.spec.ts` si un proyecto ya usa Playwright Test |

## 4. Foto 2 — stack de videojuegos C++/Godot

Leída con API de GitHub, es un stack de motor nativo (Godot/C++), no de web:
`jrouwe/JoltPhysics` (MIT ★13.682, «Horizon Forbidden West, Death Stranding 2»),
`TokisanGames/Terrain3D` (Godot 4), `Effekseer/Effekseer` (partículas para
juegos), `Zylann/godot_voxel`, `recastnavigation/recastnavigation` (Zlib,
navmesh), `RodZill4/material-maker` (texturas procedurales sobre Godot),
`guillaumeblanc/ozz-animation` (skeletal C++, licencia no estandarizada en
GitHub), `zeux/meshoptimizer` (el único que cruza a web, ya integrado),
`Auburn/FastNoise2` (ruido SIMD C++17) y `ConfettiFX/The-Forge` (framework de
rendering C++ multiplataforma/consolas).

Para un harnés cuyo 3D es web (three.js/R3F en proyectos del usuario), el
90% no aplica: Terrain3D/godot_voxel/material-maker presuponen Godot;
The-Forge/ozz/FastNoise2-C++ presuponen binarios propios. Lo reutilizable es
conceptual y cabe en dos filas de decisión en `3d-web-designer`: Jolt =
física nativa de juegos; su equivalente web es Rapier.js. Recast concept
(navmesh) solo interesaría en escenas web explorables con personajes
autónomos. Abrir un dominio «Godot/juegos» es una decisión de alcance del
operador, no una mejora incremental.

## 5. Paquete recomendado (si se aprueba, por fases)

Fase 1 — destilaciones baratas, sin vendor ni dependencias:

1. `video/references/editing.md`: checklist OBS (mono, test 5 s, escenas) y
   nota de transcripción local word-level como opción de privacidad.
2. `video/references/preflight-test.md`: test ciego/squint de packaging.
3. `web`/`html-demo`: chequeo de early-frame y overflow listados en el QA.
4. `3d-web-designer`: filas de decisión Rapier vs Jolt, pmndrs vs addons.

Fase 2 — vendor MIT con pin y provenance (patrón GSAP/three.js):

5. Prompts cinematic+walk-in bajo `scroll-film-studio/references/` (con el
   7.º arquetipo) y técnicas bajo `web-animation/references/` empezando por
   el INDEX (21.º patrón: cargar una receta, no las 58).
6. `scrub.js`: evaluarlo como script copiable al proyecto en el carril
   runtime, fijando mp4box y registrando el CDN; el default JPEG no cambia.

Fase 3 — solo con disparador real (un encargo, no la lista):

7. Remotion como segundo motor; módulo Transformers.js; módulo Rapier;
   dominio Godot; posting/Composio. Hasta entonces: notas externas en
   `REGISTRO.md` sin código vendorizado.

## 6. Preguntas para el operador

1. ¿Apruebas el paquete Fase 1 + Fase 2 (destilaciones y vendor MIT de
   MotionSites bajo routers existentes, sin `examples/`/`media/` ni credit
   line)? Responder «sí» lo aprueba tal cual.
2. ¿El harnés sigue web-first (sin dominio Godot/juegos), registrando la
   foto 2 como nota de decisión? Recomendado: sí.
3. ¿Remotion y posting quedan como herramientas externas vigiladas, sin
   segundo motor ni skills de publicación hasta un encargo real?
   Recomendado: sí.
