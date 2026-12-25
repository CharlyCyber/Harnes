# Craftwork por MCP — recursos reales de catálogo para webs

Destilado de la doc oficial de Craftwork Design
(<https://craftwork.design/skill/docs>) y del paquete
`@craftwork-design/wizard@0.1.0` (MIT, revisado en estático el 2026-12-25),
consultados el 2026-12-25. Texto propio del canon. Inventario y registro:
`knowledge/mcps.md` §Craftwork y `config/mcp.json`. La dirección visual sigue
mandando en `charli-design`; este MCP es una fuente de recursos, no un segundo
sistema de diseño.

## Puerta solo-recursos (obligatoria cuando se invoca Craftwork)

- Sin MCP conectado no se usan assets de Craftwork. Si falta, el agente pide
  permiso **una vez** para instalarlo (al ver el AVISO del `refresh` o al
  necesitar el catálogo en una tarea). Si el operador acepta, el agente ejecuta
  el wizard **pineado** y no interactivo —verificado en el código de la 0.1.0:
  `--all` implica `-y`, y `mcp add -y` instala en todos los clientes detectados—:

  ```bash
  npx -y @craftwork-design/wizard@0.1.0 add --all -g
  npx -y @craftwork-design/wizard@0.1.0 mcp add -y
  ```

  Después verifica la detección (sensor de `sync/harnes.py`/`doctor`) y avisa
  qué clientes necesitan reinicio y dónde falta el sign-in OAuth —ese paso lo
  completa el operador en su cliente, con el navegador; el agente nunca pide
  tokens por el chat—. Si el operador rechaza, no se insiste hasta el próximo
  refresh. Nunca `@latest`, nunca auto-instalación sin permiso, y el `refresh`
  del Harnés tampoco instala nada: solo imprime el AVISO (sensor). Requiere
  Node ≥18.17 y red en la máquina; en una PC nueva este flujo es el bootstrap
  completo del kit.
- **Solo free.** Buscar e inspeccionar es gratuito; las descargas de pago (plan
  Pro) **no se hacen**: si el asset elegido es de pago, se elige alternativa
  gratuita o se deja el hueco vacío/tipográfico y se informa. Sin reintentos
  automáticos ante errores de descarga.
- Autenticación OAuth en el cliente, con nombre de conexión habitual
  `craftwork` (Streamable HTTP). Nunca pidas tokens por el chat ni rodees
  controles de acceso. Si la sesión caduca, reconectar desde el cliente.

## Cuándo usarlo (y cuándo no)

- Úsalo para **rellenar huecos reales**: componentes, layouts, fuentes, iconos,
  ilustraciones o inspiración de referencia cuando el proyecto no trae los
  suyos o el brief pide un salto de calidad tipo *awwwards*.
- **El proyecto manda.** Si ya tiene tokens, fuentes, librería de iconos o kit
  de componentes (propios o de cliente), se siguen esos — aunque contradigan
  una regla de gusto de Craftwork — y Craftwork solo cubre lo que falta.
- Las restricciones silenciosas (sector público, accesibilidad primero,
  regulado, infantil) ganan a la estética: un recurso deslumbrante que las
  contradice es un defecto.
- Preparación por llamada: `tools/list` para los esquemas vigentes y
  `craftwork_catalog` para qué entrega cada catálogo; si faltan tools de un
  catálogo, se salta ese catálogo y se dice. Prefiere `format: "json"` y lee
  `structuredContent` cuando exista; `isError: true` es fallo aunque el HTTP
  sea 200. Sin MCP, los metadatos públicos de solo lectura viven en
  `https://craftwork.design/.well-known/api-catalog` — no adivines rutas
  privadas ni enumeres el catálogo raspando.

## Flujo de trabajo con recursos

1. **Design read (una línea antes de codificar):**
   `Reading this as: <tipo de página> for <audiencia>, in a <familia de estilo> language, with <recursos clave>.`
   Si la dirección es realmente ambigua, una pregunta; si no, declararla e ir.
   Nombra además la **idea única** de la pieza — un motivo tomado del propio
   producto que layout, labels y motion repiten (un escáner de ajedrez: el
   tablero, las coordenadas como labels, las esquinas de escaneo). Una página
   de bloques limpios sin relación entre sí se lee descuidada.
2. **Diales** (varianza, motion, densidad, 1–10) según el tipo: una landing SaaS
   empieza ~`7/6/4`; un dashboard ~`3/3/8`. Decláralos en el read.
3. **Recursos en orden:** inspiración → layouts → componentes → fuentes →
   iconos → mockups. Las ilustraciones, últimas y raras: solo cuando la página
   las necesita de verdad. Por recurso: **find** (candidatos) → **inspect**
   (elegir uno) → **obtain** (el entregable real: fichero, código exportado o
   payload) y conectarlo al proyecto con sus tokens.
4. **Armonía entre piezas:** todo lo traído debe parecer de una misma familia
   visual (mismo mundo de forma, trazo y peso). **Una imagen equivocada es peor
   que ninguna:** un hueco vacío, tipografía, UI de producto o un fondo
   tranquilo son respuestas aceptables siempre.
5. **Acentos:** página típica (SaaS, dev-tool, fintech, dashboard…): el visual
   fuerte es el producto mismo (screenshot real, componente vivo, tipografía
   audaz); puede llevar **un** acento fuerte afín a su mundo (textura a
   sangrado, un objeto grande, una ilustración de apertura) si pasa la armonía —
   cero acentos se lee plantilla, tres se lee collage. Pieza *material-led*
   (evento póster, festival, campaña): una sola familia visual manda y el
   contenido se subordina a ella.

## Reglas de gusto que ya viven en el canon

No reimplementes: sin Inter por defecto ni glow morado, sin em-dashes ni
separadores de punto medio como decoración, nada de tres tarjetas iguales con
relleno, hero con un visual real — todo eso ya lo exige `charli-design`
(`tells.md`, `polish.md`, `brand.md`) y el test final «si se predice la
plantilla, ha fallado». Si la skill que instala el wizard (`craftwork-assets`)
queda presente en los directorios de agentes, **manda este router** (`web`) y
el sistema del proyecto: Craftwork consulta primero el catálogo solo para
assets que faltan, nunca para re-dirigir el diseño.

## Pre-flight antes de dar por buena una pantalla con recursos

- [ ] Design read + dials declarados y cumplidos a ojo
- [ ] Cada recurso traído pasa armonía (misma familia) y se cableó con tokens
      del proyecto, no con valores sueltos del catálogo
- [ ] Ningún asset de pago descargado; ningún placeholder fingiendo ser real
- [ ] Verificado en navegador real (captura en breakpoints reales) como el
      resto de entregas de `web`
- [ ] Lo no comprobado (MCP caído, catálogo no inspeccionado) se declara
      `Not verified`, no se disimula
