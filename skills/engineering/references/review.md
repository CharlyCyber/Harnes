# Revisión multidimensional

Adaptación selectiva de Addy Osmani, MIT; ver `provenance.md`.

Lee el objetivo, contrato, diff y contexto ejecutable. Una petición de revisión
no autoriza editar, aprobar en GitHub, fusionar ni publicar. Evalúa:

- **Corrección:** requisitos, límites, errores, concurrencia y regresiones.
- **Claridad:** flujo, nombres y complejidad; no bloquees por gusto personal.
- **Arquitectura:** contratos entre capas, compatibilidad, dependencias y alcance.
- **Seguridad:** autorización, aislamiento entre usuarios, entrada no fiable,
  secretos y efectos destructivos. Un grep limpio no demuestra seguridad.
- **Rendimiento:** rutas críticas, escalado y recursos con mediciones cuando
  existan. No presentes sospechas como benchmarks realizados.

Para cada hallazgo informa `severidad | archivo:línea | escenario que falla |
impacto | evidencia | corrección sugerida`. Prioriza bugs accionables introducidos
por el cambio. Distingue confirmado, hipótesis pendiente y sugerencia no bloqueante.
Si ejecutas un test o reproducción, indica comando y resultado; si solo leíste
código, dilo. No inventes hallazgos para llenar las cinco categorías ni afirmes
que la ausencia de hallazgos demuestra ausencia de defectos.

Cierra con riesgos y verificaciones pendientes. Una segunda revisión de otro
modelo es opcional, requiere herramienta y permiso para compartir contenido;
no implica corrección garantizada ni independencia perfecta.
