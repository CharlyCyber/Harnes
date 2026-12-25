# Fluid motion — springs, interrupción y momentum (interfaces que se agarran)

Destilado de **Apple Design** (Emil Kowalski, MIT, basado en las charlas WWDC de
Apple, en especial *Designing Fluid Interfaces*, 2018;
<https://craftwork.design/skills/apple-design>), consultado el 2026-12-25.
Texto propio del canon. Cubre lo que los tokens y recipes de `charli-design/references/motion.md`
no cubren: motion dirigido por gesto que se puede agarrar, revertir y lanzar.

## La idea central

Una interfaz se siente viva cuando el movimiento **parte del valor actual en
pantalla**, hereda la velocidad del usuario, proyecta el momentum y puede
agarrarse y revertirse en cualquier instante. Los springs lo hacen natural porque
son interruptibles y conscientes de la velocidad por construcción. Sirve a cuatro
necesidades: seguridad/previsibilidad, comprensión, logro y alegría.

## 1. Respuesta inmediata

- Feedback en **pointer-down**, no en soltar: el botón se marca al instante
  (`:active { transform: scale(0.97); transition: transform 100ms ease-out; }`).
  Esperar a `click` se siente muerto.
- Audita cada latencia del camino de entrada (debounces, timers artificiales,
  esperas de transición, el delay de tap antiguo): lo no esencial es regresión.
- El feedback es continuo **durante** la interacción (drag/slider/drawer 1:1 con
  el puntero), nunca solo al completar el gesto.

## 2. Manipulación directa 1:1

Al arrastrar, el contenido va pegado al dedo **respetando dónde se agarró**
(offset de captura, sin snap al centro). Pointer Events con
`setPointerCapture`; guarda un historial corto posición+tiempo de
`pointermove`: necesitarás la velocidad al soltar.

## 3. Interrupción (la regla más importante)

- Nunca bloquees el input durante una transición.
- Anima siempre desde el valor de **presentación** (el que se ve), nunca desde
  el valor destino: al interrumpir, lee el transform vivo. Partir del destino
  lógico produce un salto visible.
- Nada de transiciones CSS ni `@keyframes` para lo dirigido por gesto: no se
  pueden agarrar a mitad. Springs sí: re-apuntar cambia el destino y el motion
  sigue continuo.
- Al revertir, **mezcla velocidades**, no cortes: sustituir una animación por
  otra crea discontinuidad («pared»). Descompón el 2D en springs X e Y
  independientes: uno solo desincroniza si las velocidades difieren.

## 4. Springs: damping + response, no duración

Piensa en dos parámetros de diseñador, no en masa/stiffness/damping:

- **Damping ratio:** `1.0` = críticamente amortiguado, sin overshoot; `<1.0` =
  sobrepasa y oscila. Default de UI: **1.0** (response `0.3–0.4`).
- **Bounce (~0.8 / bounce 0.2)** solo cuando el gesto trajo momentum (flick,
  lanzamiento). Overshoot en un menú que acaba de aparecer se siente mal; en una
  tarjeta lanzada, bien. Valores que Apple usa: mover PiP `1.0/0.4`, rotación
  `0.8/0.4`, drawer/sheet `0.8/0.3`.
- En Motion/Framer: springs `bounce+duration` mapean cerca de damping+response;
  estilo de casa seguro: `damping: 1.0` en todo por defecto.

## 5. Velocity handoff y 6. Momentum projection

Al soltar un drag, la animación continúa a la **velocidad exacta del dedo**
(sin costura). En APIs con velocidad relativa:
`velocidadInicial = velocidadGesto / (destino − actual)`; Motion/Framer toman
px/s absolutos vía `velocity`.

Al lanzar, no hagas snap desde el punto de suelta: **proyecta dónde aterrizaría**
y elige el destino más cercano a la proyección, luego entrega la velocidad.
Proyección de Apple (decay exponencial; **no** es `v²/2a`):

```
project(v, d=0.998) = (v/1000) * d / (1 - d)   // 0.99 grounded/snappier
destino = snapMásCercano(actual + project(vSuelta))
```

Es el comportamiento estándar de buenos bottom-sheets y carousels (Vaul, Embla).

## 7–10. Consistencia espacial, gestos y bordes

- Entra/sale por el **mismo camino**: panel que entra por la derecha sale por la
  derecha. Origen en el disparador (`transform-origin` al trigger; modales
  exentos, centrados). Espeja la curva de easing en reversibles (béziers inversos).
- El movimiento intermedio **anticipa** el destino: los frames cuentan hacia
  dónde va el gesto, no interpolan a ciegas.
- **Rubber-banding:** al borde, resistencia progresiva (cuanto más pasas, menos
  sigue), nunca parada dura que se lee «congelado»:
  `rubberband(x, dim, c=0.55) = x·dim·c / (dim + c·|x|)`.
- Tap: highlight al tocar, commit al soltar; ~10px de histéresis y permitir
  cancelar arrastrando fuera y volviendo. Drag: umbral ~10px antes de comprometer
  dirección, luego 1:1. Detecta gestos plausibles en paralelo desde el primer
  movimiento y cancela perdedores con confianza; evita recognizers de estado
  final tipo `swipeleft` (tiran el tracking continuo). Minimiza delays de
  desambiguación (doble-tap solo donde exista doble-tap).
- Frame-level: cambio por frame bajo el umbral de percepción (sin strobing);
  en motion muy rápido, leve motion blur/stretch lee mejor que streak duro;
  anima solo `transform`/`opacity` (ver `animation-performance.md`).

## 11. Materiales y profundidad (web)

- Nav/toolbars/sheets translúcidos (`backdrop-filter: blur()` + fondo
  semitransparente) con el contenido pasando debajo, no barras opacas de franja
  fija. El peso del material codifica jerarquía: oscuro separa regiones
  estructurales; claro atrae a lo interactivo. **Nunca** superficie translúcida
  clara sobre otra clara.
- Superficies mayores = material más grueso (más blur, sombra más profunda);
  sombra contextual según lo que haya detrás. Modal → scrim + fondo que retrocede;
  panel paralelo no bloqueante → translucidez sin scrim. Sheets apiladas: dim y
  empuja cada capa padre progresivamente.
- Vibrancy: sobre translúcido, texto con más contraste, peso algo mayor y bump
  de tracking; el color va en capa sólida, no en el foreground translúcido.
  Edge effects de scroll (fade/blur) en vez de divisores duros bajo headers
  flotantes, solo donde hay solape real. Materializa: anima radio de blur y
  escala juntos al entrar/salir, no solo opacidad.

## 12. Feedback multimodal

Causalidad (obvio qué lo disparó, en el evento causal, con carácter acorde),
Armonía (visual/sonido/háptico en el **mismo frame**; la latencia entre capas
rompe la ilusión), Utilidad (solo en momentos con significado: éxito, error,
commit, snap; sobre-feedback entrena a ignorarlo).

## 13. Accesibilidad con fluid motion

Reduced motion no es «sin feedback»: equivalentes no vestibulares.

- `prefers-reduced-motion: reduce`: slides/springs/parallax → cross-fades
  cortos de opacidad o transiciones estáticas; sin overshoot elástico; conserva
  cambios de opacidad/color que ayudan a comprender.
- `prefers-reduced-transparency: reduce`: superficies más sólidas (sube opacidad
  de fondo, quita blur). `prefers-contrast: more`: fondos casi sólidos con borde
  contrastado definido.
- Evita fondos móviles a pantalla completa, oscilaciones lentas (~0.2 Hz), saltos
  de brillo (animar tema claro/oscuro); objetos grandes en movimiento, algo
  semitransparentes en tránsito.

## Quick reference

| Necesidad | Técnica | Valor |
|---|---|---|
| Spring de UI por defecto | Críticamente amortiguado | damping 1.0, response 0.3–0.4 |
| Spring con momentum | Sub-amortiguado | damping ~0.8, response 0.3 |
| Gesto → spring | Entrega velocidad de suelta | absoluta px/s (Motion) |
| Aterrizaje de flick | Proyecta momentum | `actual + (v/1000)·d/(1−d)`, d≈0.998 |
| Interrumpir | Parte del valor en pantalla | lee el transform vivo |
| Revertir sin pared | Mezcla velocidad al re-apuntar | spring con carry-through |
| Decidir commit/reverse | Signo de velocidad al soltar | no la posición |
| Drag 1:1 | Pointer Events + capture | respeta grab offset |
| Borde | Rubber-band progresivo | nunca parada dura |
