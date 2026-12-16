# Implementación incremental

Adaptación selectiva de Addy Osmani y Matt Pocock (MIT); ver `provenance.md`.

Para cambios multifichero o de riesgo, define un plan corto de unidades
comprobables. Cada unidad tiene contrato, archivos afectados y prueba observable.
No añadas abstracciones, flags o migraciones que el objetivo no necesite.

1. Empieza por la incertidumbre o riesgo mayor; confirma la interfaz entre capas.
2. Implementa la unidad mínima útil de extremo a extremo cuando sea viable.
3. Ejecuta su prueba focalizada y las regresiones pertinentes antes de ampliar.
4. Guarda evidencia local del resultado; si falla, depura antes de la siguiente.
5. Revisa el diff acumulado y ejecuta las comprobaciones finales del proyecto.

Un checkpoint **no exige commit**, árbol limpio, stash, reset ni cambio de rama.
No conviertas cambios ajenos en parte de la entrega. Los commits solo se hacen
con autorización, en la rama de sesión y seleccionando archivos de la tarea.
Una modificación pequeña no necesita este plan; no fuerces un número de archivos
ni un máximo arbitrario de líneas. Si hay pasos destructivos o despliegue, separa
su aprobación de la implementación local.

## Diseñar módulos sin sobre-abstraer

En refactors que cruzan módulos, empieza por lo que el llamador necesita saber:
entradas, resultados, efectos, errores, invariantes y restricciones de orden.
Busca concentrar comportamiento relacionado detrás de una interfaz clara y
pequeña; la profundidad se mide por la capacidad que ofrece al llamador, no por
las líneas internas. Si el nuevo módulo solo reenvía parámetros o obliga a
conocer más piezas, probablemente no está reduciendo complejidad.

Prueba el comportamiento observable a través de esa interfaz, como lo haría un
llamador. Mantén detalles de prueba internos cuando no sean parte del contrato.
No introduzcas un puerto o adaptador solo para añadir un mock: exige una variación
real que justifique la costura (por ejemplo, una frontera externa y una sustitución
local útil). Prefiere el seam más alto que permita probar el contrato sin acoplar
la prueba a la estructura privada.

## Prototipar para aprender

Si lo que falta es decidir **cómo debe comportarse** una máquina de estados o
**cómo debería organizarse** una interfaz, y no cómo implementar un contrato ya
acordado, define primero la pregunta que el prototipo debe responder. Elige el
artefacto mínimo que la haga visible: una exploración visual dentro del flujo de
`web` para UI, o una demostración pequeña e interactiva para lógica/estados.
No conviertas una duda acotada en un prototipo si una pregunta breve o un test
pequeño la resuelve mejor.

Márcalo como exploratorio y mantenlo desechable: usa el stack y los datos de
prueba existentes, sin dependencia nueva, persistencia, llamadas a servicios ni
mutaciones reales salvo que sean precisamente la hipótesis autorizada. Expón los
estados relevantes y al menos el caso normal y los límites que motivan la duda.
Cuando la persona elija o descarte una opción, registra la pregunta, la decisión
y el motivo; porta la decisión al código de producción con el flujo normal de
TDD/refactor y retira el andamiaje experimental, salvo que pida conservarlo.
Un prototipo no autoriza commits, ramas, issues, cambios persistentes ni acciones
sobre producción.
