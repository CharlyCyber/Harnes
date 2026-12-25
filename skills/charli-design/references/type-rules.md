# Reglas de composición tipográfica — valores exactos

Destilado de **Better Typography** (Jakub Krehel, MIT,
<https://craftwork.design/skills/better-typography>), consultado el 2026-12-25.
Texto propio del canon: no se vendoriza el upstream. Complementa a `type.md`
(estudio de escala y familias) con la capa de *render*: cómo se comporta el texto
ya elegido. Las palabras son de `interface-copy.md`; la estructura semántica y el
contraste viven en `web/references/accessibility-review.md` y `color-system.md`.

## Principio: medido, no preferido

Un hallazgo necesita un fallo mostrable (recorte a 320px o al 200%, una palabra
huérfana, un número que salta). Los valores de abajo son exactos donde se afirma;
donde son heurística (tracking, ratio de escala, pairing), solo se reportan si
rompen la escala o el sistema del propio proyecto. Nunca propongas una tipografía
nueva —pagada o gratuita— salvo que la tarea sea cambiarla.

## Escala y roles

- Pocas fuentes: rara vez más de tres (las landings admiten más que las apps).
  Cada peso/tamaño extra diluye la jerarquía: manda peso+tamaño antes que añadir
  familias. Dos sans casi idénticas se leen como error; serif+ sans se lee como
  decisión.
- Define pocos tamaños con nombre semántico por rol (`text-body-sm` en equipo;
  `text-sm` basta en solitario) y empareja cada tamaño con su line-height y peso:
  un rol es una decisión, no tres.
- Los headings descienden con el nivel dentro de cada sección; un heading nunca
  va por debajo del cuerpo salvo overline deliberado.
- Suelo de legibilidad: bajo `18px`, peso `400` o mayor (los 100–300 solo desde
  ~`28px`, verificados contra el fondo). Cuerpo largo desde `16px`; UI desde
  `14px`; captions `13px`; rara vez bajo `12px`. Tamaños en `rem` para respetar
  la preferencia del navegador.

## Interlineado, tracking y medida

- Line-height **sin unidad** (nunca `px`/`rem`): display `1.1`, headings
  `1.2–1.3`, cuerpo `1.5–1.6`. Lo que envuelve a 3+ líneas necesita `≥1.4`
  aunque viva en una fila constreñida.
- Letter-spacing en `em`, no en `px`: headings `≥24px` en `-0.01em…-0.02em`;
  labels uppercase `≤14px` en `0.05em`; cuerpo en `0`. Kerning activado por
  defecto: `font-kerning: none` nunca es un arreglo.
- Medida de lectura larga: **60–75 caracteres** por línea, con tope explícito en
  cualquier unidad.

## Envoltura y truncado

- `text-wrap: balance` solo en titulares/descripciones cortas (nunca párrafos;
  Chromium lo ignora tras ~6 líneas). `text-wrap: pretty` en párrafos: evita la
  palabra viuda final sin riesgo.
- `overflow-wrap: break-word` donde una palabra larga, URL o ID puede escapar;
  `white-space: nowrap` en labels/badges que no deben partirse.
- Alineación `start` en UI; `justify` solo en layouts editoriales concretos.
- `tabular-nums` (`font-variant-numeric`) en relojes, contadores, precios y
  columnas numéricas; en prosa, cifras proporcionales.
- Truncar exige salida: una línea = `truncate`; varias =
  `display:-webkit-box` + `-webkit-box-orient: vertical` + `line-clamp`. Todo
  valor truncado necesita vía al texto completo (expandir, detalle o tooltip
  alcanzable por teclado). Nunca truncar lo que se compara (importes, fechas).

## Propiedades modernas, no etiquetas crudas

- Usa la propiedad cuando exista: `font-weight: 650`, no
  `font-variation-settings: "wght" 650`; `font-variant-numeric: tabular-nums`,
  no `"tnum"`. Deja `font-optical-sizing: auto`; hardcodea `"opsz"` solo si el
  diseño desacopla óptica y tamaño a propósito. Reserva etiquetas para ejes sin
  propiedad (`"GRAD"`, `"ss01"`).
- Carga **todas** las caras que el diseño usa: sintetizar un peso/estilo que la
  familia no trae deforma la letra. Desactiva síntesis solo tras verificar el
  stack de fallback, y solo el longhand no deseado.
- Puntuación tipográfica en lo renderizado (`…`, —, –, comillas curvas, NBSP);
  el código conserva comillas rectas. El texto guardado va en caso natural y el
  caso se aplica con `text-transform`.
- Subrayados desde la fuente (`text-underline-position/thickness: from-font`) o
  con offset/grosor ajustados; el color es lo único que se anima con fiabilidad
  (`skip-ink: none` no es arreglo).

## Formularios, idioma y smoothing

- Inputs a **16px** en móvil (si no, iOS hace zoom al enfocar y no deshace):
  súbelo en móvil o mantén `font-size:16px` reescalando con `transform`; pregunta
  cuál quiere el diseño, se ven distinto. Nunca `maximum-scale=1` (ver a11y).
- `-webkit-font-smoothing: antialiased` (+ `-moz-osx-font-smoothing: grayscale`)
  una sola vez en la raíz, nunca por componente.
- `lang` para comillas/guionado/pronunciación; `dir` en documento y donde cambie
  la dirección; `<bdi>` en valores de dirección mixta (nombres, números, URLs);
  nunca reordenes dígitos a mano.
- `text-box: trim-both cap alphabetic` como mejora progresiva en botones/badges
  donde el espacio de línea descentra el texto.
- Texto decorativo (drop caps, gradiente, outline) en CSS, no en imagen: debe
  seguir seleccionable y buscable. `user-select: none` solo en superficies de
  arrastre/gesto, nunca en la interfaz ni «porque el label se puede resaltar».

## Severidad y verificación

HIGH: texto ilegible, truncado sin salida, o recorte a 320px/200%. MEDIUM: rompe
el sistema tipográfico o la jerarquía de headings. LOW: pulido aislado.
Verifica: sin navegador, tamaños/pesos por nivel, line-height, unidades y medida
declaradas; con navegador, valores computados y redimensionado real con contenido
de verdad. Reporta lo no comprobable como `Not verified`; no apruebes lo no
inspeccionado.
