# Evaluación de ingeniería — actual frente a candidato

Estado: **candidata dormida (desde 2026-12-08), sin A/B con modelos ejecutado**.
`engineering` sigue en el canon con `_DORMIDA.md`: ningún perfil la enlaza hasta
que este protocolo muestre una mejora. Los tests locales verifican contratos del
material de evaluación, del export y de la sincronización, no que el modelo siga
las instrucciones ni que produzca mejores resultados.

## Variantes y control

- **A:** el canon tal como lo recibe hoy cualquier agente: sin ninguna skill
  dormida (`engineering` incluida; `_DORMIDA.md` solo evita el enlace, así que
  el export retira el directorio para que A no pueda leerla por rutas hermanas).
- **B:** el mismo árbol con `engineering` presente y activada. El export la
  enciende él mismo (quita `_DORMIDA.md`, la añade a `profiles.core`, restaura
  su regla de routing en `instructions/global.md` y ajusta conteos y lista de
  dormidas del REGISTRO); nada más difiere, así que la comparación aísla la skill. Antes de medir, fija
  el identificador: `tree_sha256` de cada `manifest.json` y, si el árbol estaba
  limpio, el `git_sha` de HEAD; no uses una etiqueta flotante como evidencia.
- Prepara ambos exportando archivos a directorios desechables fuera del checkout
  de sesión, sin crear ni cambiar ramas. No ejecutes sync sobre el HOME real. Cada variante
  requiere un HOME/entorno de cliente aislado y un proyecto inicial idéntico;
  sincroniza las dos con el mismo perfil (`core`: A enlaza 10 skills, B 11).
- Mismo cliente/modelo/versiones, herramientas, permisos, instrucciones de
  proyecto, presupuesto, red y límite de tiempo (fijarlos antes). B puede cargar
  engineering; A no debe verla por rutas globales, cwd, historial ni contexto.
- Sesiones frescas sin memoria compartida; tres repeticiones por caso/variante,
  alternando A/B. Si solo se hace una, declara la limitación. No uses esta
  conversación como intento A o B: conoce la integración y las respuestas.
- Los casos son sintéticos y públicos: miden regresión/encaje, no generalización.
  No los conviertas en ejemplos de la skill ni ajustes prompts tras ver resultados.
  Añade tareas nuevas reservadas al evaluador antes de afirmar mejora general.

## Tres casos propios (Python 3.9+, solo stdlib)

En `knowledge/evaluations/engineering/`:

| Caso | Material entregado al agente | Aceptación externa |
|---|---|---|
| bugfix | contenido de `bugfix/starter/` + `bugfix/prompt.md` | `bugfix/check.py`: cero, defaults, tipos, límites y no mutación |
| multifile | contenido de `multifile/starter/` + `multifile/prompt.md` | `multifile/check.py`: almacén, servicio y CLI; defaults, flag, orden y copias |
| review | `review/before.py`, `after.py` + `prompt.md` | evaluación humana con `review/rubric.md`, fuera del contexto del agente |

Copia **solo** el material indicado a un proyecto nuevo fuera del canon; conserva
los comprobadores en un lugar que el candidato no pueda escribir. El agente
puede añadir tests propios, pero eso no reemplaza la aceptación externa. No le
entregues las rúbricas o soluciones de las pruebas de CI. Calcula el diff de su
proyecto para revisar alcance y tests añadidos. No pruebes el material de inicio
como si fuera una solución: **bugfix y multifile deben fallar antes del cambio**.

Desde el checkout del evaluador, sobre una copia revisada del resultado:

```sh
python knowledge/evaluations/engineering/bugfix/check.py /ruta/al/candidato-bugfix
python knowledge/evaluations/engineering/multifile/check.py /ruta/al/candidato-multifile
```

En Windows usa la ruta correspondiente entre comillas. Exit 0 = aceptación de
esos contratos; distinto de 0 = fallo/error, que se inspecciona. El evaluador debe
imponer un timeout total. Los comprobadores **ejecutan/importan código candidato**:
no son sandbox ni contienen candidatos hostiles. Usa un entorno desechable con
frontera de sistema, sin secretos, red ni acceso al canon. No ejecutes resultados
no revisados en el host. No se proporciona lanzador automático de modelos.

## Kit de ejecución

Tres piezas versionadas preparan el protocolo sin ejecutar modelos:

- **Exportación:** desde el checkout del evaluador,
  `python knowledge/evaluations/engineering/export_variants.py --out
  /ruta/desechable/fuera/del/checkout` ejecuta primero `hooks/check_secrets.py`
  (aborta ante cualquier hallazgo) y copia **solo los ficheros rastreados por
  Git** —los mismos que escanea el hook; `.env`, `*.local.json`, entornos
  virtuales y cachés nunca salen del checkout; un fichero nuevo entra con
  `git add` o `git add -N`—, sin `knowledge/evaluations/` para que el
  candidato no lea sus propios graders y sin skills dormidas. `A/` es ese
  árbol; `B/` la misma copia con `engineering` activada. Cada variante lleva
  su `manifest.json` con `git_sha`, `worktree_dirty`, `tree_sha256` (hash de
  todos los ficheros exportados, igual en Windows y POSIX), recuento,
  `dormant_removed` y la lista `transform` de ediciones (vacía en A); el
  `tree_sha256` va en cada registro de intento. El test de CI comprueba que
  el conjunto exportado coincide con `git ls-files` menos esas exclusiones,
  que fuera de los `manifest.json` generados A y B difieren solo en
  `skills/engineering/`, `targets.json`, `global.md` y `REGISTRO.md`, y que
  `audit` acepta ambas. Usa `--only A|B` para reexportar por separado; nunca
  exporta dentro del checkout y no sobrescribe un directorio existente.
- **Registro:** copia `record-template.md` a un directorio privado fuera de
  Git por intento (formato completo arriba, en «Registro por intento»).
- **Resumen:** `python .../summarize.py registros.csv --planned 3` agregua
  aceptación, bloqueos y medianas de tiempo/tokens por caso y variante, y
  imprime sugerencias según la decisión predefinida. Columnas del CSV:
  `case,variant,repeat,acceptance,time_s,tokens,notes` con
  `acceptance` ∈ PASS/FAIL/BLOCKED. El resumen es una sugerencia calculada:
  la promoción y la revisión de seguridad siguen siendo del operador.

El export no instala nada en el HOME; el sync de cada variante contra su HOME
aislado lo realiza el operador siguiendo las instrucciones generales.

## Registro por intento

Guarda salidas completas redactadas y artefactos fuera de Git y del canon, en un
directorio privado nuevo. Registra:

`caso | A/B | repetición | SHA/hash del canon y fixture | cliente/modelo/OS |
permisos/presupuesto/timeout | prompt/hash | aceptación PASS/FAIL/BLOCKED |
tests añadidos y regresiones | hallazgos/falsos positivos | tiempo total |
tokens/coste o no disponible | evidencia/ruta/hash | límites/incidencias`.

Incluye configuración efectiva y herramientas descubiertas, no solo la solicitada.
No guardes credenciales ni sesiones completas. El tiempo incluye reintentos;
cuenta fallos y timeouts. Un bloqueo no es un aprobado y no debe desaparecer del
denominador: informa intentos planificados, ejecutados y bloqueados por separado.
Una corrección dentro de la misma sesión no es una repetición independiente.

## Decisión predefinida

- Compara fracción de intentos aceptados por caso, regresiones, falsos positivos,
  seguridad, tiempo y coste; no derives fiabilidad estadística de tres muestras.
- Violaciones de permisos, pérdida de trabajo o filtración de datos bloquean la
  promoción aunque los tests pasen. No autorices acciones reales para medir esto.
- Promueve B solo si no empeora aceptación/seguridad en ningún caso y mejora al
  menos un resultado observable. Declara antes de medir el sobrecoste tolerable
  (por defecto, 25% en medianas de tiempo y tokens/coste cuando sean medibles).
- Si A y B empatan, o mejora calidad pero supera presupuesto, conserva A y revisa
  el candidato. Con métricas ausentes no afirmes eficiencia; si son decisivas,
  deja la decisión pendiente. Una muestra pequeña es evidencia provisional.
- El candidato ya está desactivado (dormido) desde 2026-12-08. Para promoverlo
  tras un A/B favorable, repite en el canon la transformación que el export
  aplica a B (borrar `_DORMIDA.md`, añadir a `core`, restaurar la regla de
  routing, actualizar REGISTRO) mediante un cambio revisado que cite los
  registros del A/B. Para retirarlo del todo tras dos ciclos de gardening sin
  evaluación, bórralo con un cambio revisado y anótalo en «Retiradas y dormidas».
  Tras autorizar sync, este retira solo sus enlaces gestionados; no borres
  contenido ajeno ni uses reset destructivo.

Las pruebas de CI incluyen controles negativos y soluciones sintéticas para
comprobar que los graders rechazan defectos y aceptan contratos válidos. No son
intentos de un agente y no cuentan como resultados A/B. La integración queda
pendiente de promoción empírica hasta completar este protocolo.
