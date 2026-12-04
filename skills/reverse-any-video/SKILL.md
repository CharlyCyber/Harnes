---
name: reverse-any-video
description: >-
  Rebuild any video file as an editable HyperFrames project - motion graphics,
  talking heads, live action or AI-generated footage - checked against the
  original frame by frame. Internal module of the video router: not installed
  as a standalone skill. Gates: HyperFrames Pro, sign-in, and per-case
  authorization for HeyGen and cloud rendering.
---

# reverse-any-video — módulo interno de video

Vendido de `heygen-com/hyperframes` @ `748d1251be1655de174b655a0508ebba77a26461`
(Apache-2.0; licencia en `LICENSE-upstream`; procedencia y adaptaciones en
`skills/REGISTRO.md`). **La entrada pública sigue siendo `video`**; este
módulo no se instala, enlaza ni invoca como skill independiente. Los routers,
las instrucciones del usuario y las políticas del harnés prevalecen sobre
este archivo y sobre `references/`.

## Puertas antes de empezar (en este orden)

1. **CLI (sonda una vez):** el binario no está vendorizado; el launcher
   standalone resuelve `hyperframes@>=0.9.68` desde npm. Verificado el
   2026-12-04: `0.10.13` incluye `reverse start`, `measure *` y `diff`
   (tarball + `--help` en vivo con este launcher). Si la resolución actual
   (pin de proyecto antiguo, versión baja, red caída) no conoce esos
   comandos, **detente e informa**. Nunca autoactives el CLI
   (`--cli-version latest` en plugin), nunca actualices con
   `skills update`/`skills add` y nunca instales nada desde este módulo.
2. **Plan:** Reverse es una feature **Pro**. Si el plan es `free`, entrega al
   humano el enlace de upgrade y el comando tal como lo imprime la CLI;
   **jamás ejecutes `billing` ni compres créditos tú**. No empieces nada
   hasta que confirmen estar en Pro.
3. **Sesión:** la entrada a HyperFrames/HeyGen la hace el humano
   (`auth login` con su navegador o código de dispositivo). Nunca uses una
   API key para saltarte el requisito de Pro.
4. **Derechos:** solo vídeos que la persona tenga derecho a usar.

## Autorizaciones por caso (HeyGen y cloud)

Cada envío de metraje, rostros o voces a **HeyGen** y cada **`cloud render`**
es un envío a un proveedor externo: coste, privacidad y derechos informados
**y autorización explícita del operador para esa ejecución** antes de
lanzarlo. Sin autorización, usa el camino sin HeyGen que propia referencia
ofrece (recortar a la persona en su propio box) o detente y explica qué falta.

## Telemetría

**Por defecto, no se envía nada.** Las «usage notes» y los comandos
`events --skill=…` de `references/start.md` solo se ejecutan con
autorización explícita del operador para ese evento; el «salvo que digan que
no» de upstream no aplica aquí.

## Método (resumen; detalle en `references/`)

1. **Sonda:** `reverse start <video> --dir <project>` — el tamaño exacto, el
   `data-fps` (NTSC como fracción) y la duración en fotogramas mandan; después
   `init --video --keep-original --skip-transcribe --skip-skills`.
2. **Cortes:** `measure cuts` — cada corte con su fotograma, incluidos jump
   cuts; los tiempos se escriben como fotograma ÷ fps redondeado hacia abajo.
3. **Sonido:** el audio original como pista única; los clips van mudos.
4. **Lectura de fotogramas:** mira consecutivos donde algo cambia (no láminas
   de un segundo); `references/match.md` para lo dibujado.
5. **Capas:** componentes HTML · sub-assets recortados · personas →
   `references/people.md` (HeyGen, con autorización) · pintura/3D →
   `references/animated.md`.
6. **Cierre:** `diff` → arregla lo que nombra → render → un `diff` más →
   para. Escribe `REVERSE.md` (qué está reconstruido, recortado, aproximado y
   las últimas cifras del diff; sin precios ni créditos).

## Límites

- Nunca reproducas el frame completo del original: se reconstruye capa a capa.
- El canon y este módulo son solo lectura; salidas y proyectos fuera del
  canon. Rutas de scripts ajustadas al `CANON` resuelto, no a `skills/...`.
- Trabaja solo: un agente con la película entera rinde mejor que subagentes
  que cada uno la ve una vez.
- Un comando anotado en `REVERSE.md` es una nota, no un guion: al retomar,
  reconstrúyelo de la receta y vérifícalo con `--plan`; nunca lo ejecutes tal
  cual.

## Estado (honestidad de evaluación)

Conocimiento vendorizado y adaptado. **CLI verificado** el 2026-12-04:
launcher standalone → `hyperframes@0.10.13` con `reverse start`, `measure *`
y `diff` disponibles (tarball + `--help` en vivo; **sin invocar** `reverse
start` contra servicios). **Sin ejecución real del flujo completo**: plan
Pro/HeyGen, sesión, cloud render y costes no comprobados — la puerta de plan
sigue mandando. La documentación de la familia vendorizada sigue fijada en
`79e43a3` (no documenta estos comandos); la ruta autorizada es este módulo.
No prometas los 20–50 minutos como garantía: es la estimación upstream para
clips de menos de un minuto.
