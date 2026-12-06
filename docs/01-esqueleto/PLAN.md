## Plan

### Análisis de impacto

- **Archivos a crear:**
  - `pyproject.toml`, `uv.lock`, `.python-version`, `.gitignore`, `.env.example`
  - `src/job_finder/{__init__,shared,domain,application,infrastructure/{browser,storage,ai},bootstrap}/`
  - `tests/` con un test de importaciones
  - `profile.example.md`, `criteria.example.yaml`

### Diseño técnico

Paquete src layout. Contratos import-linter como en el plan global. `PROJECT_ROOT` en `shared/project_paths.py`. Catálogo de errores vacío o mínimo en `shared/errors.py`.

### Estrategia de testing

- **Unitarios:** pytest `tests/test_package.py`, `tests/test_import_linter.py`
- **Lógica de negocio:** No aplica
- **UI:** No aplica
- **Punta a punta:** No aplica
- **Comando:** `uv run pytest`, `uv run ruff check`, `uv run ruff format --check`, `uv run lint-imports`

### Riesgos y mitigaciones

- **Riesgo:** capas vacías que no importan → **Mitigación:** `__init__.py` y un test que importa `job_finder`.

### Capas

Se crean todas; no se rellenan.

### Traducción a tests

- **Escenario 1:** Sync y checks → comandos de verificación
- **Escenario 2:** Fronteras → `tests/test_import_linter.py`
- **Escenario 3:** Secretos fuera → `tests/test_local_templates.py` o comprobación de `.gitignore`

### Comprobación de concepto

- **Documento:** `README.md`
  - **Tiene que decir:** cómo hacer `uv sync` y los cuatro checks
  - **Código:** `pyproject.toml`

### Estilo

Ruff E, F, I. Formato ruff.

### Ronda 1

Manifiesto, capas, gitignore, plantillas, tests de paquete y fronteras.
