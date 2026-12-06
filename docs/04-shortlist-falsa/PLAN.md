## Plan

### Análisis de impacto

- **Archivos a crear:**
  - `application/offer_source.py`, `application/build_daily_shortlist.py`
  - `bootstrap/daily_shortlist.py` (o equivalente)
  - `tests/application/test_build_daily_shortlist.py`
  - doble de `OfferSource` en tests

### Diseño técnico

Fábrica `build_daily_shortlist(*, profile, criteria, offers, state, ...) -> execute`. Comando vacío o con rutas ya inyectadas.

### Estrategia de testing

- **Unitarios:** No aplica
- **Lógica de negocio:** pytest application con dobles
- **UI:** No aplica
- **Punta a punta:** No aplica
- **Comando:** `uv run pytest tests/application`

### Riesgos y mitigaciones

- **Riesgo:** bootstrap importa Playwright pronto → **Mitigación:** esta ronda solo storage + falso.

### Capas

`application` y `bootstrap`.

### Traducción a tests

- **Escenario 1:** Lista de cinco → `test_build_daily_shortlist.py`
- **Escenario 2:** Vistas fuera → mismo
- **Escenario 3:** Vacío → mismo

### Comprobación de concepto

- **Documento:** README
  - **Tiene que decir:** se puede listar con ofertas de ejemplo, sin Chrome
  - **Código:** bootstrap + OfferSource falso

### Estilo

Ruff.

### Ronda 1

Puerto, caso de uso, bootstrap, tests.
