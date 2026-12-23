# Store Auditor · Instrucciones para Claude Code

## Qué es este proyecto

Una página pública donde alguien pega la URL de una tienda online y en ~1 minuto recibe un reporte:
qué medición tiene instalada, qué está roto en el camino de compra y qué arreglar primero.

Es el **proyecto de portfolio de Kevin** para postularse a puestos de **Forward Deployed Engineer (FDE)**
y **Applied AI Engineer**. Cada decisión técnica tiene que poder explicarse en una entrevista.

Documentos que mandan (leelos antes de trabajar):
- `docs/SPEC.md` — qué hace y qué no hace la v1
- `docs/ARCHITECTURE.md` — piezas, carpetas, flujo de datos, herramientas del agente
- `docs/MILESTONES.md` — hitos con su "listo cuando"
- `docs/DETECTORS.md` — huellas para detectar plataforma, GTM, GA4, Meta
- `docs/EVALS.md` — cómo se mide si funciona
- `schemas/report.schema.json` — la ficha fija del reporte
- `docs/GLOSARIO.md` — términos explicados simple

## Cómo trabajar con Kevin

Kevin tiene experiencia en desarrollo y años de trabajo técnico con clientes (Chrome DevTools, REST, SQL,
integraciones JS, Google Tag Manager, GA). **No usó Python en el trabajo** y recién está aprendiendo
Playwright, agentes con LLM y evals. El objetivo es que **entienda cada pieza**, no solo que exista.

Reglas:
1. **Idioma:** conversación y docs en español. Código, nombres de variables, commits y comentarios en inglés.
2. **Antes de cada paso nuevo**, explicá en 3-5 líneas, en español simple, qué vas a construir y por qué.
   Si aparece un concepto nuevo (async, fixture, schema, etc.), explicalo con una analogía corta.
3. **Paso a paso:** proponé el plan del paso y esperá el OK antes de cambios grandes
   (nuevas dependencias, cambios de estructura, borrar archivos).
4. **Hitos, no fechas:** trabajamos por hitos de `docs/MILESTONES.md`. Si un hito cumple su "listo cuando",
   se pasa al siguiente aunque sea antes de la fecha de referencia. No saltar hitos.
5. **Al cerrar un hito:** actualizá los checkboxes de `docs/MILESTONES.md` y escribí en `docs/LOG.md`
   un resumen de 5 líneas en "lenguaje de entrevista": qué se hizo, qué decisión se tomó y por qué.
6. **Simple primero:** MVP pragmático. Nada de abstracciones "por si acaso". Si algo se resuelve con código
   común (regex, reglas), no uses el LLM. El LLM se usa solo donde aporta: navegar cuando las reglas fallan,
   diagnosticar y redactar el reporte.
7. **No inventar:** si no sabés la versión actual de una librería o un modelo, buscalo en la documentación
   oficial antes de escribir el código. Nunca hardcodees un nombre de modelo: va en `.env`.

## Reglas duras del robot (no negociables)

- Solo páginas públicas. **Nunca** iniciar sesión, **nunca** entrar al checkout ni completar datos de pago.
- Solo el dominio de la URL pedida (y sus subdominios). Ignorar links externos.
- Máximo 5 navegaciones y 20 llamadas a herramientas por auditoría. Timeout total: 90 segundos.
- Una visita por auditoría, sin rastrear el sitio entero. Esperas cortas entre acciones.
- Si el sitio bloquea el robot (captcha, 403), el reporte dice "no pude entrar" y no inventa nada.

## Reglas duras del reporte

- Cada hallazgo debe citar al menos una evidencia capturada (`evidence_ids`). Sin evidencia, no se publica.
- Todo ID (GTM-XXXX, G-XXXX, píxel) mencionado en un texto debe existir en los datos capturados.
- El reporte sale en español e inglés.
- Siempre incluye el aviso: es una revisión automática de 3 páginas, no una auditoría completa.

## Secretos (regla absoluta: el repo es público)

- **Nunca** escribir una clave, token o contraseña en un archivo versionado, ni en código, tests, docs,
  ejemplos, logs ni mensajes de commit. Las claves viven solo en `.env` (ignorado por git) y en el panel
  de secretos de cada servicio de hosting.
- **Nunca** poner claves en el frontend. Todo lo que empieza con `VITE_` termina visible en el navegador
  de cualquier visitante. El frontend solo habla con nuestra API; la clave de Gemini vive en el backend.
- Antes de cada commit corre el hook de `gitleaks` (`.pre-commit-config.yaml`). Si detecta algo, el commit
  se frena. **No** saltearlo con `--no-verify`.
- Si una clave llegó a un commit, aunque sea local: avisar a Kevin de inmediato, **revocarla** en el
  proveedor y generar una nueva. Borrarla del código no alcanza, porque queda en el historial.
- En los logs y la traza (`audit_events`) nunca se guardan headers de autorización ni claves.

## Stack

- Backend: Python 3.12+, FastAPI, Playwright (Python), Pydantic
- LLM: Gemini (free tier) detrás de una interfaz propia (`backend/auditor/llm/`), intercambiable
- Base de datos: Postgres (alojado en Neon). En desarrollo local se puede usar SQLite hasta el hito M6.
- Frontend: React + Vite + TypeScript, publicado en Cloudflare (plan gratis)
- Backend: contenedor Docker en Google Cloud Run, con Chromium adentro (ver "Deploy" en `docs/ARCHITECTURE.md`)
- Navegador intercambiable con `BROWSER_MODE=local|remote` (no acoplar el código al hosting)
- Dominio: comprado en cualquier registrador, DNS en Cloudflare (se compra en M7)
- Tests: pytest. Lint/format: ruff. Secretos: gitleaks (pre-commit).

## Comandos útiles (se completan a medida que existen)

```bash
# backend
cd backend && source .venv/bin/activate
python -m auditor.capture <url>          # M1: graba red/consola/cookies
python -m evals.run_detection            # M3: puntaje de detectores
python -m evals.run_navigation           # M4: % que llega al carrito
python -m evals.run_report               # M5: validez de evidencia
uvicorn auditor.api.main:app --reload    # M6: API local
pytest
```

## Comandos de Claude Code del proyecto

- `/siguiente-paso` — dónde estamos y cuál es la próxima tarea concreta
- `/explicar` — explica simple la pieza en la que estamos trabajando
- `/cerrar-hito` — verifica el "listo cuando" y registra el hito
