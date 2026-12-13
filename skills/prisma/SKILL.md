---
name: prisma
description: >
  Referencia de Prisma ORM 6.x (Prisma Client con PostgreSQL u otra base SQL):
  modelo de datos, consultas del cliente, filtros, relaciones, paginación,
  transacciones, SQL crudo, migraciones y errores comunes. Úsala al escribir o
  revisar consultas Prisma, tocar `schema.prisma`, crear migraciones o depurar
  errores P2002/P2025. Lee primero la versión en `package.json`: en 6.x manda
  esta guía; en 7/8 solo sirve para no mezclar APIs, nunca para migrar sin que
  lo pidan.
---

# prisma — Prisma ORM 6.x

> **Cubre Prisma ORM 6.x.** Antes de proponer nada, lee la versión real del
> proyecto en `package.json` (`prisma` y `@prisma/client`) o en el lockfile; si
> necesitas ejecutar algo, `npx --no-install prisma --version` usa el binario
> local y no descarga nada. En 6.x, confirma el generador en `schema.prisma`
> (habitualmente `prisma-client-js`, import desde `@prisma/client` y
> `new PrismaClient()`) y no introduzcas APIs de v7/v8; migrar a 7 es otra
> tarea, solo bajo petición (`references/upgrade-6-to-7.md`). Si el proyecto
> ya está en 7 u 8, no apliques esta guía a ciegas: usa
> `references/version-differences.md` para no mezclar APIs y apóyate en los
> tipos generados y en la documentación de esa versión (p. ej. vía
> `context7`).

## Cuándo se aplica

- Escribir, revisar u optimizar consultas con Prisma Client.
- Modificar `prisma/schema.prisma` o crear migraciones.
- Depurar errores de Prisma (P2002, P2003, P2025, timeouts).
- Diseñar paginación, filtros, relaciones o transacciones.
- Proyectos en Prisma 6.x. En 7/8 solo la tabla de diferencias y el plan de
  migración, y este último únicamente si el usuario lo pide.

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
| Retorno de filas | `createManyAndReturn` (5.14+, Postgres/CockroachDB/SQLite), `updateManyAndReturn` (6.2+, Postgres/CockroachDB/SQLite) |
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

- Ejecuta siempre la CLI local del proyecto (sus scripts de `package.json` o
  `npx --no-install prisma …`); un `npx prisma` sin `--no-install` puede bajar
  y ejecutar otra versión mayor de la CLI sobre tu esquema.
- Local: `npx --no-install prisma migrate dev`. Producción/CI:
  `npx --no-install prisma migrate deploy`.
- `prisma db push` solo para prototipos; no sustituye migraciones versionadas.
- **Nunca ejecutes `migrate reset`, `db push --force-reset` ni
  `db push --accept-data-loss` sin consentimiento explícito del usuario,
  inmediatamente antes y con el alcance explicado.** Muchos proyectos los
  exponen como scripts de `package.json`: no los lances por inercia.
- No edites migraciones ya aplicadas en producción; crea una nueva.
- No subas `.env` ni cadenas de conexión al repositorio.

## Diferencias con v7/v8 (no mezclar)

| Tema | v6 (esta guía) | v7/v8 |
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
