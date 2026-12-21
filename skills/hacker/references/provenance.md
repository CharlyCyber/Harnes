# Hacker — procedencia y alcance del subset vendorizado

Revisión estática del 2026-12-21, sin ejecutar código de ningún repo.
La decisión completa (tabla de los 11 repos) vive en `skills/REGISTRO.md`.

## Vendorizado: PayloadsAllTheThings (subset de texto)

- Fuente: `swisskyrepo/PayloadsAllTheThings` @
  `22a2a5f0a3016efd5ecf83d77512d5db2d01ce0a` (HEAD 2026-12-18), **MIT**
  (texto completo en `payloads/LICENSE-MIT.txt`).
- Incluido, solo texto: los `README.md` y subtemas `.md` de SQL Injection,
  XSS Injection, Server Side Request Forgery, Server Side Template
  Injection, Command Injection, File Inclusion, Directory Traversal,
  Upload Insecure Files, Insecure Deserialization, XXE Injection,
  GraphQL Injection, JSON Web Token, CORS Misconfiguration, Open Redirect,
  Request Smuggling y Prompt Injection; las listas de texto de sus
  directorios `Intruder/` e `Intruders/`; y 3 ficheros de metodología («Web Attack
  Surface», «Methodology and enumeration», «Vulnerability Reports»).
- Excluido a propósito: imágenes (se suprimieron además las 11 líneas de
  embebido de capturas upstream), directorios `Files/` con scripts y
  ejemplos de webshell, zips, XML/XSD de payload, y el resto de categorías
  (CVE Exploits, Denial of Service, Brute Force, post-explotación Windows/
  AD de `Methodology and Resources`, etc.). Lo excluido se consulta en el
  repo upstream dentro de un lab/scope, no en el canon.
- No se vendoriza ninguna otra fuente hacker: el resto son índices
  enlazados (`external-index.md`), wordlists instalables fuera del canon
  (SecLists) o descartes por obsolescencia/licencia/solape.

## Candidatos pendientes (no adoptados)

- `lissy93/personal-security-checklist` (CC BY 4.0): posible destilación en
  `security-audit` como referencia de higiene personal; requiere decisión
  separada y no se ha fusionado contenido.
- `wrong-nebula/sculta` no es seguridad: es un motor CAD/3D con MCP (GPL-3.0,
  instalación `npx` sin pin). Queda fuera de este dominio; cualquier
  evaluación sería como herramienta externa para `3d-web-designer`.
