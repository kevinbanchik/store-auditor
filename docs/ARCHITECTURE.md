# Arquitectura · Store Auditor v1

## La idea en un dibujo

```
 URL ──► [1. Captura]  robot navegador (Playwright) graba red, consola, cookies, capturas
            │
            ▼
         [2. Navegación]  inicio → producto → carrito
            │              reglas primero; si fallan, el agente LLM decide con herramientas
            ▼
         [3. Detectores]  código común: plataforma, GTM, GA4, Meta, errores (sin LLM)
            │
            ▼
         [4. Diagnóstico] LLM compara esperado vs observado y llena la ficha del reporte
            │
            ▼
         [5. Validación]  chequeo automático: cada hallazgo con evidencia real
            │
            ▼
         [6. API + página] FastAPI guarda en Postgres, la web en React lo muestra
```

**Principio central:** lo que se puede resolver con código común se resuelve con código común.
El LLM entra solo en (2) cuando las reglas no encuentran el camino y en (4) para diagnosticar y redactar.
Esta decisión es parte de la historia para la entrevista: más barato, más confiable y medible.

## Carpetas

```
store-auditor/
├── CLAUDE.md
├── README.md                     # en inglés, para reclutadores
├── .env.example
├── docs/                         # spec, arquitectura, hitos, evals, glosario, log
├── schemas/report.schema.json    # ficha fija del reporte
├── backend/
│   ├── pyproject.toml
│   ├── auditor/
│   │   ├── capture/              # sesión de Playwright + grabadores de red/consola/cookies
│   │   │   ├── session.py
│   │   │   └── recorder.py
│   │   ├── navigation/
│   │   │   ├── heuristics.py     # reglas: encontrar producto y botón de carrito
│   │   │   ├── agent.py          # loop del agente LLM con herramientas (fallback)
│   │   │   ├── tools.py          # definición de herramientas del agente
│   │   │   └── guardrails.py     # dominio permitido, palabras prohibidas, límites
│   │   ├── detectors/            # funciones puras sobre la captura
│   │   │   ├── platform.py
│   │   │   ├── gtm.py
│   │   │   ├── ga4.py
│   │   │   ├── meta.py
│   │   │   └── errors.py
│   │   ├── llm/
│   │   │   ├── base.py           # interfaz: generate(), generate_structured(), call_tools()
│   │   │   └── gemini.py         # implementación Gemini
│   │   ├── report/
│   │   │   ├── models.py         # Pydantic, espejo de schemas/report.schema.json
│   │   │   ├── diagnose.py       # prompt + llamada estructurada
│   │   │   └── validate.py       # chequeo de evidencia e IDs
│   │   ├── pipeline.py           # orquesta 1→5 para una URL
│   │   ├── api/
│   │   │   ├── main.py           # FastAPI
│   │   │   ├── routes.py         # POST /audits, GET /audits/{id}, GET /audits/{id}/events (progreso)
│   │   │   └── limits.py         # caché 24 h y 3 por visitante por día
│   │   └── db/
│   │       ├── models.py
│   │       └── session.py
│   ├── evals/
│   │   ├── ground_truth.csv      # la "respuesta correcta", cargada a mano
│   │   ├── run_detection.py
│   │   ├── run_navigation.py
│   │   ├── run_report.py
│   │   └── results/              # resultados con fecha (se publican en la página)
│   └── tests/
│       └── fixtures/             # capturas guardadas para testear sin internet
└── frontend/                     # React + Vite + TypeScript
```

## La captura (qué se guarda)

Por cada paso (`home`, `product`, `cart`):
- `url` final, título, captura de pantalla (PNG)
- requests de red: url, método, status, tipo, query params decodificados, body (si es pequeño)
- mensajes de consola (nivel `error` y `warning`)
- errores de página (`pageerror`)
- cookies (nombre y dominio, sin valores)
- variables globales seleccionadas: `window.dataLayer`, `window.Shopify`, `window.LS`, etc. (ver DETECTORS.md)

Cada elemento recibe un `evidence_id` estable (ej.: `ev_cart_req_014`) para que el reporte lo cite.

La captura completa se guarda en JSON. Eso permite **re-correr detectores y diagnóstico sin volver a visitar
la tienda** (fixtures para tests y evals baratas).

## Navegación

1. **Reglas primero** (`heuristics.py`):
   - Producto: links con patrones `/products/`, `/producto/`, `/p/`, `/product/`; o el primer link de una
     grilla de productos.
   - Agregar al carrito: botón con texto `agregar al carrito`, `añadir al carrito`, `comprar`, `add to cart`,
     o atributos conocidos por plataforma (`name="add-to-cart"`, `.js-addtocart`, etc.).
   - Si hay variantes obligatorias (talle, color), elegir la primera disponible.
2. **Agente LLM como respaldo** (`agent.py`) si las reglas fallan en un paso.
3. En las evals se registra qué pasos resolvieron las reglas y cuáles el agente. Ese dato es valioso para la entrevista.

### Herramientas del agente

| Herramienta | Qué hace | Devuelve |
|---|---|---|
| `list_links(filter?)` | Lista links visibles del dominio | texto + href (máx. 40) |
| `list_buttons()` | Lista botones visibles | texto + selector |
| `open_page(url)` | Navega (solo dominio permitido) | url final + título |
| `click(selector)` | Hace click | ok/error + cambios de url |
| `select_option(selector, value)` | Elige variante | ok/error |
| `screenshot()` | Captura (para la evidencia) | evidence_id |
| `finish(step_reached, notes)` | Termina la navegación | — |

`guardrails.py` bloquea: dominios externos, URLs o textos con `checkout`, `pagar`, `payment`, `login`,
`ingresar`, `mi-cuenta`, `account`, y corta al llegar a los límites de CLAUDE.md.

## LLM

`llm/base.py` define una interfaz mínima. `gemini.py` la implementa.
Modelo, clave y proveedor van en `.env`. Verificar en la documentación oficial de Gemini el modelo actual
del free tier y cómo se pide salida estructurada (response schema) y function calling.

Registrar por llamada: tokens de entrada/salida, latencia, costo estimado (0 en free tier, pero se calcula
con el precio de lista para mostrar cuánto costaría). Esto alimenta la sección "costo y latencia".

Nota: el free tier puede usar los datos para mejorar productos de Google. Es aceptable porque solo procesamos
páginas públicas; dejarlo escrito en el README.

## Diagnóstico

Entrada al LLM: resumen estructurado de los detectores por paso (no la captura cruda) + eventos esperados
de SPEC.md + lista de `evidence_id` disponibles.
Salida: JSON que cumple `schemas/report.schema.json`, en español e inglés.
Luego `validate.py` rechaza hallazgos sin evidencia o con IDs inventados y, si hay rechazos, reintenta una vez.

## Datos (Postgres)

```
audits
  id, url, domain, status (queued|running|done|blocked|failed),
  created_at, finished_at, duration_ms,
  steps_reached (text[]), report_json (jsonb), capture_path,
  llm_calls, tokens_in, tokens_out, est_cost_usd

audit_events          -- progreso en vivo y traza
  id, audit_id, ts, kind (step|tool_call|llm_call|error), payload (jsonb)

rate_limits
  visitor_hash, day, count
```

## API

- `POST /audits` `{url, lang}` → `{id}` (si hay reporte de <24 h para el mismo dominio, lo devuelve)
- `GET /audits/{id}` → estado + reporte
- `GET /audits/{id}/events` → progreso (Server-Sent Events)
- `GET /evals/latest` → último resultado de evals para la página pública

## Deploy (todo en planes gratis)

| Pieza | Dónde | Notas |
|---|---|---|
| Frontend | Cloudflare (sitio estático) | Gratis. Sin claves. |
| Backend Python + Chromium | **Google Cloud Run** (contenedor Docker) | Free tier mensual; se apaga solo sin tráfico |
| Base de datos | Postgres alojado en Neon | Gratis. Cambiar de proveedor = cambiar `DATABASE_URL` |
| Dominio y DNS | Comprado en cualquier registrador, DNS en Cloudflare | Se compra en M7 |

### Cloud Run: configuración de partida
- Imagen base: la imagen oficial de Playwright para Python (trae Chromium y sus dependencias).
  Verificar la etiqueta vigente en la documentación de Playwright.
- `min-instances=0` (se apaga sin tráfico, no consume free tier).
- `concurrency=1` (una auditoría por instancia; Chromium consume mucha memoria).
- Memoria 2 GiB, 1-2 vCPU, timeout 300 s. Ajustar con mediciones reales.
- Claves (Gemini, base de datos) en **Secret Manager** de Google o como secretos del servicio,
  nunca en la imagen ni en el repo.
- Cuenta de facturación con **alerta de presupuesto en USD 1** antes del primer deploy.
- Verificar los números vigentes del free tier y la región elegida antes de publicar.

**Por qué no Vercel ni Cloudflare para el backend:** las funciones de Python de Vercel no traen Chromium,
y los Workers de Python de Cloudflare corren en WebAssembly sin Chromium (su navegador propio se usa desde
TypeScript, con 10 minutos por día gratis). Ambos obligarían a usar un navegador remoto o reescribir el backend.

### El navegador, intercambiable
`capture/session.py` lee `BROWSER_MODE` del `.env`:
- `local` (por defecto): Playwright lanza Chromium dentro del mismo contenedor o en tu compu.
- `remote`: Playwright se conecta por CDP a `BROWSER_CDP_URL` (un navegador en otro servicio).

Así el hosting se puede cambiar sin tocar el resto del código.

**Plan B (en este orden), si Cloud Run no funciona:**
1. Backend en otro host liviano + `BROWSER_MODE=remote` contra Cloudflare Browser Rendering
   (10 min/día gratis ≈ 10-20 auditorías, alcanza para la demo con el límite por visitante).
2. La demo muestra reportes pregenerados de tiendas de ejemplo y las auditorías en vivo se desactivan.

Las evals completas (30 tiendas) **siempre** corren en local, no en producción.
