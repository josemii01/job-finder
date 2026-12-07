# Rondas — fase 02 Dominio

## Ronda 0

**Tasks:** TASK-01, TASK-02

**Veredicto:** pasa

- Esqueleto: `uv run pytest` 5 passed; `ruff check` y `ruff format --check` ok; `lint-imports` 5 contratos KEPT.
- Creado `docs/ARCHITECTURE.md` desde la plantilla: rutas de shared, domain, application, infrastructure (browser, storage, ai), bootstrap, presentación (`notebooks/`) y tests. Comando de fronteras `uv run lint-imports`. Sin `Por decidir` en el mapa.
- Sin código de dominio en esta ronda.

**Linter:** no aplica a docs.

**Docs desfasadas:** `AGENTS.md` ya apunta a `docs/ARCHITECTURE.md` cuando exista; el fichero ya existe. README aún no enlaza el mapa.

**Comprobaciones fallidas:** ninguna.

## Ronda 1

**Tasks:** TASK-03

**Veredicto:** pasa

- Pydantic 2.x en dependencias. `DomainModel` frozen, extra prohibido.
- `exclude_offer` por título, descripción, tecnologías, idiomas, seniority, empresa, sector y contrato.
- CB-01: pesos que no suman 100 no cargan (`ValidationError`).
- `uv run pytest`: 9 passed. Ruff ok. import-linter 5 KEPT.

**Linter:** ruff E,F,I y formato.

**Docs desfasadas:** README no menciona pydantic ni `docs/ARCHITECTURE.md`.

**Comprobaciones fallidas:** ninguna.

## Ronda 2

**Tasks:** TASK-04, TASK-05

**Veredicto:** pasa

- Rúbrica de seis notas y total ponderado; `build_shortlist` umbral y tope 5; `unique_offers` por id; presupuesto 3 búsquedas y 30 ofertas abiertas.
- Tests: exclusión, fit_score (determinismo y fórmulas), shortlist (top 5 y vacía), deduplicación, volumen.
- `uv run pytest`: 17 passed. Ruff ok. import-linter 5 KEPT.

**Linter:** ruff E,F,I y formato.

**Docs desfasadas:** README aún no enlaza `docs/ARCHITECTURE.md` ni menciona pydantic.

**Comprobaciones fallidas:** ninguna.

## Cierre

**Task:** TASK-06 (`concept-tester`)

**Veredicto:** pasa

- `docs/ARCHITECTURE.md` coincide con `src/job_finder/{shared,domain,application,infrastructure/{browser,storage,ai},bootstrap}` y `tests/`; presentación `notebooks/` (fase 07). Comando `uv run lint-imports`.
- Dominio no importa infraestructura, Playwright, YAML ni IA. Modelos frozen. Seis notas, umbral, máximo cinco, presupuesto 3/30, deduplicación por id.
- README enlaza constitución y mapa de capas.

**Ficheros de docs:** `docs/ARCHITECTURE.md`, `README.md`, esta spec (estado Implementada).

**Observaciones:** ninguna.
