# Glosario · términos explicados simple

Para entender cada pieza y poder explicarla en una entrevista.

| Término | En simple | En este proyecto |
|---|---|---|
| Playwright | Un navegador manejado por código | El robot que visita la tienda |
| Headless | Navegador sin ventana visible | Corre en el servidor |
| Request | Un pedido que la página hace a internet | Lo que ves en la pestaña Network |
| Evidencia (`evidence_id`) | Etiqueta única de algo capturado | Prueba de cada hallazgo |
| Detector | Función que busca una huella conocida | "¿Hay GA4? ¿Con qué ID?" |
| Heurística | Regla práctica escrita a mano | "Buscá un botón que diga 'agregar al carrito'" |
| Agente | LLM que decide pasos usando herramientas | Navega cuando las reglas fallan |
| Tool calling | Los botones que le das a la IA; solo puede usar esos | `open_page`, `click`, `list_links` |
| Guardrails | Límites que el agente no puede cruzar | Nunca checkout, nunca login, máx. 5 páginas |
| Salida estructurada | La IA completa una ficha fija en vez de texto libre | El reporte en JSON |
| Schema | El molde de esa ficha | `schemas/report.schema.json` |
| Alucinación | La IA inventa algo que no está en los datos | Un ID de GA4 que no existe |
| Evals | El examen del sistema, con respuestas conocidas | 30 tiendas revisadas a mano |
| Ground truth | La respuesta correcta del examen | `ground_truth.csv` |
| Precisión / cobertura | ¿Lo que dijo era cierto? / ¿Encontró todo lo que había? | Métricas de los detectores |
| LLM como juez | Otra IA califica un texto | Claridad del reporte (opcional) |
| Fixture | Datos guardados para testear sin internet | Capturas JSON de tiendas |
| API | La puerta por donde la página habla con el servidor | `POST /audits` |
| SSE (Server-Sent Events) | El servidor manda novedades en vivo | "Agregando al carrito…" |
| Caché | Guardar un resultado para no recalcularlo | Mismo dominio en 24 h = mismo reporte |
| Rate limit | Límite de usos | 3 auditorías por visitante por día |
| Webhook | Un "timbre": un sistema avisa a otro que pasó algo | Mini proyecto de M2 |
| Deploy | Publicar para que funcione en internet | Cloud Run (backend) + Cloudflare (página) |
| Cloud Run | Servicio de Google que corre tu contenedor solo cuando alguien lo usa | Donde vive el backend con Chromium |
| Postgres vs. Neon | Postgres es la base de datos; Neon es la empresa que la aloja | Cambiar de proveedor = cambiar una URL |
| CDP | El "cable" para manejar un Chrome a distancia | Plan B: navegador remoto |
| Docker | Una caja con todo lo necesario para que el programa corra igual en cualquier lado | Backend con Chromium |
