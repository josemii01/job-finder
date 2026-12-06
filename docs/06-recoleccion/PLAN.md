## Plan

### Análisis de impacto

- **Archivos a crear:**
  - `domain/search_url.py`, `risk_signal.py`, `human_pacer.py`, `volume_budget.py` (si no está)
  - `application/run_brake.py`
  - `infrastructure/browser/linkedin_jobs.py`
  - tests grandes con dobles de página

### Diseño técnico

`LinkedInJobSearch` recibe la página. Tras cada carga y tras scroll: `detect_risk`. Presupuesto en dominio.

### Estrategia de testing

- **Unitarios:** search_url, risk_signal, volume_budget
- **Lógica de negocio:** recolector con página falsa
- **UI:** No aplica
- **Punta a punta:** No contra LinkedIn
- **Comando:** pytest domain + test_linkedin_jobs + test_run_brake

### Riesgos y mitigaciones

- **Riesgo:** tests frágiles al DOM → **Mitigación:** dobles que simulan cajas y filtros, no el sitio real.

### Capas

Dominio (pasos, riesgo, presupuesto), application (freno), browser (adaptador).

### Traducción a tests

- **Escenario 1:** Límites → `test_linkedin_jobs.py` / `test_volume_budget.py`
- **Escenario 2:** Freno → `test_risk_signal.py`, `test_run_brake.py`
- **Escenario 3:** Búsqueda vacía → `test_linkedin_jobs.py`

### Comprobación de concepto

- **Documento:** README
  - **Tiene que decir:** límites, qué clics hay, qué hacer con `run-block`
  - **Código:** recolector y freno

### Estilo

Ruff. URLs de frames de riesgo no se loguean.

### Ronda 1

Pasos de búsqueda, riesgo, presupuesto, freno.

### Ronda 2

Adaptador LinkedInJobSearch y tests con dobles.
