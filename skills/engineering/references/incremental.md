# Implementación incremental

Adaptación selectiva de Addy Osmani, MIT; ver `provenance.md`.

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
