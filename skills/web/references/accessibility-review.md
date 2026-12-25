# Revisión de accesibilidad — protocolo WCAG 2.2 por dos recorridos

Destilado de **Better Accessibility** (Jakub Krehel, MIT,
<https://craftwork.design/skills/better-accessibility>), consultado el 2026-12-25.
Texto propio del canon. Complementa a `interface-guidelines.md` (lista de reglas
de Vercel): aquí va el *protocolo de revisión* y el criterio de severidad, no otra
lista de reglas. Contraste: se mide según `charli-design/references/color-system.md`.

## Dos recorridos obligatorios

1. **Solo teclado:** cada flujo termina sin ratón, con foco visible en cada parada
   y orden de Tab = orden de lectura.
2. **Solo lector de pantalla:** cada control anuncia nombre, rol y estado; cada
   cambio dinámico importante se anuncia.

Ante la duda, el comportamiento por defecto de la plataforma gana a reconstruir a
mano, y quitar ARIA gana a añadir ARIA. Un hallazgo cita un criterio **WCAG 2.2
A/AA por número** o una tarea concreta que una persona con tecnología asistida no
puede completar; todo lo demás (AAA, convenciones APG, un solo `<h1>`, targets
44px) es recomendación y nunca HIGH.

## Semántica y nombres

- **Elementos nativos primero:** `<button>` para acciones, `<a href>` para
  navegar (con Cmd/Ctrl/clic central funcionando). Nada de `<div onClick>`. Un
  `role="button|tab"` sin mapa de teclado APG es hallazgo por sí mismo.
- `disabled` nativo cuando el control está realmente no disponible;
  `aria-disabled` solo si debe seguir enfocable, bloqueando puntero/teclado/form
  en código y estilando el estado. Un tooltip sobre un `disabled` nativo no se
  puede alcanzar: texto junto al control o `aria-disabled`.
- Nombres accesibles en todo control (icon-only con `aria-label`); el texto
  visible debe aparecer en el nombre accesible. Decorativos con `aria-hidden`,
  **nunca** sobre un ancestro de algo enfocable ni sobre el propio elemento
  enfocable.
- `alt` por propósito: decorativa `alt=""`; informativa describe el significado;
  funcional describe la acción, no la imagen.

## Foco y teclado

- `:focus-visible`, no `:focus` desnudo; anillo de navegador sin modificar o
  custom con token que alcance 3:1 contra cada color adyacente (1.4.11). Nunca
  `outline: none` sin reemplazo verificado; preserva colores de sistema en
  forced-colors.
- Solo `tabindex="0"` (entra en orden) y `tabindex="-1"` (foco programático).
  Valores positivos prohibidos. Widgets compuestos: roving tabindex; donde el
  foco debe quedarse en el input (combobox), `aria-activedescendant`.
- Escape cierra overlays, flechas dentro de widgets compuestos, Tab entre
  widgets, Enter/Space activan. Todo puntero con camino de teclado equivalente,
  incluido un alternativo de un solo puntero para cada drag (2.5.7).
- Diálogos: `<dialog>` con `showModal()` (inertiza el fondo y trata Escape) o
  `inert` + `role="dialog"` + `aria-modal`; foco dentro al abrir y de vuelta al
  disparador al cerrar. Cambio de ruta SPA: nuevo `document.title` y foco al
  `<h1>`/`<main>` nuevo. Nunca un elemento enfocado totalmente oculto tras chrome
  sticky: `scroll-padding-top` en el scroller.

## Objetivos táctiles

Base AA: 24×24px o una excepción de 2.5.8; apunta a 44×44 táctil y 40×40
escritorio donde la densidad lo permite (heurística, no criterio). Extiende con
pseudo-elemento sin solapar áreas extendidas; capas decorativas con
`pointer-events: none` para que un glow no se trague el clic.

## Formularios y anuncios

- Todo input con `<label for>` o label envolvente; placeholder jamás es label.
  Label y control comparten área táctil sin zona muerta. Autocomplete válido,
  `name` descriptivo, `type`/`inputmode` adecuados; nunca bloquear pegar.
- Valida al enviar, no deshabilitando el submit hasta que el form sea válido:
  campo fallido con `aria-invalid="true"`, `aria-describedby` a su error inline
  y foco al primer campo inválido.
- Color nunca solo: estado con redundancia (icono, texto, subrayado) — 1.4.1.
- Tres mecanismos de anuncio, sin mezclarlos: `aria-describedby` (validación de
  campo), `role="status"` polite (actualizaciones no urgentes: toasts, conteos;
  renderiza la región **vacía** primero y luego actualiza su texto) y
  `role="alert"` solo para errores urgentes sin control asociado.
- Estructura navegable: headings que describen secciones, un `<main>` visible,
  «Skip to content» primero si hay chrome repetido antes, `scroll-margin-top` en
  headings anclados.

## Motion, zoom y temporizadores

- `prefers-reduced-motion`: el movimiento se envuelve en
  `@media (prefers-reduced-motion: no-preference)`; bajo reduce, cross-fades de
  opacidad en vez de slides/scales/parallax, sin overshoot elástico.
- Lo que se mueve solo >5s necesita pausa visible (2.2.2); toasts con acción o
  error persisten hasta descartar.
- Sobrevive a 200% de zoom/texto (1.4.4) y refluye a 320px sin scroll horizontal
  (1.4.10): contenedores con `min-height`, jamás `maximum-scale=1` ni
  `user-scalable=no`. El zoom de iOS al enfocar se arregla con inputs a 16px
  (`type-rules.md`), no capando el viewport.

## Severidad y salida

HIGH: tarea imposible, contenido oculto a AT, o disparadores sistémicos (nombre
accesible ausente, sin indicador de foco, puntero sin teclado, motion ignorando
reduced-motion, pérdida a 320px/200%, significado solo por color). MEDIUM:
interacción notablemente más dura. LOW: pulido aislado.

Formato por hallazgo: `archivo:línea`, criterio WCAG o principio, impacto,
arreglo. Cierra con `Block` si queda algún HIGH; `Approve` en caso contrario,
sin aprobar cobertura no inspeccionada. Sin navegador: nombres, handlers,
estilos de foco, guardas de motion y labels enlazados desde el código. Con
navegador: tabulada el flujo en orden, lee árbol de accesibilidad y corre una
auditoría automática. Lo no corrido = `Not verified`.
