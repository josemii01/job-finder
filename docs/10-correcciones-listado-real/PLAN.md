## Plan

### Análisis de impacto

- **Archivos nuevos:** `src/job_finder/bootstrap/ensure_chrome.py`, `tests/test_ensure_chrome.py`, `docs/10-correcciones-listado-real/*`
- **Archivos modificados:** bootstrap (`list_daily_shortlist`, `first_login`, `__init__.py`), `infrastructure/browser/*`, dominio (`job_card`, `search_url`, `risk_signal`, `fit_score`, `modality`), notebook, `CONFIGURACION.md`, `README.md`, specs 05/06/07, tests asociados

### Diseño técnico

Flujo notebook: `list_daily_shortlist` → `ensure_chrome_open` (reutilizar puerto, descubrir proceso o `open_chrome`) → `create_linkedin_shortlist_runner` → `ChromeSession.connect` → `LinkedInJobSearch.collect` → `build_daily_shortlist` → vista con mensaje vacío enriquecido.

Correcciones de DOM: selectores i18n, tarjetas por `componentkey`, `page.frames` como propiedad Playwright, riesgo sin reCAPTCHA de fondo.

### Estrategia de testing

- **Unitarios / dominio:** `test_ensure_chrome`, `test_risk_signal`, `test_fit_score`, `test_job_card` (fixture), `test_chrome_session`
- **Infraestructura:** `test_linkedin_jobs` con `FakePage`
- **Bootstrap / notebook:** `test_list_daily_shortlist`, `test_notebook_daily_shortlist`, `test_package`
- **Punta a punta:** manual en `ROUNDS.md` (LinkedIn real, no obligatorio en CI)
- **Comando:** `uv run pytest` · `uv run ruff check` · `uv run ruff format --check`

### Riesgos y mitigaciones

- **Riesgo:** UI LinkedIn cambia → **Mitigación:** tests con fixtures; fallo `collect.zero_cards` si 0 tarjetas en lote.
- **Riesgo:** segundo Chrome con mismo perfil → **Mitigación:** no borrar `chrome-port` al cerrar Playwright; descubrir puerto existente.

### Capas

Bootstrap, infraestructura browser, dominio (parsers y puntuación), presentación (notebook + CONFIGURACION).

### Traducción a tests

- **Escenario 1:** Chrome ensure → `test_ensure_chrome.py`
- **Escenario 2:** Tarjetas / riesgo / stack → `test_linkedin_jobs`, `test_risk_signal`, `test_fit_score`
- **Escenario 3:** Notebook sin imports prohibidos → `test_notebook_daily_shortlist.py`

### Comprobación de concepto

- **Documento:** `CONFIGURACION.md` y README (fase 10)
- **Código:** `bootstrap.list_daily_shortlist`, `ensure_chrome_open`
- **Manual:** celda 3 → shortlist o mensaje con N revisadas (ver `ROUNDS.md`)

### Estilo

Ruff en `.py` e ipynb; mensajes de usuario en español en notebook; API bootstrap sin nuevos imports de infra en celdas.

### Ronda 1

Bootstrap Chrome + listado integrado.

### Ronda 2

Dominio (tarjetas, riesgo, puntuación) y recolector.

### Ronda 3

Notebook, CONFIGURACION, specs 05/06/07 y cierre.