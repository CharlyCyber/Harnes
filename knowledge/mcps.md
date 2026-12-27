# MCPs del harnés

> Este documento conserva observaciones históricas de una máquina (2026-11-05), no demuestra el estado actual de ninguna instalación. El inventario portable vive en `config/mcp.json` y `config/opencode.example.json` es opt-in; el sync no cambia MCPs. Verifica y rota las claves expuestas manualmente.

Estado de `~\.config\opencode\opencode.json` tras la migración a sintaxis V2 (2026-11-15).
Cada MCP justifica su existencia con comportamiento observable; los eliminados tienen registro en `decisions.md`.

## Equipar los MCP en un cliente (2026-12-07)

`python ~/.harnes/repo/sync/harnes.py mcp --client codex` (o `claude`, `gemini`,
`opencode`) lee `config/mcp.json` y **imprime** los comandos de registro; no ejecuta nada ni
toca configuraciones. El agente los muestra y el usuario aprueba cuáles correr.

| Cliente | Forma impresa | Ámbito | Evidencia |
|---|---|---|---|
| Claude Code | `claude mcp add --scope user <nombre> -- npx -y <paquete@versión>` | usuario (todos los proyectos) | Documentación oficial de `claude mcp add`; no ejecutado desde este repo |
| Codex CLI | `codex mcp add <nombre> -- npx -y <paquete@versión>` | global (`~/.codex/config.toml`) | `codex-rs/cli/src/mcp_cmd.rs` en `openai/codex` (`codex mcp add [OPTIONS] <NAME> (--url <URL> \| -- <COMMAND>...)`, `--env KEY=VALUE`), leído el 2026-12-07 |
| Gemini CLI | `gemini mcp add --scope user <nombre> npx -y <paquete@versión>` | usuario (por defecto sería proyecto) | `packages/cli/src/commands/mcp/add.ts` en `google-gemini/gemini-cli` (`add <name> <commandOrUrl> [args...]`, `--scope`, `--env`), leído el 2026-12-07 |
| OpenCode | bloque JSON `mcp.servers` V2 para fusionar en `~/.config/opencode/opencode.json` | config del usuario | Sintaxis V2 verificada el 2026-11-15 (abajo) |

Servidores con `env` (hoy `apify`) se imprimen marcados como opcionales y con
`--env VAR="$VAR"` (`$env:VAR` en PowerShell): el valor se toma del entorno del
usuario al registrar y queda en la configuración local del cliente, nunca en el
canon ni en el chat. En OpenCode se usa `{env:VAR}` y el servidor queda
`disabled: true` hasta que el operador lo active. `craft-anything` no tiene
comando portable y se lista como instalación manual. Reinicia el cliente tras
registrar. Sigue vigente el prerrequisito de rendimiento: paquetes instalados en
la caché global de npm para que `npx -y` arranque antes del timeout del cliente.

## Sintaxis vigente (V2)

OpenCode V2 anida los servidores en `mcp.servers.<nombre>`; los nombres directos bajo `mcp` siguen aceptándose pero están deprecados. En V2:

- `enabled: false` se ignora: para dejar un servidor configurado sin conectar se usa `disabled: true`.
- `${VAR}` no se expande: las credenciales se escriben `"environment": {"APIFY_TOKEN": "{env:APIFY_TOKEN}"}`.

Ejemplo completo y opt-in en `config/opencode.example.json`. Una config con la forma V1 arranca sin error visible pero deja servidores sin conectar y tokens literales: es el fallo que mantuvo `apify` fuera del catálogo hasta el 2026-11-15.

## Activos

| MCP | Qué entrega | Necesita | Arranque medido | Estado |
|---|---|---|---|---|
| `chrome-devtools` | DevTools real: consola, red, performance, screenshots, interacción (29 tools en v1.6.0). Herramienta primaria de inspección web del loop anti-slop de `web` (módulo `design/`). | Nada (lanza Chrome local) | 1.3 s | ✅ operativo |
| `context7` | Documentación fresca y versionada de librerías, directo de la fuente. | Key opcional (free tier funcional, verificado sin key) | 3.7 s | ✅ operativo |
| `apify` | Actores de scraping a demanda (plataformas con login, paginación pesada, redes). | `APIFY_TOKEN` (env user, cuenta `regal_crane`, plan FREE) | 8.9 s | ✅ operativo |

## Candidatos y opcionales (no verificados)

| MCP | Qué entrega | Necesita | Estado |
|---|---|---|---|
| `firecrawl` | Crawling/scraping estructurado de sitios (research, competidores). | `FIRECRAWL_API_KEY` (env user, key presente) | ⛔ **retirado del inventario** (2026-11-15): egress bloqueado hacia `*.firecrawl.dev` (ver `failures.md`). `FIRECRAWL_API_KEY` sigue en el entorno; reañadir solo con VPN o red que lo permita y dejarlo `disabled: true` hasta verificar el handshake. |
| `craft-anything` | Estudio y **reconstrucción** de targets (webs/apps/juegos) con bucle Study→Build→Check; 315 tools engine CLI+MCP (`craft-anything-cli mcp`, más capa AI/setup); clean-room por defecto; Deep solo con autorización. Alternativa opt-in a REA cuando se quiere rebuild+check, no solo evidencia. | App/CLI instalada (release de GitHub o `cargo install --path apps/craft-anything-cli`, Rust 1.97+); agente de código con sesión (Claude Code primero; Codex/Copilot/Grok sin verificar en instalación real); engines que descarga en runtime | ⚠️ **early alpha**, no instalado ni verificado por este canon (2026-11-15; revisado 2026-12-27: release `v0.7.0` del 2026-12-08, HEAD `fa670de…`, sigue alpha). En `config/mcp.json` como opcional; `craft-anything-cli setup` escribiría la config del agente — solo con autorización explícita. No pasa a "operativo" hasta medir arranque y comportamiento en la máquina del usuario. Puntero de uso: apéndice local en `skills/reverse-engineer-anything/SKILL.md` + `references/clean-room-rebuild.md` (protocolo destilado; sin el motor, `setup` no se ejecuta). |

### Craftwork (MCP de recursos) — aprobado harness-native (2026-12-25), pendiente en la máquina del operador

| MCP | Qué entrega | Necesita | Estado |
|---|---|---|---|
| `craftwork` | Catálogo real de Craftwork por MCP: inspiración, layouts, componentes, fuentes, iconos, mockups e ilustraciones para `web`/`charli-design` (ver `skills/web/references/craftwork-assets.md`). | Wizard **pineado, ejecutado por el agente solo tras permiso expreso** (`npx -y @craftwork-design/wizard@0.1.0 add --all -g` + `npx -y @craftwork-design/wizard@0.1.0 mcp add -y`; `-y`/`--all` no interactivo verificado en el código de la 0.1.0), o registro HTTP nativo del endpoint `https://craftwork.design/api/mcp` según el cliente. Cuenta Craftwork (OAuth lo completa el operador en el cliente; nunca tokens en el chat). | 🟡 **aprobado harness-native** (2026-12-25): en `config/mcp.json` como instalación manual; `refresh`/`doctor` avisan si no se detecta (skill del wizard o endpoint en configs conocidas) y **nunca lo instalan**. Solo free: la búsqueda es gratuita y las descargas de pago (Pro) no se hacen. Pendiente: primera instalación (con permiso) + verificación del handshake en la máquina del operador antes de pasar a «operativo» (el sensor detecta presencia, no conectividad ni OAuth). |

Reglas de la entrada: el pin `@0.1.0` se revisó en estático el 2026-12-25 (descarga el `SKILL.md` vivo desde `craftwork.design/SKILL.md`, escribe la skill en los directorios de agentes detectados y añade el MCP `https://craftwork.design/api/mcp`); subir el pin exige re-revisión estática en PR, y `@latest` está prohibido en comandos del canon. Si un cliente exige transporte stdio vía `mcp-remote`, se pinea su versión exacta del mismo modo (el wizard upstream usa `mcp-remote@latest`: no copiar eso). Puerta solo-recursos: sin MCP conectado no se usan assets de Craftwork; ante el aviso de refresh (o al necesitar el catálogo) el agente pide permiso una vez para instalar el wizard pineado —si aceptan, lo ejecuta, verifica la detección y avisa de reinicios/sign-in OAuth pendientes; si rechazan, no insiste hasta el próximo refresh—; el diseño sin Craftwork no se bloquea. En una máquina nueva (el kit viaja con el operador) este es el camino de bootstrap completo. Procedencia y veredictos completos: sección craftwork de `skills/REGISTRO.md` (incl. enmienda 2026-12-25).

### shadcn (MCP de registries) + React Bits — aprobado harness-native (2026-12-25)

| MCP | Qué entrega | Necesita | Estado |
|---|---|---|---|
| `shadcn` | Servidor MCP oficial de shadcn (`shadcn mcp`): buscar, inspeccionar e instalar componentes desde registries shadcn en el **proyecto** activo — incluido `@react-bits` cuando ese proyecto declara el registry en su `components.json`. | Proyecto shadcn/React existente si se van a instalar componentes; Node para `npx`. El registry `@react-bits` (`https://reactbits.dev/r/{name}.json`) se declara por proyecto, no se instala en la máquina. | 🟡 **aprobado harness-native**: pineado `shadcn@4.24.1` en `config/mcp.json` (latest en npm al revisar el 2026-12-25; la doc upstream dice `@latest` — el canon pinea siempre y sube el pin solo tras re-revisión). Permiso del operador antes de añadir registry/MCP o copiar componentes/dependencias a un proyecto. Pendiente: verificar handshake e instalación real en la máquina/proyecto del operador. |

Reglas de la entrada: React Bits llega vía el registry, no como servidor propio; solo componentes **free** —confirma el nombre exacto (case-sensitive) en `https://reactbits.dev/r/registry.json` antes de instalar; Pro queda fuera—. Licencia de los componentes free: **MIT + Commons Clause** (uso comercial permitido, incluso en productos de pago; prohibido vender/sublicenciar/redistribuir los componentes sueltos o como librería/hosted; conserva el aviso de copyright al copiar código al proyecto). Instalar un componente copia su fuente al proyecto: los ficheros resultantes se revisan como código propio (diff, deps que liste —p. ej. GSAP— solo con permiso). Sin proyecto shadcn/React no aplica: no se migra un proyecto a shadcn para usar un componente. Uso destilado: `skills/web/references/react-bits.md`; procedencia y veredictos: `skills/REGISTRO.md`.


## Causa raíz del apagón total (2026-10-31 → 2026-11-05)

Los 7 servidores fallaban con `Request timed out` a los ~36 s. No era la red ni las keys: **era `npx` arrancando en frío**. Medición real:

| Comando | Antes (sin caché global) | Después (paquete instalado global) |
|---|---|---|
| `npx -y @upstash/context7-mcp@3.2.5` | 41.7 s | 3.7 s |
| `npx -y chrome-devtools-mcp@1.6.0` | > 30 s (timeout) | 5.1 s |

El inicializador de OpenCode corta a los ~30 s; con `npx` resolviendo e instalando en cada arranque, todos morían antes del handshake. **Prerrequisito de la config:**

```powershell
npm i -g "@upstash/context7-mcp@3.2.5" "@apify/actors-mcp-server@0.13.0" "chrome-devtools-mcp@1.6.0"
```

Con los paquetes en caché global, `npx -y paquete@version` arranca en < 9 s y la config sigue siendo portable (sin rutas absolutas). Si algún día se limpia la caché global de npm, repetir el comando.

## Config legacy eliminada

`~\.opencode\opencode.json` (ubicación heredada) se fusionaba con la canónica y **resucitaba** `markitdown`, `playwright` y `motion` — los tres que la auditoría del 2026-10-30 había retirado — además de reactivar `firecrawl` y guardar tres API keys en texto plano. Quedó reducido a `{"$schema": ...}`. Toda la config MCP vive ahora solo en `~\.config\opencode\opencode.json` con `{env:VAR}`.

## Keys del operador

- `FIRECRAWL_API_KEY` y `APIFY_TOKEN` viven como variables de usuario (`setx`); nunca en archivos rastreados (regla 3).
- `CONTEXT7_API_KEY` no existe y no hace falta: el free tier respondió el handshake sin key.
- Las tres keys estuvieron en texto plano en el archivo legacy. Ese archivo nunca fue un repo Git, así que no hay fuga versionada; el riesgo es local (backups, sincronización de perfil, otro proceso del usuario). **Recomendación: rotar `APIFY_TOKEN` y `FIRECRAWL_API_KEY` cuando haya 5 minutos** — cuesta menos que auditar el alcance.

## Política anti-inflación

- Menos tools = menos contexto por request, mejor foco del modelo.
- Ojo con el solape: el cliente ya trae un toolset `browser` nativo (45 tools de Review pane). `chrome-devtools` se justifica solo por lo que el nativo no da (network/performance/a11y/CDP fino); nunca cargar ambos para la misma tarea.
- Todo MCP futuro: se canonicaliza aquí con justificación de comportamiento + su env key; si deja de usarse en 2 auditorías seguidas, fuera.
