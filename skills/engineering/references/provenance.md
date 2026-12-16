# Procedencia y límites — engineering

Integración selectiva inicial, 2026-12-01; ampliación con Matt Pocock, 2026-12-14.
Documentos adaptados y resumidos en español;
no son copias completas ni plugins upstream. Se conservan ambos avisos MIT en
`../licenses/`. No se incorpora código ejecutable upstream ni assets.

| Fuente fijada | Archivos consultados / adaptados | Destino |
|---|---|---|
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/e997ac5b9a74eab332d5e9793bb38a38c8cfdd74) @ `e997ac5b9a74eab332d5e9793bb38a38c8cfdd74` | `skills/test-driven-development/SKILL.md`, `debugging-and-error-recovery/SKILL.md`, `incremental-implementation/SKILL.md`, `code-review-and-quality/SKILL.md` (los tres últimos también bajo `skills/`) | TDD, debugging, incremental, review |
| [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/4adeee6732a12d1540f49a4d50a38ce8c97f9a53) @ `4adeee6732a12d1540f49a4d50a38ce8c97f9a53` (antes Everything Claude Code) | `skills/verification-loop/SKILL.md`, `skills/eval-harness/SKILL.md` | verification y protocolo propio `knowledge/engineering-evaluation.md` |
| [mattpocock/skills](https://github.com/mattpocock/skills/tree/f56ededbf47d58775d2f18985744a6b0b7b06cb9) @ `f56ededbf47d58775d2f18985744a6b0b7b06cb9` (MIT, `LICENSE`) | `skills/engineering/prototype/{SKILL.md,LOGIC.md,UI.md}` y `skills/engineering/codebase-design/{SKILL.md,DEEPENING.md}` | Prototipo temporal para resolver una pregunta y diseño de módulos con interfaces estrechas en `references/incremental.md`; no se copian scripts, archivos ni texto literal |
| Práctica pública del equipo de Claude Code (Anthropic): sesiones en paralelo con git worktrees aislados — [Claude Code power user tips](https://support.claude.com/en/articles/14554000-claude-code-power-user-tips), consultado 2026-12-04. Sin texto MIT copiado; redacción propia. | `references/parallel-worktrees.md` | trabajo paralelo (advisory, sin A/B propio) |

Licencias leídas desde `LICENSE` en esos commits, no inferidas de popularidad o
metadatos de GitHub. Inspección estática de las secciones relevantes, no auditoría
completa de ninguno de los repositorios ni prueba de sus agentes.

## Decisiones de adaptación

- Una skill pública con referencias bajo demanda, sin 26 skills ni otro harnés.
- Sin comandos slash nuevos, instaladores, hooks de sesiones, memoria automática,
  subagentes obligatorios, telemetría ni envío a otros proveedores.
- Sin commits, limpieza de árbol, git bisect ni cambios de rama automáticos.
- Sin comandos npm universales, umbral de cobertura fijo o grep del código como
  prueba de comportamiento. Sin imprimir coincidencias que pudieran ser secretos.
- Los permisos, sandbox y herramientas dependen del cliente; no se garantizan.
- Casos de evaluación propios, sintéticos y stdlib-only, no copiados de upstream.
  No prueban por sí solos mejora de calidad del agente. El A/B real está pendiente.

No se incorporan SlopMonster, Agent Desktop, Firecrawl, Astryx, Power Design,
FreeLLMAPI, Game Studios ni Heretic. Lemo-Opuscar conserva su puntero externo.
