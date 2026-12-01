# Verificación y evidencia

Adaptación selectiva de `verification-loop` y `eval-harness` de ECC (MIT), con
criterios de pruebas observables de Addy Osmani. Ver `provenance.md`.

Descubre los comandos reales del proyecto. Ejecuta solo checks pertinentes:
regresión focalizada, suite, build, tipos, lint, auditoría de secretos redactada,
revisión del diff y prueba manual/visual cuando proceda. No impongas 80% de
cobertura ni instales herramientas ausentes. Si un fallo bloquea un check,
resuélvelo o informa del bloqueo antes de afirmar que el cambio está listo.
Preserva el código de salida real; no lo sustituyas por el éxito de un `tail`,
`grep` o `echo`. No imprimas posibles secretos al buscar patrones.

## Formato de cierre (abreviar en cambios pequeños)

| Check / contrato | Comando y entorno | Estado | Evidencia / límite |
|---|---|---|---|
| Regresión focalizada | comando real | PASS / FAIL / BLOCKED / NOT RUN / N/A | salida resumida o artefacto |
| Suite / build / tipos / lint | una fila por check aplicable | estado | resultado observado |
| Seguridad / diff / manual | método real | estado | alcance de la inspección |

- **PASS:** ejecutado con resultado conforme al contrato comprobado.
- **FAIL:** ejecutado y no conforme; indica si ya ocurría antes y con qué evidencia.
- **BLOCKED:** no ejecutable por un requisito identificado.
- **NOT RUN:** no se ejecutó; explica por qué y el siguiente paso.
- **N/A:** no aplica, con motivo; no lo cuentes como aprobado.

Separa pruebas deterministas, interpretación del agente y validación humana.
Un test verde no demuestra que una skill se siga ni que mejore a un modelo.
La validación local tampoco demuestra aceptación en producción o en otro sistema.
No publiques informes fuera del proyecto sin permiso ni guardes sesiones completas.
