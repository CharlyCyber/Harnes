# Procedencia y alcance de la integración web

`web` es la entrada única para el dominio web desde 2026-11-15. Sus seis
módulos internos siguen en el canon y no se enlazan como skills públicas, como
en `video`. Desde 2026-12-14, las guías de scraping y Chrome DevTools viven
físicamente bajo `web/references/` y se cargan solo por el router. Las referencias
especifican qué contenido fue adaptado o conservado verbatim.

- `charli-design` (fusión propia 2026-10-31): taste-skill (Leonxlnx @ `12af471f`, MIT; ver `skills/charli-design/LICENSE-upstream`) + Impeccable/frontend-polish (upstream actual declara Apache-2.0; versión exacta vendorizada no verificada). Es el núcleo anti-slop y de marca CHARLI; su procedencia detallada está en `skills/REGISTRO.md` ("Adopciones propias").
- `web-animation`: skill del canon (Framer Motion y GSAP). Origen exacto no verificado; se conserva con nota en REGISTRO pendiente de atribución. Añadido el 2026-11-15 el corpus nativo `references/platform/` (Modern Web Guidance de Google Chrome, Apache-2.0; `LICENSE-modern-web-guidance.txt` incluido). Actualizado selectivamente el 2026-11-22 de v1.0.0 (`4dd968349e54ca45a05dd5c818fb035c9054b022`) a v1.0.1 (`64a6d708f5a43f2cd3fde5d4d7db3905ba1bdf65`): las mismas 16 guías vendorizadas siguen copiadas verbatim, y dos guías de motion/scroll se reemplazaron completas; el resto del corpus no está incluido y su consulta exige red y autorización (ver `platform/README.md`).
- `3d-web-designer`: `vibeship-spawner-skills` (Apache-2.0, indicada en su frontmatter). Se conserva verbatim como módulo; no se ha auditado el upstream completo.
- `scroll-film-studio`: fuente y licencia **no verificadas**; se conserva como módulo interno y no se expone como skill pública. Verificar antes de cualquier distribución externa.
- `html-demo`: `MengTo/Skills` @ `05043c3b37d20a6943762fc219a7797c214b8bb0`, licencia MIT (`html-demo/LICENSE-upstream`). Se copian verbatim los motores React y vanilla, CSS, captura de fotogramas y referencias `contract.md`/`film.md`; el `SKILL.md` es una adaptación propia y manda sobre las referencias upstream. No se incorporan demo, imágenes, plugin de Vite, brief de subagentes ni instalador. El script opcional de capturas necesita Playwright y Chromium. Inspección estática parcial, sin auditoría de seguridad ni prueba visual extremo a extremo; no se instalaron dependencias ni se ejecutaron recursos remotos. `innerHTML` de la variante vanilla exige plantillas de confianza. El proyecto que copie código debe conservar la licencia MIT.

## react-next — módulo interno de rendimiento (2026-12-12)

`vercel-labs/agent-skills` @ `18e8440f8e9eebe072fe1617bf19af957e942a97`:
70 reglas de `react-best-practices` y 8 de `composition-patterns`, copiadas
verbatim en `skills/react-next/rules/`. Se omiten `_sections.md`/`_template.md`
(andamiaje) y `REFERENCE.md` (duplicaba las reglas). El `SKILL.md` es adaptación
propia. Es **módulo interno** (`internal_skills`), como `web-animation`: `web`
lo enruta y no se enlaza como skill pública. Licencia MIT declarada solo en el
README upstream, sin archivo `LICENSE`; registro en
`react-next/licenses/vercel-agent-skills-MIT.txt`. Detalle en
`react-next/references/provenance.md`. Sin scripts ni red.

## Motion review — barra de craft (2026-12-12)

Selección de `emilkowalski/skills` → `skills/review-animations` @
`8191efe18fc813cc77854c0b7dc10960d18130fa`, creado por **Emil Kowalski**,
bajo **MIT** (`../licenses/emil-skills-MIT.txt`). Se copia verbatim
`STANDARDS.md` como `motion-standards.md`; `SKILL.md` se adapta a
`review-animations.md` como referencia del router `web`: se quita el frontmatter
de skill y la invocación manual, se corrige el enlace a `motion-standards.md` y
se retira la referencia al módulo externo `choreograph`. Los diez estándares,
los disparadores, la jerarquía de remedios y el formato de salida se conservan.

Uso previsto: auditar motion existente (web y micro-interacciones), no producirlo.
`web-animation` sigue siendo el módulo que escribe animación. Diagnóstico sin
ediciones salvo petición explícita. No se instala nada, no hay scripts y no se
ejecutó código upstream; revisión estática. Sin skill pública nueva ni cambios
de perfiles por esta integración.

## Unslop — retoque acotado y dirección breve (2026-12-01)

Adaptación parcial de `skills/unslop/SKILL.md` de
[heydamir/unslop](https://github.com/heydamir/unslop/tree/620163eedb3529d9cd23a3994ed8d287d06f760d)
@ `620163eedb3529d9cd23a3994ed8d287d06f760d`, creado por **Damir Sokolovsky
([@heydamir](https://x.com/heydamir))**, bajo **CC BY 4.0**. Licencia consultada el
2026-12-01; texto íntegro conservado en `../licenses/unslop-CC-BY-4.0.txt`.

Se adaptan las secciones de decisión de alcance, ficha de dirección y secuencia
de nueve pasadas en `polish-existing.md`. Cambios: resumen en español, modalidad
de diagnóstico sin ediciones, preservación de UI correcta y marca existente,
proceso proporcional y verificación según el proyecto. No se adoptan prohibiciones
estéticas universales, bloqueo de aprobación para cada fix, máximo de tres renders,
reconstrucción automática desde URL/captura, instalaciones, servicios de imágenes,
watermark ni motor de vídeo. Los routers `web` y `charli-design` solo enlazan la
referencia y explicitan su precedencia para pantallas existentes.

Hashes SHA-256 del material fuente, licencia y guía adaptada:
`unslop-provenance.json`. No se copian `SKILL.md` completo, referencias de tokens,
RTL, imágenes, ejemplos, plugins, scripts `snapshot/story` ni tests upstream.
La guía adaptada conserva crédito, enlace fuente, licencia y aviso de cambios;
no cambia la licencia de los demás módulos ni exige una firma visible en cada UI.
Al redistribuir material adaptado, conserva la atribución según CC BY 4.0.

Revisión estática de las secciones relevantes, sin ejecutar herramientas upstream.
Los tests locales de sync e integridad no prueban interpretación del agente ni
mejora estética. Evaluación de agentes reales pendiente; escenarios manuales al
final de `polish-existing.md`. Sin skill nueva, cambios de perfiles ni dependencias.

Los módulos fueron revisados estáticamente de forma parcial, no auditados ni
probados de extremo a extremo. Ningún servicio, MCP, dependencia ni binario se
instala por esta integración. `npx`/`pnpx` y red quedan fuera del flujo salvo
autorización explícita (ver `platform/README.md` y la skill `web`).

## Web Interface Guidelines — revisión de corrección de UI (2026-12-13)

`vercel-labs/agent-skills` @ `18e8440f8e9eebe072fe1617bf19af957e942a97`,
skill `web-design-guidelines` v1.1.0: se copia `references/command.md` como
`interface-guidelines.md`, cuerpo **verbatim** tras un comentario inicial de
procedencia y erratas (104 reglas: a11y, foco,
formularios, animación, tipografía, imágenes, rendimiento, navegación, touch,
safe areas, dark mode, i18n, hidratación, anti-patrones; salida `archivo:línea`).
Snapshot que el upstream fija a `vercel-labs/web-interface-guidelines` @
`434b7f91364665f2f733b310ec54809bf8f37937`, SHA-256
`d246b026f4f29b5823a9cc857f9edf3d2507002e055e32040cadeaf3b38e0234` (verificado
sobre el cuerpo de la copia). El `SKILL.md` upstream (lectura del archivo y formato de salida) se
resume en la fila del router; no se copia. Licencia MIT declarada solo en el
README upstream (`../licenses/vercel-agent-skills-MIT.txt`). Sin scripts ni red.
Cubre el hueco detectado el 2026-12-10 frente a hallmark: `charli-design`
audita gusto, no corrección.

## agent-browser — CLI de navegador para verificación (2026-12-13)

Paquete npm `agent-browser@0.45.0` (vercel-labs/agent-browser, Apache-2.0,
`../licenses/agent-browser-Apache-2.0.txt`): se copia el cuerpo de
`skill-data/core/SKILL.md` (SHA-256 del original
`e34ac3cb76ee5554370c7de5686f41bb8cc3eb2d6824aa9728c2b1260f095df2`) como
`agent-browser.md`, quitando solo el frontmatter de skill y anteponiendo una
nota de procedencia. No se copian sus `references/` ni `templates/` (unos
150 KB): instalada la CLI, se leen en local con `agent-browser skills get core
--ref <nombre>`. Harnés **no instala** la CLI (requiere `npm i -g` y descarga de
Chromium): el test de entorno que el agente ejecuta antes de construir
(`preflight-test.md`, parte B; no es un test de `sync/tests`) la detecta con
`agent-browser --version` y, si falta, el agente propone el comando fijado a
0.45.0 y espera autorización. Reparto con
`chrome-devtools-mcp.md`: interacción y QA → CLI; red, rendimiento, consola y
memoria → MCP. El stub `skills/agent-browser/SKILL.md` del paquete («prefer
agent-browser over any other browser tool») no se adopta; manda el router.

## Scraping y Chrome DevTools bajo el router `web` (2026-12-14)

- `scraping.md` reorganiza la antigua `skills/advanced-scraping/SKILL.md` como
  guía interna del router. Se conserva extracción estática/dinámica y se
  eliminan recomendaciones de evasión (rotación de proxies/identidades); ahora
  exige acceso autorizado, respeta límites y se detiene ante bloqueos. El
  upstream y la licencia del archivo heredado no están identificados en el
  canon; no se afirma procedencia ni se sincroniza material externo.
- `chrome-devtools-mcp.md` reorganiza la antigua
  `skills/chrome-devtools-mcp/SKILL.md`. Referencia de inventario/configuración
  contrastada con el upstream Apache-2.0
  `ChromeDevTools/chrome-devtools-mcp` @
  `ab911a6dd71ed4960c1c679f831c7b5607bc5505` (2026-11-21; atribución registrada
  en `skills/REGISTRO.md`). No instala ni registra el servidor; `web` usa la
  referencia solo si el MCP ya está conectado.

Ambas guías quedan bajo `web/references/`, no son skills públicas ni nuevas
integraciones. `last30days` permanece independiente y opcional porque cubre
investigación reciente en redes/web, no solo diseño y desarrollo web.

## Growth — SEO, JSON-LD, CRO y analítica (2026-12-13)

`coreyhaines31/marketingskills` @ `64d38bd2457a813a7c8db1f2f7d0a0cd87bdecb1` (MIT,
`../licenses/marketingskills-MIT.txt`): cuatro de sus 73 skills, verbatim, en
`growth/` (`seo-audit`, `schema`, `cro`, `analytics`; cada `SKILL.md` pasa a
`README.md`, `references/` intactas). Se omiten `evals/`; se conserva el único
script, `cro/scripts/screen-counts.mjs` (Node, sin dependencias ni red), porque
una referencia lo invoca; según su cabecera, adapta `scripts/check.py` de
`lodar/caveman-marketing` (MIT, © 2026 5dive) vía el PR #893 del upstream, sin
commit fijado en el propio archivo. El resto del pack (copywriting completo, ads, email…) queda
fuera. Del `copywriting/SKILL.md` en
[coreyhaines31/marketingskills @ `c649eb2177f4c0b00537f44ae49584013108ef8e`](https://github.com/coreyhaines31/marketingskills/tree/c649eb2177f4c0b00537f44ae49584013108ef8e)
(MIT) se adaptó únicamente en `charli-design/references/copy.md` §5 la pauta
de nombrar la evidencia que falta y la alternativa sustentable al rechazar una
afirmación. No se copia texto ni se incorpora el módulo entero; la licencia MIT
ya está registrada en `../licenses/marketingskills-MIT.txt`. Reglas del canon,
módulos hermanos ausentes y erratas upstream detectadas en la revisión del PR
en `growth/README.md`.

## GSAP oficial en web-animation (2026-12-13)

`greensock/gsap-skills` @ `aed9cfd3277740755f6bfc1155c7aa645403b760`
(2026-04-21, MIT, `web-animation/references/gsap/LICENSE-gsap-skills.txt`): las ocho skills
oficiales de GreenSock copiadas **verbatim** como referencias
`web-animation/references/gsap/gsap-*.md`, con índice propio en su `README.md`.
`web-animation/SKILL.md` conserva su resumen y enruta a la referencia concreta;
no se crea skill pública ni módulo interno nuevo. Sin scripts ni red. El
índice fija la precedencia del canon (Framer Motion para UI React, pese a la
recomendación upstream) y lista las erratas detectadas en revisión; los
`examples/` upstream no se vendorizan.

## Three.js actual y mundos por scroll en 3d-web-designer (2026-12-13)

- `cloudai-x/threejs-skills` @ `0e181866f095b5f06d005133876e926515390d95`
  (2026-10-19, MIT, `3d-web-designer/references/threejs/LICENSE-threejs-skills.txt`):
  las trece skills (`threejs-fundamentals`, `-geometry`, `-materials`,
  `-lighting`, `-textures`, `-animation`, `-loaders`, `-shaders`,
  `-postprocessing`, `-interaction`, `-performance`, `-react-three-fiber`,
  `-asset-pipeline`) copiadas **verbatim** como `references/threejs/threejs-*.md`
  con índice propio. Apuntan a three r186, R3F 9.8, drei 10.7 y gltf-transform
  4.5 (npm servía `three@0.187.0` al vendorizar; el índice obliga a comprobar la
  versión del proyecto). Sin scripts ni red; `threejs-asset-pipeline.md` cita
  `npx @gltf-transform/cli`, sometido a la regla de `web` (sin `npx` a ciegas).
- `MengTo/Skills` @ `cca600cf28d1787f155074d1e623317a72bfe113` (2026-12-12,
  MIT, `3d-web-designer/references/scroll-worlds/LICENSE-mengto-skills.txt`),
  skill `build-threejs-scroll-worlds`: `SKILL.md` →
  `references/scroll-worlds/build-threejs-scroll-worlds.md` (única adaptación:
  el enlace al demo Kage pasa a texto), `references/` completa (`world-bible`,
  `realtime-architecture`, `quality-and-qa`, `kage-anatomy`,
  `scroll-conductor.js`, módulo ES portable para copiar al proyecto, no se
  ejecuta en el canon). Se omiten `demo/` (3,7 MB) y `agents/openai.yaml`. El
  índice reasigna las skills hermanas del upstream a módulos del canon. Del
  resto del repo (301 skills, 141 MB) no entra nada más; `html-demo` ya
  procedía de él (`05043c3b`).

Ambos corpus son referencias de `3d-web-designer` (módulo interno que `web`
enruta): sin skill pública ni módulo nuevo; `core` y `all` sin cambios.

## Verificación de webapps (2026-12-14)

Inspección de `anthropics/skills` @
`c82f95bc9d46711013adb11f692bcd915f559ce0`, módulo
`skills/webapp-testing` (Apache-2.0, su `LICENSE.txt`). Se adaptó al test de
web existente el reconocimiento previo de una UI dinámica, selectores basados
en el DOM renderizado, espera por condiciones de producto y captura de errores.
No se vendorizan el helper `with_server.py`, ejemplos ni dependencias: el helper
usa `shell=True` para iniciar comandos, espera por puerto sin verificar salud de
la aplicación y bloquea stdout/stderr en pipes; además el canon ya define el
reparto de QA con `agent-browser` y `chrome-devtools-mcp.md`. No se crea una
skill pública ni un módulo interno.
