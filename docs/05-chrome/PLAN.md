## Plan

### Análisis de impacto

- **Archivos a crear:**
  - `infrastructure/browser/open_chrome.py`, `chrome_session.py`
  - `domain/job_card.py`, `domain/offer_detail.py`
  - `tests/fixtures/*.html`, tests de browser (dobles) y de extractores

### Diseño técnico

Extractores puros sobre string HTML. `linkedin_jobs` aún no busca. Página tipada `Any` fuera del módulo que importa Playwright.

### Estrategia de testing

- **Unitarios:** extractores con fixtures
- **Lógica de negocio:** No aplica
- **UI:** No aplica
- **Punta a punta:** No contra Chrome real; `open_chrome` y sesión con procesos/puerto mockeados
- **Comando:** pytest domain + infrastructure/browser

### Riesgos y mitigaciones

- **Riesgo:** acoplar a clases CSS hash de LinkedIn → **Mitigación:** fixtures con `componentkey`, `data-testid`, `aria-label` y `href` `/jobs/view/<id>`; un test falla si el fixture con ofertas rinde 0 tarjetas.

### Capas

`domain` (HTML) e `infrastructure/browser`.

### Traducción a tests

- **Escenario 1:** Conectar → `tests/infrastructure/test_chrome_session.py`
- **Escenario 2:** Tarjetas → `tests/domain/test_job_card.py`
- **Escenario 3:** Detalle → `tests/domain/test_offer_detail.py`

### Comprobación de concepto

- **Documento:** README
  - **Tiene que decir:** cómo abrir Chrome con el script y que el login es a mano
  - **Código:** `open_chrome.py`

### Estilo

Ruff. Playwright no sale de `browser/`.

### Ronda 1

Extractores y fixtures de AI job search.

### Ronda 2

open_chrome y ChromeSession.
