# Procedencia y alcance de la integración web

Skill `web` como entrada única (2026-11-15). No mueve directorios: los cuatro
módulos viven en su sitio como **módulos internos** del canon (no se enlazan
como skills públicas), como en `video`. Contenido propio sin reescritura.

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
