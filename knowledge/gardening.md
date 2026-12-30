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

### Greps de triage de seguridad (solo lectura, sin ejecutar nada externo)

Tres chequeos baratos de las auditorías públicas de skills (Snyk/NVIDIA), para
correrlos a mano sobre `skills/`; los hits se revisan uno a uno (son esperables BOM en ficheros
vendorizados y lecturas de variables de entorno en `media-use`):

```sh
grep -rniE "curl |wget |fetch\(['\"]https?" skills --include="*.py" --include="*.sh" --include="*.js" --include="*.mjs" --include="*.ps1"
grep -rliE "API_KEY|SECRET|~/\.aws|~/\.ssh" skills --include="*.py" --include="*.sh" --include="*.js" --include="*.mjs" | cut -d/ -f1-2 | sort | uniq -c
python3 - <<'PY'   # Unicode invisible, portable (grep -P no existe en macOS y con LC_ALL=C no decodifica UTF-8)
import pathlib
bad = set(range(0x200B,0x2010)) | set(range(0x2060,0x2070)) | set(range(0xE0000,0xE0080)) | {0xFEFF}
exts = {'.md','.txt','.py','.sh','.js','.mjs','.json','.toml','.yaml','.yml','.ps1','.html','.css'}
for p in pathlib.Path('skills').rglob('*'):
    if not p.is_file() or p.suffix.lower() not in exts: continue
    try: txt = p.read_text(encoding='utf-8')
    except (UnicodeDecodeError, OSError): continue
    if any(ord(c) in bad for c in txt): print(p)
PY
```

Un escáner externo completo (SkillSpector/mcp-scan) sigue siendo trabajo de la
máquina del operador; aquí no se vendoriza ninguno. Verificado el 2026-12-30:
`mcp-scan` en PyPI es hoy un paquete redirección a **`snyk-agent-scan`**
(`requires-python >=3.10`) y **exige `SNYK_TOKEN`** (sin token, exit 100);
**SkillSpector** (`skillspector`) exige `>=3.12,<3.16`. Este sandbox tiene Python
3.11 y ningún token, así que sigue pendiente de la máquina del operador.

> **Windows (falso positivo conocido):** al descargar/extraer el zip en un PC
> nuevo, el escáner del navegador y Windows Defender pueden marcar los `.ps1`
> de sync (`install.ps1`, `sync/*.ps1`, `hooks/check-secrets.ps1`) como
> `HackTool`/`Wacatac`: son scripts sin firmar que escriben en el perfil del
> operador, patrón que la heurística castiga sin leer su contenido (verificable:
> no descargan nada, llaman a `sync/harnes.py`). Se confirma fichero a fichero
> en el Historial de protección y, si procede, se excluye solo la carpeta del
> checkout; nunca se desactiva la protección. El corpus de payloads que antes
> era el motivo principal de la marca se retiró con la skill `hacker`
> (2026-12-25).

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

## Gate de promoción: de fallo a cambio duradero

Cuando un fallo de `knowledge/failures.md` (o de una revisión) vaya a convertirse
en regla, skill, hook o cambio de router, pasa este gate ligero antes de ser
duradero — la práctica que Anthropic, LangChain y el equipo de OpenAI formalizan
como replay + regresión + aprobación separada de la activación:

1. **Clasifica el fallo**: contexto que faltaba · instrucción ineficaz o
   contradictoria · herramienta/contrato · hueco de verificación · defecto de
   especificación · defecto del grader · varianza (no se reproduce: se registra
   y no se toca nada).
2. **Un cambio por hipótesis.** Si el fallo es «el modelo no atendió la regla»,
   la salida es enforcement o borrado de la regla, no otra capa de prosa.
3. **Replay y regresión:** repite la tarea que falló con el cambio y corre el
   subconjunto de regresión que ya exista (suite de `sync/tests`, casos de
   `knowledge/evaluations/` o el check de la skill afectada). El caso usado para
   diseñar el cambio no prueba generalización: si la decisión es irreversible o
   cara, deja un caso de reserva sin tocar durante el ajuste.
4. **Aprobación separada:** el operador aprueba el cambio como propuesta en PR;
   nada se activa «porque el bucle lo validó». Registra el resultado (aceptado,
   rechazado o sin efecto) en `knowledge/failures.md` y, si cambia una decisión,
   en `knowledge/decisions.md`.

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
