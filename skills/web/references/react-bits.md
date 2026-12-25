# React Bits vía registry de shadcn — componentes animados en proyectos React

Destilado de las docs oficiales de React Bits (MCP, skill e instalación),
su `SKILL.md` público y el repo `DavidHDev/react-bits`, consultados el
2026-12-25. Texto propio del canon. Inventario MCP: `knowledge/mcps.md`
§shadcn/React Bits y `config/mcp.json` (servidor `shadcn` pineado `4.24.1`).
La dirección visual sigue mandando en `charli-design`; esto es una fuente de
componentes para proyectos React/shadcn, no un segundo sistema de diseño.
Los patrones ya reimplementados en el canon (Threads, Lanyard, FlowingMenu,
Squares — ver `charli-design/references/brand.md`) siguen valiendo sin
instalar nada.

## Qué es (y qué no)

No hay un MCP propio de React Bits: hay un **registry** shadcn. El proyecto
declara en su `components.json`:

```json
{ "registries": { "@react-bits": "https://reactbits.dev/r/{name}.json" } }
```

y el MCP de shadcn (pineado en el inventario del Harnés) busca/inspecciona/
prepara la instalación. Instalar un componente **copia su código fuente al
proyecto** (variantes JS/TS × CSS/TW según el sufijo del nombre, p. ej.
`SplitText-JS-CSS`) junto a las dependencias que liste su ficha (GSAP, etc.):
pasa a ser código del proyecto y se revisa como tal.

## Puerta por proyecto y licencia

- Investigar el registry (índice en `https://reactbits.dev/llms.txt`, ítems
  en `https://reactbits.dev/r/{name}.json`) no instala nada y no necesita
  permiso. **Añadir el registry/MCP al proyecto, copiar un componente o
  instalar sus dependencias sí lo necesita**: se pide, se muestra el diff
  resultante y se conserva el aviso de copyright en los ficheros copiados.
- **Solo free.** Confirma que el ítem exacto (nombre case-sensitive) está en
  el registry free (`https://reactbits.dev/r/registry.json`) antes de
  instalar; React Bits Pro va con licencia comercial aparte y queda fuera.
  El índice general incluye Pro: no lo des por instalable.
- Licencia de lo free: **MIT + Commons Clause** — uso comercial permitido,
  incluso en productos de pago; prohibido vender, sublicenciar o redistribuir
  los componentes sueltos, en bundle o como servicio hosted. Lo que construyas
  *con* un componente es tuyo; el componente suelto, no.
- Sin proyecto React/shadcn no aplica: no se migra un proyecto a shadcn ni a
  Tailwind para colocar un componente. En vanilla/otro stack se reimplementa
  el patrón con `web-animation`, no se copia el componente.

## Elegir por lo que el visitante puede hacer

Empieza por la tarea, no por el efecto. Compara con lo que el proyecto ya
tiene (un control nativo o una imagen quieta ganan a menudo), coste a la
cantidad real de instancias y comportamiento táctil. Puntos de partida
(verifica siempre el nombre exacto y la variante en el registry):

| Necesidad | Candidatos | Detalle que decide |
|---|---|---|
| Luz tras un titular | `LightRays`, `GradientWaves`, `DotGrid` | Dirigir la atención, llevar un horizonte a través del tipo, o mostrar alineación precisa |
| Entrada de un título | `SplitText`, `FadeContent` | Escalonar palabras cortas o enfocar el lockup entero; el texto esencial visible ya en el primer paint |
| Tarjetas de producto | `SpotlightCard`, `FocusLens` | Sugerir cuál tarjeta está activa o dejar inspeccionar un detalle real; la tarjeta aún necesita enlace/botón |
| Explorar trabajo | `Masonry`, `DepthCarousel`, `LiquidDrag` | Mostrar mucho a la vez, recorrer una secuencia o poner un recorte y su título en escena |
| Navegación | `PillNav`, `CardNav` | Destinos directos o enlaces agrupados; comprobar ruta actual, atrás, Escape y retorno de foco |
| Ajustes y elecciones | `SquishSwitch`, `RubberSegment`, `GlideSelect` | Binario, pocas alternativas visibles o lista larga; separar borrador de guardado |
| Espera y progreso | `LatticeLoader`, `StatusMark`, `RefineFrame` | Sin duración conocida, estados explícitos de tarea, o preview de un trabajo de media |
| Actividad de agente | `SignalOrb`, `CallChip`, `SourceStack` | Estado de voz, llamada a herramienta o evidencia tras la respuesta, con la respuesta legible |

Busca en el índice por propósito y descripción, con términos relacionados
(«inspect», «zoom», «lens»). Antes de instalar, inspecciona el JSON del ítem
(`files[].content`): exports, props, unidades, defaults y dependencias.
Si la fuente no está disponible, di qué pudiste verificar. **Nunca inventes
un componente del registry ni su API.**

## Instalar (con permiso, en el proyecto)

1. Declara el registry `@react-bits` en el `components.json` del proyecto
   (arriba) y registra el MCP de shadcn del cliente si se va a usar para
   buscar/instalar (comando pineado en `config/mcp.json`; la doc upstream
   dice `@latest` — el canon usa el pin).
2. Instala con la CLI del proyecto usando el pin y el runner del proyecto
   (`npx shadcn@4.24.1 add @react-bits/<Nombre>`; en pnpm/yarn/bun el runner
   equivalente que ya use el proyecto), o copia a mano las fuentes del
   registry/Code tab en la variante JS/TS × CSS/TW correcta.
3. Revisa los ficheros copiados (diff completo: es código de terceros que
   entra al repo), instala solo las dependencias listadas por el componente
   (con el mismo permiso) y conserva el aviso de copyright.
4. Importa y úsalo como un componente más, retocado a los tokens del
   proyecto (el código instalado es del proyecto: se puede adaptar).

## Componer y verificar

- **Primero el frame quieto:** titular, media y acción reales en su sitio;
  un solo trabajo de motion por región. Si todo el movimiento se detiene, la
  jerarquía debe seguir leyéndose. El texto esencial no depende de que la
  animación de entrada termine para ser visible.
- **Fondos en capas:** la sección es dueña del fondo — `position: relative`,
  `isolation: isolate`, color de superficie real, altura desde el contenido.
  **Nunca** `position: fixed` ni `background-attachment: fixed` para fondos.
  Capa decorativa `absolute; inset: 0` con `aria-hidden` y
  `pointer-events: none`, recortando solo el arte. Encima del arte y debajo
  del copy va un shade suave (gradiente elíptico centrado en el grupo de
  texto; ayuda más al subtítulo que al titular, con contraste ≥4.5:1 texto
  normal y ≥3:1 texto grande). Texto, enlaces, focus rings y menús quedan
  encima, en flujo normal. Para cerrar el borde: desvanece la **capa de arte**
  hacia la superficie exacta de la sección siguiente (máscara o gradiente
  hacia ese color); una raya débil sin explicar se lee como accidente.
  En móvil se recompone la misma escena (otro origen/escala/crop), no se
  apaga el arte dejando una tira suelta bajo el botón.
- **Feedback ligado a eventos reales**, no decorativo suelto. Prueba motion
  interrumpido, teclado y táctil, operaciones lentas/fallidas y el cambio de
  preferencia de motion: el componente debe tener degradación respetable bajo
  `prefers-reduced-motion`, o se envuelve en la puerta de
  `web-animation/references/fluid-motion.md`. Contenido y controles usables
  sin efectos, siempre.

| Síntoma | Primer ajuste |
|---|---|
| El hero parece texto junto a una muestra de papel pintado | Restaura el campo completo: gradiente detrás del copy y detalle cruzando sus bordes |
| Óvalo oscuro visible alrededor del titular | Ensancha el falloff, baja la opacidad central, aleja el brillo mayor de las letras |
| El título se lee pero el subtítulo desaparece | Revisa el frame más brillante (en dark) / más oscuro (en light); refuerza el shade bajo el texto pequeño |
| La sección siguiente abre con una raya | Compara los últimos píxeles pintados con la superficie siguiente: endpoint de máscara, márgenes colapsados, backgrounds del padre |
| Todo grita igual | Pausa los loops; restaura primero el motion que explica el producto y quita la decoración que compite |
| Sigue pareciendo demo de librería | Sustituye copy, paleta y assets del ejemplo; reusa una forma/tempo/interacción propios del proyecto y ajusta las dimensiones por defecto a tu layout |

- **Rendimiento:** el coste se mide al número real de instancias y en un
  teléfono real (ver `web-animation/references/animation-performance.md`:
  qué propiedades se animan y en qué hilo corren los shaders/canvas de cada
  componente). Una pantalla que solo va bien en tu máquina no está verificada.
- **Pase visual final:** renderiza la página real; mira teléfono estrecho,
  el ancho donde el titular envuelve, desktop ancho y cualquier tema
  soportado; primer paint, frame brillante en movimiento, frame asentado y
  el punto medio hacia la siguiente sección. Acerca y aleja: si al alejar
  solo se ven líneas horizontales, cajas repetidas o una ilustración ajena
  a la oferta, simplifica y mira otra vez.
- Reporta como siempre: qué renderizaste, qué inspeccionaste en fuente y
  qué queda `Not verified` (type/build/interacción, consola, layout shifts).
