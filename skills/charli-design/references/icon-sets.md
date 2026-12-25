# Sets de iconos SVG propios y coherentes

Destilado de **Icon Set Generator** (Jezweb, MIT,
<https://craftwork.design/skills/icon-set-generator>), consultado el 2026-12-25.
Texto propio del canon: se destila el método, no las listas de industria del
upstream. Complementa a `imagery.md` cuando el proyecto necesita iconografía
propia en vez de una librería genérica (Lucide/Heroicons funcionan, pero delatan
el template).

## Flujo

1. **Brief mínimo:** negocio/proyecto, nombre, vibes, guías de marca y paleta si
   existen (los SVG usan `currentColor`, pero la paleta informa el estilo),
   número aproximado (sitio pequeño: 15–25). No sobre-entrevistes.
2. **Lista propuesta** por grupos — navegación, comunicación, confianza,
   acciones, específicos del sector — presentada para añadir/quitar/renombrar
   antes de generar.
3. **Style spec** elegida como punto de partida y confirmada:

   | Preset | Para | Stroke | Caps/joins | Esquinas |
   |---|---|---|---|---|
   | Clean | Negocio general | 1.5px | round/round | 2px |
   | Sharp | Corporativo/técnico | 1.5px | square/miter | 0px |
   | Soft | Amable/cercano | 2px | round/round | 4px |
   | Minimal | Editorial/elegante | 1px | round/round | 0px |
   | Bold | Alto impacto/accesible | 2.5px | round/round | 2px |

4. **Generación por lotes de ~5**, revisando consistencia visual tras cada lote
   antes de seguir; al final, página de preview y `style-spec.json`.
5. **Entrega:** `icons/<slug>.svg` + `style-spec.json` (preset, grid, stroke,
   caps/joins, radio, padding, balance óptico, lista) + `preview.html`
   autocontenido (grid a 24px y 48px, sección sobre oscuro, spec arriba, SVG
   inline sin dependencias). Presenta primero el preview.

## Reglas SVG (todas, sin excepción)

- Plantilla raíz idéntica en todo el set: mismo `viewBox`, mismos
  `stroke-width`, `stroke-linecap`, `stroke-linejoin` en el `<svg>`, `fill="none"`
  y `stroke="currentColor"`. Overrides por elemento solo si son imprescindibles.
- `currentColor` exclusivamente (o `fill="currentColor"` si una forma necesita
  relleno): colores hardcodeados rompen el recoloreo por estado (ver
  `polish-values.md`).
- Sin transforms en la raíz: la posición va horneada en coordenadas.
- Sin `id` ni `class`. Precisión máxima 2 decimales, snap a medio píxel.
- Padding consistente desde el borde del grid (grid 24 con padding 2 ⇒ dibuja en
  2–22). Mínimos elementos prácticos: más simple = más pequeño y rápido.
- Nombres de fichero slug en kebab-case.

## Correcciones ópticas

La consistencia matemática no basta; se revisa a ojo en el preview:

- Curvas («curved stroke compensation»): una curva parece más fina que una recta
  a igual stroke; compensa con caminos ligeramente mayores, no cambiando el stroke.
- Overshoot en formas apuntadas: flechas/chevrons/triángulos se extienden ~0.5px
  más allá de donde pararía un cuadrado para igualar tamaño percibido.
- Balance de peso visual: un icono simple (un chevron) pesa menos que uno
  complejo (un gear); haz el simple ligeramente mayor o algo más sustancial.
  Ninguno debe verse notablemente más ligero o pesado.
- Centro visual, no matemático: una flecha hacia la izquierda se desplaza un
  poco a la derecha; una casa con chimenea se ajusta por asimetría.

## Checklist de entrega

- [ ] `viewBox`, stroke-width, caps y joins idénticos en todo el set
- [ ] Solo `currentColor`; nada toca el borde del grid
- [ ] Peso visual equilibrado y centros ópticos verificados en el preview
- [ ] Slugs consistentes; `style-spec.json` exacto y completo
- [ ] `preview.html` renderiza (claro y oscuro) sin dependencias

Si el proyecto ya tiene librería de iconos establecida, no la sustituyas: esto
aplica a sets nuevos o a familias puntuales pedidas por la marca.
