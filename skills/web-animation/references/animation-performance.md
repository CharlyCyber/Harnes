# Animation performance — el presupuesto de frame manda

Destilado de **Animation Performance** (Emil Kowalski, MIT,
<https://craftwork.design/skills/animation-performance>), consultado el 2026-12-25.
Texto propio del canon. Diagnóstico de fluidez: no elige easing ni juzga si el
motion debe existir (`../web/references/review-animations.md`); pregunta si cada
frame termina a tiempo. Valores de identidad de springs: `fluid-motion.md`.

## Presupuesto

60fps = **16.7ms**/frame; en pantallas 120Hz el presupuesto es **8ms** — diseña
contra el número menor (la mayoría de móviles ya van a 120Hz). Un layout en página
compleja puede pasar de 100ms: no es un frame perdido, son doce. La vara es un
móvil de gama media, nunca tu máquina: una laptop rápida esconde casi todos estos
problemas.

## Tabla síntoma → causa → solución

| Problema | Solución |
|---|---|
| Tirones continuos | Anima `transform`/`opacity`, no `width`/`height`/`top`/`margin` |
| Sombra animada a trompicones | `filter: drop-shadow()` en vez de animar `box-shadow` |
| Jank solo al navegar/cargar | Mueve la animación a CSS o WAAPI (fuera del main thread) |
| Framer Motion `x`/`y` pierde frames | string completo de transform (con matiz abajo) |
| Animación a mano a tirones en React | Escribe a `ref.current.style`, no a estado |
| Drag se degrada al crecer la lista | Variable CSS heredada animada; pon `transform` directo |
| Blur transicionando se atasca (Safari) | Blur animado bajo 20px (2–5px basta para crossfade) |
| Se animan propiedades inesperadas | Sustituye `transition: all` por la lista exacta |
| Salto de 1px al empezar/terminar | `will-change: transform`, solo tras verlo |

## Qué se anima (coste por propiedad)

Cada cambio recorre layout → paint → composite; el punto de entrada decide el
coste en órdenes de magnitud:

| Nivel | Propiedades | Coste |
|---|---|---|
| Composite solo | `transform`, `opacity` (y en Chrome/Firefox actuales también `filter`, `clip-path`, `background-color`) | El más barato: capa propia |
| Paint + composite | `box-shadow`, `border-radius`, `color` | Sin re-medición, pero repaint por frame |
| Layout + paint + composite | `width/height/padding/margin/top/left/border-width` | El más caro: mueve todo |

Bajar un nivel: crecer/encoger con `scale()` en vez de `width`/`height`; mover
con `translate()` (los % son del propio tamaño) en vez de `top`/`left`; swaps
con `opacity` en vez de `display`; sombras con `drop-shadow`. La sombra animada
parece inofensiva y repinta cada frame: es la que más se olvida. Animaciones de
layout no siempre pierden frames (elemento absoluto con pocos hijos), pero la
alternativa por transform se ve igual sin el riesgo en un dispositivo lento.

## Dónde corre (hilo)

JS siempre corre en el main thread; una animación por `requestAnimationFrame`
compite con todo lo demás de la página. Drivers acelerables por hardware:
transiciones/keyframes CSS y WAAPI (`element.animate()`, `animate()` de Motion).
Fiablemente acelerables: `transform` y `opacity`.

El patrón a vigilar es motion que corre **mientras la página trabaja**: transiciones
de ruta, indicador de tab durante navegación, lo que dispara junto a fetch o
hidratación. El dashboard de Vercel animaba su indicador de tab con shared
layout de Framer Motion mientras cargaba la página siguiente: perdía frames;
pasado a CSS, suave. La aceleración es mejora progresiva: el navegador puede
declinarla en silencio entre versiones (históricamente, transforms con % en
Chrome). No dejes de usar `translateY(100%)` por eso —es correcto para tamaños
desconocidos (así posicionan Sonner/Vaul)—; la corrección gana a la optimización
best-effort.

Matiz Framer Motion: los shorthands `x/y/scale/rotate` se implementan con
variables CSS y las variables animadas no se aceleran. Se leen mejor: úsalos por
defecto y cambia a la forma string `transform` solo cuando la animación debe
sobrevivir a un main thread ocupado.

**División de trabajo:** CSS para motion simple y todo lo que suena mientras la
página está ocupada; librería JS para motion complejo, interruptible y dirigido
por gesto (springs reales, layout compartido, exits, momentum). No animar en JS
no es la regla: la pregunta es si necesitas lo que JS da.

## React: no animes a través de estado

Las librerías animan fuera del ciclo de render de React y están bien. La trampa
es la animación a mano que llama `setState` cada frame: re-render cada 16.7ms y
el presupuesto se va solo en renderizar.

```js
setY(nextY);                                    // pierde frames
ref.current.style.transform = `translateY(${nextY}px)`;  // suave, sin re-render
// o MotionValue: y.set(nextY)
```

Busca updates de estado dentro de `rAF`, `pointermove`, `scroll` o handlers de drag.

## Dos trampas que «parecen correctas»

- **Variables CSS heredadas:** el drag de Vaul se volvía lag con >~20 ítems sin
  re-renders: la distancia iba a una variable que `translateY()` leía; cambiarla
  recalcula estilos de **todos** los descendientes cada frame. Es la misma
  razón por la que los shorthands de FM no se aceleran. Sospecha cuando un
  `transform` se degrada al crecer el contenido.
- **Blur:** `filter: blur()` se encarece rápido, sobre todo en Safari. Animado,
  bajo 20px.

`will-change` promueve la capa por adelantado y evita el salto del handoff
CPU→GPU a mitad de vuelo. Añádelo **solo** tras ver el salto o medir frames:
el navegador ya promueve lo que anima `transform`/`opacity`, y cada capa
promovida cuesta memoria GPU. En el elemento que anima, nunca en `*` ni en
contenedores grandes; gana su sitio en paints caros (elementos grandes con
blur/filtros), manteniendo la capa pequeña.

## Flujo de diagnóstico

1. **Inventario:** lista cada animación con driver, propiedades y cuándo suena;
   expande `transition: all` y shorthands de Motion a lo que animan de verdad.
2. **Diagnóstico en orden de frecuencia:** (a) ¿propiedades ≠ transform/opacity?
   (layout primero; luego `box-shadow`/`border-radius`, fáciles de pasar por
   alto); (b) ¿el jank coincide con página ocupada? → CSS/WAAPI; (c) ¿re-render
   de React por frame? (d) ¿empeora al crecer el contenido? → variable heredada
   o demasiados nodos; (e) ¿blur animado >20px?; (f) solo entonces,
   `will-change: transform` en el elemento.
3. **Confirmación con grabación, no con sensación:** panel Performance
   (frames perdidos, long tasks) y Animations a cámara lenta; perfila en un
   móvil real de gama media por remote debugging. El throttling de CPU en
   escritorio modela CPU lenta, no GPU débil ni poca memoria.
4. **Reporte por hallazgo:** elemento + `archivo:línea`, causa numerada,
   antes/después exactos, verificado-desde-código vs necesita-grabación-en-
   dispositivo. Ordena por coste (layout antes que paint). Aplica arreglos
   cuando se pidan.
