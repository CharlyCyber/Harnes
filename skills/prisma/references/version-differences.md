# Prisma 6 frente a 7 y 8 — diferencias relevantes

> Referencia de apoyo para no mezclar versiones. Este proyecto está en
> **Prisma 6.x** (`^6.11.1`). No apliques nada de las columnas 7/8 sin una
> petición explícita de migración.

## Tabla comparativa

| Tema | v6 (actual) | v7 | v8 |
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
- **Métodos renombrados en el cliente nuevo de v7+**: `createMany` →
  `createAndCount`, `createManyAndReturn` → `createAll`, `updateMany` →
  `updateAndCount`, `updateManyAndReturn` → `updateAll`, `deleteMany` →
  `deleteAndCount`. En v6 usa los nombres clásicos.
- **`omit`**: preview desde 5.16, GA desde **6.2**. En 6.11.1 está disponible.
- **`createManyAndReturn`**: desde 5.14 (Postgres, CockroachDB, SQLite).
- **`updateManyAndReturn`**: desde 6.2 (Postgres, CockroachDB).

## Cómo decidir

1. `npx prisma --version` y `package.json` mandan sobre cualquier suposición.
2. Si la versión es 6.x, quédate con `SKILL.md` y las referencias de consultas.
3. Si el usuario pide migrar, lee `upgrade-6-to-7.md`, trabaja en rama y
   verifica migraciones y tipos antes de desplegar.
4. MongoDB en v6: no migres a v7; valora quedarte en 6.x o la ruta específica
   de v8.
