# Hacker — índice externo (enlaces, no vendorizado)

Estas fuentes se consultan online o se instalan fuera del canon en la caja de
testing. Ninguna se copia al repo: o son listas de enlaces que caducan, o
pesan demasiado, o su licencia no encaja con redistribuirlas en el Harnés.
La puerta de autorización de `../SKILL.md` aplica igual a lo externo.

| Fuente | Licencia / pin revisado | Para qué | Cómo usarla |
|---|---|---|---|
| [HackTricks](https://github.com/HackTricks-wiki/hacktricks) | CC BY-NC 4.0; HEAD `91862922` (2026-12-21), ~1,33 GB | Wiki técnica amplísima de pentest/CTF (privesc, AD, cloud, contenedores, cripto, post-explotación) | Consultar online en el lab/scope. No vendorizar: NC + tamaño + imágenes (890) |
| [SecLists](https://github.com/danielmiessler/SecLists) | MIT; HEAD `3b393777` (2026-12-20), ~3,77 GB | Wordlists: usernames, passwords, rutas, fuzzing, payloads genéricos | Instalar en la caja de testing (`apt install seclists` en Kali, o clon superficial fuera del canon) y consumir desde ffuf/dirsearch/etc. Nunca copiar al repo |
| [Awesome Bug Bounty](https://github.com/djadmin/awesome-bug-bounty) | CC0; HEAD `d63f5f44` (2026-03-07) | Índice de programas bug bounty y write-ups públicos | Primero leer la política del programa concreto (scope, reglas, canal). El índice solo orienta; caduca, por eso no se vendoriza |
| [Awesome Hacking](https://github.com/Hack-with-Github/Awesome-Hacking) | CC0; HEAD `440486fd` (2026-10-27) | Meta-índice de listas awesome de seguridad | Punto de partida si falta una lista concreta; seguir el enlace a la fuente, no copiarla |
| [InternalAllTheThings](https://swisskyrepo.github.io/InternalAllTheThings/) | Hermana de PayloadsAllTheThings (misma familia), solo enlazada | AD y pentest interno en lab propio | Consulta online dentro de un lab/scope interno; no vendorizada en esta adopción |
| [personal-security-checklist](https://github.com/lissy93/personal-security-checklist) | CC BY 4.0; HEAD `cf8cc897` (2026-12-01) | Higiene de seguridad/privacidad personal (300+ tips) | Ángulo defensivo-personal: candidato a destilar en `security-audit`, no ruta ofensiva |

Descartados como fuente (ver `provenance.md`): listas paradas desde 2024,
listas GPL de enlaces y dumps de cursos que solapan con las anteriores.
