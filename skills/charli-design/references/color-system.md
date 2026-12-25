# Sistema de color — rampas, roles y contraste medido

Destilado de **Better Colors** (Jakub Krehel, MIT,
<https://craftwork.design/skills/better-colors>), consultado el 2026-12-25.
Texto propio del canon. La dirección cromática y los campos de color siguen en
`colour.md`; esto es la ingeniería del sistema: rampas, tokens y medición.

## Regla de oro

Nunca reportes un contraste no medido ni estimes un color que puedes calcular.
Notación, neutro teñido y espacio de interpolación son decisiones del proyecto,
no hallazgos. Son hallazgos: rol mal mapeado, par que no pasa, paso fuera de
gamut. «Luminosidad percibida» = `L` de OKLCH (0–1).

## Un sistema es rampas, no colores sueltos

- Una rampa neutra, una de acento y solo las de estado que el producto realmente
  pinta. Una rampa `warning` que nada importa es mantenimiento para cero píxeles.
- Un segundo acento solo si dos cosas deben distinguirse de un vistazo; si no,
  más pasos de la única rampa.
- Cada paso tiene un trabajo (fondo de página, hover, borde, relleno sólido,
  texto): no generes pasos que ningún rol consume. Tailwind `50–950` y Radix
  `1–12` mapean a esos roles.
- Rampas con una librería de color, nunca a ojo: hue constante de extremo a
  extremo, vivacidad con pico a mitad de rampa, pasos más finos en el extremo
  claro (~`0.04–0.05` de L por paso en `50–200`).
- Un color, un significado: lo que esté a <15° de hue OKLCH cuenta como el mismo
  color. Un estado a <15° del acento se aleja o recibe tratamiento distinto.

## Tokens: primitivos por hue, semánticos por rol

- Primitivos nombran un valor (`--blue-600`) y jamás se aplican en un componente.
  Semánticos nombran un trabajo (`--color-text-secondary`), apuntan a un
  primitivo y son el único nivel que los componentes referencian.
- Usa cada token **solo en su rol**: nunca lo tomes prestado «porque el valor hoy
  coincide». Si falta el rol, añade el token.
- Nombres semánticos sin hue ni componente (`--color-accent-solid`, no
  `--color-blue-button`); si coexisten `--color-primary` y `--color-text-primary`,
  el de marca se llama `accent`.
- Respeta la notación del proyecto: un sistema hex consistente gana a un
  `oklch()` suelto en medio. Para sistema nuevo, `oklch()` es el mejor default
  porque sus números se comportan como describen las reglas de rampa. HSL que
  solo varía lightness se reconstruye en OKLCH con hue constante.
- Un solo mecanismo de cambio de tema (`prefers-color-scheme` **o** clase
  `.dark`), no ambos. En oscuro: baja croma del acento, ensancha el extremo
  oscuro y remide cada par (invertir la rampa clara tal cual es defecto).

## Uso en la interfaz

- Rellena exactamente una acción por vista cuando el relleno codifica énfasis;
  las demás neutras. El color va en el fondo, no en el label: botón relleno se
  lee primario a distancia; texto de acento sobre neutro se lee enlace.
- Conserva una jerarquía ya establecida que enfatice por otra vía. Varios fondos
  de color valen si codifican estados/categorías distintos, no primarios rivales.
- Gradientes: interpola `in oklab` por defecto; `in oklch` cuando un gradiente
  de dos hueses ensucia hacia gris en el medio.
- Fuera de gamut sRGB: declara primero el valor sRGB y el vívido dentro de
  `@media (color-gamut: p3)`.

## Medir el par renderizado

Mide cada foreground contra el fondo **donde realmente se pinta** (no el fondo de
página), incluidos alpha, imagen bajo el texto y ambos temas. Si falla: reporta
par, valor medido y umbral que incumple, y deja los colores tranquilos —son
decisión de diseño— salvo petición contraria; tras un cambio, remide.
Arreglos típicos:

| Patrón | Arreglo |
|---|---|
| Literal hex/rgb/oklch en componente habiendo token | Reusa o añade el token de rol en la notación del proyecto |
| `var(--blue-600)`/`bg-blue-600` en componente | Token semántico que apunte al primitivo |
| Token `border` en `color:` o token `text` en `background:` | Añade el token del rol que falta |
| Blanco sobre relleno Tailwind `500` | Mide; casi siempre no llega a 4.5:1 → relleno `600` |
| Texto sobre color con alpha (`/50`, `rgba`, `color-mix`) | Mide el resultado renderizado o usa token sólido |
| Corrección de contraste que cambia hue y no lightness | Cambia lightness, el canal al que responde el contraste |
| `prefers-contrast: more` sobrescribiendo ambos temas igual | Valor propio por apariencia |

Qué umbral exige cada par y qué criterio WCAG aplica: `accessibility-review.md`.
Severidad: HIGH = texto ilegible o color semántico contra su significado; MEDIUM
= tema/token/gamut roto; LOW = pulido aislado. Sin navegador: valores de token,
gamut declarado, ambos bloques de tema y contraste calculado del par declarado.
