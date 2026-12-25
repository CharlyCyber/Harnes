# Copy de interfaz — etiquetas, errores y estados vacíos

Destilado de **Better Writing** (Jakub Krehel, MIT,
<https://craftwork.design/skills/better-writing>), consultado el 2026-12-25.
Texto propio del canon. Esto es microcopy de producto; el argumento comercial y
los titulares siguen en `copy.md`. Cómo se pinta el texto: `type-rules.md`.

## Primero, inventario

Antes de escribir o revisar: localiza dónde vive el copy (llamada `t(`, `i18n.`,
`<FormattedMessage`, ficheros `locales/**`, `messages/**`, `*.po`, `*.strings`,
CMS o API) y lee el copy vecino. Lista el sustantivo de cada objeto y el verbo de
cada acción («project»/«workspace», «Delete»/«Remove»), la capitalización por
tipo de elemento y cualquier guía de voz. El copy nuevo usa esos términos: un
sinónimo solo es hallazgo donde la misma cosa se nombra de dos maneras.

## Una voz, un vocabulario

El producto tiene una voz y la establece el copy existente; un arreglo local no
inventa otra. Si el menú dice «Archive», el toast no dice «Move to storage». Un
flujo usa un vocabulario: entrar / avanzar con **Continue** o **Next** (no ambos)
/ terminar. El tono varía con lo que está en juego:

| Contexto | Tono |
|---|---|
| Éxito, onboarding, vacíos | Cálido, puede ser ligero |
| Acciones rutinarias, ajustes | Neutro, mínimo |
| Errores, confirmaciones destructivas | Calmado, plano, cero ingenio |
| Pérdida de datos, seguridad | Serio, explícito |

Escribe «you» en instrucciones, no «the user» (en español: «tu»/imperativo
consistente). En errores evita «we» («Unable to load…» antes que «We couldn't…»).
Posesivos con cuentagotas («Favorites» gana a «Your favorites») y jamás mezclar
perspectivas en un flujo («My account» junto a «Your settings»). Palabras llanas
para un lector cansado; sin modismos ni humor que no traduzca. Género innecesario
fuera; «tap» en táctil, «click» con puntero, «select» si ambos.

## Strings enteros y formato

- Nunca ensambles frases con fragmentos (`"You have " + n + " messages"`): el
  orden cambia por idioma. Una sola cadena con placeholders y reglas de plural
  de la locale (`Intl.PluralRules` / ICU), nunca `n === 1 ? "" : "s"`.
- Números, fechas y listas con `Intl.*` y la locale del usuario: sin
  `toLocaleDateString()` sin locale ni fechas armadas con `getMonth()`.
  `successfully` y `Please` rutinario se cortan («Changes saved»).

## Botones, enlaces y toggles

- Botones verbo-primero con objeto: «Save draft», «Delete project». Nunca
  «OK!», «Let's go!», «Yes/No». El nombre accesible de un icon-button nombra la
  acción («Delete project»), nunca el glifo («Trash icon»).
- El texto de enlace se entiende fuera de contexto (quien navega por lista de
  enlaces): «Read the billing docs», nunca «Click here». Dos «Learn more» en una
  página se renombran con destino («Learn more about exports»).
- Una política de capitalización por tipo de elemento (sentence case por defecto
  sin política): «Save Changes» junto a «Discard changes» se lee descuido.
- Los toggles describen el estado ON («Send read receipts», nunca empezar por
  «Don't…»: doble negación al apagar). Enlace directo al ajuste, no ruta descrita
  («Notification settings», no «Go to Settings > …»).

## Errores, confirmaciones y vacíos

- Un error es una instrucción junto al campo que falló: qué falló y cómo se
  arregla, sin culpa ni «Oops». Frasea en positivo («Use at least 8 characters»)
  y muestra el requisito como ayuda visible antes de escribir, no solo tras el
  fallo. Un error visible = «Invalid date»; uno útil = «Enter a date as DD/MM/YYYY».
- **Undo antes que confirmación** cuando la acción es reversible y frecuente
  (archivar, mover, papelera): actúa ya y ofrece deshacer («Project archived. Undo»).
  Confirma solo si no es reversible, afecta a otros o destruye mucho a la vez; la
  confirmación repite la consecuencia y se responde sin leer el cuerpo: título con
  acción+objeto («Delete 'Q3 report'?» — nunca «Are you sure?»), cuerpo con lo que
  se pierde y conteos, botones verbo+objeto («Delete project» / «Cancel»). Para
  cuenta/workspace/repo: escribir el nombre del objeto.
- Vacío orienta y empuja: qué es este sitio y cómo llenarlo, una acción clara.
  Filtrado: nombra la consulta y ofrece salida («No results for 'quarterly'. Clear
  filters»). Nunca información persistente dentro de un estado vacío.
- Placeholder = ejemplo realista en el formato aceptado (`name@example.com`),
  nunca una instrucción; el label visible es obligación de a11y.

**HIGH:** error sin vía de recuperación; acción destructiva sin confirmación ni
undo. **MEDIUM:** voz, terminología o capitalización inconsistentes. Verifica
también los ficheros de locale, no solo componentes; strings de servidor/CMS no
vistos = `Not verified`.
