# Extracción de datos web

Guía interna de `web` para extraer datos de páginas públicas dentro del alcance autorizado. Antes de extraer, prioriza una API oficial, exportación o mecanismo documentado.

## Límites

- Comprueba las condiciones de uso, `robots.txt` y límites publicados. Reduce la frecuencia, limita el volumen y reutiliza resultados mediante caché.
- No evadas autenticación, paywalls, CAPTCHA, controles anti-bot ni bloqueos. No rotes proxies, cuentas, `User-Agent` u otras identidades para sortearlos. Si el sitio bloquea el acceso, detente y pide autorización o busca una fuente oficial alternativa.
- No consultes endpoints internos o no documentados ni recojas datos personales sin base y autorización adecuadas.
- No instales dependencias ni lances servicios sin permiso. Comprueba qué herramientas ya existen.

## Elegir método

1. **HTML estático:** usa el cliente HTTP y parser ya disponibles; `BeautifulSoup` sirve para seleccionar elementos con CSS o XPath.
2. **Página dinámica:** usa Playwright solo si ya está disponible y la interacción está permitida. Espera selectores o cambios de estado observables, no demoras arbitrarias.
3. **Paginación o carga incremental:** avanza con el mecanismo normal de la página, respeta sus límites y detente al llegar al volumen acordado.

## Flujo mínimo

1. Inspecciona una página y valida la estructura con una muestra pequeña.
2. Extrae campos concretos; tolera valores ausentes y cambios de estructura.
3. Registra fuente, fecha y limitaciones; no presentes una muestra como conjunto completo.
4. Guarda los datos solo en la ubicación acordada y evita duplicar solicitudes con caché.

## Ejemplos de selección

```python
# BeautifulSoup, una vez obtenido el HTML mediante acceso permitido
soup = BeautifulSoup(html, "html.parser")
for row in soup.select(".ranking-table tr.item-row"):
    name = row.select_one("td.name")
    print(name.get_text(strip=True) if name else None)
```

Para interfaces dinámicas, interactúa con los controles públicos de la página y verifica que la acción haya producido el estado esperado antes de extraerlo.
