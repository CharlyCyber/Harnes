# shadcn/ui — reglas de uso en proyectos que ya lo usan

Destilado de la skill oficial **shadcn/ui** (MIT,
<https://craftwork.design/skills/shadcn>), consultado el 2026-12-25.
Texto propio del canon, **solo la capa de reglas estáticas**.

**Límite duro:** esta referencia no instala ni actualiza nada. Sin `shadcn@latest`,
sin `npx … add`, sin registries remotos: el «detecta el proyecto y añade
componentes por CLI» del upstream queda fuera del canon (sync sin runtime-fetch,
2027). Se aplica únicamente cuando el proyecto **ya** tiene shadcn montado
(`components.json` y componentes en el repo); los componentes se escriben o
ajustan como código del proyecto, respetando su setup real (base Radix o Base
UI, runner del proyecto). Nada de migrar un proyecto a shadcn desde esta guía.

## Principios

1. Componentes existentes antes que UI a mano (comprueba primero qué hay ya en
   `components/ui` del repo antes de crear markup nuevo).
2. Componer, no reinventar: settings = Tabs + Card + controles de form;
   dashboard = Sidebar + Card + Chart + Table.
3. Variantes integradas antes que estilos custom; colores semánticos
   (`bg-primary`, `text-muted-foreground`), nunca valores crudos tipo
   `bg-blue-500` para lo que un token ya representa.

## Styling y Tailwind

- `className` para layout, no para pisar color/tipografía del componente.
- Nada de `space-x-*`/`space-y-*`: flex con `gap-*` (`flex flex-col gap-*`).
- `size-*` cuando ancho = alto (`size-10`, no `w-10 h-10`); `truncate` shorthand
  en vez de la terna larga.
- Sin overrides manuales `dark:` de color: mandan los tokens semánticos.
- `cn()` para clases condicionales, no ternarias con template literals a mano.
- Sin `z-index` manual en overlays (Dialog/Sheet/Popover gestionan su stacking).

## Formularios e inputs

- Layout de form con `FieldGroup` + `Field`; nada de `div` con `space-y-*` o
  grid para agrupar campos.
- `InputGroup` usa `InputGroupInput`/`InputGroupTextarea`; botones dentro del
  input van en `InputGroupAddon`, nunca `Input` crudo.
- Opciones 2–7: `ToggleGroup`, no loop de `Button` con estado activo a mano.
- Agrupar checkbox/radio relacionados: `FieldSet` + `FieldLegend`, no `div` con
  heading.
- Validación: `data-invalid` en `Field` + `aria-invalid` en el control;
  disabled: `data-disabled` en `Field` + `disabled` en el control.

## Estructura y composición

- Ítems siempre dentro de su grupo: `SelectItem`→`SelectGroup`,
  `DropdownMenuItem`→`DropdownMenuGroup`, `CommandItem`→`CommandGroup`.
- Trigger custom: `asChild` (Radix) o `render` (Base) según la base real del
  proyecto; verificar antes de escribir.
- Dialog/Sheet/Drawer siempre con Title (`DialogTitle`, `SheetTitle`,
  `DrawerTitle`); `sr-only` si va visualmente oculto.
- Card completa (`CardHeader/Title/Description/Content/Footer`), no todo
  volcado en `CardContent`. `TabsTrigger` dentro de `TabsList`, nunca directo.
- `Button` no tiene `isPending`/`isLoading`: componer `Spinner` + `data-icon` +
  `disabled`. `Avatar` siempre con `AvatarFallback`.

## Componentes antes que markup custom

- Callouts → `Alert`; estados vacíos → `Empty`; separadores → `Separator` (no
  `<hr>` ni divs con borde); loading → `Skeleton` (no divs `animate-pulse`);
  etiquetas de estado → `Badge` (no spans con clases de color a mano).
- Toast según la base del proyecto (el `toast` del componente en Base UI;
  `sonner` en Radix/React Aria), no un sistema paralelo.

## Iconos y chat

- Icono en `Button`: `data-icon="inline-start|inline-end"`; sin clases de tamaño
  dentro de componentes (ellos dimensionan); iconos como objetos
  (`icon={CheckIcon}`), no lookup por string.
- Chat/mensajería con primitivas de chat (conversaciones, filas `Message`,
  superficies `Bubble`): nunca scroll containers ni burbujas hechos a mano; el
  scroll following lo posee el primitivo, no un hook `useStickToBottom` propio.
  Adjuntos → `Attachment`; notas de sistema/divisores → `Marker`.

## Antes de entregar en un proyecto shadcn

- [ ] ¿Había ya un componente del repo que lo resolvía? Si se creó uno nuevo, ¿por qué?
- [ ] Sin colores crudos tokenizables, sin `space-*`, sin `dark:` manual de color
- [ ] Formularios en Field/FieldGroup; validación con `data-invalid`/`aria-invalid`
- [ ] Ítems en su grupo, titles en overlays, Card/Tabs compuestos completos
- [ ] Nada instalado ni actualizado por CLI durante la tarea

## Registries externos de componentes (p. ej. `@react-bits`)

Un proyecto shadcn puede declarar registries ajenos en `components.json`
(`"@react-bits": "https://reactbits.dev/r/{name}.json"`). Eso no cambia estas
reglas: el código instalado se revisa como código del proyecto, se conserva
su aviso de licencia y su instalación requiere permiso del operador (ver
`react-bits.md` para el flujo completo y la política solo-free).
