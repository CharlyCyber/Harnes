# Jetpack Compose adaptativo y motion — API mínima que expresa el trabajo

Destilado de **Adaptive Compose** (Android, oficial, Apache-2.0,
<https://craftwork.design/skills/compose-adaptive>), **Compose Animations**
(Chris Banes, Apache-2.0, <https://craftwork.design/skills/compose-animations>)
y el repo `chrisbanes/skills` enlazado por este último, consultados el 2026-12-25.
Texto propio del canon; se lee junto a `platform-android.md`. Prerrequisitos del
upstream: Compose en todas las pantallas (si hay Fragments/Views, migrar antes
con la skill de migración XML→Compose) y Jetpack Navigation 3 (si no, migrar
de Navigation 2 primero). No reescribas la navegación de un proyecto sin pedirlo.

## Hacer la app adaptativa (workflow oficial)

Pasos, o el subconjunto que pida la tarea:

1. **Verificar la UI actual** en todos los form factors con screenshot tests:
   previews `Phone/Foldable/Tablet/Desktop` anotadas en una sola anotación
   (`@PreviewTest` + previews de cada factor) cubren la regresión visual antes
   de tocar layout.
2. **Navigation bar adaptativa:** la bottom bar es de teléfono en portrait; en
   handhelds grandes (tablet, plegable desplegado) la navegación debe salir del
   borde (navigation rail). Migrar ítems a `NavigationSuiteItem`, sustituir el
   contenedor (suele ser `Scaffold`) por `NavigationSuiteScaffold` de Material 3
   adaptive con `navigationItems`. Si la visibilidad varía (ocultar al bajar,
   mostrar al subir; cámara/foto a pantalla completa), mantén ese
   comportamiento con `NavigationSuiteScaffoldState`
   (`rememberNavigationSuiteScaffoldState()` + `show()`/`hide()` en
   `LaunchedEffect(isNavBarVisible)`). El detalle a pantalla completa en móvil
   desactiva el fullscreen en pantallas grandes.
3. **Multi-pane con Navigation 3 Scenes (SceneStrategy),** no con
   `ListDetailPaneScaffold`/`SupportingPaneScaffold`:
   - *List-detail* (lista → detalle relacionado; email/notas/mensajería): librería
     `androidx.compose.material3.adaptive:adaptive-navigation3`,
     `rememberListDetailSceneStrategy` pasado a `NavDisplay(sceneStrategies)`;
     metadata `ListDetailSceneStrategy.listPane(detailPlaceholder = …)` en la
     entrada lista y `.detailPane()` en el detalle. Sin back arrow en el detalle
     cuando está en layout list-detail; sin fullscreen mobile dentro del pane.
     Evita el patrón —salvo petición— cuando el detalle necesita espacio
     sustancial (media a presentación completa).
   - *Supporting pane* (una pantalla principal muestra un ítem y otra lo
     complementa): `rememberSupportingPaneSceneStrategy` con
     `SupportingPaneSceneStrategy.mainPane()` / pane de apoyo.
4. **Listas verticales adaptativas:** cambia el nº de columnas según el ancho
   disponible (LazyVerticalGrid con columnas adaptativas del sistema de
   breakpoints de ventana), en vez de columnados fijos de teléfono.
5. **Ocultar app bars al hacer scroll** cuando el contenido es de consumo
   (bajar), reapareciendo al subir estilos de navegación.

## Animación: la API más pequeña que expresa la vida del motion

Principio (Chris Banes): elige la API cuyo ciclo de vida coincide con lo que
animas. Identifica el trabajo — mostrar/ocultar un subárbol, animar un valor,
coordinar valores desde un estado, redimensionar, intercambiar contenido o
motion dirigido por el usuario — y baja la tabla:

| Necesidad | Preferir |
|---|---|
| Mostrar/ocultar subárbol con semántica enter/exit | `AnimatedVisibility` |
| Un valor sigue a un estado | `animate*AsState` |
| Varios valores siguen a un booleano/enum/sealed | `rememberTransition` + hijos |
| Cambia el tamaño del hijo | `Modifier.animateContentSize()` |
| Árboles distintos en la misma región | `AnimatedContent` (o `Crossfade` si es simple) |
| Drag, fling, interrupción o control imperativo | `Animatable` |

- Prefiere APIs de estado destino; `Animatable` solo con gesto, interrupción o
  control imperativo. `AnimationSpec` cuando el default no vale; `label`
  distinto con varias animaciones que deban verse en tooling.
- Ciclo de vida: animar alpha mantiene el contenido compuesto; `AnimatedVisibility`
  lo retira tras el exit. No uses un fade cuando hace falta desmontar.
- `AnimatedContent`: renderiza desde el **target del lambda** de contenido;
  `contentKey` solo cuando la identidad visual difiere de la igualdad del
  payload. En un swap entre ítems distintos, la identidad es el valor destino
  (default) o un ID estable de ítem; no colapses ítems distintos a una clave
  compartida. En revisión, nombra toda expresión renderizada que capture el
  estado destino exterior y recomienda usar el target del lambda ahí. Para
  probar la identidad en transición, comprueba entrante y saliente durante el
  overlap: mirar solo el destino asentado pierde el bug de identidad compartida.
- Valores que deben ir sincronizados se definen sobre **una** transición, no
  varios `animate*AsState` independientes. Para fills animados cada frame,
  prefiere `drawBehind { drawRect(color.value) }` a un background en forma de
  valor. Ciclos: `rememberInfiniteTransition`; progreso seekable/probado:
  `SeekableTransitionState`. Ambigüedad de API: la guía oficial «Choose an
  animation API».
- Para swaps de destino que posee Navigation Compose, usa sus transiciones; el
  motion basado en arte va a librerías dedicadas. Mantén el `State` animado en
  modifiers de bloque layout/draw cuando cambia a ritmo de frame; el diagnóstico
  profundo de recomposición pertenece a la guía de performance de Compose del
  mismo autor (fuera de este destilado).
- Fuera de alcance aquí: timing de side-effects y trabajo lanzado por clic
  (state/effects), y diagnóstico profundo de lecturas de estado/recomposición
  (performance): se derivan a sus guías.

## Verificación

Screenshot tests en phone/foldable/tablet/desktop tras cada paso; navegación
adaptativa alcanzable por gesto y por teclado/switch según el dispositivo;
transiciones con contenido entrante/saliente solapado correcto; y sin
recomposiciones por frame en valores que solo se dibujan (el State animado debe
leerse en el bloque de layout/draw, no bajar por el árbol).
