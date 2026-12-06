## Plan

### Análisis de impacto

- **Archivos a crear:**
  - `application/profile_source.py`, `criteria_source.py`, `offer_state_store.py`, `run_blocker.py`, `run_log_writer.py`
  - `infrastructure/storage/profile.py`, `criteria.py`, `offer_state.py` (o sqlite en storage), `run_block.py`, `run_log.py`
  - tests en `tests/infrastructure/` y de puertos

### Diseño técnico

Puertos Protocol/ABC. Adaptadores leen rutas por parámetro, no `.env`. Sqlite en `data/offer-state.sqlite`.

### Estrategia de testing

- **Unitarios:** tests de storage con directorio temporal
- **Lógica de negocio:** puertos con dobles en application si hace falta
- **UI:** No aplica
- **Punta a punta:** No aplica
- **Comando:** pytest de storage

### Riesgos y mitigaciones

- **Riesgo:** YAML en dominio → **Mitigación:** import-linter.

### Capas

`application` (puertos) e `infrastructure/storage`.

### Traducción a tests

- **Escenario 1:** Carga válida → `tests/infrastructure/test_criteria_loader.py`, `test_profile_source.py`
- **Escenario 2:** Carga inválida → mismos
- **Escenario 3:** Estado → `tests/infrastructure/test_offer_state_store.py`

### Comprobación de concepto

- **Documento:** README
  - **Tiene que decir:** copiar plantillas a `profile.md` y `criteria.yaml`
  - **Código:** loaders

### Estilo

Ruff. Errores sin contenido de perfil.

### Ronda 1

Loaders de perfil y criterios.

### Ronda 2

Estado, log y bloqueo.
