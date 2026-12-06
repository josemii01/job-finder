## Plan

### Análisis de impacto

- **Archivos a crear:** `docs/ARCHITECTURE.md`; `src/job_finder/domain/*.py` (modelos, exclusion, fit_score, shortlist, volume_budget, deduplication, text_match, profile_terms, seniority, modality)
- **Tests:** `tests/domain/test_*.py`

### Diseño técnico

`DomainModel` pydantic base. Funciones puras. Shortlist es función de (ofertas puntuadas, umbral, límite 5).

### Estrategia de testing

- **Unitarios:** pytest dominio
- **Lógica de negocio:** mismos tests con ofertas de juguete
- **UI:** No aplica
- **Punta a punta:** No aplica
- **Comando:** `uv run pytest tests/domain`, ruff, lint-imports

### Riesgos y mitigaciones

- **Riesgo:** rúbrica ambigua → **Mitigación:** las fórmulas cerradas en la spec; tabla de ejemplos en tests como contrato.

### Capas

Mapa en `docs/ARCHITECTURE.md` (ronda 0). Código de esta fase: solo `domain` y `shared`.

### Traducción a tests

- **Escenario 0:** Mapa → Comprobación de concepto (`docs/ARCHITECTURE.md`)
- **Escenario 1:** Exclusión → `tests/domain/test_exclusion.py`
- **Escenario 2:** Top 5 → `tests/domain/test_shortlist.py`
- **Escenario 3:** Determinismo → `tests/domain/test_fit_score.py`

### Comprobación de concepto

- **Documento:** `docs/ARCHITECTURE.md`
  - **Tiene que decir:** rutas de capas, bootstrap como raíz de composición, notebooks como presentación, `uv run lint-imports`
  - **Código:** `src/job_finder/` (esqueleto de la 01)
- **Documento:** esta spec
  - **Tiene que decir:** seis notas, umbral, máximo cinco, sin I/O
  - **Código:** `src/job_finder/domain/`

### Estilo

Ruff. Modelos frozen.

### Ronda 0

`docs/ARCHITECTURE.md` desde la plantilla, rellenado con el esqueleto.

### Ronda 1

Modelos y exclusiones.

### Ronda 2

Rúbrica, shortlist, volumen, deduplicación.
