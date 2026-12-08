## Plan

### Análisis de impacto

- **Archivos a crear:**
  - `domain/search_url.py`, `risk_signal.py`, `human_pacer.py`, `volume_budget.py` (si no está)
  - `application/run_brake.py`
  - `infrastructure/browser/linkedin_jobs.py`
  - tests grandes con dobles de página

### Diseño técnico

`LinkedInJobSearch` recibe la página. UI: **AI job search** (no copiar la caja clásica ni `/jobs/search/` de job-helper). `build_search_steps` lee `Criteria.searches` de la fase 05b. `search_url` conoce `/jobs/search-results/`, `keywords` y `geoId` del mapa de **esta** spec; no arma `/jobs/search/` ni `f_WT`. Tras cada carga y tras scroll: `detect_risk`. Presupuesto: `limits` del YAML con techo `volume_budget`. Texto de consulta = roles + modalidades (`remote or hybrid`, etc.).

### Estrategia de testing

- **Unitarios:** search_url, risk_signal, volume_budget
- **Lógica de negocio:** recolector con página falsa
- **UI:** No aplica
- **Punta a punta:** No contra LinkedIn
- **Comando:** pytest domain + test_linkedin_jobs + test_run_brake

### Riesgos y mitigaciones

- **Riesgo:** tests frágiles al DOM o LinkedIn cambia la UI → **Mitigación:** dobles de la caja `Describe the job you want`; tests que fallan si se esperaban tarjetas y salen 0; lote real con todas las búsquedas a 0 es fallo, no shortlist vacía.
- **Riesgo:** `f_TPR` o la URL directa no funcionan → **Mitigación:** huecos en la spec; no usarlos hasta verificar en vivo.

### Capas

Dominio (pasos, riesgo, presupuesto), application (freno), browser (adaptador).

### Traducción a tests

- **Escenario 1:** Límites → `test_linkedin_jobs.py` / `test_volume_budget.py`
- **Escenario 2:** Freno → `test_risk_signal.py`, `test_run_brake.py`
- **Escenario 3:** Búsqueda vacía → `test_linkedin_jobs.py`
- **Escenario 4:** Lote vacío → `test_linkedin_jobs.py`

### Comprobación de concepto

- **Documento:** README
  - **Tiene que decir:** límites, caja única, `geoId`, sin `f_WT`, `run-block`, cero tarjetas en todo el lote es fallo
  - **Código:** recolector y freno

### Estilo

Ruff. URLs de frames de riesgo no se loguean.

### Ronda 1

Pasos de búsqueda desde `criteria.searches` (`search-results`, keywords, geoId propio, texto con modalidad), riesgo, presupuesto + `limits`, freno.

### Ronda 2

Adaptador LinkedInJobSearch (caja AI job search) y tests con dobles; fallo si 0 tarjetas cuando el doble las tenía.
