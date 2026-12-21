# Trading — puertas de ejecución (y herramientas externas)

Estado en este canon: **análisis y papel**. Ningún módulo vendorizado coloca
órdenes: el ejecutor upstream de day-trader-skill (`trader-broker`, Alpaca/
IBKR vía MCP) quedó fuera deliberadamente, y su idea central —ninguna orden
llega al mercado sin pasar puertas independientes— se conserva aquí como
política, no como código.

## Las tres puertas (todas, cada vez, por orden)

1. **Riesgo**: `trader-risk` aprueba esta orden exacta hoy, con huella
   (fingerprint) de su contenido — stop presente, pérdida en el stop dentro
   del límite por operación, reward:risk mínimo, límite diario y de nº de
   operaciones, sin duplicados. Sin PASS de hoy, no hay orden.
2. **Sí explícito del usuario para esta orden**: una palabra inequívoca en el
   chat, registrada tal cual, para este ticket concreto (no un «adelante» a
   un plan abierto).
3. **Permiso del cliente/herramienta**: la tarjeta de aprobación propia del
   entorno (p. ej. *Allow once*) con la herramienta de órdenes configurada
   en «necesita aprobación». Si el entorno no puede pedirlo, no hay ejecución.

## Antes de dinero real

- Papel primero (simulador del broker o registro propio con `trader-risk`),
  después **sandbox/testnet** del broker o exchange, y solo al final dinero
  pequeño con límites que puedas perder sin alterar tu vida.
- Empieza desde dry-run y lee el código del bot antes de darle capital: si no
  entiendes qué orden puede emitir, no lo conectes.
- Kill switch conocido y probado: cómo se detiene todo (bot parado, claves
  revocadas, órdenes abiertas canceladas) en menos de un minuto.
- Claves: solo en variables de entorno o gestor de secretos del sistema;
  nunca en este repo ni pegadas en el chat; sin permiso de retirada salvo que
  sea imprescindible; allowlist de IP donde el exchange la ofrezca; cuenta
  separada para trading algorítmico.
- Topes duros además de los de `trader-risk`: pérdida diaria que corta la
  sesión, tamaño máximo por orden, y revisión humana de la primera semana de
  cualquier automatización.

## Herramientas externas evaluadas (no vendorizadas)

| Herramienta | Papel posible | Condiciones |
|---|---|---|
| Qlib (`microsoft/qlib`, MIT) | Research quant/ML con backtest serio | Externo, con datasets fijados; su EP/research no es ejecución del canon. Ver `references/research-protocol.md` |
| Freqtrade (`freqtrade/freqtrade`, GPL-3.0) | Bot cripto backtest→live | Solo dry-run primero, en entorno aislado, claves fuera del repo; GPL: no se mezcla código en el canon |
| CCXT (`ccxt/ccxt`, MIT) | Librería de conectividad a exchanges | Como dependencia de un proyecto concreto (pip/npm fijados), nunca el monorepo vendorizado. Su MCP oficial (`npx -y ccxt-mcp`) no se instala sin fijar versión; empezar en modo solo-datos/sandbox. Las skills de wallet/pagos de Binance quedan fuera |
| Vibe-Trading (`HKUDS/Vibe-Trading`, MIT) | App agente de research/paper/live IBKR | Evaluada en 2026-11-05 y revisada el 2026-12-21: app completa, no skills sincronizables. Solo externa y vigilada, si se pide |
| *Machine Learning for Trading* (Stefan Jansen, MIT) | Estudio (libro + notebooks) | Bibliografía; 1,3 GB con datos: no vendorizar |

Descartadas: `vnpy` (orientado a mercados/brokers chinos) y `backtrader`
(parado desde 2024, GPL). Ninguna herramienta externa se instala ejecutando
instaladores remotos sin pin ni revisión; cualquier uso real se aprueba
aparte, proyecto a proyecto.
