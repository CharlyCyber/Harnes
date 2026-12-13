# Prisma 6 frente a 7 y 8 — diferencias relevantes

> Referencia de apoyo para no mezclar versiones. La skill cubre **Prisma
> 6.x**; determina la versión del proyecto antes de usar cualquier columna y no
> apliques nada de las columnas 7/8 sin una petición explícita de migración.

## Tabla comparativa

| Tema | v6 | v7 | v8 |
|---|---|---|---|
| Generador | `prisma-client-js` | `prisma-client` (por defecto) | `prisma-client` |
| Salida del cliente | `node_modules/.prisma` | `output` obligatorio | `output` obligatorio |
| Import | `@prisma/client` | ruta generada | ruta generada |
| Driver adapter | Opcional | Obligatorio en SQL | Obligatorio |
| Config | `.env` + `schema.prisma` | `prisma.config.ts` | `prisma.config.ts` |
| Carga de entorno | Automática | Manual (`dotenv`) | Manual |
| Módulos | Mixto | ESM-first, `moduleFormat = "cjs"` opcional | ESM-first |
| Middleware | `$use()` | Client Extensions | Client Extensions |
| `Prisma.validator()` | Disponible | `satisfies` | `satisfies` |
| MongoDB | Soportado | **No soportado** | Ruta propia (`prisma-mongodb-upgrade`) |

## Detalles que suelen romper

- **`output` obligatorio en v7+**: si el generador no declara `output`, el
  cliente no se genera donde el código lo importa. Error típico:
  `Cannot find module '../generated/prisma/client'`.
- **Adapters**: en v7 una app SQL necesita `@prisma/adapter-pg` (PostgreSQL),
  `@prisma/adapter-mariadb` (MySQL), `@prisma/adapter-better-sqlite3` (SQLite),
  etc. En v6 no los añadas sin motivo.
- **`prisma.config.ts`**: no existe en v6. Si aparece en un proyecto v6, es un
  archivo huérfano o de una migración a medias.
- **API encadenada solo en Prisma 8**: el cliente de v8 sustituye el objeto
  de opciones por llamadas encadenadas (`findMany({ where })` →
  `.where({...}).all()`, `findUnique({ where: { id } })` → `.first({ id })`,
  `createMany({ data })` → `.createAll([...])`, `updateMany`/`deleteMany` →
  `.where({...}).updateAll()`/`.deleteAll()` o `.deleteAndCount()`).
  **En v6 y también en v7 siguen los nombres clásicos** (`createMany`,
  `updateMany`, `deleteMany`). Evidencia en `prisma/skills @ 4d24bca`: la tabla
  de `prisma-postgres-upgrade/references/client-api-mapping.md` se titula
  «Prisma ORM 6 / 7 → Prisma 8» (agrupa 6 y 7 en la columna de origen), y
  `prisma-client-api/references/model-queries.md` (versión 7.9.1) documenta
  `createMany`/`updateMany`/`deleteMany` con los nombres clásicos.
- **`omit`**: preview desde 5.13 (`omitApi`; global desde 5.16), GA desde
  **6.2**. Disponible en cualquier 6.2+.
- **`createManyAndReturn`**: desde 5.14 (Postgres, CockroachDB, SQLite).
- **`updateManyAndReturn`**: desde 6.2 (Postgres, CockroachDB, SQLite).

## Cómo decidir

1. `package.json` y el lockfile mandan sobre cualquier suposición; si hace
   falta ejecutar algo, `npx --no-install prisma --version` (binario local, sin
   descargas).
2. Si la versión es 6.x, quédate con `SKILL.md` y las referencias de consultas.
3. Si el usuario pide migrar, lee `upgrade-6-to-7.md`, trabaja en rama y
   verifica migraciones y tipos antes de desplegar.
4. MongoDB en v6: no migres a v7; valora quedarte en 6.x o la ruta específica
   de v8.
