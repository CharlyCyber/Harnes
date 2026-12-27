# Revisión 2026-12-27 — storytold/craft-anything frente a la skill REA

Estado: **cerrada con adopción parcial de contenido** (operador,
2026-12-27: «súmale a REA todo lo nuevo y valioso»). Ejecutado: puntero
local restaurado en la skill REA + `references/clean-room-rebuild.md`
destilado + inventario a `v0.7.0`; el motor craft-anything sigue sin
instalarse ni verificarse. Revisión estática (API de GitHub, README/docs/`AGENTS.md`
vía sparse-checkout) el 2026-12-27; nada instalado ni ejecutado.

## TL;DR

- Como **motor**, craft-anything no suma nada nuevo hoy: ya estaba
  documentado como alternativa opt-in a REA el 2026-11-15
  (`skills/REGISTRO.md:793`, `knowledge/mcps.md:52`, `config/mcp.json:32`),
  sigue **early alpha** (release estable `v0.7.0`, 2026-12-08; HEAD
  `fa670de076be94b472661e4182478af18f7c7237`) y no está verificado en la
  máquina del operador. El propio upstream admite que el adapter de Codex
  «exists but hasn't been verified on a real install yet».
- Como **contenido para la skill** `reverse-engineer-anything`, suma en dos
  destilaciones concretas y acotadas (abajo), no como vendor: el repo
  **no contiene ningún `SKILL.md`** (0 en el árbol HEAD).
- **Deriva real detectada [Certain]**: `REGISTRO.md:793` y `mcps.md:52`
  afirman que hay un puntero a craft-anything en
  `reverse-engineer-anything/SKILL.md`; un grep actual devuelve 0 hits
  (la skill se sincronizó verbatim desde `morluto/rea` v63 @ `e726f89…` y el
  puntero local se perdió). Hay que repararlo o corregir las dos menciones.

## Qué es craft-anything hoy

- `storytold/craft-anything` @ `fa670de…`, 56.262★, MIT OR Apache-2.0
  (ambos ficheros de licencia en raíz), Rust 1.97+, ~37 MB de repo.
- Motor Rust de RE con **315 tools** en 17 toolsets (`docs/tools.md`,
  generado), cada una CLI + MCP: core 37, native 55, apple 14, formats 38,
  managed 8, android 14, java 6, **adb 24**, browser 24, javascript 11,
  runtime 14, frida 9, **application 17** (comparar/reconstruir),
  database 1, **projects 25**, setup 11, **build 7**. Desensamblador y
  decompilador propios (sin Ghidra obligatorio; Deep lo usa si está).
- Flujo de producto **Study → Build → Check → Ready**: estudia el target,
  un agente constructor (Claude Code primero, su propio `claude` sin tocar
  la cuenta) levanta un proyecto nuevo en el stack pedido, lo compara con
  el original (webs a 3 anchos, self-test de juegos, runs de apps) y
  refina por rondas. Proyecto en carpeta con `craft.json`, `capture/`,
  `app/`, `checks/`, `investigation.cany/`, `inbox/`.
- **Clean room por defecto**: no lee código ni fuentes del original; trabaja
  de lo visible (capturas, texto visible, layout medido) y rechaza las
  tools que mirarían dentro. **Deep** solo con autorización (todo el motor
  + Ghidra). Uso responsable declarado: nunca saltar DRM/logins/anti-cheat;
  no copiar logos/fotos/textos salvo titularidad confirmada. Ojo, matiz de
  su `docs/claude-code.md`: la garantía clean-room por herramientas solo
  está aplicada en el camino de Claude Code; otros agentes (Codex, Gemini,
  OpenCode…) «no están sujetos a esto» igual — el protocolo debe ser
  procedimental, no fiarse del enforcement.

## Solape con la skill REA actual

La skill (`SKILL.md` de 678 líneas + 8 referencias, ~3.240 líneas) ya cubre
el territorio de *evidencia*: rutas por tipo de artefacto (nativo, managed,
JS/ASAR, Android APK, bundles Apple, firmware, pcap, IL2CPP, Bun/Deno…),
tools Frida en `runtime-observation.md`, comparaciones de versiones en
`evidence-workflows.md`, y al cerrar: «cuando pidan construir algo, usa las
herramientas normales de código y separa comportamiento observado de
decisiones de diseño». El modelo evidencia/incertidumbre/hallazgos es
equivalente (REA: Evidence IDs + Unknown history + finding ledger en su
workflow por fases; Craft: `core_evidence_*`, `core_unknowns_*`,
`core_hypothesis_*`, `core_finding_*`, summary-first con paginado).

Aportaciones diferenciales de Craft que REA **no** tiene (grep: 0 hits de
`clean-room` y sin protocolo rebuild-check en `reverse-engineer-anything/`):

1. **Modo clean-room con separación de roles**: quien opera la app
   propietaria solo escribe especificación de comportamiento; quien
   construye no opera esa app ni lee su instalación ni fuentes GPL/LGPL/
   AGPL (regla 23 de su `AGENTS.md`). REA es Deep por naturaleza (decompila);
   no tiene protocolo para el caso «recrear comportamiento sin mirar
   código», que es justo el caso con riesgo legal.
2. **Bucle rebuild→check como protocolo**: baseline capturada del original
   (capturas a 3 anchos/flujos/self-test), lista de desajustes, rondas de
   refinado hasta cerrar, y evidencia de similitud separada de la
   confianza de la evidencia. REA termina en la investigación; su
   `environments.md`/`desktop-build.md` construyen *AgentEnv bundles*
   (entornos para entrenar/evaluar agentes), que es otro entregable — no
   un clon de producto verificado. (Para webs, el compare fotograma a
   fotograma ya existe en `video/scripts/reanimate/`; el hueco es apps/
   juegos y el protocolo general.)
3. **Motores propios sin prerrequisito externo**: Craft desensambla/
   decompila en Rust puro; REA nunca instala Ghidra/IDA/JADX y sus tareas
   nativas CLI exigen el engine elegido. Como motor alternativo opt-in ya
   estaba inventariado; el valor aquí es solo el puntero correcto y la
   condición de uso (provider REA ausente + Deep autorizado).
4. Menores: toolset **adb** (teléfono conectado; REA Android es estático
   vía APK) y toolset **application/projects/build** (ledger de rebuild,
   `app_coverage_evaluate`, `app_rebuild_claim_check`, presupuestos de
   build/activos). Nicho; no justifican nada por sí solos.

Descartado: vendorizar el engine/app/docs (es un producto Rust con GUI
egui, `setup` que escribe la config del agente y `engines_install` que
descarga en runtime; su README advierte que instalar dependencias del
build ejecuta código — npm/cargo/python — y hay que pedir permiso por
tipo de comando). Tampoco su `AGENTS.md`/pitfalls como contenido: reglas
de su repo (claims, ramas `feature/<id>`), y lo genérico ya está en el
harnés (`knowledge/failures.md`, gate de `knowledge/gardening.md`).

## Propuesta mínima (si se aprueba)

1. **Reparar la deriva**: puntero local a craft-anything visible desde la
   skill —apéndice local marcado como adaptación Harnés al final del
   `SKILL.md` de REA + nota en su `provenance.md` para re-añadirlo tras
   cada sync desde upstream— y actualizar `knowledge/mcps.md` /
   `config/mcp.json`: versión `v0.6.1` → `v0.7.0` (2026-12-08), sigue
   early alpha no verificado. Sin registrar ni instalar nada.
2. **Una referencia local nueva** en `reverse-engineer-anything/references/`
   (redacción propia destilada de `README.md` + `docs/claude-code.md` citados
   en §2, atribución MIT OR Apache-2.0): protocolo clean-room (roles,
   qué puede mirar cada uno, no copiar assets/textos sin titularidad,
   nunca saltar DRM/logins) y bucle rebuild-check (baseline, checklist de
   desajustes, rondas, cuándo parar, qué evidencia separa de similitud).
   Presentada como ruta solo si el encargo es «recrear comportamiento»,
   distinta de AgentEnv y del análisis REA de evidencia.

Sin disparador (un encargo real de recrear un target), la parte 2 puede
quedar como nota corta en `provenance.md` en vez de referencia completa.
