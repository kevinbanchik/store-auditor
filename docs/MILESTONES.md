# Hitos · Store Auditor v1

**Cómo se usa:** se avanza por hitos, no por fechas. Las fechas son de referencia (≈20 h/semana).
Si un hito cumple su "listo cuando" antes, se pasa al siguiente. Si se atrasa, no se saltea:
se recorta alcance dentro del hito.

Horas estimadas al lado de cada hito. Desde M4 se reservan ~6 h/semana para postulaciones.

---

## M0 · Preparar el terreno (~3 h) · ref. 21 dic
- [ ] Repo en GitHub (público desde el día 1), con estos archivos
- [ ] En GitHub: activar **secret scanning** y **push protection** (Settings → Code security)
- [ ] Instalar `pre-commit` y el hook de `gitleaks` (`.pre-commit-config.yaml`, con la última versión estable)
- [ ] Probar que el hook frena un commit con una clave falsa de prueba (y después borrar la prueba)
- [x] Python 3.12+, entorno virtual en `backend/.venv`
- [x] Playwright instalado con Chromium
- [x] `pyproject.toml` con FastAPI, Playwright, Pydantic, pytest, ruff
- [ ] `.env` creado desde `.env.example` (clave de Gemini)
- [x] Hola mundo: script que abre una URL con Playwright y imprime el título

✅ **Listo cuando:** `python -m auditor.hello https://ejemplo.com` imprime el título de la página.

## M1 · El robot ve (~10 h) · ref. 21-27 dic
- [ ] `capture/session.py`: abre el navegador con viewport y user agent realistas
- [ ] `capture/recorder.py`: graba requests, consola, errores de página, cookies, capturas
- [ ] Lee variables globales (`dataLayer`, `Shopify`, `LS`, etc.)
- [ ] Asigna `evidence_id` a cada elemento
- [ ] Guarda todo en un JSON por paso
- [ ] Probado con 3 tiendas conocidas

✅ **Listo cuando:** `python -m auditor.capture <url>` genera un JSON con los requests de la página de inicio
y Kevin puede reconocer en él lo mismo que vería en la pestaña Network de DevTools.

## M2 · Mini webhook + elegir tiendas (~12 h) · ref. 28 dic-3 ene
- [ ] Mini proyecto en TypeScript (repo aparte, ver `mini-webhook/CLAUDE.md`), publicado
- [ ] Lista de 30 tiendas en `evals/ground_truth.csv` (solo URL, país, plataforma esperada):
      20 argentinas (Tiendanube, WooCommerce, Shopify, VTEX) + 10 de afuera
- [ ] Criterio de elección anotado: mezcla de plataformas, tamaños y "tiendas con problemas probables"

✅ **Listo cuando:** el webhook responde online y las 30 URLs están en el CSV.

## M3 · Detectores + respuesta correcta (~20 h) · ref. 4-10 ene
- [ ] Detectores de `docs/DETECTORS.md`: plataforma, GTM, GA4, Meta, errores
- [ ] Kevin completa a mano, con DevTools, la respuesta correcta de las 30 tiendas en el CSV
      (por ahora solo página de inicio: qué herramientas hay y con qué IDs)
- [ ] Tests con fixtures guardados (sin internet)
- [ ] `evals/run_detection.py` compara detectores vs CSV y da puntaje por revisión

✅ **Listo cuando:** el script corre sobre las 30 tiendas y muestra el % de acierto de cada detector.

## M4 · El robot navega (~20 h) · ref. 11-17 ene
- [ ] `navigation/heuristics.py`: inicio → producto → carrito con reglas
- [ ] `navigation/guardrails.py`: dominio, palabras prohibidas, límites
- [ ] `llm/base.py` + `llm/gemini.py`
- [ ] `navigation/agent.py` + `tools.py`: el agente como respaldo cuando fallan las reglas
- [ ] La captura cubre los 3 pasos
- [ ] Kevin completa en el CSV los eventos de producto y carrito (¿se dispara `add_to_cart`?)
- [ ] `evals/run_navigation.py`: % que llega a producto y a carrito, separando reglas vs agente
- [ ] ➕ Arrancan las postulaciones (~6 h/semana)

✅ **Listo cuando:** sabemos en qué % de las 30 tiendas llega al carrito, y cuánto aporta el agente.

## M5 · Diagnóstico y reporte (~16 h) · ref. 18-24 ene
- [ ] `report/models.py` según `schemas/report.schema.json`
- [ ] `report/diagnose.py`: prompt + salida estructurada en español e inglés
- [ ] `report/validate.py`: evidencia obligatoria e IDs reales; un reintento si falla
- [ ] `pipeline.py`: URL → reporte, de punta a punta
- [ ] `evals/run_report.py`: % de hallazgos con evidencia válida + coincidencia con el CSV
- [ ] Registro de tokens, latencia y costo estimado por auditoría

✅ **Listo cuando:** las 30 tiendas tienen reporte y ninguno tiene hallazgos sin evidencia.

## M6 · La página (~16 h) · ref. 25-31 ene
- [ ] Postgres (Neon) + modelos de `ARCHITECTURE.md`
- [ ] API: crear auditoría, consultar, progreso en vivo
- [ ] Caché 24 h por dominio y límite de 3 por visitante por día
- [ ] Frontend: pegar URL, progreso, reporte, selector de idioma, "Ver detalle técnico", capturas
- [ ] Página "Cómo lo medimos" con el último resultado de evals

✅ **Listo cuando:** funciona de punta a punta en local con una tienda nueva (que no esté en las 30).

## M7 · Publicar (~14 h) · ref. 1-7 feb
- [ ] Cuenta de Google Cloud con **alerta de presupuesto en USD 1** (antes de cualquier deploy)
- [ ] Dockerfile del backend sobre la imagen oficial de Playwright para Python
- [ ] Deploy en Cloud Run con la configuración de ARCHITECTURE.md (min-instances 0, concurrency 1)
- [ ] Postgres de producción en Neon
- [ ] Frontend en Cloudflare
- [ ] Claves solo en Secret Manager / secretos de cada servicio; verificar que el frontend publicado no expone ninguna
- [ ] Plan B si Cloud Run no funciona (ver "Deploy" en ARCHITECTURE.md)
- [ ] Dominio comprado (cualquier registrador, revisar precio de renovación) y conectado vía Cloudflare (ej.: `auditor.tudominio.com`)
- [ ] README en inglés: problema, demo, arquitectura, decisiones, evals, costo/latencia, límites
- [ ] Video de demo de 2 minutos: consulta normal, tienda con problema, tienda bloqueada, evals
- [ ] `docs/LOG.md` completo: sirve de guion para entrevistas

✅ **Listo cuando:** Kevin puede mandarle el link a un reclutador.

🚦 **Control:** si M7 no está cerrado, no se empieza nada nuevo (incluida la accesibilidad).

---

## Después de M7 (ref. 8 feb-14 mar)

Ya no es construcción: preparación de entrevistas, postulaciones y mudanza.
Ajustes al auditor solo si salen de feedback real (entrevistas, usuarios).
Opcional, solo si sobró tiempo: módulo de accesibilidad.
