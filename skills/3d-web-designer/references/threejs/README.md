# Three.js — referencia actual vendorizada (r186)

Copia **verbatim** de las trece skills de `cloudai-x/threejs-skills` @
`0e181866f095b5f06d005133876e926515390d95` (2026-10-19, MIT,
`LICENSE-threejs-skills.txt`). Cada archivo conserva su frontmatter upstream;
aquí no son skills independientes sino referencias de `3d-web-designer`, que
`web` enruta. Solo lectura desde proyectos. Sin scripts ni red en el corpus.

Objetivo del upstream: que el código corra en la versión que el proyecto
instala. Apunta a **three r186** (`three@0.186`), React Three Fiber 9.8, drei
10.7 y gltf-transform 4.5; cada archivo acaba con «WebGPU and TSL» (lo mismo
bajo `WebGPURenderer`) y «Common Mistakes» (código de versiones viejas → la
forma r186 y el porqué). Al vendorizarlo npm servía `three@0.187.0`: comprueba
la versión del `package.json` del proyecto y, si es más nueva, revisa la guía
de migración antes de fiarte de un detalle fino. Si es más vieja (r160-r180),
las secciones «Common Mistakes» te dicen qué cambió.

## Qué cargar según la tarea

| Tarea | Archivo |
|---|---|
| Escena, cámaras, renderer, tone mapping, bucle (`setAnimationLoop`, `Timer`), resize, jerarquía, limpieza | `threejs-fundamentals.md` |
| Formas, `BufferGeometry`, merge, instancing, `BatchedMesh`, puntos y líneas | `threejs-geometry.md` |
| Materiales, PBR, blending, stencil, recompilaciones, node materials | `threejs-materials.md` |
| Luces y unidades físicas, sombras, entornos HDR, light probes | `threejs-lighting.md` |
| Carga de texturas, espacios de color, UV, tipos, render targets, memoria | `threejs-textures.md` |
| Keyframes, `AnimationMixer`, esqueletos, morph targets, blending | `threejs-animation.md` |
| glTF con Draco/meshopt/KTX2, otros formatos, HDR, progreso, `dispose` | `threejs-loaders.md` |
| `ShaderMaterial`/`RawShaderMaterial`, chunks, TSL y node materials | `threejs-shaders.md` |
| `EffectComposer`, efectos del renderer, `RenderPipeline` WebGPU | `threejs-postprocessing.md` |
| Raycasting, controles de cámara, gizmos, drag y selección | `threejs-interaction.md` |
| Medir coste de frame, draw calls, memoria GPU, fill rate, compile stalls | `threejs-performance.md` |
| React Three Fiber 9 y helpers de drei verificados, WebGL o WebGPU | `threejs-react-three-fiber.md` |
| gltf-transform: Draco, meshopt, KTX2, WebP y el loader correspondiente | `threejs-asset-pipeline.md` |

## Reglas del canon que mandan sobre el upstream

- Elección de stack según `../../SKILL.md`: React Three Fiber **solo** en
  proyectos React; en DOM vanilla, three vanilla; Spline cuando baste. No
  migres el stack del proyecto por seguir un ejemplo.
- `threejs-asset-pipeline.md` ejecuta `npx @gltf-transform/cli …`: regla de
  `web`, nada de `npx` a ciegas; informa, fija la versión (4.5) y espera el OK,
  o usa una instalación existente.
- Presupuesto, carga progresiva, móvil y `prefers-reduced-motion` según
  `../../SKILL.md` («Anti-Patterns») y `../../../web/SKILL.md` §4; los números
  de craft de motion salen de `../../../web/references/motion-standards.md`.
- Para un mundo 3D conducido por scroll (varias composiciones en una sola
  escena viva), sigue `../scroll-worlds/README.md`; esta carpeta es la API.

## Erratas detectadas (el cuerpo upstream no se toca)

- `threejs-asset-pipeline.md`: los comandos `npx @gltf-transform/cli …` van
  sin versión. Usa `npx @gltf-transform/cli@4.5 …` (la API documentada) o el
  binario ya instalado en el proyecto, y solo con autorización.
- `threejs-interaction.md` §DragControls: `event.object.material.emissive?.set(…)`
  falla cuando `material` es `undefined` (grupos con `transformGroup`); escribe
  `event.object.material?.emissive?.set(…)` en `dragstart` y `dragend`.
- `threejs-fundamentals.md` §limpieza: el `dispose` de ejemplo no recorre las
  texturas guardadas en `ShaderMaterial.uniforms` ni normaliza
  `mesh.material` como array (mallas multimaterial). Amplíalo al copiarlo.

Comprobado contra el código de three r186 y **correcto** tal cual (no lo
«corrijas»): `import * as MikkTSpace from "three/addons/libs/mikktspace.module.js"`
(el módulo exporta `ready`, `isReady` y `generateTangents` con nombre y
`BufferGeometryUtils` los lee del espacio de nombres); `MeshDepthMaterial` y
`MeshDistanceMaterial` no tienen clase node en `src/materials/nodes`; en R3F
`position={{ x, y, z }}` lanza porque `Object3D` define `position` sin
`writable`.
