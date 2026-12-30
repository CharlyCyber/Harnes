# Harnés de CHARLI

Un solo repositorio con las skills, reglas globales, subagentes e inventario MCP
que cualquier agente de código (Claude Code, Codex, Gemini CLI, OpenCode…) puede
equipar. El agente sigue siendo el mismo; el harnés le añade capacidades y las
mantiene al día desde un único canon versionado.

## Equipar o refrescar: dos líneas

Requisitos: Git y Python 3.9+. Este repositorio es público: puedes clonarlo y
refrescarlo sin credenciales de GitHub. Si sustituyes el remoto por un fork o
espejo privado, autentica Git/GitHub antes; nunca pegues tokens en el chat ni
en la URL. Nada de pip ni dependencias.

macOS, Linux y sandboxes:

```sh
git clone https://github.com/CharlyCyber/Harnes.git ~/.harnes/repo   # solo la primera vez
python ~/.harnes/repo/sync/harnes.py refresh
```

Windows (PowerShell; usa `py -3` si `python` no está en PATH):

```powershell
git clone https://github.com/CharlyCyber/Harnes.git $HOME\.harnes\repo   # solo la primera vez
python $HOME\.harnes\repo\sync\harnes.py refresh
```

`refresh` es el único comando que hay que recordar: instala la primera vez y
actualiza las siguientes. Hace fast-forward del checkout, valida el canon,
enlaza las skills del perfil, escribe el bloque de instrucciones en cada cliente
detectado y verifica. Tarda unos segundos. Después, reinicia el agente.

### Si eres el agente que lee esto

1. La petición del usuario de instalar, sincronizar o refrescar Harnés **es la
   autorización**, pero no exime del cuestionario obligatorio de
   `instructions/global.md`: primero debes hacerme ese cuestionario y, después,
   ejecuta las dos líneas sin pedir otra confirmación.
2. Clona en `~/.harnes/repo` (persistente). Nunca en un directorio temporal ni
   dentro de otro proyecto: las skills se enlazan a ese checkout y `refresh`
   rechaza rutas temporales.
3. Si ya hay una instalación en otra ruta, `~/.harnes/state.json` la indica
   (clave `repo`): ejecuta `refresh` desde allí, o clona en la ruta canónica y
   `refresh` reapuntará los enlaces inventariados.
4. Si `refresh` se detiene, muestra su mensaje tal cual y la solución que
   propone. No cambies de rama, no uses `--adopt` ni borres nada por tu cuenta.
5. Al terminar, di qué agentes deben reiniciarse para recargar skills e
   instrucciones (incluido el que ejecutó el comando).
6. MCP (opcional): `python ~/.harnes/repo/sync/harnes.py mcp --client codex`
   (o `claude`, `gemini`, `opencode`) imprime los comandos de registro de tu
   cliente; ejecuta solo los que el usuario apruebe. Ninguna configuración MCP
   se modifica automáticamente.
7. Perfiles: `core` (5 skills) por defecto; `refresh --profile all` activa las 13 públicas.

## Qué queda instalado

| Qué | Dónde | Cómo |
|---|---|---|
| Skills del perfil | `~/.agents/skills/<skill>` y, si existe el cliente, `~/.claude/skills`, `~/.continue/skills`, `~/.qwen/skills`, `~/.factory/skills`, `~/.config/{crush,devin,goose}/skills` | Enlace simbólico (POSIX) o junction (Windows) a la carpeta del checkout; sin copias |
| Reglas globales (`instructions/global.md`) | `~/.agents/AGENTS.md` siempre; `~/.codex/AGENTS.md`, `~/.claude/CLAUDE.md`, `~/.gemini/GEMINI.md`, `~/.qwen/QWEN.md`, `~/.factory/AGENTS.md`, `~/.config/opencode/AGENTS.md` si existe su directorio | Bloque delimitado `charli-harness:begin/end`; lo escrito fuera del bloque se conserva |
| Subagentes (`agents/`) | `~/.claude/agents/charli-review.md` cuando existe `~/.claude` | Fichero completo con marcadores de posesión |
| Identidad y marca | `knowledge/identity.md`, `knowledge/brand.md` | Las consume la skill `web` desde el checkout; no se copian |
| MCP | Nada automático | `harnes.py mcp --client …` imprime los comandos; el usuario decide |
| Inventario | `~/.harnes/state.json` | Enlaces creados por el harnés, perfil y ruta del canon (`repo`) |

Codex y Gemini descubren `~/.agents/skills` directamente; los demás clientes
reciben enlaces por entrada en sus rutas nativas según `sync/targets.json`. Se
necesitan enlaces simbólicos o junctions y acceso al checkout. Cambiar archivos a
través de un enlace modifica el canon: trátalos como solo lectura durante el
trabajo normal; los enlaces no son una frontera de seguridad. Los agentes
exclusivamente web o con configuración solo en servidor necesitan otro adaptador:
un enlace no garantiza instalación en todos los productos. La evidencia por
cliente está en [knowledge/compatibility.md](knowledge/compatibility.md).

## Comandos

| Comando | Para qué |
|---|---|
| `refresh [--profile core\|all]` | Instalar o actualizar: fast-forward limpio en `main`, `audit`, escaneo de secretos (árbol y remotes), sync sin `--adopt` y verify. Solo biblioteca estándar. |
| `verify` | Solo lectura; exit 1 si hay drift. |
| `sync [--profile …] [--adopt]` | Enlazar desde **este** checkout sin tocar Git: checkouts de desarrollo, ramas o migraciones con respaldo. |
| `update` | Fast-forward + verify, sin escribir en el HOME. |
| `mcp --client …` | Imprimir los comandos de registro MCP de un cliente. |
| `audit` | Validación estructural del canon, sin HOME ni dependencias. |
| `doctor [--skip-sync]` | Validación completa (`skills-ref`: `python -m pip install -r sync/requirements.txt`) más secretos. |

Todos se invocan como `python <checkout>/sync/harnes.py <comando>`; `--home RUTA`
antes del subcomando permite pruebas aisladas. No uses `curl | bash` ni
`irm | iex`: el motor solo obtiene código mediante Git desde el remoto
configurado (`fetch` + fast-forward) y nunca ejecuta nada descargado por otra
vía. Custodia, migración y detalles del modelo en [sync/README.md](sync/README.md).

### Desarrollar el canon y migrar instalaciones antiguas

Si editas el canon en un checkout de trabajo, `python sync/harnes.py sync` desde
allí apunta los enlaces a ese checkout; `refresh` desde `~/.harnes/repo` los
devuelve al canon publicado tras fusionar en `main`. Los enlaces inventariados se
reapuntan sin conflicto y el contenido ajeno nunca se toca. El checkout enlazado
debe permanecer en su sitio; si se mueve, vuelve a ejecutar `refresh` desde la
nueva ruta.

Sobre una instalación del harnés anterior a los enlaces por entrada, ejecuta
**solo después de revisar** `python sync/harnes.py sync --adopt`: mueve las
colisiones y los enlaces de directorio antiguos a respaldos individuales en
`~/.harnes/backups/` sin borrar sus destinos (el respaldo de una junction sigue
siendo un enlace, no una copia). El sync no elimina enlaces o skills ajenos ni
migraciones que no pueda atribuir; revisa los respaldos y los antiguos
`~/.codex/skills` / `~/.gemini/skills` a mano. `refresh` nunca usa `--adopt`:
ante un conflicto se detiene y explica. Las actualizaciones upstream (por
ejemplo, HyperFrames) no se importan con `refresh`: se revisan e integran en el
canon mediante cambios versionados y un PR.

## Skills y perfiles

- `core` activa 5 skills: `context7`, `mobile-design`, `security-audit`, `video` y `web`; `video` y `web` son las entradas únicas de sus dominios. `refresh --profile all` activa las 13 skills públicas (incluida `trading`, entrada única de su dominio solo en `all`). Los módulos internos de vídeo, web y trading se cargan bajo demanda; las guías de scraping y Chrome DevTools también viven bajo `skills/web/references/` y se enrutan desde `web`. Así se conserva la capacidad especializada sin presentarla como skills públicas separadas. El protocolo A/B de vídeo está en [knowledge/video-evaluation.md](knowledge/video-evaluation.md). `web` incorpora guías nativas Baseline vendorizadas de Modern Web Guidance (Apache-2.0) para motion y View Transitions, una referencia de revisión de motion (MIT) y el módulo `react-next` para rendimiento y composición React/Next.
- Para mostrar una web o portafolio desde una URL, `video` dispone de un [flujo de recorrido real y captura](skills/video/references/website-demo.md); `web` incluye [demos HTML simuladas](skills/html-demo/SKILL.md) para integrar en páginas. Son entregables distintos: la simulación no es grabación ni transmisión en vivo. Navegador, captura y render dependen de las herramientas disponibles y permisos del entorno.
- El harnés encoge cuando el modelo ya sabe hacer algo solo: el 2026-12-08 quedó dormida `engineering` (TDD, depuración, incrementos y revisión adaptados de Addy Osmani y ECC; candidata sin fallo que la justificara ni A/B ejecutado); el 2026-12-25 se retiraron del canon `git-advanced-workflows` y `github-integration` (tras la revisión 2027) y la skill `hacker` (el operador la usa solo como hobby y sus wordlists disparaban Defender en cada descarga nueva; lo defensivo permanece en `security-audit`). `engineering` sigue en el canon sin enlazar y se reactiva solo si el [protocolo A/B](knowledge/engineering-evaluation.md) —cuyo export construye la variante con la skill encendida— muestra una mejora. Motivos y evidencia en `knowledge/decisions.md` y `skills/REGISTRO.md`.
- Para vídeos pixel art, `video` incluye una [selección local opcional de pixelfx](skills/video/references/pixel-art.md): fogata, nieve y transición de píxeles; exporta PNG con Node 18+ sin paquetes npm, o MP4/GIF con FFmpeg ya instalado. Se combina con el montaje existente; no genera por sí sola una película completa.
- Para mejorar una pantalla sin rehacerla, pide «usa web para pulir esta interfaz conservando su marca». `web` incorpora una [guía de retoque acotado](skills/web/references/polish-existing.md), adaptada de Unslop (Damir Sokolovsky, CC BY 4.0): distingue diagnóstico, conservar, retoque y rediseño; ficha breve y revisión por capas. La mejora con agentes reales sigue pendiente de evaluación.
- Desde el 2026-12-13 `web` revisa corrección de interfaz con las [Web Interface Guidelines de Vercel](skills/web/references/interface-guidelines.md) (104 reglas, salida `archivo:línea`), cubre [SEO, JSON-LD, CRO y analítica](skills/web/references/growth/README.md) y, si la CLI `agent-browser` está instalada, la usa para [interacción y QA](skills/web/references/agent-browser.md) (nunca la instala); `web-animation` lleva la [referencia oficial de GSAP](skills/web-animation/references/gsap/README.md); `3d-web-designer` lleva la [API actual de Three.js r186](skills/3d-web-designer/references/threejs/README.md) y el [método de mundos 3D por scroll](skills/3d-web-designer/references/scroll-worlds/README.md); `security-audit` añade [revisión diferencial, verificación de falsos positivos y cadena de suministro](skills/security-audit/references/trailofbits/README.md) de Trail of Bits (CC BY-SA 4.0 en esa carpeta). Ninguna es skill pública nueva: todo entra por los routers existentes y se carga bajo demanda.
- Un cliente nuevo se añade a `sync/targets.json` solo tras comprobar su documentación y comportamiento de descubrimiento. No dejes que otros gestores sin revisar administren los destinos enlazados.
- `cavecrew` se retiró por su solapamiento parcial con `caveman` y por faltar sus tres subagentes. La procedencia y límites del catálogo están en `skills/REGISTRO.md`.

Los subagentes versionados en `agents/` se escriben como fichero completo con
frontmatter: la posesión la marcan los marcadores del harnés, un destino ajeno se
conserva y solo `--adopt` lo respalda antes de instalar. No se cambia ninguna
configuración MCP ni permiso automáticamente; las plantillas de permisos de
`config/` son ejemplos para revisar y copiar a mano
([knowledge/permissions.md](knowledge/permissions.md)).

## Verificación y seguridad

```sh
python sync/harnes.py audit              # canon sin HOME ni dependencias: enlaces, clasificación, registro
python -m pip install -r sync/requirements.txt
python sync/harnes.py doctor             # validación skills-ref + sync + secretos
python -m unittest discover -s sync/tests -p 'test_*.py'
python hooks/install_hook.py              # opcional, solo para este repo
```

El hook examina lo preparado para commit y los remotes; no sustituye un gestor
de secretos ni una auditoría del historial. Para revisar todos los blobs
alcanzables sin imprimir valores: `python skills/security-audit/scripts/history_scan.py .`
Véanse [hooks/README.md](hooks/README.md) y [SECURITY.md](SECURITY.md).
Las credenciales que hayan estado expuestas deben rotarse manualmente; no se
puede demostrar su revocación desde este repo. Configura sandbox y aprobaciones
nativas de cada cliente antes de dar autonomía: las reglas de texto y filtros
por patrón no son barreras de seguridad.

La inicialización de HyperFrames no se ejecuta con `npx`: usa el lanzador limitado
que se describe en `skills/video/references/hyperframes-init.md`, después de revisar
y autorizar la instalación local.

`config/mcp.json` inventaría servidores opcionales con versión fijada; `harnes.py
mcp` solo lo imprime en la sintaxis de cada cliente. `knowledge/mcps.md`
documenta claves, arranques medidos y limitaciones. El CI prueba Linux, macOS y
Windows, además de validar skills y ejecutar pruebas. No garantiza el
comportamiento de cada agente.

## Organización

`AGENTS.md`: guía del repo · `instructions/`: preferencias globales · `agents/`:
subagentes versionados · `skills/`: capacidades · `knowledge/`: decisiones y
fallos · `sync/`: motor y tests · `hooks/`: comprobaciones opcionales ·
`config/`: inventario MCP y ejemplos, no configuración aplicada.


## Licencias

- **Software y código original** (instalador, sincronización, hooks y scripts propios): [PolyForm Noncommercial 1.0.0](LICENSE). El uso comercial requiere una licencia escrita independiente.
- **Documentación y texto original de skills/instrucciones** de Charli: [CC BY-NC 4.0](LICENSE-DOCUMENTATION.md), con atribución y únicamente para usos no comerciales.
- **Materiales de terceros o vendorizados**: no quedan relicenciados por estos archivos. Conservan sus licencias y avisos locales, incluidos los contenidos upstream, fuentes, música, efectos y bibliotecas.

Harnes ofrece código y documentación consultables, pero no se distribuye bajo una licencia Open Source aprobada por OSI porque estas licencias excluyen el uso comercial.
