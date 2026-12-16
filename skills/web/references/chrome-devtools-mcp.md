# Chrome DevTools MCP — guía interna de `web`

Guía de enrutado y uso del servidor MCP oficial de Chrome DevTools. Esta referencia no registra, instala ni configura el MCP por sí misma.

## Disponibilidad

- El servidor debe estar configurado y conectado en el cliente actual. Comprueba las herramientas MCP disponibles; no des por hecho que una conexión mencionada en una configuración de otro equipo está activa aquí.
- No ejecutes `npx`, instalaciones o cambios de configuración para habilitarlo sin autorización.
- Requisitos típicos del servidor: Node.js y Chrome. La configuración y las categorías cambian entre versiones; consulta la documentación oficial antes de modificar flags.

## Cuándo usarlo

- Red, consola, rendimiento y Core Web Vitals (LCP, INP, CLS).
- Depuración de páginas, capturas de pantalla y emulación de dispositivos o condiciones de red.
- Heap snapshots y análisis de fugas de memoria.
- Lighthouse y accesibilidad cuando las herramientas correspondientes estén expuestas.

Para interacciones largas de QA (login, formularios o exploración paso a paso), prefiere `agent-browser` si está instalado: sus referencias al árbol de accesibilidad suelen consumir menos contexto. Usa DevTools cuando necesites inspección de red, rendimiento, consola o memoria; no presupongas que todas las herramientas opcionales están activadas.

## Configuración upstream

La lista actual de herramientas y categorías está en la [referencia oficial de herramientas](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/tool-reference.md) y la [guía oficial de configuración](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/configuration.md). Confirma allí nombres, flags y defaults antes de cambiar la configuración. Algunas categorías requieren opt-in; `--slim` expone un conjunto reducido.
