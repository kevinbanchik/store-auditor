# Spec · Store Auditor v1

## En una frase

Pegás la URL de una tienda online y en ~1 minuto te dice qué medición tiene, qué está roto en el
camino de compra y qué arreglar primero.

## Para quién

**Usuario principal:** el dueño de una tienda online (Tiendanube, Shopify, WooCommerce, VTEX).
No es técnico. Quiere saber si su medición y sus anuncios funcionan, y qué hacer.

**Usuario secundario:** alguien técnico (agencia, desarrollador). Ve todo lo mismo, más el
"Ver detalle técnico" de cada hallazgo.

**Audiencia del portfolio:** reclutadores y entrevistadores de puestos FDE / Applied AI.
La página de evals y el README son para ellos.

## Qué hace la v1

### Recorrido (como un cliente)
1. Página de inicio
2. Una página de producto
3. Carrito, después de tocar "agregar al carrito"

Nunca avanza al checkout.

### Qué revisa

| Revisión | En simple | Por qué le importa al dueño |
|---|---|---|
| Plataforma | Con qué está hecha la tienda | Define cómo se arregla cada problema |
| Google Tag Manager | El "contenedor" donde se instalan las etiquetas | Es donde suele estar el error |
| Google Analytics 4 | Cuenta visitas y compras | Sin esto no sabe qué funciona |
| Píxel de Meta | Conecta la tienda con anuncios de Instagram/Facebook | Si falla, paga anuncios a ciegas |
| Errores | Partes rotas por dentro (errores de JavaScript) | Pueden romper botones o la medición |

### Eventos esperados por paso

| Paso | GA4 | Meta |
|---|---|---|
| Inicio | `page_view` | `PageView` |
| Producto | `page_view`, `view_item` | `PageView`, `ViewContent` |
| Carrito | `add_to_cart` | `AddToCart` |

Faltantes típicos que el reporte debe detectar:
- Herramienta instalada pero un evento clave no se dispara (ej.: `add_to_cart`).
- Herramienta instalada dos veces (eventos duplicados).
- Errores de consola en el camino de compra.
- IDs distintos entre páginas (dos propiedades de GA4 mezcladas).

### El reporte
- Resumen de una línea + puntaje simple (ej.: "3 problemas: 1 alto, 1 medio, 1 bajo").
- Cada hallazgo: título, prioridad (alta/media/baja), qué pasa, por qué importa, cómo arreglarlo,
  evidencia y "Ver detalle técnico" (request, ID, error exacto).
- Capturas de pantalla de cada paso.
- Español e inglés (selector en la página).
- Aviso: revisión automática de 3 páginas, no reemplaza una auditoría completa.
- Si no pudo entrar o no llegó al carrito, lo dice claro.

### La página pública
- Campo para pegar URL + botón "Auditar".
- Progreso en vivo: "Abriendo inicio… buscando producto… agregando al carrito…".
- Reporte.
- Página "Cómo lo medimos": resultados de las evals sobre 30 tiendas.
- Límites: auditorías guardadas 24 h (misma URL = mismo reporte), máximo 3 por visitante por día.

## Qué NO hace la v1

Accesibilidad, TikTok y otros píxeles, banner de cookies / consent mode, velocidad de carga,
comparar tiendas, exportar PDF, cuentas de usuario, monitoreo periódico.

**Futuro posible (no tocar hasta pasar el control de M7):** módulo de accesibilidad
(axe-core + texto alternativo sugerido por IA + página "por qué importa").

## Éxito de la v1

- Detección correcta en ≥90% de los casos (plataforma, GTM, GA4, Meta) sobre las 30 tiendas.
- Llega al carrito en ≥70% de las tiendas.
- 100% de los hallazgos con evidencia válida.
- Publicada, con link compartible, README y video de demo de 2 minutos.

(Umbrales iniciales; se ajustan con datos reales en M3-M5 y el cambio se anota en `docs/LOG.md`.)
