# Dormida desde 2026-12-08

Fuera de `core` y de `all` por el ritual de actualización de modelo
(`knowledge/gardening.md` §3; decisión en `knowledge/decisions.md`, 2026-12-08).

**Motivo.** Entró en `core` el 2026-12-01 como «integración candidata» sin un
fallo registrado en `knowledge/failures.md`, cuando el 2026-11-05 el canon había
decidido no instalar `addyosmani/agent-skills` ni ECC porque «el ratchet exige un
fallo real, no una skill buena». La decisión predefinida de su propio protocolo
conserva el canon sin la skill mientras no haya mejora medida, y el A/B sigue
sin ejecutarse. Su contenido es práctica general (TDD, depuración por causa
raíz, incrementos, revisión) que los modelos actuales traen de serie; lo
específico del harnés ya vive en `instructions/global.md` (sin commit ni push sin
autorización —un checkpoint, por tanto, nunca es un commit—, checks ejecutados
antes de dar algo por terminado) y en `agents/charli-review.md` (revisión con
evidencia y contexto fresco).

**Reactivación.** Solo con el A/B de `knowledge/engineering-evaluation.md`:
`export_variants.py` construye la variante B borrando este fichero, añadiendo
`engineering` a `profiles.core` y restaurando su regla de routing. Se promueve solo
si B mejora algún resultado observable sin empeorar aceptación ni seguridad en
ningún caso y sin superar el sobrecoste tolerable declarado antes de medir (por
defecto, 25 % en las medianas de tiempo y tokens/coste), mediante un cambio
revisado que repita esa transformación en el canon y cite los registros.
