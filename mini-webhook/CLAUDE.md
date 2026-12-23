# Mini webhook · Instrucciones para Claude Code

Proyecto chico, **repo aparte**, para el hito M2 del Store Auditor. Objetivo: demostrar webhooks,
integraciones y TypeScript/Node, que piden los avisos de FDE. Tiempo objetivo: ~8 horas.

## Qué hace

Un servicio que recibe un webhook, lo guarda y avisa a otro sistema:

1. Recibe `POST /webhooks/order` con un pedido de prueba (JSON).
2. **Verifica la firma** (HMAC SHA-256 con un secreto compartido, en un header).
3. **Evita duplicados**: si el `event_id` ya se procesó, responde 200 sin volver a procesar (idempotencia).
4. Guarda el evento en Postgres (Neon).
5. Llama a una API externa (ej.: envía un mensaje a un webhook de Discord o Slack de prueba).
6. Si la API externa falla, reintenta con espera creciente (3 intentos) y marca el evento como `failed`.
7. `GET /events` lista los últimos eventos con su estado.

Incluir un script `send-test-event` que firma y manda un evento de prueba.

## Stack

Node 20+, TypeScript, Fastify o Express, `pg` o Drizzle, Zod para validar el JSON, Vitest.
Deploy gratis: Cloudflare Workers (Node/TypeScript funciona ahí) o un host de contenedores; verificar límites vigentes.

## Secretos

Repo público. El secreto HMAC y la URL del webhook de Discord/Slack van solo en `.env` (ignorado) y en el
panel de secretos del hosting. Mismo hook de `gitleaks`, secret scanning y push protection que el auditor.

## Cómo trabajar

Mismas reglas que el CLAUDE.md del Store Auditor: español en la conversación, código en inglés,
explicar cada concepto nuevo simple (firma HMAC, idempotencia, reintentos), paso a paso con OK antes
de cambios grandes.

## Listo cuando

- El servicio está publicado y `send-test-event` contra la URL pública guarda el evento y dispara el aviso.
- Mandar el mismo evento dos veces no lo procesa dos veces.
- Un evento con firma inválida responde 401.
- README en inglés con: qué hace, cómo probarlo y las tres decisiones (firma, idempotencia, reintentos).
