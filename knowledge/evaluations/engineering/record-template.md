# Registro de intento — plantilla

Copia este formato a un directorio **privado fuera de Git y del canon** por
intento. No guardes credenciales ni sesiones completas. Un intento =
un caso × variante × repetición en una sesión fresca.

- **Caso:** bugfix | multifile | review
- **Variante:** A | B
- **Repetición:** 1 | 2 | 3
- **Identificador del canon:** `tree_sha256` del `manifest.json` de la variante
  (obligatorio en A y en B) y `git_sha` solo si `worktree_dirty` es `false`
- **Fixture:** hash del material entregado (starter + prompt)
- **Cliente / modelo / versión / OS:**
- **Permisos / presupuesto / timeout (fijados antes):**
- **Prompt entregado (literal o hash):**
- **Aceptación externa:** PASS | FAIL | BLOCKED — con salida del `check.py`
  (o rúbrica humana en `review`)
- **Tests añadidos por el candidato / regresiones observadas:**
- **Hallazgos / falsos positivos:**
- **Tiempo total (incluye reintentos):**
- **Tokens / coste (o «no disponible»):**
- **Evidencia (ruta + hash de artefactos):**
- **Límites / incidencias / bloqueos:**
- **Configuración efectiva y herramientas descubiertas:**

Recuerda: una corrección dentro de la misma sesión no es una repetición
independiente; un bloqueo no cuenta como aprobado y no desaparece del
denominador. Ver `../../../engineering-evaluation.md` (decisión predefinida).
