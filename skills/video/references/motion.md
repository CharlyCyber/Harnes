# Motion y dirección visual

Aplicar según el brief; no son efectos obligatorios. Mantener la composición determinista y seguir el contrato de `hyperframes-core` al usar HyperFrames.

1. **Una idea visual**: define mensaje, sujeto, audiencia, duración y un arco de apertura-desarrollo-cierre. Planifica beats y jerarquía antes de añadir efectos. Cada plano debe comunicar una idea en un tiempo legible.
2. **Continuidad antes que diapositivas**: cuando tenga sentido, conserva uno o dos elementos protagonistas entre escenas y cambia su estado, escala o posición; usa el corte cuando sirva mejor a la narración. No encadenes por defecto páginas idénticas de texto con fade.
3. **Cámara motivada**: piensa en un espacio continuo y en un objetivo por movimiento (revelar, comparar, seguir, enfatizar). Planea escala, encuadre, trayectoria y ritmo de entrada/salida. Limita los movimientos simultáneos; evita mareo, recortes involuntarios y zooms sin propósito.
4. **Tipografía cinética**: destaca palabras importantes siguiendo significado y ritmo de voz o música; mantén contraste, tamaños legibles y tiempos suficientes para leer. Respeta el formato y zonas de interfaz de la plataforma.
5. **Storyboard ligero**: anota por beat el plano, duración, sujeto, acción, texto, sonido si procede y un fotograma de control. Para UI verifica estado real, fidelidad de capturas y privacidad; representa el cursor solo si aporta claridad.
6. **Construcción**: jerarquía, profundidad y materialidad antes de adornos. Usa easing coherente, entradas y salidas coordinadas, y variación de ritmo. Nunca sacrifiques claridad por densidad.
7. **Render reproducible**: fuentes y medios locales/licenciados; movimiento consultable por tiempo, sin reloj en tiempo real ni azar sin semilla. Para HyperFrames usa `data-composition-id`, clases/atributos temporales y una timeline pausada en `window.__timelines`, conforme a `hyperframes-core`. El contrato `window.OPENER` de Bang Motion no es interoperable sin adaptación.
8. **Revisión visual**: inspecciona el primer y último frame, antes y después de cortes y transiciones, momentos de texto y puntos de máxima cercanía a bordes. Comprueba que no hay parpadeos, colisiones ni planos vacíos inesperados.

## Plan de plano cuando importa la cámara

Para un storyboard, vídeo generativo, un corte que necesita notas precisas o una secuencia con continuidad, convierta «cinemático» en instrucciones ejecutables. No hace falta planear cada plano en un clip sencillo: aplica el nivel de detalle que el encargo necesita.

1. Resume historia, sensación buscada, duración, formato y música/tempo si existe. Distingue tiempo de la historia, duración en pantalla y ritmo de cambios.
2. Ordena los beats y fija geografía, dirección de pantalla, escala y punto de vista antes de elegir movimientos. Cada plano debe aportar información o emoción nueva; si no, considera quitarlo.
3. Para cada plano registra propósito, sujeto y acción, tamaño/ángulo, cámara/lente si se conocen, movimiento, inicio→final, duración/pausa y cue de corte/sonido. Señala qué debe permanecer estable.
4. Da **un movimiento principal por plano**; añade un segundo solo si un evento lo dispara. Precisa dirección, velocidad, punto de parada y acción del sujeto. Si la acción no funciona en una composición fija, el movimiento no la rescata.
5. No confundas paneo con desplazamiento lateral, inclinación con pedestal, zoom óptico con travelling/dolly ni POV con cámara en tercera persona. Describe la diferencia física que importa; no fuerces vocabulario técnico si el proyecto no lo soporta.
6. Revisa el arco y cada resultado: dirección de pantalla y geografía, escala de referencia en planos abiertos, fotograma inicial como imagen legible (no negro), safe areas en vertical, cadencia de cortes y una pausa donde haga falta. Formula notas como plano + tiempo + movimiento/dirección + inicio→final + velocidad + lo que no cambia.

| # / tiempo | Beat y propósito | Encuadre · ángulo | Sujeto y acción | Movimiento · dirección | Inicio → final · pausa | Cue · duración |
|---|---|---|---|---|---|---|
| 01 | Qué comunica | Qué sabemos / qué falta | Qué hace | Uno, motivado | Qué cambia y qué queda fijo | Cuándo corta |

No inventes lente, equipo, procedencia de imágenes ni comportamiento que no conste en el material. Las indicaciones de cámara son decisiones creativas, no evidencia sobre cómo se filmó una referencia.

9. **3D/WebGL**: HyperFrames lo soporta con el adapter `three` en runtime (contrato `hf-seek`/`__hfThreeTime`; `data-duration` obligatorio en la raíz — ver `hyperframes-animation/adapters/three.md`). Para renders reproducibles/offline prefiere una copia local fijada de `three` (MIT; conserva el aviso de licencia) frente a traerla por CDN; el adapter pinea `three@0.181.2` y upstream ya va por 0.187.0. React Three Fiber solo dentro de proyectos Remotion; en HyperFrames porta la escena a three vanilla. `three` es dependencia, no una skill: no vendorices el repo en el canon.

10. **Pixel art:** si se pide estética retro, efectos o transiciones pixeladas, consulta `pixel-art.md`. La selección local de pixelfx exporta capas PNG deterministas; conserva la rejilla y el escalado entero con vecino más cercano. No sustituye storyboard, escenarios, personajes propios ni composición, y no instala otra skill.

Adaptación propia de ideas de Bang Motion (cámara, continuidad y anti-PPT), Huashu Design (storyboard y revisión) y `AustinZ21/cinematic-skills` (planificación de planos, movimiento motivado, tiempos/espacio y revisión). Las fuentes, commits y licencias están en `provenance.md`; no se incorporan skills, scripts, assets ni sus pipelines pesados.
