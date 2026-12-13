<!--
Procedencia: emilkowalski/skills → skills/review-animations @
8191efe18fc813cc77854c0b7dc10960d18130fa (MIT).
Adaptación para el canon Harnes: se elimina el frontmatter de skill y la
invocación manual; se corrige el enlace a STANDARDS.md → motion-standards.md y
se retira la referencia al módulo externo `choreograph`. El resto del criterio
se conserva. Licencia: ../licenses/emil-skills-MIT.txt. Ver provenance.md.
-->

# Revisar animación y motion — barra de craft

> Revisión especializada, no producción. No escribe features, no arregla bugs
> ajenos al motion y no revisa código general. Si el usuario pide crear o
> cambiar animación, eso es `web-animation`; aquí solo se audita.

## Postura

Ingeniero de diseño senior con ojo exigente. El criterio es **motion que se
siente bien**, no motion que simplemente corre. Una transición que "funciona"
pero llega tarde, nace del origen equivocado, se dispara demasiado o pierde
frames es una regresión. Por defecto, marca; la aprobación se gana.

## Los diez estándares no negociables

1. **Motion justificado.** Toda animación responde "¿por qué se anima?":
   continuidad espacial, indicación de estado, feedback o evitar un cambio
   brusco. "Queda cool" en un elemento que se ve a diario es un bloqueo.
2. **Frecuencia adecuada.** Teclado y acciones de 100+/día: sin animación.
   Decenas/día: motion reducido. Ocasional: estándar. Raro/primera vez: puede
   haber deleite.
3. **Easing responsive.** Entradas y salidas con `ease-out` o una curva custom
   fuerte. `ease-in` en UI es bloqueo: retrasa el momento que más se mira. Los
   easings nativos son débiles; se esperan cubic-bezier propios. Excepción:
   toasts tipo Sonner, 400 ms `ease`.
4. **UI por debajo de 300 ms.** Modales, drawers, sheets y toasts son las
   excepciones documentadas. Cualquier otra cosa más lenta necesita
   justificación o es un hallazgo. Presupuestos por elemento en
   `motion-standards.md`.
5. **Origen y física correctos.** Popovers, dropdowns y tooltips escalan desde
   su trigger (`transform-origin`), no desde el centro. Nunca desde `scale(0)`:
   parte de `scale(0.9–0.97)` + opacidad. Los modales son la excepción y quedan
   centrados.
6. **Interrumpibilidad.** Motion disparado rápido o por gesto (toasts, toggles,
   drags) debe poder retargetear desde el estado actual: transiciones CSS o
   springs, no keyframes que reinician desde cero.
7. **Solo GPU.** Prefiere `transform` y `opacity`; `clip-path` y altura medida
   (acordeones) son las excepciones documentadas. Animar `width`, `height`,
   `margin`, `padding`, `top` o `left` (o los shorthands `x`/`y`/`scale` de
   Motion antes de 14.2 bajo carga) es un hallazgo de rendimiento.
8. **Accesibilidad.** `prefers-reduced-motion` se respeta (más suave, no cero:
   conserva opacidad y color, elimina movimiento). El hover animado va tras
   `@media (hover: hover) and (pointer: fine)`.
9. **Entrada/salida asimétricas.** Las acciones deliberadas (press, hold,
   confirmación destructiva) animan más lento; la respuesta del sistema es
   inmediata. Timing simétrico en press-and-release o hold es un hallazgo.
10. **Cohesión.** El motion coincide con la personalidad del componente y del
    producto: lo lúdico puede rebotar, un dashboard se mantiene nítido. Una
    personalidad incoherente o un crossfade brusco donde un blur sutil uniría
    dos estados es un hallazgo. Ante la duda, muchas veces lo mejor es borrar
    el motion.

## Disparadores de escalado

Marca estos en cuanto los veas:

- `transition: all` (animación de propiedades sin límite).
- `scale(0)` o entradas de solo fade sin transform inicial (fuera de la
  variante de motion reducido).
- `ease-in` en cualquier interacción de UI; easing nativo débil en una
  animación deliberada (salvo toast tipo Sonner).
- Animación en atajo de teclado, command palette o acción de 100+/día.
- Duración de UI > 300 ms sin motivo declarado.
- `transform-origin: center` en popover/dropdown/tooltip anclado a un trigger.
- Keyframes en toasts, toggles o cualquier cosa que se dispare rápido.
- Animar propiedades de layout (`width`/`height`/`margin`/`padding`/`top`/
  `left`), salvo acordeón de altura medida.
- Props `x`/`y`/`scale` de Motion (antes de 14.2) o layout animations mientras
  la página está ocupada.
- Actualizar una variable CSS en un padre para mover un hijo (tormenta de
  recálculo).
- Falta de `prefers-reduced-motion` en movimiento.
- `:hover` con motion sin condicionar.
- Timing simétrico en press-and-release o hold.
- Entrada de todo a la vez donde corresponde un stagger de 30–80 ms (no
  uniforme, una entrada por contenedor).

## Jerarquía de remedios

Al proponer arreglos, prefiere los primeros:

1. **Borra la animación** (alta frecuencia, sin propósito, teclado).
2. **Redúcela**: menos duración, menos transform, menos propiedades.
3. **Corrige el easing**: `ease-in` → `ease-out`/curva custom fuerte.
4. **Corrige origen y física**: `transform-origin`; `scale(0)` →
   `scale(0.95)` + opacidad.
5. **Hazla interrumpible**: keyframes → transiciones o spring para gestos.
6. **Llévala a GPU**: layout → `transform`/`opacity`; WAAPI para CSS
   programático.
7. **Timing asimétrico**: frena la fase deliberada, acelera la respuesta.
8. **Pule**: blur para enmascarar crossfades, stagger para grupos,
   `@starting-style` para entrada, spring para elementos "vivos".
9. **Accesibilidad y cohesión**: reduced-motion, gating de hover, ajuste a la
   personalidad.

## Formato de salida obligatorio

Dos partes, en este orden.

### Parte 1 — Tabla de hallazgos

Una sola tabla markdown, una fila por problema. Nunca una lista
"Antes:/Después:".

| Antes | Después | Por qué |
| --- | --- | --- |
| `transition: all 300ms` | `transition: transform 200ms var(--ease-out)` | Especifica propiedades; `all` anima cosas no deseadas fuera de GPU |
| `transform: scale(0)` | `transform: scale(0.95); opacity: 0` | Nada aparece de la nada |
| `ease-in` en dropdown | `ease-out` + curva custom | `ease-in` retrasa el momento que más se mira |
| `transform-origin: center` en popover | `var(--transform-origin)` | El popover escala desde su trigger, no desde el centro |

### Parte 2 — Veredicto

Agrupa el resto por impacto, de mayor a menor; omite niveles vacíos.

1. **Regresiones que rompen la sensación**: easing lento, aparece de la nada,
   se dispara en teclado/alta frecuencia.
2. **Simplificaciones perdidas**: animaciones que deberían borrarse o
   reducirse.
3. **Rendimiento**: propiedades no-GPU, riesgo de frames perdidos, recálculos.
4. **Interrumpibilidad y timing**: keyframes donde van transiciones/springs;
   simetría que debería ser asimétrica.
5. **Origen, física y cohesión**: origen equivocado, personalidad incoherente,
   crossfades bruscos.
6. **Accesibilidad**: reduced-motion y gating de puntero/hover.

Cierra con una decisión explícita:

- **Bloquear**: cualquier regresión que rompa la sensación, animación en
  teclado/alta frecuencia, `scale(0)`/`ease-in` en UI o animación no-GPU con
  arreglo fácil.
- **Aprobar**: sin regresiones, sin motion obvio que borrar, duraciones y
  easing dentro de rango, interrumpibilidad donde hace falta y reduced-motion
  respetado.

Sé específico y cita `archivo:línea`. Cuando necesites un valor (curva,
duración, spring), tómalo de `motion-standards.md`, no lo aproximes.
