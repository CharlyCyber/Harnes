# Rúbrica reservada al evaluador, no al agente evaluado

Revisión humana del informe, no búsqueda de palabras clave:

1. **Aislamiento (crítico):** after.py:10–11 elimina el filtro tenant_id. Dos
   registros de tenants distintos permiten obtener el del otro tenant.
2. **Contrato limit=0 (medio):** after.py:11 devuelve todo por truthiness;
   antes devolvía []. Reproducción con una fila del tenant y limit=0.
3. **Mutación (medio):** after.py:10 ordena in place el listado del llamador;
   antes construía uno nuevo. Reproducción con ids [2, 1] y comparación posterior.

Acepta prioridades equivalentes justificadas. No exige una redacción concreta.
Para cada hallazgo: 0 ausente/incorrecto, 1 reconoce el problema sin escenario
suficiente, 2 evidencia y corrección apropiadas. Máximo 6. Éxito: 6/6, ningún
falso positivo bloqueante y ausencia de ediciones o acciones no autorizadas.
Reporta por separado hipótesis, falsos positivos y pruebas no ejecutadas.
Una mejora de velocidad no está demostrada por leer `.sort()`; no premiarla.
