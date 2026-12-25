# Expo / React Native — UI nativa, listas y animación en el hilo correcto

Destilado de **Expo Native UI** (Expo, oficial, MIT,
<https://craftwork.design/skills/expo-native-ui>), **React Native Skills**
(Vercel, oficial, MIT, <https://craftwork.design/skills/vercel-react-native>) y
**Animate Expo** (Emil Kowalski, MIT,
<https://craftwork.design/skills/animate-expo>), consultados el 2026-12-25.
Texto propio del canon; se lee junto a `mobile-performance.md` y
`platform-ios.md`/`platform-android.md`. Los targets y SDK del proyecto mandan:
verifica versiones reales antes de aplicar APIs nuevas (los consejos de SDK 56+
del upstream no aplican a proyectos antiguos).

## Primero, nativo de verdad (@expo/ui)

Antes de elegir componente, comprueba `@expo/ui`: equivalentes nativos
(BottomSheet, Button, Picker, Slider, Menu, Section, Switch, SegmentedControl…)
renderizados como SwiftUI real en iOS y Jetpack Compose en Android, en Expo Go
desde SDK 56+ sin custom build. Para sheets, pickers, sliders, toggles, menús o
secciones agrupadas de settings: `@expo/ui` antes que built-ins de RN o
librerías de la comunidad. Para rutas/stacks/tabs/modals/headers: Expo Router;
para motion: las decisiones de animación de abajo.

**Expo Go primero:** arranca con Expo Go y verifica ahí casi todo (la mayoría de
paquetes `expo-*`, navegación/deep links, reanimated, gesture handler). Custom
build (`expo run:*` / EAS) solo con módulos nativos locales, Apple targets
(widgets/extensiones), módulos de terceros fuera de Expo Go o configuración
nativa inexpresable en `app.json`. Recuerda límites conocidos (p. ej. push
remoto en Android fuera de Expo Go desde SDK 53) y no prometas lo que el entorno
no da.

## Preferencias de librería y estilo

- Nunca módulos retirados de RN (Picker, WebView, SafeAreaView, AsyncStorage),
  nunca `expo-permissions` legacy; `expo-audio`/`expo-video` en vez de
  `expo-av`; `expo-symbols` (`SymbolView`) para SF Symbols en iOS en vez de
  `@expo/vector-icons` (en Android todo icono necesita fuente Material: nunca
  iconografía solo-SF). `react-native-safe-area-context` en vez del SafeAreaView
  de RN; `process.env.EXPO_OS` en vez de `Platform.OS`; `React.use` en vez de
  `useContext`; `expo-image` para imágenes; `expo-glass-effect` para glass;
  `Color` de `expo-router` para colores semánticos nativos (tipado, adapta a
  light/dark) en vez de `PlatformColor` crudo. En proyectos SDK 56+ no importes
  de `@react-navigation/*` directo: usa `expo-router/react-navigation`.
- Código: imports arriba, ficheros kebab-case sin caracteres especiales,
  alias de tsconfig preferidos sobre relativas en refactors; cuidado con strings
  sin terminar y backticks anidados sin escapar.
- Cada plataforma con su lenguaje: HIG en iOS, Material 3 en Android. Nunca
  vestir una plataforma con el lenguaje de la otra.
- **Listas:** `List`+`ListItem` de `@expo/ui` solo para filas agrupadas cortas y
  de longitud conocida (settings); es NO virtualizada. Listas grandes o de
  longitud desconocida (feeds, búsqueda, catálogos): `FlatList`/`FlashList`.
  Raíz que es lista no lleva ScrollView externo; ScrollView con
  `contentInsetAdjustmentBehavior="automatic"` (también en FlatList/SectionList)
  en vez de SafeAreaView; flexbox en vez de Dimensions; `useWindowDimensions`
  en vez de `Dimensions.get()`.
- `Pressable` sobre `TouchableOpacity`; texto siempre dentro de `<Text>`
  (nunca falsy `&&` para condicionales: puede renderizar `0`/`false`);
  `StyleSheet.create` o Nativewind según el proyecto; `useLayout`/`onLayout`,
  no `measure()`.

## Reglas de rendimiento RN/Expo (por impacto)

1. **Listas (crítico):** virtualiza (FlashList en listas grandes), memoiza el
   componente ítem, estabiliza callbacks y referencias de funciones fuera del
   render, cero objetos inline en el render del ítem, imágenes optimizadas
   dentro de la lista, trabajo caro fuera del ítem, `itemTypes` para listas
   heterogéneas.
2. **Animación (alto):** solo `transform`/`opacity` (abajo), `useDerivedValue`
   para valores animados computados, `Gesture.Tap` en vez de Pressable cuando
   haya gesto.
3. **Navegación (alto):** stack y tabs nativos sobre navegadores JS.
4. **UI (alto):** `expo-image` siempre, galería/lightbox con la librería del
   proyecto, safe area en scrolls y `contentInset` para headers, menús de
   contexto y modales nativos cuando existan.
5. **Estado (medio):** suscripciones mínimas, patrón dispatcher para callbacks,
   fallback visible en primer render; con React Compiler, desestructurar
   funciones y tratar shared values según sus reglas.
6. **Monorepo (medio):** dependencias nativas dentro del paquete app; una sola
   versión por dependencia en el workspace. **Config (bajo):** fuentes vía
   config plugin, imports del design system desde su carpeta, `Intl` hoisted
   (no crear formatters por render).

## Comportamiento de pantalla

- Toda pantalla con datos tiene cuatro estados (loading, error, empty, content);
  el vacío nunca se muestra mientras la primera carga resuelve. Formularios y
  búsqueda scrollables: `keyboardShouldPersistTaps="handled"` (con `"always"`
  solo si al tocar debe seguir abierto).
- La acción primaria de un form nunca queda bajo el teclado; UI que sigue al
  teclado usa `react-native-keyboard-controller` (posición real frame a frame
  en el hilo UI), jamás `Keyboard.addListener` + animación de timing.
- `<Text selectable />` en datos copiables; números grandes formateados (1.4M,
  38k). Nada de elementos intrínsecos web (`img`) fuera de webview/DOM
  components. Todo control habilitado ejecuta su acción anunciada: guardar
  confirma de verdad, buscar filtra, ajustes afectan; handlers vacíos y alerts
  de éxito no son implementación (estado local basta en prototipos pedidos).
  En saves async: preserva borradores y estados pending/fallo; no despidas el
  form antes de que el guardado succeeds.

## Animación: dos runtimes y ningún hover

Hecho móvil diferencial: no hay hover (todo vive en press, posición o nada) y
hay **dos runtimes** — RN (React/lógica) y UI (worklets por frame, Reanimated
4)—. Animar tocando el runtime RN se atasca en cuanto la app hace otra cosa;
el oficio es mantener el motion en el hilo UI. Se juzga en **release build en el
dispositivo más lento soportado**; simulador o flagship en dev no verifican nada.

- **Gate primero:** 100+/día (cambio de tab, abrir/cerrar teclado, toggles) ⇒
  sin animación, default de plataforma. Decenas/día ⇒ <150ms casi imperceptible
  o nada. Ocasional (sheets, modales, toasts) ⇒ estándar. Raro ⇒ ahí vive el
  presupuesto delight. Los **tabs nunca deslizán**: los peers no son jerarquía;
  `animation: 'none'`.
- **Propósito en una palabra** antes de construir: feedback, consistencia
  espacial, estado, anti-salto, explicación, o delight (solo tier raro). Sin
  nombre, no se construye.
- **Reanimated, no Animated core** (no se conduce por gesto sin cruzar el
  puente; `useNativeDriver` solo admite transform/opacity). Escala de herramienta
  más barata que funciona: cambio de estado sin gesto → transición CSS de
  Reanimated; loop/multietapa/mount sin estado → animación CSS (keyframes);
  mount/unmount/lista que refluye → layout animations
  (`entering`/`exiting`/`itemLayoutAnimation`); dedo o scroll → shared value +
  `Gesture` + `useAnimatedStyle` (solo cuando el valor es continuo o
  interrumpible: un press scale es transición, un drag es shared value; usar
  worklet para un toggle de dos estados es instalar una motion library para un
  fade). Pantalla→pantalla: opciones nativas del stack; sheet que es pantalla:
  `presentation: 'formSheet'` (UISheet real); tab bar: `NativeTabs`; menús
  contextuales y peek: `Link.Menu`/`Link.Preview` (iOS); header colapsable:
  `headerLargeTitleEnabled`, no worklet de scroll; pull-to-refresh:
  `RefreshControl` salvo interacción firma; teclado: keyboard-controller;
  ilustración/celebración: Lottie (solo ilustración, nunca estado de UI);
  escena enorme o dibujo libre: Skia, cuando la jerarquía es el cuello.
  Dependencias con `npx expo install <pkg>` (resuelve la versión del SDK).
- **Propiedades:** `transform`/`opacity` gratis; todo lo demás re-corre Yoga
  para el nodo y sus hermanos (`width/height/margin/padding/flex/top/left/gap`).
  Excepción: elemento absolutamente posicionado sin hijos (pill de tab, relleno
  de progreso). Nunca `scale(0)`: desde `scale(0.9–0.97)` + opacity 0.
  `transform` es array y el orden importa (translate primero salvo que busques
  multiplicar). Sombras Android = `elevation`: animarla repinta la sombra;
  anima opacity de una capa pre-sombreada. Nunca animes la intensidad de un
  `BlurView` (en Android re-renderiza el blur): crossfade de opacity sobre un
  BlurView estático. Porcentajes en translate son del propio tamaño
  (`translateY('100%')` mueve un sheet su altura).
- **Si hubo dedo, spring:** los springs cargan velocidad a través de la
  interrupción; los timings no. Valores exactos y reglas de velocity handoff/
  momentum: `../web-animation/references/fluid-motion.md` §3–6. Reduced motion
  viaja **con** la animación, no como follow-up. Haptics (`expo-haptics`) con
  criterio: feedback causal en el mismo instante que lo visual, solo en momentos
  con significado.

## Verificación de pantalla

Recorre la tarea primaria entera, incluido un fallo y su recuperación si carga o
guarda; teclado y atrás/descartar; título largo, imagen ausente, cero resultados
y texto de sistema grande, con acciones requeridas alcanzables. Reporta qué
ejercitaste y qué no pudiste correr.
