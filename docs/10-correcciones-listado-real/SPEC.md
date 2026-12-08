## Spec

> Estado: **Implementada** · Creada: 2026-12-08 · Aprobada: 2026-12-08 · Fase: 10 Correcciones y listado real

Cierra el hueco entre la fase 09 (documentación de datos) y un **listado diario real** desde el notebook: Chrome sin paso manual obligatorio, DOM LinkedIn en español, puntuación con ofertas sin campo `technologies` estructurado, y mensajes comprensibles cuando la shortlist queda vacía.

### Metadata

- **Componente(s) Afectado(s):** `bootstrap/` (`ensure_chrome`, `list_daily_shortlist`, `first_login`), `infrastructure/browser/` (`chrome_session`, `linkedin_jobs`, `open_chrome`), `domain/` (`job_card`, `search_url`, `risk_signal`, `fit_score`, `modality`), `notebooks/daily_shortlist.ipynb`, `CONFIGURACION.md`, `README.md`
- **Impacto:** Alto (producto usable con LinkedIn real)

### Requerimientos funcionales

- [x] **RF-01:** `list_daily_shortlist` llama `ensure_chrome_open` antes de recolectar. El flujo notebook no exige `open_chrome` en terminal (sigue disponible como opción).
- [x] **RF-02:** Si falta `data/chrome-port` pero Chrome dedicado sigue en marcha, recuperar el puerto CDP (`discover_chrome_debug_port` en Windows) y reescribir el fichero.
- [x] **RF-03:** `ChromeSession.close()` solo desconecta Playwright; no borra `chrome-port`.
- [x] **RF-04:** Caja AI job search: selector multidioma (inglés y español mínimo). Ver ampliación en spec de la fase 06.
- [x] **RF-05:** Extracción de tarjetas con `componentkey="job-card-component-ref-…"` sin exigir `role="button"` en el mismo nodo; título desde texto si no hay `aria-label`.
- [x] **RF-06:** `detect_risk` no marca captcha solo por iframes `google.com/recaptcha` embebidos en páginas normales.
- [x] **RF-07:** Navegación Playwright con `domcontentloaded`, timeouts ampliados, espera a URL de resultados y a tarjetas visibles antes de parsear HTML.
- [x] **RF-08:** Puntuación con ofertas reales: stack por mención en título y descripción; modalidad inferida desde el texto de ubicación (`remoto` / `híbrido`).
- [x] **RF-09:** Shortlist vacía: mensaje explicativo usando la última línea de `data/runs.jsonl` y el umbral de `criteria.yaml`; celda 3 del notebook imprime cierre del listado.
- [x] **RF-10:** Timeout de Playwright en listado → mensaje claro al usuario, no solo error técnico genérico.

### Requerimientos no funcionales (límites)

- [x] **RNF-01:** Tests con dobles y fixtures; sin CI obligatorio contra LinkedIn en vivo.
- [x] **RNF-02:** Notebook versionado sin salidas; errores de negocio sin trazas ni secretos (fase 07).
- [x] **RNF-03:** No versionar `data/`, `criteria.yaml` local ni `.env`.

### Criterios de aceptación

- **Escenario 1:** Listado real
  - **Dado que:** hay sesión `li_at`, criterios válidos y Chrome dedicado
  - **Cuando:** se ejecuta `bootstrap.list_daily_shortlist()` desde el notebook
  - **Entonces:** termina sin error técnico genérico y devuelve shortlist o mensaje vacío con contador de ofertas revisadas

- **Escenario 2:** Regresión
  - **Cuando:** corre `uv run pytest`
  - **Entonces:** suite en verde y ruff sin fallos en código tocado

### Casos de borde y errores

- [x] **CB-01:** Ofertas ya vistas en `offer-state.sqlite` no se reabren; mensaje si 0 nuevas en la pasada.
- [x] **CB-02:** Perfil Chrome bloqueado o segundo arranque fallido → mensaje de no poder arrancar Chrome dedicado.

### Huecos

- Descripción de oferta en HTML LinkedIn actual: el parser de detalle puede seguir vacío; la puntuación de stack usa título (y descripción cuando exista). Ampliar parsers si LinkedIn cambia otra vez.
- `discover_chrome_debug_port` orientado a Windows (WMI); otras OS pueden requerir otro mecanismo.

### Relación con fases anteriores

- Ampliaciones documentadas en specs **05**, **06** y **07** (sin reabrir su estado Implementada).