# Sincronización

`harnes.py` usa Python 3.9+ de biblioteca estándar, sin Git ni PowerShell en
runtime. En POSIX crea enlaces simbólicos; en Windows, junctions por skill. Cada
enlace apunta a la carpeta del canon, no a una copia. Los wrappers `sync.ps1` y
`doctor.ps1` siguen disponibles en PowerShell 5.1 y 7, con Python en PATH.

## Comandos

```sh
python sync/harnes.py refresh              # instalar o actualizar: fast-forward + audit + sync seguro + verify
python sync/harnes.py refresh --profile all   # lo mismo con el catálogo completo; --profile core vuelve al mínimo
python sync/harnes.py verify               # solo lectura; exit 1 con drift
python sync/harnes.py sync                 # enlaza desde este checkout sin Git; último perfil elegido, core al principio
python sync/harnes.py sync --adopt         # respalda colisiones y migra enlaces antiguos
python sync/harnes.py update               # fast-forward limpio en main + verify solo lectura
python sync/harnes.py mcp --client codex   # imprime comandos de registro MCP (claude|codex|gemini|opencode)
python sync/harnes.py audit                # estructura del canon, sin HOME ni dependencias
python sync/harnes.py doctor --skip-sync   # validación completa con skills-ref, sin instalación
```

`--home RUTA` antes del subcomando permite pruebas aisladas. `HARNES_HOME` es
alternativa para los wrappers. `update` actualiza solo un checkout limpio en la
rama local `main`, mediante `fetch` y `merge --ff-only` de `origin/main`; nunca
cambia de rama ni hace stash. Después verifica enlaces/instrucciones en modo
lectura y no ejecuta `sync`.

`refresh` es la única entrada que un agente necesita: comprueba que el checkout
esté limpio y en `main`, hace fast-forward, ejecuta `audit` sobre el canon
actualizado y el escaneo heurístico de secretos (`hooks/check_secrets.py`:
ficheros rastreados y URL de los remotes, sin imprimir valores; detecta un token
incrustado al clonar, algo que el CI no puede ver), y aplica `sync` sin
`--adopt`; por último verifica los enlaces/instrucciones gestionados. Solo usa la biblioteca estándar, así que un
clon recién hecho lo ejecuta sin `pip`; `doctor` y `skills-ref` quedan para el
desarrollo del canon y el CI. No hay validación previa al fetch: una corrección
publicada en `main` siempre puede descargarse. Si `audit` falla tras el
fast-forward, el checkout queda actualizado y el HOME intacto. Un conflicto
detiene la sincronización sin adoptar ni sobrescribir la ruta conflictiva. No
instala software ni cambia de rama.

Ubicación canónica: `~/.harnes/repo`. No es obligatoria —cualquier checkout
persistente sirve y `sync` desde un checkout de trabajo reapunta los enlaces
inventariados sin conflicto—, pero `sync` y `refresh` rechazan un checkout dentro
del directorio temporal del sistema porque los enlaces se romperían
(`HARNES_ALLOW_TEMP_CHECKOUT=1` lo permite solo para pruebas). La ruta del
checkout enlazado se guarda en `~/.harnes/state.json` (clave `repo`) y la
imprimen `sync`, `verify` y `refresh`.

`mcp` es de solo lectura: toma `config/mcp.json` (`command`, `args`, `env`,
`optional`) y escribe los comandos de registro del cliente (`claude mcp add
--scope user`, `codex mcp add`, `gemini mcp add --scope user`) o el bloque JSON
V2 de OpenCode. No ejecuta nada ni modifica configuraciones; las variables de
`env` se toman del entorno del usuario al registrar y el valor queda en la
configuración local del cliente, nunca en el canon. Sintaxis de Codex y Gemini
verificada en su código fuente el 2026-12-07; la de Claude Code, según su
documentación oficial, no ejecutada desde este repo.

## Modelo y custodia

`targets.json` declara perfiles, rutas, fuentes de instrucciones, subagentes
(`agents`: fichero completo con frontmatter obligatorio y marcadores
`charli-harness` como prueba de posesión; `requires` debe existir para
instalarlo; un destino sin nuestros marcadores se conserva y solo `--adopt`
lo respalda; el drift entra en `verify`) y rutas antiguas que el doctor revisa
por posibles duplicados (sin modificarlas). El directorio
padre debe existir para detectar un cliente; la ruta universal se crea siempre.
Como con las instrucciones, no se poda un agente retirado de la configuración:
solo se gestiona lo declarado.
El inventario `~/.harnes/state.json` registra **solo enlaces creados por el
harnés**, el perfil activo y la ruta del checkout enlazado (`repo`). Al cambiar de perfil, se quitan solo enlaces inventariados que siguen
apuntando al destino registrado. Contenido ajeno, enlaces cambiados y enlaces
idénticos de otro gestor no se borran. El sync se detiene si encuentra conflictos,
ancestros enlazados, marcadores malformados o un inventario inválido.

`--adopt` mueve cada colisión a `~/.harnes/backups/<id>/...`; no fusiona su
contenido. Los enlaces antiguos de directorio se respaldan como enlaces, no se
copian sus destinos. Las instrucciones del harnés anterior se respaldan antes
de sustituirlas; las demás conservan su contenido externo en torno al bloque
`charli-harness:begin/end`. No se adopta ni limpia un enlace individual cuyo
propietario se desconoce. `--adopt` es una operación de migración explícita, no
una política de borrado.

El estado se guarda por operación para facilitar recuperación tras interrupciones;
no es una transacción completa. Haz backup propio antes de migrar. Si un enlace o
el checkout cambia durante el sync, vuelve a verificar. No ejecutes dos sync en
paralelo. El inventario y los backups deben ser privados y fiables.

## Extender a otro agente

Comprueba su documentación, ubicación global, descubrimiento de enlaces,
precedencia, versión y permisos. Si lee `~/.agents/skills`, no añadas otro
puente; si no, declara su ruta nativa en `clients`. Añade instrucciones solo
cuando el cliente las cargue realmente; lo mismo aplica a `agents`: un destino
por cliente que cargue subagentes markdown. Prueba con HOME desechable y con el
cliente real. Algunos productos solo aceptan configuraciones remotas o no pueden
seguir enlaces: necesitan un adaptador distinto, no una promesa de soporte.
No se instala ni modifica el servidor de Codebuff/Freebuff.

## Pruebas con clientes reales

`python sync/tests/probe_codex.py --codex /ruta/a/codex` crea HOME y proyecto
temporales, sincroniza y consulta el catálogo por `app-server`; no inicia sesión
ni invoca el modelo. Verifica que `video` aparece una vez y que los módulos
internos no se exponen. Claude y otros clientes requieren una sesión del
operador y no se prueban con credenciales del repo.

El test opcional de HyperFrames (`test_real_hyperframes_init_preserves_home_skills`)
se ejecuta solo si `HARNES_TEST_HYPERFRAMES_PACKAGE` apunta a un paquete local ya
revisado. No descarga nada y no forma parte del CI.

## Video unificado y migración

`video` está en `core` y `all`; `internal_skills` enumera módulos del canon que
se consultan desde ella, pero no se enlazan como skills públicas. En el siguiente
`sync` se retiran solo los enlaces anteriores inventariados que aún apuntan a sus
destinos originales. Copias y enlaces de terceros se conservan y pueden competir;
revísalos manualmente. El checkout debe seguir accesible y el cliente debe poder
leer referencias fuera del directorio de la skill a través de la ruta real resuelta;
clientes que lo impidan necesitan otro adaptador. Reinicia el agente.
