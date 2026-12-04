# Trabajo paralelo — worktrees y sesiones múltiples

Práctica documentada públicamente por el equipo de Claude Code (Anthropic):
tres a cinco sesiones en paralelo, cada una en su propio git worktree, es el
mayor salto de productividad que reportan. Aquí se adapta al canon; **no está
medida en este harnés** → aplícala como `advisory` hasta evaluarla.

## Cuándo

- Tareas **independientes** (nada que se solape en ficheros) que puedes
  supervisar a la vez: una refactorización, un bug, tests, una revisión.
- No procede si las tareas comparten ficheros, si necesitas una sola línea de
  historial ordenada, o si no podrás mirar las sesiones que dejes corriendo.

## Cómo

1. Estado limpio y commit en la rama base; sin trabajo sin commitear.
2. Un worktree por tarea y sesión:
   `git worktree add ../proyecto-tarea2 -b tarea2` — rama propia, ruta propia.
3. Cada sesión arranca leyendo el estado (rama, último commit, qué queda) y
   trabaja **solo** dentro de su worktree; nada de tocar el checkout principal.
4. Checkpoints frecuentes: commit por incremento verificado; así se revierte
   sin dramas y otra sesión puede retomar.
5. Cierre: verifica con evidencia (comando y salida) y, si el cliente dispone
   del subagente `charli-review`, pásale el diff antes de dar el trabajo por
   bueno — revisor con contexto fresco, distinto de quien implementó.
6. Resultado: un PR por worktree (o una serie ordenada), nunca un merge
   directo a `main` sin autorización.

## Límites

- No empujes, fusiones ni publiques recursos remotos desde ninguna sesión sin
  permiso explícito, por mucho que la tarea parezca terminada.
- No abras más sesiones de las que puedas revisar; el contexto de supervisión
  es el techo real del paralelismo.
- Un worktree abandonado se limpia con `git worktree remove` solo cuando su
  rama está integrada o descartada con autorización.
- Presupuesto: en entornos con coste por tokens, cuenta el total de sesiones
  antes de lanzarlas, no solo la individual.
- `git worktree` vive en el cliente del sistema; los agentes 100% web o sin
  shell necesitan otro mecanismo (ramas secas, no prometer soporte).

## Estado de evaluación

Sugerido por la práctica pública del equipo de Claude Code; sin protocolo A/B
propio ejecutado. Si la adoptas, registra qué tareas corrieron en paralelo y
qué se cayó por falta de supervisión antes de tratarlo como hábito fijo.
