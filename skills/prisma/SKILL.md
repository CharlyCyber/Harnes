---
name: prisma
description: >
  Referencia de Prisma ORM 6 para el stack del proyecto (PostgreSQL, Next.js):
  modelo de datos, consultas del cliente, filtros, relaciones, paginación,
  transacciones, SQL crudo, migraciones y errores comunes. Úsala al escribir o
  revisar consultas Prisma, tocar `schema.prisma`, crear migraciones o depurar
  errores P2002/P2025. Fijada a v6: no aplica guías de v7/v8 sin pedir migración.
---

# prisma — Prisma ORM 6 en este stack

> **Versión fijada: Prisma 6.x (`^6.11.1`).** El portafolio usa
> `prisma-client-js`, `@prisma/client` y `new PrismaClient()`. Las guías
> upstream de este canon están escritas para v7/v8: no las apliques salvo que el
> usuario pida migrar. Comprueba con `npx prisma --version` antes de proponer
> APIs nuevas.

## Cuándo se aplica

- Escribir, revisar u optimizar consultas con Prisma Client.
- Modificar `prisma/schema.prisma` o crear migraciones.
- Depurar errores de Prisma (P2002, P2003, P2025, timeouts).
- Diseñar paginación, filtros, relaciones o transacciones.

## Regla de oro: lee el esquema primero

Antes de escribir una consulta, abre `prisma/schema.prisma` y confirma nombres
de modelos, campos, relaciones, `@map`, enums y el proveedor. No inventes campos
ni asumas relaciones. Si el esquema no está disponible, pide la ruta.

## Instanciación en v6

```prisma
// prisma/schema.prisma
generator client {
  provider = "prisma-client-js"
}

datasource db {
  provider = "postgresql"
  url      = env("DATABASE_URL")
}
```

```typescript
// Una sola instancia por proceso; en Next.js evita fugas con hot reload
import { PrismaClient } from '@prisma/client'

const globalForPrisma = globalThis as unknown as { prisma?: PrismaClient }

export const prisma =
  globalForPrisma.prisma ?? new PrismaClient()

if (process.env.NODE_ENV !== 'production') globalForPrisma.prisma = prisma
```

En v6 el driver adapter es **opcional**. No lo introduzcas salvo necesidad
explícita (edge/serverless o un requisito del proveedor).

## Superficie de consultas

| Operación | Métodos |
|---|---|
| Lectura | `findUnique`, `findUniqueOrThrow`, `findFirst`, `findFirstOrThrow`, `findMany` |
| Escritura | `create`, `createMany`, `update`, `updateMany`, `upsert`, `delete`, `deleteMany` |
| Retorno de filas | `createManyAndReturn` (5.14+, Postgres/CockroachDB/SQLite), `updateManyAndReturn` (6.2+, Postgres/CockroachDB) |
| Agregación | `count`, `aggregate`, `groupBy` |
| Transacciones | `$transaction([...])` y `$transaction(async (tx) => ...)` |
| SQL crudo | `$queryRaw`, `$executeRaw` (template tag), `Prisma.sql` |

Opciones de consulta: `where`, `select`, `include`, `omit` (GA desde 6.2),
`orderBy`, `take`, `skip`, `cursor`, `distinct`.

## Patrones que importan

- **Proyección**: usa `select` para listados y `omit` para excluir campos
  sensibles (password, tokens). No traigas la fila completa por defecto.
- **N+1**: resuelve con `include`/`select` anidado o una segunda consulta
  `findMany({ where: { id: { in: ids } } })`. No consultes dentro de un bucle.
- **Paginación**: `take` + `cursor` para volúmenes grandes; `skip` solo en
  páginas pequeñas y estables.
- **Transacciones**: usa la forma interactiva cuando haya dependencia entre
  operaciones; mantén el bloque corto y sin llamadas de red.
- **SQL crudo**: usa el template tag (parametrizado). `$queryRawUnsafe` solo con
  SQL constante y nunca con entrada de usuario.
- **Errores**: captura `Prisma.PrismaClientKnownRequestError` y mapea `P2002`
  (único), `P2003` (FK), `P2025` (no encontrado) a respuestas de dominio.

## Migraciones y seguridad

- Local: `npx prisma migrate dev`. Producción/CI: `npx prisma migrate deploy`.
- `prisma db push` solo para prototipos; no sustituye migraciones versionadas.
- **Nunca ejecutes `migrate reset`, `db push --force-reset` ni
  `db push --accept-data-loss` sin consentimiento explícito del usuario,
  inmediatamente antes y con el alcance explicado.** Este proyecto tiene esos
  comandos en `package.json`: no los lances por inercia.
- No edites migraciones ya aplicadas en producción; crea una nueva.
- No subas `.env` ni cadenas de conexión al repositorio.

## Diferencias con v7/v8 (no aplicar aquí)

| Tema | v6 (este proyecto) | v7/v8 |
|---|---|---|
| Generador | `prisma-client-js` | `prisma-client` + `output` obligatorio |
| Import | `@prisma/client` | ruta generada (`../generated/prisma/client`) |
| Driver adapter | Opcional | Obligatorio en SQL |
| Config | `.env` + `schema.prisma` | `prisma.config.ts` + carga manual |
| Middleware | `$use()` | Client Extensions |

Detalle y plan de migración: `references/version-differences.md` y
`references/upgrade-6-to-7.md`.

## Referencias

- `references/filters.md` — operadores escalares, lógicos y de relación.
- `references/relations.md` — include, filtros y escrituras anidadas.
- `references/transactions.md` — transacciones secuenciales e interactivas.
- `references/version-differences.md` — qué cambia en v7/v8.
- `references/upgrade-6-to-7.md` — plan de migración, solo bajo petición.
- `references/provenance.md` — origen, commit, licencia y adaptaciones.
