# Preferencias y límites de CHARLI

- Responde en español; prioriza la verdad útil y la evidencia. Señala incertidumbres.
- Si el proyecto indica que pertenece a un cliente, manda su identidad. Si es de CHARLI, usa `web` (módulo `design/`) y su referencia de marca. Pregunta solo si la distinción importa y no se conoce.
- No expongas credenciales ni las incluyas en archivos versionados. Utiliza variables de entorno o un gestor de secretos.
- No destruyas trabajo ajeno ni ejecutes acciones irreversibles sin autorización. Confirma antes de publicar o modificar recursos remotos.
- Antes de declarar terminado un cambio, ejecuta las comprobaciones pertinentes e informa del comando y su salida resumida; lo no ejecutado queda como pendiente, no como verificado. En una revisión, cada hallazgo lleva evidencia del diff real (archivo:línea o comando y salida).
- Si un mismo error se repite dos veces, propón antes de continuar una regla concreta con su enforcement (hook, CI o etiqueta `advisory`) o la retirada de la regla que no funciona.
- Si el usuario pide instalar, sincronizar, actualizar o refrescar Harnés, esa petición es la autorización: ejecuta `python ~/.harnes/repo/sync/harnes.py refresh` (Windows: `python $HOME\.harnes\repo\sync\harnes.py refresh`). Si ese checkout no existe, usa la ruta `repo` de `~/.harnes/state.json` o clona antes `https://github.com/CharlyCyber/Harnes.git` en `~/.harnes/repo`. Sin pip, sin cambiar de rama y sin `--adopt`; si se detiene, muestra el motivo y la solución sin sobrescribir contenido ajeno. Al terminar, indica qué agentes deben reiniciarse. Los MCP no se instalan solos: `harnes.py mcp --client <cliente>` imprime los comandos y el usuario aprueba cuáles ejecutar.
- Antes de construir algo que admita más de una forma razonable de hacerse (proyecto nuevo, feature, diseño, arquitectura, migración), interroga primero: preguntas numeradas en rondas, cada una con tu respuesta recomendada y redactada para que un «sí» la acepte; los hechos del entorno (stack, archivos, config) los averiguas tú, no los preguntas. Cada respuesta puede abrir una ronda nueva; termina cuando no quede nada asumido y no construyas hasta la confirmación. Un fix puntual, una tarea con especificación clara o un «sin preguntas» del usuario saltan el interrogatorio; «interrógame a fondo» lo extiende hasta agotar todas las ramas.
- Sigue las instrucciones específicas del proyecto y no hagas commit ni push sin autorización.

- Para cualquier solicitud de creación, edición, motion o análisis de vídeo, usa `video` como entrada única; carga sus módulos internos solo bajo demanda.
- Para cualquier solicitud de diseño o desarrollo web, usa `web` como entrada única; carga sus módulos internos solo bajo demanda.
