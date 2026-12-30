# Permisos y capas de enforcement

Mapeo de las reglas de `instructions/global.md` a la capa que las hace cumplir.
Principio: el Markdown **aconseja**; los permisos, hooks y CI **enforcementan**.
Una regla solo en instrucciones es una petición, no una garantía.

## Mapeo regla → capa

| Regla (global.md, abreviada) | Capa | Enforcement hoy | Límite |
|---|---|---|---|
| Verdad útil, evidencia, incertidumbres | advisory | — (estilo) | Sin enforcement por diseño |
| Identidad de cliente vs marca (`web`) | advisory | — (routing) | — |
| Cuestionario obligatorio antes de cualquier trabajo | advisory | — (interacción con el operador) | No hay enforcement automático; el agente debe esperar las respuestas del operador |
| Sin credenciales en ficheros versionados | enforcement | `hooks/check_secrets.py` en pre-commit y CI; MCP con `${VAR}`/`{env:VAR}` | Los patrones de lectura no bloquean `cat` vía Bash; el sandbox del cliente manda |
| No destruir trabajo ajeno ni irreversible sin autorización | enforcement + advisory | Sync conservado (`conservado`, `--adopt` con respaldo); `ask`/`deny` en settings | Acciones fuera del alcance de permisos quedan en advisory |
| Terminado = comprobado (comando + salida; lo no ejecutado es pendiente) y hallazgos de revisión con evidencia del diff real | advisory | Subagente `charli-review` (sin Write/Edit) estructura la revisión con contexto fresco | Candidato futuro: Stop hook; no instalado. Regla fusionada el 2026-12-08 a partir de las dos anteriores (verificación y revisión); `engineering/references/verification.md` queda dormida con su skill |
| Error repetido dos veces → regla con enforcement o retirada | advisory | Rutina en `knowledge/gardening.md` | — |
| `refresh` solo bajo petición del usuario (la petición es la autorización; el agente no añade otra confirmación en chat) | advisory + enforcement condicional | Flujo de dos líneas documentado; la plantilla `claude-settings.example.json` pone en `ask` `sync`/`refresh`/`update`, `git clone` y `claude|codex|gemini mcp add` (ruta relativa y canónica `~/.harnes/repo`) | El `ask` solo existe si el usuario copia la plantilla; los patrones cubren la forma POSIX que usa la herramienta Bash de Claude, no `$HOME\.harnes\repo` de PowerShell ni `py -3`/`python3` (cada variante necesita su regla). `mcp` solo imprime |
| Sin commit ni push sin autorización | enforcement + advisory | `ask` en `git commit`/`git push`; `deny` en force-push y `reset --hard` | Patrones de texto no cubren todas las variantes (`git -C . push`); sandbox/agentes del cliente complementan |
| Entradas únicas `video` / `web` | advisory | — (routing en instrucciones) | La regla de `engineering` se retiró el 2026-12-08 con la skill (dormida); el export del A/B la restaura solo en la variante B |

## Plantillas versionadas (ejemplos, no se instalan)

- `config/opencode.example.json` — permisos `allow`/`ask`/`deny` de Bash y MCP
  con credenciales por entorno.
- `config/claude-settings.example.json` — `permissions.allow/ask/deny` de
  Claude Code (sintaxis `ToolName(pat *)`; evaluación deny → ask → allow, la
  primera coincidencia manda). Úsalo como `~/.claude/settings.json` o
  `.claude/settings.json` **tras revisarlo**: copia manual, el sync no lo aplica.
- Sin ejemplo versionado para Codex: su capa de ejecución vive en `config.toml`
  (aprobación/sandbox), con sintaxis propia por versión; verificarla contra la
  documentación oficial antes de fijarla aquí.

## Al probarlas

- Las reglas de texto no cubren todas las variantes de comando y **no son una
  barrera de seguridad**: pruébalas con `/permissions` (Claude) o el mecanismo
  del cliente antes de operar en datos reales.
- Comandos que deban correr siempre en un intérprete concreto necesitan su
  propia regla por variante (`python`, `python3`, `py -3`).
- `deny` gana sobre `allow`: una excepción no se abre con una regla más
  específica.
- Fuentes: documentación oficial de permisos de Claude Code y de AGENTS.md de
  Codex; el resto es diseño propio del harnés.
