# Valores exactos de pulido de interfaz

Destilado de **Better UI** (Jakub Krehel, MIT,
<https://craftwork.design/skills/better-ui>), consultado el 2026-12-25.
Texto propio del canon. Se aplica cuando la interacción ya es sólida: un hallazgo
de pulido nunca gana a una interacción rota. La dirección va en `taste-core.md`;
el render de texto en `type-rules.md`; la revisión de motion, en `web-animation`.

## Superficies

- **Radio concéntrico:** donde dos superficies comparten inset visible y parejo,
  `radio exterior = radio interior + padding + borde`. Pasado 24px de padding o
  con padding asimétrico deliberado, trátalas como superficies separadas con su
  token.
- **Alineación óptica** donde la geometría «se ve mal»: ~2px menos de padding en
  el lado del icono, triángulos de play desplazados hacia la punta, glifos
  asimétricos corregidos en el SVG. Son punto de partida juzgado a ojo.
- **Sombras para elevación, bordes para estructura:** el borde que solo crea
  profundidad se sustituye por `box-shadow` translúcido en capas. Bordes en
  divisores, separadores, celdas y estados seleccionados; también en inputs
  (límite 3:1). Como forced-colors elimina toda sombra, acompaña el anillo con
  `border: 1px solid transparent`.
- **Contorno en imágenes** de contenido: `1px` inset 1px en negro puro
  `oklch(0 0 0 / 0.1)` / blanco puro `oklch(1 0 0 / 0.1)` en dark. Nunca un casi-
  negro de paleta ni el acento (franja tintada). Salta arte transparente (logos,
  ilustraciones).
- Una convención deliberada y consistente (p. ej. «sin sombras») es preferencia,
  no hallazgo. El mismo detalle hecho de dos maneras en el proyecto, sí.

## Motion de estado (valores cerrados)

- Cambios de estado interactivos con **transiciones o springs** que se
  re-apuntan al revertir; los keyframes corren en línea fija y no pueden
  invertirse (reservados a secuencias de una sola vez). Nunca `transition: all`:
  nombra las propiedades exactas.
- **Press:** escala `0.96` en `150ms` ease-out; un botón disabled nunca escala
  (`enabled:active:` / `:not(:disabled):active`). Valores menores (0.95, 0.90)
  son defecto, no matiz.
- **Alta frecuencia = sin animación:** tecleo, hover de fila y cambio de tab van
  instantáneos o ≤150ms solo en `opacity`/`background-color`. Lo expresivo queda
  para lo infrecuente (primera carga, éxito, vacío). Todo cambio animado deja
  además una pista estática (color, icono, label).
- **Stagger** de entradas infrecuentes en chunks semánticos (título, descripción,
  acciones) a `100ms`, cada uno opacity + `4px` blur + `12px translateY` en
  `300ms` ease-out. Nunca en interacciones rutinarias.
- **La salida es menor y más corta que la entrada:** opacity + blur 4px +
  `-12px translateY` fijo en `150ms` ease-out; salir por completo solo donde el
  destino significa (drawer). Donde el movimiento no informa, corte instantáneo.
- En `AnimatePresence` de swaps de estado, `initial={false}` para que el default
  no se anime al montar; nunca alrededor de una entrada intencional (hero).
- **Iconos contextuales** (play/pausa, copiar/copiado) con cross-fade: escala
  `0.25→1`, opacity `0→1`, blur `4px→0`; con librería de motion,
  `{type:"spring", duration:0.3, bounce:0}` — bounce siempre 0. En tabs y
  acciones de hover de fila rige la regla de alta frecuencia (sin animación).
- **Suprime transiciones al cambiar de tema:** desactívalas, fuerza flush de
  estilos y restaura al frame siguiente; si no, el switch se emborrona entero.
- Todo movimiento tras `prefers-reduced-motion: no-preference`; bajo reduced
  motion, cross-fade de opacidad en vez de slides/scales/blur (la obligación es
  de a11y; ningún recipe se entrega sin esa puerta).

## Iconos

- El trazo del icono sigue al peso del texto vecino (~1.5px a 400, ~2.5px a 700).
  Una librería de iconos por superficie.
- Un SVG, recoloreado por estado: `currentColor` y hover/seleccionado/disabled
  desde color/opacidad CSS, nunca assets separados ni `fill/stroke` hex.
  Outline por defecto; relleno marca el estado activo. En RTL espeja solo los
  iconos cuyo significado sigue la dirección de lectura.
- `will-change` solo con propiedad nombrada (nunca `all`), solo tras ver el
  salto o medir frames perdidos, y solo en el elemento que anima.

## Hover, scroll y tema

- Hover solo tras `@media (hover: hover)` (en Tailwind 4 el `hover:` ya compila
  ahí; en v3 no). En táctil el `:hover` se queda pegado tras el tap. Si el
  control dibuja su propio estado presionado: `-webkit-tap-highlight-color: transparent`.
- Diálogos, drawers, menús y paneles scrollables: `overscroll-behavior: contain`.
- `animation:` sobre `:hover`/`.open`/clase toggled → transición en las mismas
  propiedades.

HIGH: interacción rota por el pulido (keyframes que no revierten, hover pegado,
motion sin reduced-motion, estado llevado solo por movimiento). Verificación:
recorre cada estado definido (hover, pressed, selected, loading, empty) con
duraciones/easings; con navegador, replay al 10% en el panel Animations. Lo no
comprobado, `Not verified`.
