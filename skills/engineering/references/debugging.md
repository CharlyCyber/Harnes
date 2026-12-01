# Depuración por causa raíz

Adaptación selectiva de Addy Osmani, MIT; ver `provenance.md`.

Ante un fallo inesperado, no acumules funciones o arreglos especulativos:

1. **Preserva evidencia:** comando, salida relevante redactada, código de salida,
   entorno y pasos. Nunca copies credenciales o datos privados a logs públicos.
2. **Reproduce:** ejecuta el caso mínimo con los mismos datos y condiciones.
   Distingue fallo de producto, de test y de entorno. Si no se reproduce, dilo.
3. **Localiza y reduce:** lee el camino ejecutado y el diff; formula una hipótesis
   comprobable y cambia una variable cada vez. No hagas bisect, checkout, reset
   ni sustitución de archivos que afecte trabajo ajeno o cambie la rama de sesión.
4. **Corrige la causa:** prefiere un cambio pequeño en el lugar responsable.
   No silencies excepciones ni añadas fallbacks que oculten contratos rotos.
5. **Protege:** añade o utiliza un test que falle antes y pase después; incluye
   caminos de error o casos vecinos cuando sean relevantes.
6. **Verifica:** test focalizado, suite pertinente y reproducción original cuando
   sea posible. Retira instrumentación temporal propia sin tocar datos ajenos.

No confundas una hipótesis con una causa confirmada. Si el entorno impide avanzar,
entrega la evidencia, el bloqueo y el siguiente paso permitido, no un éxito ficticio.
