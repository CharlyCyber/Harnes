# Trading — procedencia de lo adoptado

Revisión estática del 2026-12-21, sin ejecutar código de los repos origen
salvo la suite de tests de day-trader-skill en un staging local (ver abajo).
La tabla completa de los 9 repos está en `skills/REGISTRO.md`.

## Vendorizado: day-trader-skill (9 de 11 módulos)

- Fuente: `Jakeschincariol/day-trader-skill` @
  `3d0f4ef6986f4984b7c6bd46f7ff4f87744c3abd` (HEAD 2026-10-20), **MIT**
  (copia de la licencia en cada módulo `trader-*/LICENSE`).
- Módulos internos incluidos (hermanos de `trading/`, en `internal_skills`):
  `trader-risk`, `trader-budget`, `trader-scanner`, `trader-entry`,
  `trader-exit`, `trader-timemachine`, `trader-alerts`, `trader-analyst`,
  `trader-news` — cada uno con su `SKILL.md`, script Python y ejemplos
  `*.example.json`, más una cabecera de módulo interno que fija la
  prevalencia del router `trading` y la desactivación de la ejecución real.
- Excluidos deliberadamente: `trader-broker` (ejecutor de órdenes vía MCP de
  Alpaca/IBKR; su diseño de triple puerta se destila en
  `references/execution-gates.md`, sin código) y `trader-pelosi`
  (divulgaciones del Congreso: anecdótico, sin hueco en el flujo).
- Auditoría previa a la copia: scripts solo con stdlib; red únicamente a
  datos públicos (Yahoo/Stooq ≈ precios, SEC EDGAR ≈ filings/XBRL, Nasdaq
  Trader ≈ símbolos, NYSE ≈ calendario); sin `subprocess`/`eval`/`exec`/
  `pickle`/sockets. Suite upstream en staging: risk 43 OK, budget 31 OK,
  scanner 36 OK, exit 14 OK, timemachine 47 OK, alerts 30 OK, analyst 13 OK,
  news 17 OK; entry 38/39 con 1 fallo preexistente por fecha (su fixture de
  2026-10-19 supera la ventana de ~60 días de barras de 5 min de Yahoo a
  2026-12-21), ajeno a esta copia.

## Destilado (no verbatim): claude-trading-skills

- Fuente: `tradermonty/claude-trading-skills` @
  `de0ccc385bba674a4d735e88d231db147a02cc05` (HEAD 2026-12-21), **MIT**.
- No se vendoriza el pack (87 skills canónicas y 199 `SKILL.md` con
  duplicados en plugins/ejemplos/packs): se destila su disciplina de
  investigación en `references/research-protocol.md`, redactado de forma
  independiente. Sin scripts, sin proveedores de datos obligatorios.

## No vendorizado

Frameworks y apps evaluados (Qlib, Freqtrade, CCXT, Vibe-Trading, libro de
Jansen, vnpy, backtrader) quedan como herramientas externas referenciadas en
`references/execution-gates.md`, con licencias y pins en `skills/REGISTRO.md`.
