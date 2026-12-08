## Plan

### Análisis de impacto

- **Archivos a crear:** `domain/profile_terms.py`, `domain/session_policy.py`, tests `tests/domain/test_profile_terms.py`, `tests/domain/test_session_policy.py`
- **Archivos a modificar:** `infrastructure/storage/criteria.py`, modelo `Criteria` / tipos de búsqueda y límites, `domain/fit_score.py`, `infrastructure/browser/chrome_session.py`, `criteria.example.yaml` (oficial = esquema largo), `profile.example.md`, `README.md`, tests de loader y shortlist

### Diseño técnico

1. Escribir `profile_terms` en `job_finder.domain` (regla de encabezados Dominado / En aprendizaje). No copiar el módulo de job-helper.
2. Tipos de dominio para `Search`, `Limits` y rúbrica; loader YAML largo → `Criteria` que sigue sirviendo a `build_daily_shortlist`.
3. `session_policy` pura; `ChromeSession` solo traduce el veredicto a error de negocio.
4. Umbral de shortlist = `limits.fit_threshold`. `searches` se guardan para la 06.

### Estrategia de testing

- **Unitarios:** `profile_terms`, `session_policy`
- **Infra:** loader con el nuevo `criteria.example.yaml`
- **Application:** regresión `test_build_daily_shortlist`
- **Comando:** `uv run pytest`

### Riesgos y mitigaciones

- **Riesgo:** romper `criteria.yaml` locales cortos → **Mitigación:** README de migración; error si falta `searches`.
- **Riesgo:** copiar job-helper → **Mitigación:** plantillas de formato; código propio.

### Capas

`domain`, `infrastructure/storage`, `infrastructure/browser` (solo cablear política).

### Traducción a tests

- **Escenario 1:** `test_profile_terms.py`
- **Escenario 2:** `test_criteria_loader.py`
- **Escenario 3:** `test_build_daily_shortlist.py`
- **Escenario 4:** `test_session_policy.py` y ajuste de `test_chrome_session.py`

### Comprobación de concepto

- **Documento:** README + plantillas
- **Código:** loader + profile_terms + session_policy

### Estilo

Ruff. Sin YAML fuera de storage.

### Ronda 1

`profile_terms`, plantilla de perfil.

### Ronda 2

Loader criterios, adapter, `session_policy` y `ChromeSession`.