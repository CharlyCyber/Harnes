# SwiftUI moderno + Liquid Glass — revisión y reglas de material

Destilado de **SwiftUI Pro** (Paul Hudson, MIT,
<https://craftwork.design/skills/swiftui-pro>), **Liquid Glass** (rshankras, MIT,
<https://craftwork.design/skills/liquid-glass>) y **Apple Design**
 (Emil Kowalski, MIT; ver `../web-animation/references/fluid-motion.md`),
consultados el 2026-12-25. Texto propio del canon; se lee junto a
`platform-ios.md` (doctrina general iOS de esta skill). Sin instalar frameworks
de terceros sin pedir permiso; sin tocar el deployment target del proyecto.

## Antes de opinar: versión y target

Comprueba el deployment target real y el toolchain antes de aplicar consejo por
versión: usa APIs nuevas solo si el target las soporta o tras el `#available`
adecuado, y nunca subas el target «de paso». Un `#available` no hace que un SDK
viejo reconozca una declaración nueva: lo atado a versión de Xcode necesita esa
toolchain. Swift 6.4+ con concurrencia moderna como base en proyectos nuevos;
evita UIKit salvo petición expresa; un tipo por fichero; estructura por features
de la app, consistente (los proyectos existentes mandan sobre el gusto).

## Checklist de revisión (solo problemas reales)

Reporta únicamente problemas genuinos — sin nitpick ni invenciones — por fichero,
con línea, regla violada y antes/después breve; omite ficheros limpios y cierra
con resumen priorizado por impacto. La modernización ajena a la tarea pedida se
**sugiere aparte**, no se aplica sin que se pida; las APIs deprecadas sí entran
en los hallazgos.

1. **APIs deprecadas** contra la guía de modernización del SDK del proyecto
   (p. ej. `foregroundColor()` → `foregroundStyle()`).
2. **Vistas:** modifiers y animaciones óptimos; nada de `Binding(get:set:)`
   con efectos en el body: enlaza la propiedad directo y mueve el efecto a
   `onChange()` (así cubre también cambios programáticos; una asignación con el
   mismo valor no dispara guardado).
3. **Datos:** flujo correcto; wrappers de propiedad en su sitio; estado compartido
   mínimo y en el nivel adecuado.
4. **Navegación:** `NavigationStack`/`NavigationSplitView` actuales y con
   rendimiento; alertas, confirmaciones y sheets en su primitivo nativo.
5. **Diseño/HIG:** conforme a las Human Interface Guidelines de Apple.
6. **Resizabilidad:** comportamiento al cambiar la ventana (multitasking en
   iPad, plegables): barras adaptativas, safe areas, layouts de dos pantallas.
7. **Accesibilidad:** Dynamic Type (el layout escala con el texto), etiquetas
   VoiceOver que expliquen la acción (un botón `Image(systemName:)` sin label
   dice el glifo, no la acción: `Button("Add User", systemImage:)`), y
   Reduce Motion respetado con equivalentes no vestibulares.
8. **Localización:** texto localizable, formatos por locale, recursos en sus
   bundles.
9. **Rendimiento:** según `mobile-performance.md` de esta skill; la
   reestructuración profunda (estrechar dependencias de las vistas) solo en
   revisión de perf pedida o problema diagnosticado, no de rutina.
10. **Swift moderno** y concurrencia efectiva; **higiene** final: compila limpio
    y se mantiene.

Reglas de springs para gestos (damping/response, velocity handoff,
interrupción desde el valor en pantalla): las mismas que en web —
`../web-animation/references/fluid-motion.md`, §3–6.

## Liquid Glass (WWDC25): el material es de la capa de navegación

Glass es el material de barras, toolbars y controles flotantes, **nunca** de la
capa de contenido (tablas, listas, filas en un scroll view).

- **Nunca glass sobre glass:** lo que vive sobre glass no recibe el material otra
  vez; se estila con fills y vibrancy.
- **Dos variantes, no mezclar:** `regular` (default, a cualquier tamaño y sobre
  cualquier fondo, con legibilidad adaptativa) y `clear` solo si se cumple todo:
  contenido multimedia debajo, capa de dimming aceptable y contenido brillante
  encima. Clear no tiene comportamientos adaptativos. Una variante por interfaz.
- **Tiñe solo acciones primarias:** «cuando todo está teñido, nada destaca».
- **Sin intersecciones en reposo:** el contenido no queda mitad bajo un elemento
  glass; reposiciona o escala el contenido.
- **Barras sin decorar:** quita fondos/bordes customizados de barras; la
  jerarquía sale del layout y la agrupación. Nunca agrupes símbolo + label de
  texto en un mismo grupo de toolbar. Las action sheets nacen con spring desde
  su elemento fuente.
- **Scroll edge effects** (soft — fade gradual, default iOS — o hard — más denso
  con línea, sobre todo macOS): separan chrome flotante del contenido; uno por
  borde de vista y solo donde existan elementos flotantes. No decorativos.
- **Formas:** fixed (constante, elementos sueltos), capsule (mitad de la altura,
  controles a escala de teléfono, con margen extra al borde de pantalla) y
  concentric (radio del padre menos padding; interiores anidados y elementos
  iPad/Mac concéntricos con el borde de ventana). En SwiftUI:
  `.glassEffect()` (capsule por defecto), `.glassEffect(in: .rect(cornerRadius:))`,
  `.rect(corner: .containerConcentric)`, `.circle`.
- **Interactividad y fusión:** `.regular.interactive()` (scale/bounce/shimmer al
  tacto/hover) y `.tint(Color)` solo en primarias. Varios elementos glass
  cercanos comparten **un** `GlassEffectContainer(spacing:)` — es corrección,
  no solo perf: el glass no puede muestrear otro glass, y el spacing controla
  cuándo se fusionan los efectos (menor = deben estar más cerca). Unión de
  grupos con `glassEffectUnion(id:namespace:)`; morphing con
  `glassEffectID(_:in:)` + `@Namespace` animando el estado.
- **Botones:** `.buttonStyle(.glass)` y `.glassProminent` para la primaria.
- **Accesibilidad gratis del sistema:** Reduce Motion reduce lensing y efectos
  elásticos; Increased Contrast renderiza el glass en negro/blanco con borde
  contrastado. Background extension de imágenes hero bajo barras/sidebars con
  el espejado/blur del sistema (`.backgroundExtensionEffect()`).

## Verificación

Ejercita la tarea primaria de la pantalla (idealmente en dispositivo o
simulador del target real): tamaños de ventana extremos, Dynamic Type grande,
VoiceOver en flujos clave, Reduce Motion, y texto largo/degradado sin perder
acciones. Reporta qué corriste y qué no.
