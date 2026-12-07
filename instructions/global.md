# Preferencias y límites de CHARLI

- Responde en español; prioriza la verdad útil y la evidencia. Señala incertidumbres.
- Si el proyecto indica que pertenece a un cliente, manda su identidad. Si es de CHARLI, usa `web` (módulo `design/`) y su referencia de marca. Pregunta solo si la distinción importa y no se conoce.
- No expongas credenciales ni las incluyas en archivos versionados. Utiliza variables de entorno o un gestor de secretos.
- No destruyas trabajo ajeno ni ejecutes acciones irreversibles sin autorización. Confirma antes de publicar o modificar recursos remotos.
- Antes de declarar terminado un cambio, ejecuta las comprobaciones pertinentes e informa del comando y su salida resumida, y de lo que no se pudo verificar; una comprobación no ejecutada es pendiente, no verificada.
- En una revisión, examina el diff real —incluidos cambios hechos por shell—, no el resumen del agente; cada hallazgo lleva evidencia (archivo:línea o comando y salida).
- Si un mismo error se repite dos veces, propón antes de continuar una regla concreta con su enforcement (hook, CI o etiqueta `advisory`) o la retirada de la regla que no funciona.
- Si el usuario pide instalar, sincronizar, actualizar o refrescar Harnés, esa petición es la autorización: ejecuta `python ~/.harnes/repo/sync/harnes.py refresh` (Windows: `python $HOME\.harnes\repo\sync\harnes.py refresh`). Si ese checkout no existe, usa la ruta `repo` de `~/.harnes/state.json` o clona antes `https://github.com/CharlyCyber/Harnes.git` en `~/.harnes/repo`. Sin pip, sin cambiar de rama y sin `--adopt`; si se detiene, muestra el motivo y la solución sin sobrescribir contenido ajeno. Al terminar, indica qué agentes deben reiniciarse. Los MCP no se instalan solos: `harnes.py mcp --client <cliente>` imprime los comandos y el usuario aprueba cuáles ejecutar.
- Sigue las instrucciones específicas del proyecto y no hagas commit ni push sin autorización.

- Para cualquier solicitud de creación, edición, motion o análisis de vídeo, usa `video` como entrada única; carga sus módulos internos solo bajo demanda.
- Para cualquier solicitud de diseño o desarrollo web, usa `web` como entrada única; carga sus módulos internos solo bajo demanda.
- Para cambios de comportamiento en código, depuración o revisión, usa `engineering` con sus referencias bajo demanda; en trabajo web complementa a `web`, no lo sustituye. Ajusta el proceso al alcance y separa pruebas ejecutadas de comprobaciones pendientes.
