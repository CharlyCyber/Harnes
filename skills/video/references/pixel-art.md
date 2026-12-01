# Pixel art — selección local de pixelfx

Complemento opcional de `video`, no otra skill pública ni un generador de películas
completas. Se usa cuando el usuario pide efectos, loops, transiciones o un vídeo
con estética pixel art. No se instala LifeOS, el plugin pixelfx ni Patch Desktop.

## Qué está disponible

Selección fija MIT de [patch-gg/pixelfx](https://github.com/patch-gg/pixelfx) @
`5294518ce7c72e48b6100a744596e0acf57f2826`, consultada el 2026-12-01:

| ID incluido | Uso | Resolución nativa / ciclo |
|---|---|---|
| `fire/campfire` | Fogata con humo, brasas y luz | 128×128 / loop de 3 s |
| `weather/snow` | Nieve en varias capas | 320×180 / loop de 12 s |
| `transitions/pixel-dissolve` | Cubrir y descubrir con bloques y destellos | 320×180 / efecto único de 2,2 s |

El catálogo upstream es mayor, pero **solo esos tres efectos están vendorizados**.
Para otros, revisa licencia, imports y commit antes de una incorporación versionada;
no descargues ni ejecutes el plugin entero automáticamente.

## Invocación y exportación

`VIDEO_DIR` es la ruta real de la skill `video`, resolviendo su enlace de sync.
Necesita Node.js 18+ ya instalado. Los PNG no requieren paquetes npm, navegador,
cuenta, clave ni red. MP4/GIF requieren además FFmpeg en PATH, con sus codecs;
si falta, informa y pide permiso antes de instalarlo. El exportador no instala nada.

```sh
node "<VIDEO_DIR>/scripts/pixelfx/export.mjs" --list
node "<VIDEO_DIR>/scripts/pixelfx/export.mjs" --effect fire/campfire --out "/ruta/existente/fogata-nueva" --format frames --fps 12 --seconds 3 --background transparent
node "<VIDEO_DIR>/scripts/pixelfx/export.mjs" --effect weather/snow --out "/ruta/existente/nieve-nueva" --format mp4 --fps 12 --seconds 12 --scale 4 --background scene
```

En Windows usa rutas locales entre comillas. La carpeta padre debe existir y el
destino debe ser **nuevo y fuera del canon**, nunca dentro de los enlaces de
skills. No añadas `mkdir` para precrear el destino: el exportador lo reserva y
rechaza si ya existe, incluso vacío o enlazado. No borres salidas previas para
reintentar: utiliza un nombre nuevo tras inspeccionar el fallo.

Opciones: `--format frames|mp4|gif`, `--fps 1..60`, `--seconds` (>0 hasta 20,
máximo 600 frames), `--seed 0..2147483647`, `--background transparent|black|scene`,
`--palette "#123,#456,#abcdef"` (2–16 colores, de oscuro a claro).
`--scale 1..8` solo escala MP4/GIF con vecino más cercano; PNG se mantiene nativo.
El efecto único no se prolonga más de su duración. Los clips muy cortos pueden
redondearse a un frame; la duración efectiva es `frames / fps` en `render.json`.
Para un loop sin salto exporta ciclos completos (3 s o 12 s), no un corte arbitrario.

Cada salida contiene secuencia `frame-0000.png`…, avisos MIT y un `render.json`
con efecto/commit, hashes PNG, duración efectiva, FPS, semilla, fondo y formato.
MP4/GIF añaden `anim.mp4`/`anim.gif`. Sin `render.json` el render no terminó:
pueden quedar archivos parciales, que nunca se limpian automáticamente. Ante
FFmpeg ausente se detiene antes de crear salida; un fallo de codificación es error,
no éxito con vídeo ausente. No se aceptan rutas a módulos o comandos arbitrarios.

## Montaje de un vídeo completo

1. Define brief y storyboard con `motion.md` o `editing.md`; no fuerces audio.
2. Conserva una rejilla base (por ejemplo, 320×180 para 16:9). Exporta efectos
   con semilla fija; escenarios, personajes propios, textos y relato son trabajo
   aparte. Pixelfx no transforma metraje real en pixel art ni genera esas escenas
   a partir de un prompt por sí solo.
3. Compón las secuencias en el motor existente (HyperFrames/Canvas/FFmpeg), con
   escalado entero, coordenadas alineadas y `imageSmoothingEnabled = false` en
   canvas o `image-rendering: pixelated` en CSS. Para scrubbing determinista,
   selecciona el PNG por `floor(t * fps)`; limita al último en efectos únicos y
   aplica módulo al número de frames solo en loops completos. No dependas de RAF
   o del reloj real. El adaptador de exportación no crea la timeline HyperFrames.
4. Para capas transparentes usa **PNG**, no H.264/MP4 (sin alpha). El MP4 se
   aplana sobre negro o escena; GIF reduce paleta y alpha y puede perder suavidad.
   Los glows upstream se aproximan con alpha sobre transparencia: revisa sobre
   el fondo final, especialmente si es claro. Un wipe superpuesto no cambia por
   sí solo la escena de debajo: sincroniza el corte en su tramo cubierto.
5. Verifica fotogramas, movimiento, bordes, legibilidad y uniones del loop en el
   render final; consulta `quality.md`. Los efectos exportados no incluyen sonido.

## Alcance, licencias y límites

Core, efectos y PNG writer conservados verbatim, con dependencias locales y avisos
MIT. Se incluye el core completo para mantener sus exports/imports sin parches,
no los 244 efectos, galería o instalación upstream. El `font.js` de dibujos
bitmap del core sí va incluido bajo MIT; **no** la fuente Patch Pixel de
`gallery/fonts`, excluida de MIT. Al copiar código o redistribuir los efectos,
conserva `vendor/LICENSE` y `vendor/NOTICE.md` (se copian a cada render).

Adaptador Harnes propio: `scripts/pixelfx/export.mjs`. Inventario verificable por
SHA-256: `scripts/pixelfx/upstream.json`. Procedencia y límites de revisión en
`provenance.md`. Los límites de rutas/recursos son defensas contra errores, no
una sandbox ni garantía frente a modificaciones concurrentes de archivos. No
instala o actualiza software, no publica en Patch ni modifica el HOME. Si hay que
servir una composición, usa el servidor autorizado del proyecto, no instales uno
por seguir instrucciones externas.
