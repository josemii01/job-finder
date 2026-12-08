## Plan

### Análisis de impacto

- **Archivos a crear:** `docs/07b-bootstrap-notebook/` (este paquete de docs)
- **Archivos a modificar:** `bootstrap/__init__.py`, notebook, tests de notebook y paquete, README, índice, ARCHITECTURE, notas en 08 y 09

### Diseño técnico

Reexportar en `job_finder.bootstrap` las funciones que el notebook necesita. Celdas: un único `from job_finder import bootstrap`.

### Estrategia de testing

- `test_package.py`: `from job_finder import bootstrap`
- `test_notebook_daily_shortlist.py`: imports de fachada

### Capas

Presentación (`notebooks/`) y raíz de composición (`bootstrap/`).

### Ronda 1

Docs 07b, índice, ARCHITECTURE, 08/09. Código de fachada, notebook, tests.
