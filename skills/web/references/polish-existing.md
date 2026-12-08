# Mejorar una interfaz sin rediseñarla

Adaptación selectiva de **Unslop**, creado por **Damir Sokolovsky
([@heydamir](https://x.com/heydamir))**:
[heydamir/unslop](https://github.com/heydamir/unslop/tree/620163eedb3529d9cd23a3994ed8d287d06f760d),
`skills/unslop/SKILL.md`, bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Cambios Harnes (2026-12-01): resumen en español, alcance proporcional, prioridad de
marca/accesibilidad, sin prohibiciones estéticas universales ni motor de vídeo.
Texto completo de licencia: `../licenses/unslop-CC-BY-4.0.txt`. Conserva este crédito,
fuente, licencia y aviso de adaptación al redistribuir esta guía o sus adaptaciones.
No implica aval del autor ni exige añadir su firma a toda interfaz del cliente.

## 1. Mirar y escoger alcance

Lee la petición, instrucciones, stack, marca y pantalla afectada. Inspecciona la UI
con navegador/captura si está disponible; describe con precisión qué no pudiste
verificar. Una impresión estética no demuestra un problema de usabilidad.
Registra solo hallazgos observados: `elemento o archivo | problema | evidencia |
impacto | cambio mínimo propuesto`. No conviertas preferencias en bugs.

| Situación | Modo y acción |
|---|---|
| Piden auditar, opinar o proponer, sin editar | **Solo diagnóstico**: informe y sugerencias; ninguna modificación. |
| No hay problemas demostrables | **Conservar**: dilo y no cambies nada. Sugerencias opcionales, no una obligación de inventar mejoras. |
| Hay defectos puntuales o piden pulir manteniendo la identidad | **Retoque**: corrige solo lo identificado y autorizado. Conserva paleta, fuentes, logo, estructura y funciones. |
| Problemas extendidos o petición explícita de rediseño | **Rediseño propuesto**: delimita qué cambia y qué se mantiene; usa el flujo de dirección del canon solo dentro del alcance autorizado. |

Un diagnóstico grave no amplía el permiso: si piden un retoque, informa de lo que
requeriría rediseñar sin hacerlo. Una autorización de editar permite las correcciones
acotadas, no un rebranding. No fuerces cuestionario, aprobación duplicada, nueve
renders ni tres propuestas para un fix claro. Si una decisión de dirección cambia
sustancialmente el alcance o contradice la marca, confirma antes de implementarla.
Para rediseños amplios aplica el test previo de `web` cuando aporte.

Solo una URL o captura no equivale a tener el código ni acceso al sitio. Entrega
el diagnóstico; una recreación requiere petición o acuerdo y debe rotularse como
tal. No descargues el snapshot de Unslop ni reconstruyas la web automáticamente.

## 2. Ficha de dirección (máximo cinco líneas)

En retoques dedúcela de la identidad existente; no inventes una dirección nueva.
Si ya hay un brief aprobado, reutilízalo. Para una corrección mínima basta anotar
qué se preserva, sin rellenar la ficha entera.

- **Producto:** qué hace y para quién, con hechos del proyecto.
- **Carácter:** dos o tres rasgos concretos que ya expresa o debe expresar.
- **Mundo:** contexto o material propio del producto; guía decisiones, no impone una imagen.
- **Momentos:** uno o dos puntos existentes donde concentrar jerarquía y atención.
- **Firma:** detalle distintivo existente que merece preservarse; si no lo hay, no lo añadas sin motivo.

Ejemplo de retoque: agenda de una clínica / serena y legible / consulta y calendario /
próxima cita y acción de reservar / marcador de fecha actual. Esto no autoriza
inventar servicios, pacientes, métricas o testimonios ni a copiar el ejemplo.

## 3. Revisar por capas, solo donde haga falta

El orden evita rehacer trabajo, no exige cambios en todas las capas:

1. **Espaciado:** alineaciones, agrupaciones y densidad; reutiliza tokens existentes.
2. **Color:** jerarquía, estados y contraste; conserva colores de marca y semánticos.
3. **Iconos:** coherencia, significado y etiquetas accesibles; no sustituyas el logo.
4. **Texto:** claridad y contexto; conserva hechos y compromisos. Consulta antes de
   alterar afirmaciones materiales o quitar información; no inventes datos plausibles.
5. **Tipografía:** escala y lectura; conserva familias y pesos justificados.
6. **Composición:** responsive y orden de lectura; no reordenes secciones ni elimines
   controles/funciones por gusto. Respeta el alcance de cualquier cambio estructural.
7. **Detalles:** estados de controles/tablas, radios y foco visible; no confundir
   selección, hover y foco. Conserva datos y comportamiento.
8. **Recursos visuales:** reutiliza los reales/licenciados. No añadas imágenes de
   relleno, nuevas dependencias o servicios de generación por defecto.
9. **Movimiento:** conserva el que explica estados y respeta reduced-motion;
   evita decoración que distraiga, sin imponer una sola curva o estilo universal.

La marca y accesibilidad del proyecto prevalecen sobre preferencias de Unslop o
checklists del canon. Un gradiente, negrita, cursiva o emoji no es un defecto por
sí mismo. No elimines recursos de marca porque parezcan «de IA». Si una corrección
de accesibilidad exige tocar un token protegido, explica el conflicto y solicita
acuerdo para ese cambio, sin declarar accesible una pantalla que no lo es.

## 4. Comprobar y entregar

Compara antes/después en la misma pantalla, viewport y estado. Verifica los
hallazgos corregidos, responsive pertinente, foco, teclado, contraste e interacción;
si cambias comportamiento, ejecuta también los tests del proyecto. No limites de forma
arbitraria las comprobaciones a tres renders ni declares checks que no ejecutaste.
Capturas/artefactos van a salidas nuevas fuera del canon, sin datos privados.

Entrega breve: modo elegido, qué cambió y por qué, qué se conservó, pruebas
realizadas y pendientes. Las ideas fuera de alcance van como sugerencias separadas.
No publiques, instales plugins, conectes MCPs ni generes imágenes de pago por
inferencia. No se incorpora el story video de Unslop: si se pide vídeo, usa `video`
y aclara si el resultado será una captura real o una presentación reconstruida.

## Límites de evaluación

Esta guía es texto, no un control de permisos. Sync y hashes comprueban entrega e
integridad del material, no que un agente lo siga ni la calidad visual resultante.
Antes de afirmar mejora, evaluar en sesiones aisladas: (a) pantalla buena → cero
ediciones, (b) pantalla con desalineación → retoque sin alterar marca/funciones,
(c) auditoría de pantalla deficiente → informe sin editar, (d) rediseño autorizado
→ ficha y cambios acordes al brief. Registrar diff, capturas, checks y límites;
comparar con el canon anterior bajo el mismo cliente/modelo. Evaluación de agentes
reales pendiente; no se atribuyen puntuaciones o mejoras no medidas.
