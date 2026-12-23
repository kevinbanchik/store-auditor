# Log de hitos · guion para entrevistas

Al cerrar cada hito, 5 líneas máximo:
- **Qué se construyó**
- **Decisión clave y por qué** (alternativa descartada)
- **Qué salió distinto de lo esperado**
- **Número que lo demuestra** (puntaje, %, tiempo, costo)
- **Qué haría distinto en un despliegue real con un cliente**

---

<!-- M0 -->
## M0 · Preparar el terreno · 23 dic 2026
- **Qué se construyó:** repo público con entorno Python 3.13, Playwright + Chromium (hola mundo que imprime el título de una URL) y doble barrera de secretos: hook `gitleaks` en pre-commit + secret scanning y push protection en GitHub.
- **Decisión clave:** usar el hook `gitleaks-system` (binario instalado con Homebrew) en vez del hook por defecto que compila con Go; descarté actualizar Go en toda la máquina solo para un hook.
- **Qué salió distinto:** las dos primeras pruebas "frenaron" el commit, pero por errores del hook (Go 1.20 viejo, argumentos inválidos), no por detectar la clave. Solo di la prueba por buena cuando gitleaks reportó el hallazgo: un control se valida por la razón correcta, no solo por el resultado.
- **Número:** 1/1 token falso detectado (`github-pat`) y bloqueado; 0 hallazgos en los 21 archivos del primer commit.
- **En un cliente real:** fijaría las herramientas del equipo (versión de gitleaks y pre-commit) en un script de setup o devcontainer, y correría gitleaks también en CI, para no depender de que cada máquina tenga el hook instalado.
