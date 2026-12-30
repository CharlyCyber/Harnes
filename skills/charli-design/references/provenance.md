# Procedencia — copy

Integración selectiva de una cautela editorial, 2026-12-14. Se adaptó la idea de
que los detectores de patrones de escritura solo son heurísticos: los aciertos se
revisan en contexto y una puntuación limpia no demuestra claridad ni autoría
humana. No se copiaron código, reglas, textos ni herramientas del proyecto fuente;
no se añadió ninguna dependencia.

| Fuente fijada | Archivos consultados | Destino |
|---|---|---|
| [ItsssssJack/SlopMonster](https://github.com/ItsssssJack/SlopMonster/tree/3fc9787d9337b57c599a80afbefbbb3be5a8eb0b) @ `3fc9787d9337b57c599a80afbefbbb3be5a8eb0b` | `SKILL.md`, `README.md`, `references/principles.md`, `tools/deslop.py` | `copy.md` §6: uso no concluyente de detectores automáticos |

La licencia MIT de ese commit se verificó en su archivo `LICENSE`. Se registra la
procedencia de la idea; no se incorporó material sujeto a esa licencia.

## Local reference partition (Harnes, 2026-12-30)

- `references/app-screens.md` remains the index for the app-screen guide and is split into seven parts: overview, run, shell/canvas, KPIs/charts, tables/forms, style/states, and mobile/final rules. The original 1,199-line guide supplied the section bodies; no new external source was incorporated.
- The original rules, measurements, options, and links are retained in the parts. Local changes are limited to the index and part headers, routing text, and cross-reference corrections in the guide, routers, assets, and scripts. This is a local edit on top of the vendored material; re-apply it after any upstream sync rather than regenerating over later local edits.
