## Plan

### Análisis de impacto

- **Archivos a crear:** `notebooks/daily_shortlist.ipynb`, `bootstrap/list_daily_shortlist.py`, `tests/test_notebook_daily_shortlist.py`, `tests/test_list_daily_shortlist.py`

### Diseño técnico

`list_daily_shortlist` valida API si hace falta, conecta Chrome, llama al caso de uso, traduce errores a `DailyShortlistError` con `message` seguro.

### Estrategia de testing

- **Unitarios:** bootstrap con dobles
- **Lógica de negocio:** No aplica aquí
- **UI:** estructura del notebook (cuatro pasos, imports)
- **Punta a punta:** No contra Electron/LinkedIn
- **Comando:** pytest de notebook y list_daily_shortlist

### Riesgos y mitigaciones

- **Riesgo:** ofertas en git → **Mitigación:** test de que no hay outputs; nbstrip si hace falta.

### Capas

Presentación (`notebooks/`) y `bootstrap`.

### Traducción a tests

- **Escenario 1:** Ficheros → test de list/bootstrap o celda
- **Escenario 2:** Resultado → test de bootstrap
- **Escenario 3:** Sin salidas → `test_notebook_daily_shortlist.py`

### Comprobación de concepto

- **Documento:** README
  - **Tiene que decir:** `uv run jupyter lab`, orden de celdas, abrir Chrome antes de listar
  - **Código:** notebook y `list_daily_shortlist`

### Estilo

Ruff sobre el ipynb.

### Ronda 1

`list_daily_shortlist` y notebook de cuatro celdas.
