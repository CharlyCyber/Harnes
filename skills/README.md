# Skills

Catálogo canónico con perfiles en `sync/targets.json`; ver `REGISTRO.md` para
procedencia y límites. Cada skill usa `SKILL.md` y recursos opcionales en
`scripts/`, `references/` o `assets/`. Un `_DORMIDA.md` la excluye del sync.

Antes de adoptar una: justificar su utilidad, inspeccionar instrucciones y código,
verificar licencia, fijar el commit y registrar procedencia. Popularidad no implica
seguridad. Preferir referencias bajo demanda y descripciones breves; validar con
`python sync/harnes.py doctor --skip-sync`. No instalar directamente con gestores
globales si se pretende que el canon la gestione.

`video` es la entrada pública única para vídeo; sus módulos existentes permanecen
en el canon como referencias internas y no se sincronizan por separado. Resuelve
el enlace de `video` antes de acceder a sus rutas hermanas. Ver `REGISTRO.md`.

`trading` es entrada pública de su dominio (solo en `all`, bajo demanda):
papel/análisis por defecto, con módulos internos `trader-*` y sin ejecutor de
órdenes vendorizado. La antigua entrada `hacker` se retiró del canon el
2026-12-25 (ver `REGISTRO.md` → «Retirada de la skill `hacker`»); lo defensivo
sigue en `security-audit` (core). Procedencia histórica en
`REGISTRO.md` → «Revisión hacker/trading (2026-12-21)».
