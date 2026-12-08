# Gardening — rutina de deriva del harnés

Cadencia: mensual, tras fusiones grandes, y **tras cada actualización mayor de
modelo** (ver al final). Todo cambio propuesto entra como PR revisado; nada se
fusiona ni se elimina sin autorización del operador.

## 1. Parte determinista (cualquier agente o el operador)

```sh
python sync/harnes.py audit              # canon: fuentes, clasificación, enlaces, REGISTRO
python -m pip install -r sync/requirements.txt   # una vez, si falta
python sync/harnes.py doctor --skip-sync # + validación skills-ref y secretos
python -m unittest discover -s sync/tests -p 'test_*.py'
```

`audit` no tocará el HOME y no necesita dependencias. Cualquier error es
primero un arreglo de datos o de enlaces, no una discusión de estilo.

## 2. Parte semántica (juicio de agente, con evidencia)

Recorre en este orden y anota hallazgos con archivo:línea:

1. **Instrucciones contra enforcement:** para cada regla de
   `instructions/global.md`, comprueba la fila correspondiente de
   `knowledge/permissions.md`. ¿Hay regla sin capa ni intención de enforcement?
   ¿Hay enforcement descrito que ya no existe?
2. **Reglas muertas:** de cada regla pregunta «¿la quitaría y el agente
   acertaría igual?». Si una regla no faló nunca o el modelo ya la cumple sin
   ella, propón su retirada; si faló dos veces, propón enforcement concreto
   (hook, CI, permiso) o tag `advisory` explícito.
3. **Contradicciones:** global.md ↔ `AGENTS.md` ↔ `knowledge/decisions.md` ↔
   enunciados de skills públicas. Las decisiones se corrigen añadiendo una
   entrada nueva fechada; no se reescribe la historia.
4. **Catálogo:** skills dormidas que nadie ha mirado en dos ciclos → propón
   retirarlas del canon o reactivarlas con motivo; procedencias marcadas como
   pendientes en `skills/REGISTRO.md`; perfiles que crecieron sin actualizar
   el registro (el `audit` ya cubre los conteos).
5. **Presupuesto de contexto:** nombres + descripciones del perfil `core`
   (aviso del doctor por encima de 8000 caracteres) y cualquier documento que
   se haya convertido en procedimiento donde debía haber un hecho.

Salida esperada: un informe breve con (a) arreglos ya ejecutados vía `audit`,
(b) propuestas de cambio con evidencia, (c) lo que decidiste no tocar y por
qué. Sin PRs automáticos.

## 3. Ritual de actualización de modelo

Tras una actualización mayor de modelo (o de cliente):

1. Relee `instructions/global.md` y `AGENTS.md` suponiendo que el modelo ya
   conoce la mitad de lo escrito: cada línea sigue justificada?
2. Prueba retirar una capa candidata (una regla, una referencia, un paso
   ceremoniale) en una rama y ejecuta un caso de `knowledge/evaluations/`
   o una tarea real representativa. Si no hay regresión, la capa era
   suposición obsoleta; regístralo en `knowledge/decisions.md`.
3. Vuelve a correr la parte determinista. El harnés debe encogerse con los
   modelos: cada componente codifica una suposición sobre lo que el modelo no
   puede hacer solo, y esas suposiciones caducan.

Historial del ritual: 2026-12-08, primera ejecución (detonante: charla de
P. Schmid/DeepMind sobre borrar el 90 % de un harnés); resultado en
`knowledge/decisions.md` — `core` 13→10, `global.md` 12→10 reglas, tres skills
dormidas, kit A/B rediseñado para aislar `engineering`.

Referencias de práctica: OpenAI «Harness engineering» (AGENTS.md como mapa,
doc-gardening periódico) y el equipo de Claude Code (CLAUDE.md co-editado ante
errores repetidos). Esta rutina es diseño propio del harnés; no está evaluada
como mejora medida de agentes.
