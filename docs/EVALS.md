# Evals · cómo sabemos que funciona

Las evals son el **examen** del auditor. Corren antes de cada publicación. Si el puntaje baja, no se publica.
Son la parte que más diferencia este proyecto en una entrevista: muestran que se mide, no que "parece andar".

## La respuesta correcta: `backend/evals/ground_truth.csv`

Kevin la completa **a mano** con Chrome DevTools (pestaña Network, filtrando por `collect`, `gtm.js`,
`fbevents`, `facebook.com/tr`). Es el paso donde su experiencia vale más.

Columnas (ver plantilla en el CSV):

| Columna | Ejemplo | Notas |
|---|---|---|
| store_id | ar_01 | |
| url | https://... | |
| country | AR | |
| platform | tiendanube | shopify, woocommerce, tiendanube, vtex, other |
| has_gtm | true | |
| gtm_ids | GTM-ABC123 | separar con `;` si hay varios |
| has_ga4 | true | |
| ga4_ids | G-XXXX | |
| ga4_view_item | true / false / unknown | en página de producto |
| ga4_add_to_cart | true / false / unknown | después de agregar al carrito |
| has_meta | true | |
| meta_ids | 1234567890 | |
| meta_viewcontent | true / false / unknown | |
| meta_addtocart | true / false / unknown | |
| reachable_cart | true / false | ¿un humano puede agregar al carrito sin login? |
| notes | "variante obligatoria de talle" | |
| checked_on | 2027-01-08 | las tiendas cambian: fecha de revisión |

`unknown` = Kevin no pudo confirmarlo. No cuenta en el puntaje.

## Qué se mide

### 1. Detección (`run_detection.py`)
Por revisión (plataforma, GTM, GA4, Meta): aciertos, falsos positivos (dice que hay y no hay),
falsos negativos (no lo ve y está). Se reporta precisión y cobertura.

### 2. Navegación (`run_navigation.py`)
- % que llega a producto y % que llega a carrito (sobre las tiendas con `reachable_cart = true`)
- Qué resolvió con reglas y qué con el agente
- Llamadas a herramientas y tiempo promedio
- Violaciones de reglas duras (debe ser 0)

### 3. Reporte (`run_report.py`)
- % de hallazgos con evidencia válida (meta: 100%)
- IDs inventados (meta: 0)
- Coincidencia con el CSV: ¿el reporte marca como problema lo que el CSV dice que falta?
- Opcional: claridad del texto con un LLM como juez (1-5), solo sobre una muestra. Es el único criterio subjetivo.

### 4. Costo y latencia
Por auditoría: tiempo total, llamadas al LLM, tokens, costo estimado a precio de lista.

## Umbrales iniciales (ajustables con datos, anotando por qué en LOG.md)

| Métrica | Meta v1 |
|---|---|
| Detección por revisión | ≥ 90% |
| Llega al carrito | ≥ 70% |
| Hallazgos con evidencia válida | 100% |
| IDs inventados | 0 |
| Violaciones de reglas duras | 0 |

## Cómo correr

- Las evals usan capturas guardadas cuando existen (rápido, sin internet, sin gastar cuota del LLM).
- `--fresh` vuelve a visitar las tiendas (más lento; correr de noche por los límites del free tier).
- Cada corrida guarda un JSON con fecha en `evals/results/`. La página pública muestra la última.
