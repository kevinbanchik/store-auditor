# Detectores · huellas conocidas

Los detectores son **funciones puras**: reciben la captura de un paso y devuelven qué encontraron,
con los `evidence_id` que lo prueban. No usan LLM.

> ⚠️ Las huellas de abajo son el punto de partida. **Verificarlas en M3 con tiendas reales** y corregir
> este archivo con lo que se observe. Anotar los cambios en `docs/LOG.md`.

## Plataforma

| Plataforma | Huellas a buscar |
|---|---|
| Shopify | requests a `cdn.shopify.com`; variable global `window.Shopify`; header o meta `shopify` |
| WooCommerce | rutas `/wp-content/plugins/woocommerce/`; `wc-ajax=` en requests; clases `woocommerce` en `<body>` |
| Tiendanube / Nuvemshop | variable global `window.LS`; referencias a `tiendanube`, `nuvemshop` o `mitiendanube` en HTML o requests (confirmar) |
| VTEX | requests a `vteximg.com.br` o `vtexassets.com`; variable `window.vtex` |
| Otra / desconocida | ninguna huella; reportar "no identificada" |

Devolver: `{name, confidence: high|medium|low, evidence_ids}`.

## Google Tag Manager

- Request a `googletagmanager.com/gtm.js?id=GTM-XXXXXXX` → ID del contenedor.
- `window.google_tag_manager` con claves `GTM-...`.
- Más de un contenedor distinto → anotarlo (no siempre es error, pero se reporta como "revisar").

## Google Analytics 4

- Carga de la librería: `googletagmanager.com/gtag/js?id=G-XXXXXXXXXX`.
- Envío de eventos: requests a `google-analytics.com/g/collect` (o `region1.google-analytics.com/g/collect`,
  o un dominio propio si usan server-side tagging).
  - `tid` = ID de medición (`G-...`)
  - `en` = nombre del evento (`page_view`, `view_item`, `add_to_cart`)
  - Pueden venir varios eventos en un mismo request (body con líneas).
- `window.dataLayer`: eventos empujados (útil como evidencia secundaria, no prueba que se envió).

Resultado por paso: lista de `{measurement_id, event_name, evidence_id}`.

Problemas a marcar:
- Evento esperado del paso que no se envió.
- El mismo evento enviado 2+ veces en el mismo paso (posible duplicado).
- Más de un `G-...` distinto en la tienda.

## Píxel de Meta

- Carga: `connect.facebook.net/<locale>/fbevents.js`.
- Envío: requests a `facebook.com/tr` con:
  - `id` = ID del píxel
  - `ev` = evento (`PageView`, `ViewContent`, `AddToCart`)
- Puede enviarse también por Conversions API desde el servidor (no visible desde el navegador):
  si no se ve el evento, el reporte dice "no visible desde el navegador", no "no existe".

Problemas a marcar: evento faltante, duplicado, más de un ID de píxel.

## Errores

- `pageerror` (excepciones de JavaScript no atrapadas) → prioridad según el paso (carrito > producto > inicio).
- Consola nivel `error`. Filtrar ruido conocido (extensiones, favicon 404) y anotar qué se filtró.
- Requests fallidos (4xx/5xx) **solo** si son de herramientas de medición o del carrito.

## Formato de salida común

```python
class Detection(BaseModel):
    detector: Literal["platform", "gtm", "ga4", "meta", "errors"]
    step: Literal["home", "product", "cart"]
    found: bool
    details: dict          # ids, eventos, conteos
    evidence_ids: list[str]
```
