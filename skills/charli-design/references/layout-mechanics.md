# Mecánica de layout — agrupar, alinear, resistir

Destilado de **Better Layout** (Jakub Krehel, MIT,
<https://craftwork.design/skills/better-layout>), consultado el 2026-12-25.
Texto propio del canon. Cubre la mecánica espacial y de respuesta; la composición
editorial sigue en `layout.md`. Áreas táctiles y foco: `web/references/accessibility-review.md`.

## Principio

Un hallazgo necesita un fallo mostrable: recorte, solape, espejo roto o grupo
mal leído. Si el proyecto tiene escala de espaciado o sistema de densidad, manda
el suyo; estos números son el punto de partida sin sistema, no una norma extra.

## Agrupar y alinear

- **Espacio antes que líneas:** el espacio agrupa primero, las formas de fondo
  después, los separadores al final y solo donde el espacio no basta. El hueco
  entre grupos es al menos **2×** el interno (8px dentro ⇒ ≥16px entre grupos).
- Todo elemento interactivo se distingue del contenido estático: fondo, borde,
  subrayado o zona consistente (toolbar). Un control con pinta de texto no se
  lee como control.
- Pocos bordes de alineación compartidos; un paso de espaciado del proyecto por
  nivel de anidamiento (16px como default sin sistema).
- El contenido importante va arriba y al borde leading; en una fila, lo
  identificativo lidera y metadatos/acciones cierran. El orden visual iguala al
  DOM: nunca reordenes con `order`, `row-reverse` o placement de grid.
- Una acción primaria por vista; con más de 3 secundarias, a un menú. Vista corta
  que enlaza más hondo antes que vista larga con todo encima. (El color del
  primario es de `color-system.md`.)

## Espacio, chrome y scroll

- Todo contenido fuera de pantalla o colapsado necesita pista visible: el proyecto
  la define, el siguiente ítem asoma 16–32px, o hay control de disclosure. Un
  valor truncado que el usuario necesita tiene camino al completo.
- Entre controles con borde/relleno: desde 12px; entre glifos de controles sin
  borde (texto/icono): 24px contando el padding de cada botón. Compacto vale si
  las áreas táctiles no se solapan y cada control sigue distinguiéndose.
- Botones a ancho completo dentro de los márgenes (desde ~16px inline en móvil);
  edge-to-edge solo siguiendo chrome de plataforma establecido, con safe areas y
  distinguible del UI del sistema.
- **El contenido sangra, los controles flotan:** fondos/medios a los bordes del
  viewport; controles y texto dentro de márgenes y safe areas
  (`env(safe-area-inset-*)` solo es no-cero con `viewport-fit=cover`).
- El contenido pasa bajo el chrome pegajoso: `scroll-padding-block-start` =
  altura del header fijo. Los botones de ancho completo van dentro de los
  márgenes, no contra el borde físico.

## Responsive sin presets de dispositivo

- Breakpoints desde el contenido, no desde dispositivos: mantén el layout
  expandido hasta que deje de caber y entonces colapsa. Prefiere container
  queries para adaptación por componente; prueba primero el menor y el mayor
  tamaño soportados.
- Planifica para crecer: las traducciones se alargan (las cortas, proporcionalmente
  más; un label de una palabra es lo más arriesgado). Contenedores de texto con
  `max-width`/`min-height`, nunca `width`/`height` fijos; deja envolver a las
  filas. Prueba con pseudo-localización y una locale larga (alemán).
- Nunca estaciones una acción crítica donde redimensionar, zoom o scroll la
  recorten: flujo normal o chrome estable.

## RTL y propiedades lógicas

- Escribe lo dependiente de dirección con leading/trailing (`margin-inline-start`,
  `padding-inline-end`, `inset-inline-start`, `text-align: start`). Reserva
  físico izquierda/derecha para geometría física (insets de safe-area) y para lo
  que no tiene forma lógica (`translateX`, `background-position: left`,
  `float: left` en UI especular), que lleva override `[dir="rtl"]` explícito.
- `inset-inline-*` combinado con safe-area físico se rompe al espejar: usa físico
  con su inset + override RTL.

## Tabla de detección (antes de entregar)

| Patrón | Arreglo |
|---|---|
| `grid-template-columns: … 1fr` o hijo flex con texto largo desbordando | `minmax(0, 1fr)` en la pista; `min-width: 0` en el hijo |
| `width: 100vw` | `width: 100%` (100vw incluye scrollbar) |
| `height: 100vh` en panel móvil | `100dvh` |
| `height:` fijo en caja con texto | `min-height`, o `max-height` + `overflow-y: auto` |
| `@media (max-width: …)` dentro de componente reutilizable | `@container` en el padre |
| `container-type: inline-size` sin ancho definido | Dale ancho definido (si no, colapsa a 0) |
| `env(safe-area-inset-*)` sin `viewport-fit=cover` | Añade el meta o acepta 0 |
| Header sticky sin `scroll-padding-block-start` | Ajústalo a la altura del header |

HIGH: contenido o acción bloqueados en un viewport soportado; recorte/solape a
320px o 200%; sin pista hacia contenido oculto. Verifica anchos soportados,
320px, zoom 200% y espejo RTL; reporta lo no ejecutado como `Not verified`.
