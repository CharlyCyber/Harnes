# TDD y prueba de regresión

Adaptación selectiva de Addy Osmani, MIT; ver `provenance.md`.

1. **Contrato:** identifica entradas, salidas, efectos y errores de la interfaz
   pública. Usa el framework y las convenciones del proyecto.
2. **Rojo:** escribe una prueba del comportamiento pedido y ejecútala contra la
   versión sin corregir. Confirma que falla por el defecto esperado, no por un
   import roto, sintaxis o dependencia ausente. Para un bug, reproduce primero
   su escenario. No afirmes haber observado rojo si no lo ejecutaste.
3. **Verde:** implementa la corrección mínima; vuelve a ejecutar el test focalizado.
4. **Refactor:** simplifica sin cambiar el contrato. Reejecuta tests focalizados
   y la suite pertinente; cubre también límites y errores relevantes.

Prueba comportamiento observable, no nombres internos ni frases en el código.
Que un archivo contenga un `if`, función o regla no demuestra que funcione.
Usa implementaciones reales cuando sea viable; dobla solo fronteras costosas o
externas y documenta qué no ejercita el doble. Evita sleeps arbitrarios y red
real en pruebas unitarias. Un test añadido debe detectar el fallo anterior.

Si el fallo no es reproducible, declara las condiciones conocidas y qué evidencia
falta. Si ya existe un test rojo útil, reutilízalo. Si el cambio es documentación
sin comportamiento, revisión y validación de enlaces/formato pueden bastar.
No inventes una batería ni instales un framework solo por cumplir este flujo.
