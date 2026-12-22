# Design Loop: aprender un estilo desde un corpus de vídeos

Ruta profunda y **opcional** dentro de `video`: se carga cuando el usuario
pide clonar/aprender el estilo de una referencia, aporta varios vídeos del
mismo estilo o pregunta por qué funciona lo que funciona. No sustituye las
rutas habituales: un solo vídeo se analiza con `analizar-videos`, una réplica
fiel va a `reverse-any-video`/`reverse-animation.md`, y un encargo puntual no
necesita ninguna de estas fases.

Destilación propia a partir de un texto «clone: the Design Loop» aportado por
el operador el 2026-12-21, sin fuente, licencia ni scripts identificables
(los enlaces a `board.py`/`critic.py` venían rotos en el pegado): no se copia
verbatim ni se incorpora código. El tablero se monta con las herramientas que
ya existen (`analizar-videos` para frames/transcripción, `frames.ts`/
`sheet.ts` de `scripts/reanimate/` para filmstrips) y los críticos se ejecutan
con la capacidad del cliente (subagente fresco o pack manual), nunca lanzando
un CLI de agente externo sin comprobar disponibilidad, autenticación y coste.

## 1. Corpus antes que un solo vídeo

Un vídeo es una copia; varios vídeos del mismo estilo son un estilo.

- Ideal: ~20 vídeos del estilo buscado en una carpeta; mínimo razonable: 3.
  Con menos, dilo y rebaja la afirmación: serán «rasgos de este vídeo», no
  un estilo transferible.
- Si existen, añade ejemplos del mismo estilo que salieron mal: el contraste
  bueno/malo es evidencia de qué regla hace la diferencia.
- Objetivo vago («vídeos buenos», «estilo Apple») ≠ corpus: pide los vídeos
  exactos una vez. Es la causa más común de que esto falle.
- Derechos de estudio: rigen los límites de `analizar-videos` (autorización
  para descargar/analizar, nada de eludir login, DRM, paywalls ni bloqueos;
  audio a proveedor cloud solo con autorización explícita). Si un enlace no
  se puede abrir, pide el archivo o una grabación.

Entrevista reducida (deduce lo que el brief/repo ya responda; pregunta solo
lo bloqueante, en un mensaje): qué vas a hacer y cuánto dura; cuál es el
corpus; con qué materiales propios cuentas (script, brand, metraje propio,
borrador). Esta ruta no prohíbe nada: prohíbe construir antes de entender el
estilo cuando el encargo es precisamente aprenderlo.

## 2. Preflight del corpus

Reutiliza el test previo de `preflight-test.md` (A/B/C) y añade: abre cada
referencia del corpus y declara cuáles no se pudieron abrir; reporta qué
puedes ver (frames) y qué no (si nadie puede oír el sonido, el sonido queda
«no comprobado» hasta el final). Sin instalar nada sin permiso.

## 3. Whiteboard: piles y tres niveles

1. **Fija los momentos.** Por vídeo, localiza los cambios mayores (cortes,
   entradas de texto, cambios de escena) y quédate con una captura de cada
   uno: filmstrip/contact sheet en la carpeta de salida del proyecto (fuera
   del canon). Con corpus grande, limita a ~5 momentos por vídeo.
2. **Agrupa en piles.** Nombra cada momento por su función (hook, texto
   grande, demo de pantalla, close-up, cierre…) usando el mismo nombre en
   todos los vídeos. Un pile presente en dos o más vídeos es candidato a rasgo
   de estilo; uno presente en un solo vídeo es, de momento, solo de ese vídeo.
3. **Rellena tres niveles por pile**, terminando un nivel antes del siguiente:
   - **Look**: layout, texto, color, textura, forma. Cuenta y mide («dos
     líneas, tercio superior, blanco sobre oscuro»).
   - **Move**: qué entra, cómo, cuánto dura, qué se queda quieto, cómo sale
     y qué sonido cae en ese instante.
   - **Why**: qué quiere saber el espectador en ese momento y qué hace este
     momento al respecto (abre una pregunta, la mantiene o la paga).
4. **Test de quitarlo**: borra mentalmente el momento. Si el espectador no
   pierde nada, es decoración: no se copia. (Es la misma idea que «cada plano
   debe aportar algo» de `motion.md`, aplicada a momentos del corpus.)
5. **Contraste con fallos**: si hay ejemplos malos, escribe en cada nivel qué
   hacen los buenos que los malos no hacen.
6. **Reglas 5–9** (≥1 por nivel), en el tablero y en un `rules.md` del
   proyecto: imperativas, medibles y fallables por un crítico mirando el
   resultado. «Se siente premium» no es una regla; «el titular es ~5× el
   cuerpo, con tres tamaños tipográficos en total» sí.
7. **Swap**: para cada momento, escribe el nuestro —mismo trabajo, contenido
   propio y materiales disponibles— antes de construir nada.

## 4. Los primeros tres segundos (test del extraño)

Antes del build completo: un still de la apertura y una versión basta de 3 s.
Somételos a un juez **sin contexto** (subagente fresco que solo ve la imagen,
o chat nuevo del usuario): sin decirle el objetivo, que responda «¿de qué va
esto?». Un niño debería poder decirlo. Si el extraño no lo entiende, se
cambia la idea, no el pulido. Sin juez independiente disponible, el test se
declara «no comprobado», nunca PASS. Guarda el still en el proyecto
(`ours.still`) y muestra tablero + still al usuario antes de iterar el loop.

## 5. Loop: un builder y tres críticos

Orden de construcción: parte del script por frases (una gráfica/escena por
frase, sin repetir), construye primero lo más difícil, usa metraje propio
siempre que exista y genera con IA solo lo que no se puede rodar —mostrando
precio y esperando el sí antes de cualquier generación pagada— y deja las
transiciones para el final.

Críticos sobre los **fotogramas terminados, nunca sobre el código**, cada
uno en contexto limpio (sin la conversación del builder):

- **Brief**: mira primero en frío y dice qué vio y entendió sin conocer el
  objetivo; solo después abre el objetivo y juzga.
- **Sistema**: comprueba el resultado regla a regla contra `rules.md` y el
  brand file.
- **Craft**: recibe el nuestro y la referencia como A/B sin nombres y dice
  cuál está mejor hecho y cuál es el mayor hueco.

Reglas del loop:

- **PASS/FAIL, sin puntuaciones.** Las notas derivan hacia arriba en cada
  ronda. (La rúbrica 0–4 de `knowledge/video-evaluation.md` es para evaluar
  versiones del harnés entre sí, no para iterar un build.)
- Pasan los tres o no pasa ninguno; cada fallo vuelve al builder con **el
  mayor hueco único**.
- El mismo hueco dos veces = el método está mal: no pulir una tercera vez,
  cambiar cómo se hace.
- Un crítico que no se ejecutó **no aprobó**: escríbelo como «no comprobado».
- Nunca metas la respuesta en la pregunta del crítico ni en los nombres de
  archivo (nada de `nuestra_version_final.png`): nombres neutros A/B y ronda.
- Independencia real, según el cliente: subagente/agente nuevo con solo los
  ficheros nombrados, o pack manual (frames + prompt, el usuario lo pega en
  un chat nuevo y devuelve la respuesta). No lances un CLI de otro agente
  (codex/claude) como subproceso sin comprobar comando, autenticación y
  coste, e informando igual que ante cualquier proveedor externo.
- Tras cada ronda, reporta: número de ronda, los tres veredictos y el mayor
  hueco. Tres PASS seguidos = listo para enseñar; la última palabra es del
  usuario. Si dice que no, localiza el nivel que falló (look/move/why): un
  fallo de *why* no se arregla con más pulido.

## 6. style-rules: el artefacto reutilizable

Cuando el resultado guste, cierra con `style-rules.md` en el proyecto:

- Las mínimas reglas para reproducir el estilo siempre: ≤7 es un buen tamaño,
  una línea por regla, cada una con su test.
- En el siguiente vídeo se lee primero y se empieza directamente en el loop.
- Feedback del usuario = cambiar **una** regla o añadir una. La regla nueva
  debe **fallar** en la versión que no gustó; si pasa en ella, es demasiado
  blanda y se reescribe.
- Si la lista pasa de 9, se fusionan dos reglas o se elimina una: una lista
  larga no es un estilo.

## Límites

- Nunca reutilices metraje, palabras, logo ni rostro de otro creador: se
  transfiere el trabajo que hace cada momento, no sus activos.
- Objetivo vago, un solo vídeo tratado como estilo, el builder juzgándose a
  sí mismo, críticos con puntuación y copiar la superficie sin el *why* son
  los cinco modos de fallo de esta ruta.
