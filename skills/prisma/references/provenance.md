# Procedencia — skill `prisma`

## Fuente

- Repositorio: <https://github.com/prisma/skills>
- Commit inspeccionado: `4d24bca610f6abe794a3f973c906d1fa0526a366`
- Licencia: MIT (`LICENSE` en la raíz del repo; texto en `../licenses/MIT.txt`)
- Fecha de inspección: 2026-12-12

## Qué se copió

Verbatim desde `prisma-client-api/references/`:

- `filters.md`
- `relations.md`
- `transactions.md`

Son documentación de operadores y patrones, sin imports ni APIs exclusivas de
una versión. Se les añadió una cabecera de procedencia.

## Qué se escribió de nuevo

- `SKILL.md`: router y guía adaptada a **Prisma 6.x**, con instanciación v6,
  guardrails de comandos destructivos y tabla de diferencias.
- `references/version-differences.md`: comparación v6/v7/v8 verificada contra el
  changelog público de Prisma (omit GA en 6.2; `createManyAndReturn` en 5.14;
  `updateManyAndReturn` en 6.2).
- `references/upgrade-6-to-7.md`: condensado de `prisma-upgrade-v7`, marcado como
  solo bajo petición.

## Qué se descartó

- `prisma-cli` (v7), `prisma-compute` (plataforma de despliegue propia),
  `prisma-postgres-setup`/`-upgrade` (Prisma Postgres hospedado),
  `prisma-mongodb-upgrade`, `prisma-driver-adapter-implementation` (v7) y los
  alias deprecados `prisma-database-setup`/`prisma-postgres`.
- `prisma-orm-setup`: crea apps nuevas en v8 y depende de una skill `prisma-8`
  que no está en el repo; no encaja con un proyecto v6.

## Límites

- No se ejecutó código de las skills ni se instalaron paquetes.
- No se probó una migración real 6→7.
- La guía v6 se apoya en la API pública estable; ante una duda de versión,
  `package.json`/lockfile y los tipos generados mandan (`npx --no-install
  prisma --version` si hace falta ejecutar algo; nunca `npx` a ciegas).
- MIT permite adaptar y redistribuir conservando aviso de copyright y licencia.

## Revisión 2026-12-13

Revisión general del harnés tras la adopción (ver `knowledge/decisions.md`):

- `SKILL.md`, `version-differences.md` y `upgrade-6-to-7.md` dejan de citar un
  proyecto concreto («el portafolio», `^6.11.1`, `next.config.ts`): la skill
  vive en `core` y la adopta cualquier agente, así que ahora pide leer la
  versión en `package.json` y solo aplica la guía en 6.x; en 7/8 sirve para no
  mezclar APIs.
- Corrección factual: los métodos encadenados (`createAll`, `deleteAndCount`,
  `updateAll`…) pertenecen al cliente de **Prisma 8**, no a v7. El upstream los
  documenta en `prisma-postgres-upgrade` y `prisma-mongodb-upgrade`
  (`references/client-api-mapping.md`); las referencias 7.9.1 usan los nombres
  clásicos. Los nombres `createAndCount`/`updateAndCount` no existen en el
  upstream y se retiran.
- Fechas verificadas en los releases de `prisma/prisma`: `omit` preview en
  5.13.0 (global en 5.16.0) y GA en 6.2.0; `createManyAndReturn` en 5.14.0 y
  `updateManyAndReturn` en 6.2.0, ambos en PostgreSQL, CockroachDB y SQLite.
- Ningún comando de la skill usa ya `npx prisma` sin `--no-install` (podría
  descargar y ejecutar otra versión mayor de la CLI): versión por
  `package.json`/lockfile; `generate`/`migrate` con la CLI local.
