# Migrar de Prisma 6 a 7 — solo bajo petición explícita

> Condensado de `prisma/skills` → `prisma-upgrade-v7` @ `4d24bca` (MIT).
> **No ejecutes este plan por iniciativa propia.** Requiere que el usuario pida
> la migración, una rama de trabajo y verificación de migraciones y tipos.
> En un proyecto típico el cambio afecta a `prisma/schema.prisma`,
> `package.json`, `tsconfig.json`, un `prisma.config.ts` nuevo, los imports del
> cliente y, en Next.js, posiblemente `next.config.*`.

## Requisitos

- Node.js 20.19.0+
- TypeScript 5.4.0+
- Mongoose/MongoDB: **no** sigas esta guía (v7 no soporta MongoDB)

## Pasos

1. **Rama y respaldo**: crea una rama; confirma que las migraciones actuales
   están aplicadas y que tienes backup de la base de datos.
2. **Paquetes**: `npm install @prisma/client@7` y `npm install -D prisma@7`.
3. **Formato de módulo**: ESM por defecto. Si el proyecto debe seguir en CJS,
   usa `moduleFormat = "cjs"` en el generador en vez de forzar ESM.
4. **`tsconfig.json`**: `module: ESNext`, `moduleResolution: bundler`,
   `target: ES2023`.
5. **Generador**:

   ```prisma
   generator client {
     provider = "prisma-client"
     output   = "../generated/prisma"
     // moduleFormat = "cjs"  // solo si hace falta
   }
   ```

6. **`prisma.config.ts`** con `defineConfig` y `env('DATABASE_URL')`; instala
   `dotenv` y cárgalo explícitamente.
7. **Driver adapter** (obligatorio en SQL):

   ```bash
   npm install @prisma/adapter-pg pg        # PostgreSQL
   npm install @prisma/adapter-mariadb mariadb
   npm install @prisma/adapter-better-sqlite3 better-sqlite3
   ```

8. **Instanciación**:

   ```typescript
   import { PrismaClient } from '../generated/prisma/client'
   import { PrismaPg } from '@prisma/adapter-pg'

   const adapter = new PrismaPg({
     connectionString: process.env.DATABASE_URL,
   })
   const prisma = new PrismaClient({ adapter })
   ```

9. **Helpers**: `Prisma.validator()` → `satisfies Prisma.UserSelect`.
10. **Generar y probar**: `npx --no-install prisma generate`,
    `npx --no-install prisma migrate dev`, build, tests y una consulta de
    lectura real.

## Cambios que rompen

| Cambio | v6 | v7 |
|---|---|---|
| Módulo | Mixto | ESM-first |
| Generador | `prisma-client-js` | `prisma-client` |
| `output` | Automático | Obligatorio |
| Adapter | Opcional | Obligatorio en SQL |
| Config | `.env` + schema | `prisma.config.ts` |
| Entorno | Automático | Manual (`dotenv`) |
| Entrypoints | Un export | `client`, `browser`, `models`, `enums` |
| Middleware | `$use()` | Client Extensions |
| Métricas | Preview | Eliminadas |

## Problemas típicos

- `Cannot find module`: el `output` del generador no coincide con el import.
- SSL: configura certificados (`NODE_EXTRA_CA_CERTS`) o el adapter; no copies
  `rejectUnauthorized: false` a producción sin justificarlo.
- Timeouts: los adapters usan los defaults del driver subyacente; ajusta el pool
  explícitamente.

## Fuente

`prisma/skills` @ `4d24bca610f6abe794a3f973c906d1fa0526a366`, skill
`prisma-upgrade-v7` (MIT). Guía oficial:
<https://www.prisma.io/docs/guides/upgrade-prisma-orm/v7>.
