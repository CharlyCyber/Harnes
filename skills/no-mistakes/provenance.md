# Provenance

- Upstream: `kunchenguid/no-mistakes`, <https://github.com/kunchenguid/no-mistakes>.
- Pinned base: `6b4a55b9dc9552589243f8129202b9ec220047f0` (2026-09-23), `skills/no-mistakes/SKILL.md` de 28.153 bytes.
- License: MIT; full notice in `LICENSE-upstream`.
- No runtime, daemon, binary or package was installed; the skill only drives `no-mistakes axi`, que es una dependencia del operador.

## Ediciones locales sobre la base fijada

- **`user-invocable: true` eliminado.** La copia canónica lo omite a propósito: el
  harnés gestiona la invocación de sus skills y no quiere exponer `/no-mistakes`
  como comando del usuario. **No restaurar en un sync.**
- **Reestructuración 2026-12-30.** El cuerpo original (27.759 chars, ~6.939
  tokens) superaba el cupo de compactación de Claude Code (~5.000 tokens por
  skill). Se movieron a `references/ask-user-and-state.md`:
  «Escalate `ask-user` findings», «Inspecting state», «Reading the output», el
  bloque de custodia/`branch_sync` y el bloque del monitor de CI. `SKILL.md`
  conserva un resumen de cada uno y un puntero; el cuerpo queda en **17.784
  chars (~4.446 tokens)**. Ninguna regla se perdió.
  **Re-aplicar tras cada sync upstream**, como cualquier edición local.

## Deriva de upstream (registrada, no adoptada)

HEAD de `main` a 2026-12-30: `e3df839d43b04122fcdddf32748158ec818e5e3c`
(2026-12-29), `SKILL.md` de **39.523 bytes** frente a los 28.153 de la base
fijada. El diff aporta contenido nuevo relevante: regla de «oráculo
independiente» en `Test-quality rule`, tratamiento de `--intent`/`--intent-file`/stdin
con enlace a la referencia CLI, `user-invocable: true`, y más detalle en
«Validate and decide». **No adoptado en esta revisión**: es un cambio de
contenido que merece su propia revisión, no un efecto colateral de una
reestructuración. Al sincronizar, aplicar antes las ediciones locales de arriba.
