---
name: analizar-videos
description: Analiza cualquier video (URL o archivo local). Descarga con yt-dlp, extrae frames con ffmpeg, obtiene transcripción (captions nativos o Whisper API), y responde preguntas sobre el contenido visual y auditivo.
---

# Analizar Videos

Descarga un video, extrae frames como JPEGs, obtiene transcripción (captions nativos primero, luego Whisper API), y combina ambos para responder preguntas.

## Dependencias

- Python, `yt-dlp`, `ffmpeg` y `ffprobe` deben estar disponibles en el entorno; compruébalo antes de usar el script.
- Transcripción cloud es opcional. Este script usa Groq primero y luego OpenAI si encuentra claves de API.
- No ejecutes `setup.py` sin autorización: puede instalar herramientas y crear configuración en el HOME.

## Límites de evidencia y privacidad

- Distingue **observado** (fotogramas realmente abiertos, palabras de la transcripción) de **inferido** (intención, emoción, origen, método de producción). Las captions pueden ser automáticas y contener errores; una transcripción no demuestra qué aparece en pantalla.
- El muestreo es uniforme y limitado por el presupuesto de frames, no un análisis completo de cada instante. Informa esa limitación; usa `--start`/`--end` para una sección relevante y cita timestamps del material observado. No afirmes que viste un gesto o corte que no aparece en los frames leídos.
- Si preguntan si algo es IA, cómo se produjo o cómo recrearlo, separa evidencia concreta de hipótesis y marca lo no verificable como incierto. El estilo visual, metadatos ausentes o una sola anomalía no bastan para declarar procedencia.
- Descargar una URL puede copiar contenido. Confirma que el usuario tiene autorización para analizarlo/descargarlo y respeta los términos del sitio. No intentes eludir DRM, paywalls, restricciones geográficas ni autenticación. No leas ni uses cookies del navegador o archivos de sesión salvo petición y autorización explícitas.
- El script puede enviar audio a Groq u OpenAI si faltan captions y hay credenciales configuradas. **Antes de ejecutarlo, informa del proveedor y que se subirá audio; pide autorización explícita para ese envío.** Si no se autoriza, ejecuta `--no-whisper` y continúa solo con captions disponibles y/o frames. No pegues claves en chat ni ejecutes `setup.py` para configurarlas sin permiso.
- No instales ni actualices yt-dlp, FFmpeg, Python o paquetes por iniciativa propia. Si la descarga falla por login, bloqueo o restricción, informa; no busques una vía de evasión.

## Cómo invocar

**Paso 1 — parsear input.** Separar source (URL o path) de la pregunta. Si el encargo es identificar cómo se hizo un vídeo o preparar una réplica, acuerda el alcance: revisa los frames pertinentes y devuelve por plano observaciones, indicios, hipótesis y preguntas abiertas; no prometas una detección automática de escenas o procedencia.

Sources soportados por el script: YouTube, Vimeo, X/Twitter, TikTok, Instagram, Twitch clips, Loom y archivos locales `.mp4`/`.mov`/`.mkv`/`.webm` (la compatibilidad depende del sitio y puede cambiar).

**Paso 2 — ejecutar script** (desde la raíz de esta skill; solo tras aplicar los límites de privacidad anteriores):
```powershell
python scripts/watch.py "<source>" --no-whisper
```
Omite `--no-whisper` solo después de que el usuario autorice expresamente el proveedor cloud que recibirá el audio. No des por supuesto que el motor local WhisperX de otros proyectos está instalado aquí: este script solo ofrece los backends que aparecen en su `--help` (`groq` y `openai`).

Flags opcionales:
- `--start T` / `--end T` — enfocar sección (`SS`, `MM:SS`, `HH:MM:SS`)
- `--max-frames N` — límite de frames (default 80, max 100)
- `--resolution W` — ancho en px (default 512; 1024 para texto en pantalla)
- `--fps F` — override auto-fps (clamped a 2 fps max)
- `--no-whisper` — desactivar transcripción (solo frames si no hay captions)

Ejemplos:
```powershell
python "...\scripts\watch.py" "https://youtu.be/dQw4w9WgXcQ" --no-whisper
python "...\scripts\watch.py" "video.mp4" --start 2:15 --end 2:45 --no-whisper
```

**Paso 3 — leer cada frame.** Usar Read tool (JPEGs como imágenes). Leer todos en paralelo. Los frames están en orden cronológico con timestamp `t=MM:SS`.

**Paso 4 — responder.** Combinar frames (qué se ve) + transcripción (qué se dice). Citar timestamps si hay pregunta específica.

**Paso 5 — cleanup.** El script muestra el directorio temporal. Si no hay seguimiento, borrarlo.

## Frame budgets

| Duración | Frames default |
|---|---|
| ≤30s | ~30 |
| 30s-1min | ~40 |
| 1-3min | ~60 |
| 3-10min | ~80 |
| >10min | 100 (sparse) |

Hard caps: 2 fps, 100 frames max.

## Transcripción

1. **Captions nativos** (gratis, preferido) — yt-dlp extrae subs manuales o auto-generados.
2. **Whisper fallback** — si no hay captions, extrae audio y envía a Groq/OpenAI API. Requiere API key.
3. **`--no-whisper`** — saltar fallback. Solo frames si no hay captions.

## Modos de fallo

- **Sin yt-dlp/ffmpeg/ffprobe** — informa qué falta y continúa solo con capacidades disponibles; instalar requiere autorización explícita.
- **Sin transcripción** — captions ausentes o `--no-whisper`; proceder con frames y explicitar la limitación.
- **Vídeo largo** — ofrecer re-run enfocado con `--start`/`--end`; el muestreo disperso no garantiza detectar cada evento.
- **Descarga falla** — informa el error; no intentes iniciar sesión, reutilizar cookies ni sortear una restricción.
