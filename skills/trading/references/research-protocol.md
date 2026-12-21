# Trading — protocolo de investigación de estrategias

Destilación propia (no verbatim) de la disciplina de investigación de
`tradermonty/claude-trading-skills` @
`de0ccc385bba674a4d735e88d231db147a02cc05` (MIT; ver `provenance.md`).
Úsalo antes de optimizar cualquier parámetro: el objetivo es que un resultado
malo se detecte en papel, no en la cuenta.

## 1. Predeclare antes de mirar resultados

Abre un registro de investigación **antes** del primer backtest y anota:
hipótesis en una frase, universo (símbolos y por qué), ventana de datos,
reglas de entrada/salida exactas, costes asumidos, y qué resultado te haría
descartar la idea. Cada prueba posterior (incluidas las que fallan) se añade
al registro con fecha. Lo importado a posteriori «para que conste» no cuenta
como predeclared: es la diferencia entre investigar y buscar excusas.

## 2. Calidad del dato antes que del modelo

- Ajusta splits/dividendos o declara que no lo haces; sin ajustar, los
  retornos mienten en ex-dates.
- Nada de lookahead: una señal solo puede usar información disponible en el
  instante en que se calcula (ojo a cierres «finales» de barra, timestamps de
  publicación de noticias/filings y universos reconstruidos hoy).
- Nada de sesgo de supervivencia: el universo histórico debe ser el que era
  conocible entonces, no el de los supervivientes actuales.
- Fija el snapshot (fichero, rango, ajustes) y versiona; dos backtests con
  distinto snapshot no son comparables.

## 3. Backtest que se parece al mercado

- Señal al cierre → orden a la **apertura siguiente** como caso base; nunca
  ejecutes al mismo precio que generó la señal.
- Costes siempre: comisión, spread y slippage por operación. Un edge que
  desaparece con costes reales no es un edge.
- Compara contra un benchmark comprado con la misma regla de ejecución
  (primera apertura válida → último cierre), no contra un número bonito.
- Reporta exposición media (tiempo en mercado): un retorno con 5 % de
  exposición no compite con uno al 95 %.

## 4. Fuera de muestra o no hay conclusión

- Reserva un holdout que no tocas durante el desarrollo; ábrelo **una vez**,
  al final, y acepta lo que diga.
- Si pruebas muchas variantes, el mejor resultado es probablemente suerte:
  anota cuántas probaste y penaliza tu confianza en consecuencia.
- Sensibilidad: si mover un parámetro un 20 % rompe la estrategia, no hay
  estrategia, hay una curva memorizada.
- El replay de `trader-timemachine` (Monte Carlo desde barras recientes y
  lanzamientos históricos) complementa, no sustituye, este protocolo.

## 5. Cierre del ciclo

Con cada estrategia cerrada: postmortem en el registro (qué se esperaba, qué
pasó, qué regla de `trader-risk` habría evitado el daño), y ninguna promoción
a papel real-simulado hasta que el protocolo esté completo. En papel tampoco
se «prueba suerte»: se ejecutan solo planes que pasaron `trader-risk`.
