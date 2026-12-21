---
name: trading
description: >
  Trading research and paper-trading entry point: day-trade scanning, risk
  checks and position sizing, entry/exit planning, replay/backtest with
  honest costs, news and SEC-fundamentals review, alerts, and strategy
  research protocol. Paper/analysis by default; no vendored module places
  orders. Use when the user says "trading", "/trading", day trading en papel,
  position sizing, risk check, backtest/replay de una estrategia, scanner de
  setups, or asks whether a trade plan fits their stated risk limits.
---

# Trading — entrada única (papel por defecto)

Usa esta skill para investigar mercados, planificar operaciones y ensayarlas
en papel con límites de riesgo explícitos. Responde en el idioma del usuario.
Este router tiene prioridad sobre las instrucciones de instalación e
invocación de los módulos internos. Los módulos son referencias con
herramientas, no skills que deban instalarse o invocarse por nombre desde el
cliente.

Esto no es asesoramiento financiero ni una promesa de rentabilidad: es un
proceso (plan → riesgo → registro → revisión) que hace los errores visibles
antes de arriesgar capital. La mayoría del day trading pierde dinero; los
límites de esta skill acotan la pérdida por operación y por día, no garantizan
ganar ninguna operación.

## 1. Resolver rutas y estado

`TRADING_DIR` es la ruta **real** (resuelta con `realpath` o equivalente) del
directorio de esta skill; `CANON` es su padre. Los módulos internos son
`CANON/trader-*/SKILL.md` y sus scripts; lee el archivo directamente, no
dependas de `/trader-*` ni de que el cliente descubra los módulos.

El estado vive en el **proyecto del usuario** (directorio `trader/` con
`config.json`, `portfolio.json`, `orders.json`, `prices.json` y `state/`),
nunca en el canon. Cada módulo trae su `*.example.json`: copia el ejemplo al
proyecto y ajústalo; no escribas claves ni secretos en esos archivos (las
claves, si alguna vez hicieran falta, van en variables de entorno o gestor de
secretos, nunca en el repo ni en el chat).

## 2. Ruta por entregable

| Caso | Acción y módulos bajo demanda (rutas relativas a `CANON`) |
|---|---|
| Escanear miles de gráficos buscando setups | Lee `trader-scanner/SKILL.md` (datos públicos Yahoo/Stooq/Nasdaq; sin API key). |
| Noticias y filings recientes de la watchlist | Lee `trader-news/SKILL.md` (Yahoo RSS + SEC 8-K/EDGAR). |
| Fundamentos SEC de un ticker (XBRL, filings) | Lee `trader-analyst/SKILL.md`; requiere identificarte ante la SEC (`sec_user_agent` en tu `config.json` o `SEC_USER_AGENT`). |
| Plan de operación y tamaño de posición | Lee `trader-budget/SKILL.md` (escribe las órdenes propuestas y el plan). |
| **Puerta de riesgo pre-trade (obligatoria tras el plan)** | Lee `trader-risk/SKILL.md`: stop obligatorio, pérdida en el stop ≤ límite por operación, reward:risk mínimo, límite diario, duplicados, ventana horaria. Un `BLOCK` es final para esa orden: no se negocia ni se lleva a ejecución. |
| Timing de entrada | Lee `trader-entry/SKILL.md`. |
| Stop, objetivo y salida | Lee `trader-exit/SKILL.md`. |
| Replay honesto antes de arriesgar («¿qué odds tiene este setup?») | Lee `trader-timemachine/SKILL.md` (repite la sesión miles de veces desde barras recientes y desde lanzamientos históricos del setup). |
| Alertas de precio/setup en vivo | Lee `trader-alerts/SKILL.md`. |
| Investigar una estrategia en serio (hipótesis, backtest, holdout) | Lee `trading/references/research-protocol.md` antes de tocar datos. |
| Ejecutar de verdad, bot o conexión a broker | Lee `trading/references/execution-gates.md`. **Ningún módulo vendorizado coloca órdenes** (el ejecutor upstream quedó fuera a propósito): papel → sandbox → solo entonces, y con gates, se habla de real. |

Flujo de papel habitual: `trader-budget` propone → `trader-entry`/`trader-exit`
afinan → `trader-risk` da PASS con huella de la orden exacta → se registra el
resultado en papel. Saltarse el paso de riesgo invalida el flujo.

## 3. Reglas duras

1. **Papel por defecto.** Sin plan del usuario con límites escritos
   (pérdida máx. por operación, límite diario, instrumentos bloqueados), no se
   propone ninguna operación.
2. **Nada placea órdenes solo.** Ni triggers, ni scripts, ni agentes: cada
   orden real futura exigiría las tres puertas de `references/execution-gates.md`.
3. **Backtest honesto o nada.** Predeclare la hipótesis antes de ver resultados
   (journal), incluye costes/slippage, fills realistas (señal al cierre →
   orden a la apertura siguiente), datos sin lookahead ni supervivencia, y un
   holdout que no se toca hasta el final. Detalle en `references/research-protocol.md`.
4. **Un PASS no es una recomendación.** Es «esta orden cabe en tus límites»;
   la decisión sigue siendo del usuario y debe poder decir que no sin coste.
5. **Sin claves en el canon.** API keys de brokers/exchanges nunca en este
   repo, en archivos de ejemplo ni en el chat; y nunca con permiso de
   retirada en cuentas donde no sea imprescindible.
6. **Herramientas externas, no vendorizadas.** Frameworks como Qlib (research),
   Freqtrade/CCXT (ejecución cripto) o el libro *Machine Learning for Trading*
   se referencian en `references/execution-gates.md`; no se copian sus motores
   al canon.

Fuera de alcance: asesoramiento fiscal/legal, gestión discrecional de la
cuenta de otro, y cualquier ejecución autónoma. Procedencia y estado de
adopción: `trading/references/provenance.md`.
